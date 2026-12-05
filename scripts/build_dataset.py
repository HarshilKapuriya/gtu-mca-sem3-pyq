"""
Dataset Builder for Exam Prep & PYQ Analysis Web App.

Pipeline:
1. Parses all PDFs in `Syllabus/` and `previous year papers/` via `extract_and_parse.py`.
2. Applies curated semantic groupings, clean syllabus unit definitions, and exam-ready solutions.
3. Automatically clusters & unit-maps any newly added unseen PYQ PDFs if the user re-runs later.
4. Scores importance (1-100), assigns Priority Tiers, ranks questions, and emits `data/index.json`
   and `data/<subject-slug>.json`.
"""

from __future__ import annotations

import datetime
import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Any

from extract_and_parse import ROOT_DIR, match_subjects, slugify
from curated import containerization, daa, devops, mad, se

CURATED_MODULES = {
    "containerization": containerization,
    "daa": daa,
    "devops": devops,
    "mad": mad,
    "se": se,
}

STOPWORDS = {
    "what", "is", "are", "the", "a", "an", "in", "of", "for", "and", "or", "to",
    "with", "how", "why", "explain", "describe", "discuss", "define", "write",
    "short", "note", "detail", "detailed", "brief", "suitable", "example",
    "examples", "using", "its", "their", "your", "any", "two", "three", "four",
    "five", "different", "various", "between", "compare", "differentiate",
    "process", "steps", "problem", "method", "approach", "system", "android",
    "software", "application", "used", "need", "there", "below", "also",
}

DEFAULT_ACCENT_COLORS = ["#0284c7", "#2563eb", "#7c3aed", "#059669", "#d97706", "#e11d48"]


def tokenize(text: str) -> list[str]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [w for w in words if len(w) > 1 and w not in STOPWORDS]


def jaccard_similarity(text_a: str, text_b: str) -> float:
    sa, sb = set(tokenize(text_a)), set(tokenize(text_b))
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def best_matching_unit(question_text: str, units: list[dict[str, Any]]) -> dict[str, Any]:
    """Map an unseen question to its closest syllabus unit via keyword overlap."""
    q_tokens = set(tokenize(question_text))
    best_unit = units[0] if units else {"unitNumber": 1, "title": "General", "weightage": 20, "topics": []}
    best_score = -1.0
    for u in units:
        u_text = f"{u.get('title', '')} {' '.join(u.get('topics', []))} {u.get('rawDescription', '')}"
        u_tokens = set(tokenize(u_text))
        overlap = len(q_tokens & u_tokens)
        if overlap > best_score:
            best_score = overlap
            best_unit = u
    return best_unit


def compute_importance_score(
    repeat_count: int,
    distinct_papers: int,
    total_papers: int,
    avg_marks: float,
    has_non_or: bool,
    unit_weightage: int | None,
    max_unit_weightage: int,
    core_relevance: int,
) -> tuple[int, str, str]:
    """
    Compute Importance Score (1-100) and Priority Tier:
      - Repetition frequency (highest weight: up to 55 pts)
      - Marks & exam prominence (up to 15 pts)
      - Normalized syllabus unit weightage (up to 10 pts)
      - Core syllabus concept relevance (up to 20 pts)
    """
    if total_papers >= 2:
        if repeat_count >= 3:
            freq_pts = 55
        elif repeat_count == 2:
            freq_pts = 47 + (3 if distinct_papers >= 2 else 0)
        else:
            freq_pts = 26
    else:
        # Single-paper subjects still rank core pillars High, standard topics Medium, niche Low
        freq_pts = 32 if repeat_count == 1 else 52

    marks_pts = min(12, round((avg_marks / 7.0) * 11)) + (3 if has_non_or else 1)
    unit_w = unit_weightage if unit_weightage is not None else max_unit_weightage
    unit_ratio = unit_w / max(1, max_unit_weightage)
    unit_pts = max(4, min(10, round(unit_ratio * 10)))

    # Map core_relevance (8..13) cleanly to 0..22 pts
    clamped_rel = max(8, min(13, core_relevance))
    rel_pts = round(((clamped_rel - 8) / 5.0) * 22)

    score = max(1, min(100, freq_pts + marks_pts + unit_pts + rel_pts))

    if score >= 75 or (total_papers >= 2 and repeat_count >= 2):
        return score, "High", "Must Do / High"
    if score >= 55:
        return score, "Medium", "Important / Medium"
    return score, "Low", "Good to Know / Low"


def build_subject_dataset(raw_subj: dict[str, Any], idx: int) -> dict[str, Any]:
    slug = raw_subj["slug"]
    curated = CURATED_MODULES.get(slug)
    syllabus = raw_subj["syllabus"]
    papers = raw_subj["papers"]
    total_papers = len(papers)

    # 1. Build clean Syllabus Units list
    unit_overrides = curated.SUBJECT_META.get("unitOverrides", {}) if curated else {}
    units: list[dict[str, Any]] = []
    for u in syllabus["units"]:
        unum = u["unitNumber"]
        ov = unit_overrides.get(unum, {})
        units.append(
            {
                "unitNumber": unum,
                "title": ov.get("title", u["title"]),
                "topics": ov.get("topics", u["topics"]),
                "hours": u["hours"],
                "weightage": u["weightage"],
                "labOnly": u.get("labOnly", False),
                "questionIds": [],
            }
        )
    unit_by_num = {u["unitNumber"]: u for u in units}
    max_unit_weight = max((u["weightage"] or 0 for u in units), default=20) or 20

    # 2. Index every raw question from all papers
    raw_lookup: dict[tuple[str, str], dict[str, Any]] = {}
    all_raw_entries: list[dict[str, Any]] = []
    for p in papers:
        for q in p["questions"]:
            entry = {
                "paper": p["filename"],
                "session": p["session"],
                "year": p["year"],
                "examDate": p["examDate"],
                "questionNumber": q["questionNumber"],
                "marks": q["marks"],
                "isOr": q["isOr"],
                "rawText": q["text"],
            }
            key = (p["session"], q["questionNumber"])
            # Handle rare possibility of two papers in the exact same session
            if key not in raw_lookup:
                raw_lookup[key] = entry
            all_raw_entries.append(entry)

    # 3. Map curated groups -> occurrences
    grouped_questions: list[dict[str, Any]] = []
    matched_raw_keys: set[tuple[str, str, str]] = set()  # (paper, session, qnum)

    if curated:
        for q_spec in curated.QUESTIONS:
            occurrences = []
            for sess, qnum in q_spec["sources"]:
                # Find matching raw entries across papers
                matches = [
                    e for e in all_raw_entries
                    if e["session"] == sess and e["questionNumber"] == qnum
                ]
                for m in matches:
                    occurrences.append(m)
                    matched_raw_keys.add((m["paper"], m["session"], m["questionNumber"]))

            if not occurrences:
                continue

            alt_phrasings = []
            seen_norm = {re.sub(r"\s+", " ", q_spec["primaryQuestion"].lower()).strip()}
            for occ in occurrences:
                norm = re.sub(r"\s+", " ", occ["rawText"].lower()).strip()
                if norm not in seen_norm and occ["rawText"].strip() not in alt_phrasings:
                    alt_phrasings.append(occ["rawText"].strip())
                    seen_norm.add(norm)

            unit_obj = unit_by_num.get(q_spec["unitNumber"], units[0] if units else None)
            unit_title = unit_obj["title"] if unit_obj else f"Unit {q_spec['unitNumber']}"
            unit_weight = unit_obj["weightage"] if unit_obj else 20

            repeat_count = len(occurrences)
            distinct_papers = len({o["paper"] for o in occurrences})
            years = sorted({o["year"] for o in occurrences if o["year"]})
            sessions = []
            for o in occurrences:
                if o["session"] not in sessions:
                    sessions.append(o["session"])
            avg_marks = sum(o["marks"] for o in occurrences) / len(occurrences)
            has_non_or = any(not o["isOr"] for o in occurrences)

            score, tier, tier_label = compute_importance_score(
                repeat_count=repeat_count,
                distinct_papers=distinct_papers,
                total_papers=total_papers,
                avg_marks=avg_marks,
                has_non_or=has_non_or,
                unit_weightage=unit_weight,
                max_unit_weightage=max_unit_weight,
                core_relevance=q_spec.get("coreRelevance", 10),
            )

            grouped_questions.append(
                {
                    "id": q_spec["id"],
                    "rank": 0,
                    "primaryQuestion": q_spec["primaryQuestion"],
                    "alternatePhrasings": alt_phrasings,
                    "occurrences": occurrences,
                    "repeatCount": repeat_count,
                    "yearsAppeared": years,
                    "sessionsAppeared": sessions,
                    "marks": round(avg_marks),
                    "unitNumber": q_spec["unitNumber"],
                    "unitTitle": unit_title,
                    "topics": q_spec.get("topics", []),
                    "importanceScore": score,
                    "priorityTier": tier,
                    "priorityLabel": tier_label,
                    "solution": q_spec["solution"].strip(),
                    "examTip": q_spec["examTip"].strip(),
                }
            )

    # 4. Handle any unseen / newly added raw questions automatically (e.g., future PDFs!)
    unmatched = [
        e for e in all_raw_entries
        if (e["paper"], e["session"], e["questionNumber"]) not in matched_raw_keys
    ]
    next_auto_idx = len(grouped_questions) + 1
    for e in unmatched:
        # Try matching against existing grouped questions via Jaccard similarity
        best_grp = None
        best_sim = 0.0
        for grp in grouped_questions:
            sim = max(
                jaccard_similarity(e["rawText"], grp["primaryQuestion"]),
                *(jaccard_similarity(e["rawText"], alt) for alt in grp["alternatePhrasings"]),
            )
            if sim > best_sim:
                best_sim = sim
                best_grp = grp

        if best_grp and best_sim >= 0.45:
            best_grp["occurrences"].append(e)
            if e["rawText"] not in best_grp["alternatePhrasings"]:
                best_grp["alternatePhrasings"].append(e["rawText"])
            best_grp["repeatCount"] = len(best_grp["occurrences"])
            if e["year"] and e["year"] not in best_grp["yearsAppeared"]:
                best_grp["yearsAppeared"].append(e["year"])
                best_grp["yearsAppeared"].sort()
            if e["session"] not in best_grp["sessionsAppeared"]:
                best_grp["sessionsAppeared"].append(e["session"])
            u_obj = unit_by_num.get(best_grp["unitNumber"])
            score, tier, label = compute_importance_score(
                repeat_count=best_grp["repeatCount"],
                distinct_papers=len({o["paper"] for o in best_grp["occurrences"]}),
                total_papers=total_papers,
                avg_marks=sum(o["marks"] for o in best_grp["occurrences"]) / len(best_grp["occurrences"]),
                has_non_or=any(not o["isOr"] for o in best_grp["occurrences"]),
                unit_weightage=u_obj["weightage"] if u_obj else 20,
                max_unit_weightage=max_unit_weight,
                core_relevance=11,
            )
            best_grp["importanceScore"] = score
            best_grp["priorityTier"] = tier
            best_grp["priorityLabel"] = label
        else:
            u_match = best_matching_unit(e["rawText"], units)
            score, tier, label = compute_importance_score(
                repeat_count=1,
                distinct_papers=1,
                total_papers=total_papers,
                avg_marks=e["marks"],
                has_non_or=not e["isOr"],
                unit_weightage=u_match.get("weightage", 20),
                max_unit_weightage=max_unit_weight,
                core_relevance=9,
            )
            grouped_questions.append(
                {
                    "id": f"{slug}-{next_auto_idx:02d}",
                    "rank": 0,
                    "primaryQuestion": e["rawText"],
                    "alternatePhrasings": [],
                    "occurrences": [e],
                    "repeatCount": 1,
                    "yearsAppeared": [e["year"]] if e["year"] else [],
                    "sessionsAppeared": [e["session"]],
                    "marks": e["marks"],
                    "unitNumber": u_match["unitNumber"],
                    "unitTitle": u_match["title"],
                    "topics": u_match["topics"][:2],
                    "importanceScore": score,
                    "priorityTier": tier,
                    "priorityLabel": label,
                    "solution": (
                        f"### Newly Extracted Question ({e['session']} · {e['questionNumber']})\n\n"
                        f"**Syllabus Unit:** Unit {u_match['unitNumber']} — {u_match['title']}\n\n"
                        f"This question was automatically extracted when re-running the parser on new PDFs. "
                        f"Review the mapped syllabus topics: {', '.join(u_match['topics'][:4])}."
                    ),
                    "examTip": f"Mapped automatically to Unit {u_match['unitNumber']} ({u_match['title']}). Add a custom entry in `scripts/curated/{slug}.py` for a tailored solution.",
                }
            )
            next_auto_idx += 1

    # 5. Rank questions by importanceScore DESC, repeatCount DESC, unitNumber ASC
    grouped_questions.sort(
        key=lambda q: (-q["importanceScore"], -q["repeatCount"], q["unitNumber"], q["id"])
    )
    for rank_idx, q in enumerate(grouped_questions, start=1):
        q["rank"] = rank_idx
        u_obj = unit_by_num.get(q["unitNumber"])
        if u_obj is not None:
            u_obj["questionIds"].append(q["id"])

    short_name = (
        curated.SUBJECT_META["shortName"]
        if curated
        else raw_subj["folderName"]
    )
    accent_color = (
        curated.SUBJECT_META["accentColor"]
        if curated
        else DEFAULT_ACCENT_COLORS[idx % len(DEFAULT_ACCENT_COLORS)]
    )

    return {
        "slug": slug,
        "name": syllabus["courseName"],
        "shortName": short_name,
        "courseCode": syllabus["courseCode"],
        "category": syllabus["category"],
        "semester": syllabus["semester"],
        "academicYear": syllabus["academicYear"],
        "accentColor": accent_color,
        "syllabusFile": syllabus["syllabusFile"],
        "courseOutcomes": syllabus["courseOutcomes"],
        "referenceBooks": syllabus["referenceBooks"],
        "papers": [
            {
                "filename": p["filename"],
                "session": p["session"],
                "year": p["year"],
                "examDate": p["examDate"],
                "totalMarks": p["totalMarks"],
                "questionCount": p["questionCount"],
            }
            for p in papers
        ],
        "units": units,
        "questions": grouped_questions,
    }


def main():
    raw_subjects = match_subjects()
    data_dir = ROOT_DIR / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    subject_summaries = []
    total_raw = 0
    total_grouped = 0

    for idx, raw_subj in enumerate(raw_subjects):
        dataset = build_subject_dataset(raw_subj, idx)
        out_file = data_dir / f"{dataset['slug']}.json"
        out_file.write_text(
            json.dumps(dataset, indent=2, ensure_ascii=False), encoding="utf-8"
        )

        qs = dataset["questions"]
        raw_count = sum(p["questionCount"] for p in dataset["papers"])
        total_raw += raw_count
        total_grouped += len(qs)

        must_do = sum(1 for q in qs if q["priorityTier"] == "High")
        important = sum(1 for q in qs if q["priorityTier"] == "Medium")
        good_to_know = sum(1 for q in qs if q["priorityTier"] == "Low")
        repeated = sum(1 for q in qs if q["repeatCount"] >= 2)

        subject_summaries.append(
            {
                "slug": dataset["slug"],
                "name": dataset["name"],
                "shortName": dataset["shortName"],
                "courseCode": dataset["courseCode"],
                "category": dataset["category"],
                "semester": dataset["semester"],
                "academicYear": dataset["academicYear"],
                "accentColor": dataset["accentColor"],
                "papersAnalyzed": dataset["papers"],
                "totalUnits": len(dataset["units"]),
                "totalRawQuestions": raw_count,
                "totalQuestions": len(qs),
                "mustDoCount": must_do,
                "importantCount": important,
                "goodToKnowCount": good_to_know,
                "repeatedCount": repeated,
                "questionIds": [q["id"] for q in qs],
                "searchIndex": [
                    {
                        "id": q["id"],
                        "rank": q["rank"],
                        "question": q["primaryQuestion"],
                        "alternates": q["alternatePhrasings"],
                        "unitNumber": q["unitNumber"],
                        "unitTitle": q["unitTitle"],
                        "topics": q["topics"],
                        "priorityTier": q["priorityTier"],
                        "priorityLabel": q["priorityLabel"],
                        "repeatCount": q["repeatCount"],
                        "importanceScore": q["importanceScore"],
                        "yearsAppeared": q["yearsAppeared"],
                    }
                    for q in qs
                ],
            }
        )

    index_payload = {
        "generatedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "program": "GTU MCA Semester 3 (w.e.f. 2025-26)",
        "totalSubjects": len(subject_summaries),
        "totalRawQuestions": total_raw,
        "totalGroupedQuestions": total_grouped,
        "subjects": subject_summaries,
    }
    (data_dir / "index.json").write_text(
        json.dumps(index_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print(f"Built dataset into {data_dir}:")
    print(f"  Subjects: {len(subject_summaries)}, Raw Qs: {total_raw}, Grouped Qs: {total_grouped}")
    for s in subject_summaries:
        print(
            f"  * {s['shortName']} ({s['courseCode']}): "
            f"{s['totalRawQuestions']} raw -> {s['totalQuestions']} grouped | "
            f"High: {s['mustDoCount']}, Med: {s['importantCount']}, Low: {s['goodToKnowCount']}, "
            f"Repeated 2+: {s['repeatedCount']}"
        )


if __name__ == "__main__":
    main()
