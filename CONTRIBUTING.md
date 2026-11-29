# Contributing

Corrections and additions are welcome, especially from people who run the ambient STXM.

By contributing, you agree that your changes to the guide are licensed under CC BY 4.0 and your changes to the software under the MIT License, the same terms as the rest of the repository (see the README).

## How to propose a change

1. Make a branch, or use the pencil icon on `docs/index.md` in GitHub (or the edit icon on the website).
2. Edit `docs/index.md`, the single file that holds the whole guide.
3. Open a pull request that says what you changed and what it rests on: a scan, the pySTXM source, a manual, or a measurement.

Small fixes (typos, broken links) can be a pull request with a one-line description.

## Editing in the browser

Open `docs/index.md` on GitHub, click the pencil icon, edit, and click "Commit changes". Choose "Create a new branch" to open a pull request, or commit to `main` if you have write access and the change is small.

## Editing on your own computer

Set up the environment once, as in the README (`.venv` in the repository folder). Then:

```
git pull                  # bring down changes made by others or in the browser
source .venv/bin/activate
mkdocs serve              # preview at http://127.0.0.1:8000
# edit docs/index.md
git status                # check what will be committed; .venv/ and site/ must not appear
git add -A
git commit -m "Section 10: add calibration steps"
git push
```

Pushing to GitHub needs a GitHub sign-in (`gh auth login`, or an SSH key); account passwords do not work. If GitHub refuses the push because of email privacy, set your GitHub no-reply address for this repository:

```
git config user.email "$(gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"')"
git commit --amend --reset-author --no-edit
```

The second line fixes the last commit only, and only before it has been pushed.

## Conventions

- Canadian English.
- Views look downstream, along the beam, unless stated; z increases downstream. Distances are in µm and photon energies in eV unless stated.
- "Inferred" means worked out from data and not confirmed. Say which a statement is.
- Every number needs a source: a reference in the References section, a scan, or a stated calculation.
- New references go at the end of the References list.
- Headings: `#` for the title, the Parts and the Appendices; `##` for sections, numbered by Part (A1, A2 …, B1 …, C1 …) and by appendix (D1 …); "Scope and conventions" and "References" are unnumbered. Every heading starts with an anchor, `<a id="b3"></a>`, used by the Contents list; give a new heading one and add it to Contents.
- Equations: `$$` on its own line above and below; TeX symbols (`\lambda`, `\Delta`, `\mu`), not Unicode; units upright with a thin space (`25\,\mathrm{nm}`); number written as `\qquad (n)`, not `\tag{n}`, which MacDown lays out badly. Figures go in `docs/media/`.
- Symbols with subscripts in the text use `<sub>`: `Z<sub>ZP</sub>`, `E<sub>cal</sub>`. Do not write `Z_ZP`: some editors (MacDown, for example) read a pair of underscores as italics and hide them.
- Code names, motor names, file names and paths go in backticks: `DNM_COARSE_Z`, `focus_scan.py`.
- Warnings and notes go in a box that shows as an orange callout on the website and PDF and as a bold title plus text on GitHub and in MacDown:

  ```
  <div class="admonition warning" markdown>
  <p class="admonition-title"><mark><strong>NOTE – title</strong></mark></p>

  Text of the note.

  </div>
  ```

  Use `note` instead of `warning` for a blue box.
- Leave a blank line before a list and before a table, or MkDocs runs them into the paragraph above.

## Check before submitting

```
mkdocs build --strict
```

The build must finish without warnings. Also check your change on the **Printable version** page, especially any equations.
