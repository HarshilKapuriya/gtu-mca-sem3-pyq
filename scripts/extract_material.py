"""
Study Material Extraction Script.

Scans `material/` (including subject subfolders), maps files to their
corresponding subject slug, extracts text from `.pdf`, `.pptx`, `.docx`,
and `.txt`/`.md` files (with OCR fallback for image-only PDF pages if
pytesseract is installed), and saves clean reference files under
`scripts/extracted_material/`.
"""

from __future__ import annotations

import hashlib
import io
import json
import re
from pathlib import Path
from typing import Any

import pymupdf

ROOT_DIR = Path(__file__).resolve().parent.parent
MATERIAL_DIR = ROOT_DIR / "material"
OUT_DIR = Path(__file__).resolve().parent / "extracted_material"

SUBJECT_HINTS = {
    "containerization": ["containerization", "docker", "kubernetes"],
    "daa": ["daa", "algorithm", "asymptotic"],
    "devops": ["devops", "jenkins", "ansible", "github actions"],
    "mad": ["mad", "android", "mobile"],
    "se": ["se", "software engineering", "software_engineering", "lecture"],
}


def detect_subject_slug(path: Path) -> str:
    rel_parts = path.relative_to(MATERIAL_DIR).parts
    if len(rel_parts) > 1:
        folder = rel_parts[0].strip().lower()
        for slug, hints in SUBJECT_HINTS.items():
            if folder == slug or any(h in folder for h in hints):
                return slug
        return re.sub(r"[^a-z0-9]+", "-", folder).strip("-")

    name_lower = path.stem.lower()
    for slug, hints in SUBJECT_HINTS.items():
        if any(h in name_lower for h in hints):
            return slug
    return "general"


def extract_pdf(pdf_path: Path) -> tuple[str, dict[str, Any]]:
    doc = pymupdf.open(pdf_path)
    chunks: list[str] = []
    ocr_pages = 0
    low_text_image_pages = 0

    for idx, page in enumerate(doc):
        text = (page.get_text("text") or "").strip()
        imgs = page.get_images()
        if len(text) < 30 and len(imgs) > 0:
            try:
                import pytesseract
                from PIL import Image

                pix = page.get_pixmap(dpi=250)
                img = Image.open(io.BytesIO(pix.tobytes("png")))
                ocr_txt = (pytesseract.image_to_string(img) or "").strip()
                if len(ocr_txt) > len(text):
                    text = ocr_txt
                    ocr_pages += 1
            except Exception:
                low_text_image_pages += 1

        if text:
            chunks.append(f"--- Page {idx + 1} ---\n{text}")

    return "\n\n".join(chunks), {
        "pages": len(doc),
        "ocrPages": ocr_pages,
        "lowTextImagePages": low_text_image_pages,
    }


def extract_pptx(pptx_path: Path) -> tuple[str, dict[str, Any]]:
    from pptx import Presentation

    prs = Presentation(pptx_path)
    chunks: list[str] = []
    for idx, slide in enumerate(prs.slides, start=1):
        slide_lines: list[str] = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                txt = "\n".join(
                    p.text.strip() for p in shape.text_frame.paragraphs if p.text.strip()
                )
                if txt:
                    slide_lines.append(txt)
            if shape.has_table:
                for row in shape.table.rows:
                    row_txt = " | ".join(c.text.strip().replace("\n", " ") for c in row.cells)
                    if row_txt.strip(" |"):
                        slide_lines.append(row_txt)
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            notes = slide.notes_slide.notes_text_frame.text.strip()
            if notes:
                slide_lines.append(f"[Speaker Notes] {notes}")
        if slide_lines:
            chunks.append(f"--- Slide {idx} ---\n" + "\n".join(slide_lines))

    return "\n\n".join(chunks), {"slides": len(prs.slides)}


def extract_docx(docx_path: Path) -> tuple[str, dict[str, Any]]:
    import docx

    doc = docx.Document(docx_path)
    lines: list[str] = []
    for p in doc.paragraphs:
        if p.text.strip():
            lines.append(p.text.strip())
    for tbl in doc.tables:
        for row in tbl.rows:
            row_txt = " | ".join(c.text.strip().replace("\n", " ") for c in row.cells)
            if row_txt.strip(" |"):
                lines.append(row_txt)
    return "\n".join(lines), {"paragraphs": len(doc.paragraphs), "tables": len(doc.tables)}


def extract_txt(txt_path: Path) -> tuple[str, dict[str, Any]]:
    text = txt_path.read_text(encoding="utf-8", errors="replace")
    return text, {"lines": len(text.splitlines())}


def extract_file(file_path: Path) -> tuple[str, dict[str, Any]]:
    ext = file_path.suffix.lower()
    if ext == ".pdf":
        return extract_pdf(file_path)
    if ext == ".pptx":
        return extract_pptx(file_path)
    if ext == ".docx":
        return extract_docx(file_path)
    if ext in {".txt", ".md"}:
        return extract_txt(file_path)
    return "", {"skipped": f"Unsupported extension {ext}"}


def main() -> None:
    if not MATERIAL_DIR.exists():
        raise FileNotFoundError(f"Missing directory: {MATERIAL_DIR}")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    grouped: dict[str, list[tuple[Path, str, dict[str, Any]]]] = {}
    seen_hashes: dict[str, str] = {}
    manifest: dict[str, Any] = {}

    for f in sorted(MATERIAL_DIR.rglob("*")):
        if not f.is_file():
            continue
        ext = f.suffix.lower()
        if ext not in {".pdf", ".pptx", ".docx", ".txt", ".md"}:
            continue

        slug = detect_subject_slug(f)
        file_hash = hashlib.sha256(f.read_bytes()).hexdigest()[:12]
        dup_key = f"{slug}:{file_hash}"
        if dup_key in seen_hashes:
            print(f"[SKIP DUPLICATE] {f.relative_to(MATERIAL_DIR)} == {seen_hashes[dup_key]}")
            continue
        seen_hashes[dup_key] = str(f.relative_to(MATERIAL_DIR))

        text, meta = extract_file(f)
        meta["chars"] = len(text)
        meta["filename"] = str(f.relative_to(MATERIAL_DIR))
        grouped.setdefault(slug, []).append((f, text, meta))

    for slug, items in sorted(grouped.items()):
        # Save combined subject reference text AND individual source markers
        parts: list[str] = []
        file_metas: list[dict[str, Any]] = []
        for f, text, meta in items:
            rel = f.relative_to(MATERIAL_DIR)
            parts.append(f"================================================================\nSOURCE FILE: {rel}\n================================================================\n{text}\n")
            file_metas.append(meta)

        out_txt = OUT_DIR / f"{slug}.txt"
        clean_text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", "\n".join(parts))
        out_txt.write_text(clean_text, encoding="utf-8")
        manifest[slug] = {
            "outputFile": str(out_txt.relative_to(ROOT_DIR)),
            "fileCount": len(items),
            "totalChars": sum(m["chars"] for m in file_metas),
            "files": file_metas,
        }
        print(
            f"[{slug}] extracted {len(items)} unique files -> {out_txt.name} "
            f"({manifest[slug]['totalChars']:,} chars)"
        )
        for m in file_metas:
            warn = f" [WARN: {m['lowTextImagePages']} low-text image pages]" if m.get("lowTextImagePages") else ""
            print(f"    - {m['filename']}: {m['chars']:,} chars{warn}")

    (OUT_DIR / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
