# Contributing

Corrections and additions are welcome, especially from people who run the ambient STXM.

## How to propose a change

1. Make a branch, or use the pencil icon on a file in GitHub (or the edit icon on the website).
2. Edit the markdown in `docs/`.
3. Open a pull request that says what you changed and what it rests on: a scan, the pySTXM source, a manual, or a measurement.

Small fixes (typos, broken links) can be a pull request with a one-line description.

## Conventions

- Canadian English.
- Views look downstream, along the beam, unless stated; z increases downstream. Distances are in µm and photon energies in eV unless stated.
- "Inferred" means worked out from data and not confirmed. Say which a statement is.
- Every number needs a source: a reference in section 18, a scan, or a stated calculation.
- New references go at the end of the list in `docs/part-c/18-references.md`.
- Equations use `$$ ... \tag{n} $$`. Figures go in `docs/media/`.
- A new section needs a new file and a line in `nav:` in `mkdocs.yml`.

## Check before submitting

```
mkdocs build --strict
```

The build must finish without warnings.
