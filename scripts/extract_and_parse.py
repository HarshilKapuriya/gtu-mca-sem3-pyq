"""
PDF Extraction and GTU Syllabus/PYQ Parsing Module.

Scans `Syllabus/` (case-insensitive) and `previous year papers/`, extracts text
using PyMuPDF + pdfplumber (with automatic OCR fallback via pytesseract if a PDF
is image-based), and parses structured syllabus units and exam questions.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

import pdfplumber
import pymupdf

ROOT_DIR = Path(__file__).resolve().parent.parent


def find_dir_case_insensitive(parent: Path, target_name: str) -> Path | None:
    """Find a subdirectory case-insensitively."""
    for child in parent.iterdir():
        if child.is_dir() and child.name.lower() == target_name.lower():
            return child
    return None


def slugify(text: str) -> str:
    """Create a URL-safe lowercase slug."""
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    return s


def extract_pdf_content(pdf_path: Path) -> dict[str, Any]:
    """
    Extract text and tables from a PDF using PyMuPDF and pdfplumber.
    Falls back to pytesseract OCR on pages that appear scanned (very low text + images).
    """
    doc = pymupdf.open(pdf_path)
    pages_text: list[str] = []
    ocr_used = False

    for page_idx, page in enumerate(doc):
        text = page.get_text("text") or ""
        if len(text.strip()) < 40 and len(page.get_images()) > 0:
            # Attempt OCR fallback
            try:
                import pytesseract
                from PIL import Image
                import io

                pix = page.get_pixmap(dpi=300)
                img = Image.open(io.BytesIO(pix.tobytes("png")))
                ocr_text = pytesseract.image_to_string(img)
                if len(ocr_text.strip()) > len(text.strip()):
                    text = ocr_text
                    ocr_used = True
            except Exception as exc:
                print(
                    f"[WARN] Page {page_idx + 1} of {pdf_path.name} looks scanned "
                    f"but OCR fallback failed ({exc})."
                )
        pages_text.append(text)

    tables_by_page: list[list[list[str]]] = []
    with pdfplumber.open(pdf_path) as pdoc:
        for ppage in pdoc.pages:
            raw_tables = ppage.extract_tables() or []
            cleaned_tables = []
            for tbl in raw_tables:
                cleaned_rows = []
                for row in tbl:
                    cleaned_rows.append(
                        [
                            re.sub(r"\s+", " ", cell).strip() if cell is not None else ""
                            for cell in row
                        ]
                    )
                cleaned_tables.append(cleaned_rows)
            tables_by_page.append(cleaned_tables)

    return {
        "full_text": "\n".join(pages_text),
        "pages_text": pages_text,
        "tables_by_page": tables_by_page,
        "ocr_used": ocr_used,
    }


def split_topics(body: str) -> list[str]:
    """Split a syllabus unit description into clean topic strings."""
    cleaned = re.sub(r"\s+", " ", body).strip()
    # Split on semicolons or commas, while keeping parenthetical groups intact
    parts: list[str] = []
    buf: list[str] = []
    depth = 0
    for ch in cleaned:
        if ch == "(":
            depth += 1
            buf.append(ch)
        elif ch == ")":
            depth = max(0, depth - 1)
            buf.append(ch)
        elif ch in {",", ";"} and depth == 0:
            item = "".join(buf).strip(" .:-")
            if item:
                parts.append(item)
            buf = []
        else:
            buf.append(ch)
    tail = "".join(buf).strip(" .:-")
    if tail:
        parts.append(tail)
    return parts


def parse_syllabus_pdf(pdf_path: Path, folder_hint: str) -> dict[str, Any]:
    """Parse a GTU syllabus PDF into structured metadata, units, topics, and outcomes."""
    extracted = extract_pdf_content(pdf_path)
    full_text = extracted["full_text"]

    code_match = re.search(
        r"Course\s*/\s*Subject\s*Code\s*:\s*([A-Z0-9]+)", full_text, re.I
    )
    name_match = re.search(
        r"Course\s*/\s*Subject\s*Name\s*:\s*(.+)", full_text, re.I
    )
    wef_match = re.search(r"w\.?\s*e\.?\s*f\.?\s*(?:Academic\s*Year\s*:?)?\s*([0-9]{4}-[0-9]{2})", full_text, re.I)
    sem_match = re.search(r"Semester\s*:\s*([0-9]+)", full_text, re.I)
    cat_match = re.search(r"Category of the Course\s*:\s*(.+)", full_text, re.I)

    course_code = code_match.group(1).strip() if code_match else ""
    course_name = name_match.group(1).strip() if name_match else folder_hint
    academic_year = wef_match.group(1).strip() if wef_match else "2025-26"
    semester = sem_match.group(1).strip() if sem_match else "3"
    category = cat_match.group(1).strip() if cat_match else ""

    # Parse Course Outcomes
    outcomes: list[dict[str, str]] = []
    for page_tables in extracted["tables_by_page"]:
        for tbl in page_tables:
            head_sample = " ".join(" ".join(r) for r in tbl[:4]).lower() if tbl else ""
            if "course outcomes" in head_sample and "rbt" in head_sample:
                for row in tbl:
                    non_empty = [c for c in row if c]
                    if len(non_empty) >= 3 and re.fullmatch(r"\d+", non_empty[0]):
                        outcomes.append(
                            {
                                "id": f"CO{int(non_empty[0])}",
                                "statement": non_empty[1],
                                "rbt": non_empty[2],
                            }
                        )

    # Parse Course Content Units across table continuations
    units: list[dict[str, Any]] = []
    in_content_table = False

    for page_tables in extracted["tables_by_page"]:
        for tbl in page_tables:
            if not tbl:
                continue
            head_sample = " ".join(" ".join(r) for r in tbl[:5]).lower()
            is_unit_header = (
                "unit" in head_sample
                and "content" in head_sample
                and ("hours" in head_sample or "weightage" in head_sample)
            )

            if (
                "distribution of theory" in head_sample
                or "practical outcomes" in head_sample
                or "co-po" in head_sample
                or "course outcomes" in head_sample
                or "s. no." in head_sample
            ):
                in_content_table = False
                continue

            # Check if table starts directly with continuation rows (page break inside content table)
            looks_like_continuation = (
                in_content_table
                and not is_unit_header
                and "teaching scheme" not in head_sample
                and "semester" not in head_sample
            )

            if not is_unit_header and not looks_like_continuation:
                continue

            if is_unit_header:
                in_content_table = True

            for row in tbl:
                non_empty = [c for c in row if c]
                if not non_empty:
                    continue
                row_joined = " ".join(non_empty).lower()
                # Skip merged header rows inside the content table
                if any(
                    k in row_joined
                    for k in ("unit no", "no. of", "% of", "weightage", "content")
                ) and not re.match(r"^\d+\.?", non_empty[0]):
                    continue
                if row_joined in {"unit", "no.", "hours", "content", "weightage (%)"}:
                    continue
                if row_joined.startswith("total"):
                    continue
                if "distribution of theory" in row_joined:
                    in_content_table = False
                    break

                # Determine if row starts a new unit (first non-empty cell has digit + optional dot)
                first_cell = non_empty[0].strip()
                if re.fullmatch(r"\d+\.?", first_cell):
                    unit_num = int(first_cell.rstrip("."))
                    content_cell = non_empty[1] if len(non_empty) > 1 else ""
                    hours_val = None
                    weight_val = None
                    for cell in non_empty[2:]:
                        clean_c = cell.replace("%", "").strip()
                        if re.fullmatch(r"\d+", clean_c):
                            if hours_val is None:
                                hours_val = int(clean_c)
                            elif weight_val is None:
                                weight_val = int(clean_c)

                    units.append(
                        {
                            "unitNumber": unit_num,
                            "rawContent": content_cell,
                            "hours": hours_val,
                            "weightage": weight_val,
                        }
                    )
                elif units:
                    # Continuation of previous unit across page break
                    extra_text = " ".join(c for c in non_empty if c and c != "-")
                    if extra_text:
                        units[-1]["rawContent"] = (
                            units[-1]["rawContent"] + " " + extra_text
                        ).strip()

    # Post-process each unit into clean title + topics
    structured_units = []
    for u in units:
        raw = re.sub(r"\s+", " ", u["rawContent"]).strip()
        is_lab_only = "only for implementation in lab" in raw.lower()
        if ":" in raw:
            title_part, rest = raw.split(":", 1)
            unit_title = title_part.strip()
            topics = split_topics(rest)
        else:
            unit_title = raw
            topics = split_topics(raw)
        structured_units.append(
            {
                "unitNumber": u["unitNumber"],
                "title": unit_title,
                "rawDescription": raw,
                "topics": topics,
                "hours": u["hours"],
                "weightage": u["weightage"],
                "labOnly": is_lab_only,
            }
        )

    # Extract Reference Books
    books: list[str] = []
    books_match = re.search(
        r"(?:Reference\s*Books|Books)\s*:\s*(.*?)(?:\([bB]\)|Online\s*Courses|Suggested|CO-\s*PO|$)",
        full_text,
        re.S | re.I,
    )
    if books_match:
        block = books_match.group(1)
        for line in block.splitlines():
            s = line.strip()
            if re.match(r"^(\d+\.|●|•|-)", s):
                books.append(re.sub(r"^(?:\d+\.|●|•|-)\s*", "", s))

    return {
        "courseCode": course_code,
        "courseName": course_name,
        "academicYear": academic_year,
        "semester": semester,
        "category": category,
        "syllabusFile": pdf_path.name,
        "courseOutcomes": outcomes,
        "units": structured_units,
        "referenceBooks": books,
    }


def normalize_session_year(session_raw: str, date_raw: str) -> tuple[str, int, str]:
    """Extract clean session string, integer year, and normalized date."""
    session_clean = re.sub(r"\s+", " ", session_raw).strip().title()
    year_match = re.search(r"(20\d{2})", session_clean) or re.search(r"(20\d{2})", date_raw)
    year = int(year_match.group(1)) if year_match else 0
    return session_clean, year, date_raw.strip()


def parse_pyq_pdf(pdf_path: Path) -> dict[str, Any]:
    """Parse a GTU Previous Year Question paper PDF into structured questions."""
    extracted = extract_pdf_content(pdf_path)
    full_text = extracted["full_text"]

    # Header metadata
    exam_match = re.search(
        r"EXAMINATION\s*[–-]\s*([A-Za-z]+\s+20\d{2})", full_text, re.I
    )
    code_match = re.search(r"Subject\s*Code\s*:\s*([A-Z0-9]+)", full_text, re.I)
    date_match = re.search(r"Date\s*:\s*([0-9/\-]+)", full_text, re.I)
    name_match = re.search(r"Subject\s*Name\s*:\s*(.+)", full_text, re.I)
    marks_match = re.search(r"Total\s*Marks\s*:\s*(\d+)", full_text, re.I)

    session_raw = exam_match.group(1) if exam_match else "Unknown"
    date_raw = date_match.group(1) if date_match else ""
    session, year, exam_date = normalize_session_year(session_raw, date_raw)

    # Clean up page headers/footers and instruction block before parsing questions
    # Find where Q.1 starts
    q_start = re.search(r"(?m)^\s*Q\.?\s*1\b", full_text)
    body = full_text[q_start.start() :] if q_start else full_text

    # Remove Page X of Y, asterisks, and standalone "Marks"
    cleaned_lines: list[str] = []
    for line in body.splitlines():
        s = line.strip()
        if not s:
            continue
        if re.fullmatch(r"Page\s+\d+\s+of\s+\d+", s, re.I):
            continue
        if re.fullmatch(r"\*+", s):
            continue
        if s.lower() == "marks":
            continue
        cleaned_lines.append(s)

    # Tokenize into structured questions
    # Track current main Q number (1..5), whether we are inside OR block, and sub-question (a/b)
    questions: list[dict[str, Any]] = []
    current_q_num: str | None = None
    in_or_block = False
    current_sub: str | None = None
    buf_lines: list[str] = []
    pending_marks: int | None = None

    def flush_question():
        nonlocal current_sub, buf_lines, pending_marks
        if current_q_num and current_sub and buf_lines:
            q_text = " ".join(buf_lines)
            # Tidy formatting around roman numerals (i., ii., iii.)
            q_text = re.sub(r"\s+(i{1,3}\.)\s+", r"\n\1 ", q_text)
            q_text = re.sub(r"\s+", " ", q_text).strip()
            # Keep linebreaks before roman sub-bullets cleanly
            q_text = re.sub(r"\s+(?=(?:i{1,3}|iv)\.\s)", "\n", q_text)
            q_label = f"Q.{current_q_num} {'OR ' if in_or_block else ''}({current_sub})"
            questions.append(
                {
                    "questionNumber": q_label,
                    "mainQuestion": int(current_q_num),
                    "subPart": current_sub,
                    "isOr": in_or_block,
                    "marks": pending_marks if pending_marks is not None else 7,
                    "text": q_text,
                }
            )
        buf_lines = []
        pending_marks = None

    i = 0
    while i < len(cleaned_lines):
        line = cleaned_lines[i]

        # Standalone OR marker
        if line.upper() == "OR":
            flush_question()
            in_or_block = True
            current_sub = None
            i += 1
            continue

        # Standalone marks number (e.g., "07" or "7" or "04" or "03")
        if re.fullmatch(r"0?\d{1,2}", line) and int(line) <= 20:
            if current_sub is not None and buf_lines:
                pending_marks = int(line)
                flush_question()
                current_sub = None
            i += 1
            continue

        # Match "Q.1 (a)" or "Q.1"
        m_q_sub = re.match(r"^Q\.?\s*(\d+)\s*\(([a-zA-Z])\)\s*(.*)$", line)
        if m_q_sub:
            flush_question()
            new_q = m_q_sub.group(1)
            if new_q != current_q_num:
                in_or_block = False
            current_q_num = new_q
            current_sub = m_q_sub.group(2).lower()
            rest = m_q_sub.group(3).strip()
            if rest:
                buf_lines.append(rest)
            i += 1
            continue

        m_q_only = re.match(r"^Q\.?\s*(\d+)\s*$", line)
        if m_q_only:
            flush_question()
            new_q = m_q_only.group(1)
            if new_q != current_q_num:
                in_or_block = False
            current_q_num = new_q
            current_sub = None
            i += 1
            continue

        # Match "(a) ..." or "(b) ..."
        m_sub = re.match(r"^\(([a-zA-Z])\)\s*(.*)$", line)
        if m_sub:
            flush_question()
            current_sub = m_sub.group(1).lower()
            rest = m_sub.group(2).strip()
            if rest:
                buf_lines.append(rest)
            i += 1
            continue

        # Regular text line belonging to active question
        if current_sub is not None:
            buf_lines.append(line)

        i += 1

    flush_question()

    return {
        "filename": pdf_path.name,
        "subjectCode": code_match.group(1).strip() if code_match else "",
        "subjectName": name_match.group(1).strip().title() if name_match else "",
        "session": session,
        "year": year,
        "examDate": exam_date,
        "totalMarks": int(marks_match.group(1)) if marks_match else 70,
        "questionCount": len(questions),
        "questions": questions,
        "ocrUsed": extracted["ocr_used"],
    }


def match_subjects() -> list[dict[str, Any]]:
    """Scan Syllabus/ and previous year papers/ and match every subject."""
    syllabus_dir = find_dir_case_insensitive(ROOT_DIR, "syllabus")
    pyq_dir = find_dir_case_insensitive(ROOT_DIR, "previous year papers")

    if not syllabus_dir or not pyq_dir:
        raise FileNotFoundError(
            "Expected 'Syllabus/' (or 'syllabus/') and 'previous year papers/' folders in workspace root."
        )

    syllabus_pdfs = {p.stem.lower(): p for p in sorted(syllabus_dir.glob("*.pdf"))}
    pyq_folders = [d for d in sorted(pyq_dir.iterdir()) if d.is_dir()]

    matched: list[dict[str, Any]] = []
    used_syllabi: set[str] = set()

    for folder in pyq_folders:
        key = folder.name.lower()
        # Match syllabus file containing folder name (e.g., "daa" in "daa syllabus")
        syl_path = None
        for stem, p in syllabus_pdfs.items():
            tokens = re.split(r"[\s_\-]+", stem)
            if key in tokens or stem.startswith(key):
                syl_path = p
                used_syllabi.add(stem)
                break

        parsed_syllabus = (
            parse_syllabus_pdf(syl_path, folder.name)
            if syl_path
            else {
                "courseCode": "",
                "courseName": folder.name,
                "academicYear": "",
                "semester": "",
                "category": "",
                "syllabusFile": None,
                "courseOutcomes": [],
                "units": [],
                "referenceBooks": [],
            }
        )

        papers = []
        for pdf in sorted(folder.glob("*.pdf")):
            papers.append(parse_pyq_pdf(pdf))

        # Sort papers chronologically (oldest first, or Winter 2025 -> Summer 2026)
        papers.sort(key=lambda x: (x["year"], 0 if "winter" in x["session"].lower() else 1, x["filename"]))

        matched.append(
            {
                "folderName": folder.name,
                "slug": slugify(folder.name),
                "syllabus": parsed_syllabus,
                "papers": papers,
            }
        )

    # Check if any syllabus PDF had no PYQ folder
    for stem, p in syllabus_pdfs.items():
        if stem not in used_syllabi:
            matched.append(
                {
                    "folderName": p.stem,
                    "slug": slugify(p.stem),
                    "syllabus": parse_syllabus_pdf(p, p.stem),
                    "papers": [],
                }
            )

    return matched


if __name__ == "__main__":
    data = match_subjects()
    out_path = Path(__file__).resolve().parent / "parsed_raw.json"
    out_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved parsed raw dataset to {out_path}")
    for subj in data:
        total_qs = sum(p["questionCount"] for p in subj["papers"])
        print(
            f"  - {subj['folderName']} ({subj['syllabus']['courseCode']} - {subj['syllabus']['courseName']}): "
            f"{len(subj['syllabus']['units'])} units, {len(subj['papers'])} papers, {total_qs} raw questions"
        )
        for p in subj["papers"]:
            print(f"      * {p['filename']} [{p['session']}, {p['examDate']}]: {p['questionCount']} Qs")
