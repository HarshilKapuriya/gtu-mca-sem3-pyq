# PYQ Studio — GTU MCA Sem 3 Exam Prep & PYQ Analyzer

A 100% static, zero-backend exam preparation web application generated from local GTU syllabus PDFs (`Syllabus/`) and previous year question papers (`previous year papers/`). Ready to host directly on **GitHub Pages**.

## Included Subjects (GTU MCA Semester 3 · w.e.f. 2025-26)
- **Containerization (`MC03094071`)** — 5 units, Winter 2025 paper (17 Qs)
- **Design and Analysis of Algorithms (`MC03094011`)** — 5 units, Winter 2025 & Summer 2026 papers (34 raw → 24 grouped Qs)
- **DevOps Engineering (`MC03094111`)** — 15 units, Winter 2025 & Summer 2026 papers (34 raw → 23 grouped Qs)
- **Mobile Application Development (`MC03094031`)** — 7 units, Winter 2025 & Summer 2026 papers (34 raw → 22 grouped Qs)
- **Software Engineering (`MC03094021`)** — 5 units, Winter 2025 & Summer 2026 papers (34 raw → 22 grouped Qs)

## Repository Structure
```text
├── index.html          # Main static SPA entry point
├── .nojekyll           # Serves static files directly on GitHub Pages
├── css/
│   └── styles.css      # Responsive Light/Dark theme + @media print cheat sheet styles
├── js/
│   ├── storage.js      # localStorage persistence (learned, bookmarks, theme, JSON backup)
│   ├── renderer.js     # Safe Markdown + KaTeX math + Highlight.js code renderer
│   └── app.js          # Hash-routed (#/, #subject/<slug>) study workspace
├── data/
│   ├── index.json      # Dashboard metadata & global instant search index
│   └── <slug>.json     # Per-subject syllabus units, ranked questions & solutions
├── scripts/
│   ├── extract_and_parse.py  # PDF text/table extraction (PyMuPDF + pdfplumber + OCR fallback)
│   ├── build_dataset.py      # Deduplication, scoring, ranking & JSON generator
│   └── curated/              # Curated groupings & exam-ready solutions per subject
├── Syllabus/                 # Source syllabus PDFs
└── previous year papers/     # Source PYQ PDFs grouped by subject folder
```

## Deploy to GitHub Pages
1. Initialize and push this repository to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial PYQ Studio static exam prep app"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<your-repo>.git
   git push -u origin main
   ```
   *(Optional: If you prefer not to commit raw PDFs to GitHub, add `Syllabus/` and `previous year papers/` to `.gitignore` before committing—the web app only reads `./data/*.json`.)*
2. On GitHub, open **Repository Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**, select branch **`main`** and folder **`/ (root)`**, then click **Save**.
4. Your site will be live at `https://<your-username>.github.io/<your-repo>/`. Every asset uses relative paths (`./data/...`) and hash routing (`#subject/daa`), so there are zero 404 errors on subpaths.

## Adding New Question Papers Later
1. Drop new PDF question papers into `previous year papers/<Subject Name>/`.
2. Ensure Python dependencies are installed:
   ```bash
   pip install pypdf pdfplumber pymupdf
   ```
   *(If you add scanned/image-only PDFs, also install `pytesseract pillow` and Tesseract OCR on your system.)*
3. Re-run the data pipeline from the project root:
   ```bash
   python scripts/build_dataset.py
   ```
4. The script re-parses all PDFs, automatically merges matching questions into existing concepts (updating `repeatCount`, `yearsAppeared`, `importanceScore`, and `priorityTier`), maps any brand-new unseen questions to their closest syllabus unit, and regenerates `data/*.json`.
5. Commit and push the updated `data/` files to GitHub!

## Run Locally
Because browsers block `fetch('./data/index.json')` on `file://` URLs, serve the folder with any static HTTP server:
```bash
python -m http.server 8000
```
Then open `http://localhost:8000/`.
