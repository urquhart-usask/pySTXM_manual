# Guide to pySTXM on the CLS SM Ambient STXM

A guide for experienced STXM operators who use pySTXM on the ambient STXM at the Canadian Light Source SM beamline (10ID-1). It covers the coordinate systems of the microscope, scan and detectors (Part A), an operating guide (Part B), and recommended changes to pySTXM (Part C).

The markdown in `docs/` is the master copy. It was converted from the Word file v0.6 (26 November 2026), with tracked changes accepted; the Word file is no longer maintained.

## Layout

- `docs/index.md` — title page and section 1
- `docs/part-a/`, `docs/part-b/`, `docs/part-c/` — one file per numbered section
- `docs/appendices/` — Appendix A and Appendix B
- `docs/media/` — figures
- `docs/javascripts/mathjax.js` — equation display settings
- `mkdocs.yml` — site settings and the table of contents (`nav:`)
- `requirements.txt` — Python packages needed to build the site
- `.github/workflows/pages.yml` — rebuilds the website on every push to `main`

## Read it

Open the files on GitHub, or build the website on your own computer.

One-time setup, in the repository folder:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Name the environment `.venv`: `.gitignore` excludes that folder (and `site/`, the built website), so it is never committed. An environment with another name inside the repository would be committed by `git add -A`.

Each time:

```
source .venv/bin/activate
mkdocs serve
```

then open http://127.0.0.1:8000. The page updates as you save a file.

## The whole guide as one document

Each section is a separate file, but the website also has a page that joins them all in menu order, with a contents list: **Whole guide (one page)** in the menu, or http://127.0.0.1:8000/print_page/ locally. To make a PDF, print that page from the browser and choose "Save as PDF". The page is built by `mkdocs-print-site-plugin` (settings under `plugins:` in `mkdocs.yml`); its automatic numbering is off because the headings, figures and tables carry their own numbers.

## Edit it

See [CONTRIBUTING.md](CONTRIBUTING.md).
