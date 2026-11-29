# Guide to pySTXM on the CLS SM Ambient STXM

A guide for experienced STXM operators who use pySTXM on the ambient STXM at the Canadian Light Source SM beamline (10ID-1). It covers the coordinate systems of the microscope, scan and detectors (Part A), an operating guide (Part B), and recommended changes to pySTXM (Part C).

The markdown in `docs/` is the master copy. It was converted from the Word file v0.6 (26 November 2026), with tracked changes accepted; the Word file is no longer maintained.

## Layout

- `docs/index.md` — title page and section 1
- `docs/part-a/`, `docs/part-b/`, `docs/part-c/` — one file per numbered section
- `docs/appendices/` — Appendix A and Appendix B
- `docs/media/` — figures
- `mkdocs.yml` — site settings and the table of contents

## Read it

Open the files on GitHub, or build the website locally:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

then open http://127.0.0.1:8000.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md).
