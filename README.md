# Guide to pySTXM on the CLS SM Ambient STXM

**[🌐 Read the guide online](https://urquhart-usask.github.io/pySTXM_manual/)** · **[⬇ Download the guide (PDF, latest release)](https://github.com/urquhart-usask/pySTXM_manual/releases/latest/download/pySTXM-guide.pdf)** · [All releases](https://github.com/urquhart-usask/pySTXM_manual/releases)

A guide for experienced STXM operators who use pySTXM on the ambient STXM at the Canadian Light Source SM beamline (10ID-1). It covers the coordinate systems of the microscope, scan and detectors (Part A), an operating guide (Part B), and recommended changes to pySTXM (Part C).

## Read it

**Read it online.** The current guide is at <https://urquhart-usask.github.io/pySTXM_manual/>, rebuilt automatically whenever the text changes. Nothing needs to be installed.

**Download the PDF.** Use the download link at the top of this page for the latest release. Earlier versions are under **Releases** on the right of the repository page, as `pySTXM-guide-<version>.pdf`. Nothing needs to be installed.

**Read the current text on GitHub.** The whole guide is one file, [`docs/index.md`](docs/index.md). GitHub displays it formatted, with tables, figures and equations. This includes changes made since the last release.

**Or view it as a website on your own computer**, with equations rendered and the contents in the sidebar:

1. One-time setup, in the repository folder:

   ```
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Each time:

   ```
   source .venv/bin/activate
   mkdocs serve
   ```

3. Open http://127.0.0.1:8000. The page updates as you save the file. **Printable version** in the menu is a print-ready copy with a contents list; print it from the browser and choose "Save as PDF" for a PDF of the current text.

Name the environment `.venv`: `.gitignore` excludes that folder (and `site/`, the built website), so it is never committed. An environment with another name inside the repository would be committed by `git add -A`.

## About this repository

The guide is one markdown file, `docs/index.md`, and that file is the master copy. It was converted from the Word file v0.6 (26 November 2026), with tracked changes accepted; the Word file is no longer maintained.

The printable version is built by `mkdocs-print-site-plugin` (settings under `plugins:` in `mkdocs.yml`). Its automatic numbering is off because the headings, figures and tables carry their own numbers.

### Layout

- `docs/index.md` — the whole guide
- `docs/media/` — figures
- `docs/javascripts/mathjax.js` — equation display settings
- `mkdocs.yml` — site settings
- `requirements.txt` — Python packages needed to build the site
- `.github/workflows/release-pdf.yml` — makes the PDF and attaches it to each release
- `.github/workflows/pages.yml` — publishes the website to GitHub Pages; run by hand while the repository is private
- `scripts/make_pdf.py` — prints the printable version to PDF (used by the release workflow; can also be run locally)

## Make a release (and its PDF)

On GitHub: **Releases → Draft a new release**, create a tag such as `v0.7`, add a short note of what changed, and click **Publish release**. Or, on the command line:

```
gh release create v0.7 --title "v0.7" --notes "What changed"
```

The release workflow then builds the PDF and attaches it to the release; this takes a few minutes (progress on the **Actions** tab). To make a test PDF without a release: **Actions → Release PDF → Run workflow**, then download it from the run page.

To make the PDF locally instead:

```
source .venv/bin/activate
pip install playwright
playwright install chromium
mkdocs build
python scripts/make_pdf.py pySTXM-guide.pdf
```

## Edit it

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

- **The guide** (text and figures in `docs/`): © 2026 Stephen Urquhart, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Anyone may share and adapt it, for any purpose, provided they credit the author, link the licence and indicate changes. See [LICENSE](LICENSE).
- **The software** (`scripts/` and `.github/`): MIT License. See [LICENSE-CODE](LICENSE-CODE).

Suggested attribution: Stephen Urquhart, "Guide to pySTXM on the CLS SM Ambient STXM", https://github.com/urquhart-usask/pySTXM_manual, CC BY 4.0.
