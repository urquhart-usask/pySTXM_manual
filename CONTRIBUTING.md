# Contributing

Corrections and additions are welcome, especially from people who run the ambient STXM.

## How to propose a change

1. Make a branch, or use the pencil icon on a file in GitHub (or the edit icon on the website).
2. Edit the markdown in `docs/`.
3. Open a pull request that says what you changed and what it rests on: a scan, the pySTXM source, a manual, or a measurement.

Small fixes (typos, broken links) can be a pull request with a one-line description.

## Editing in the browser

Open a file under `docs/` on GitHub, click the pencil icon, edit, and click "Commit changes". Choose "Create a new branch" to open a pull request, or commit to `main` if you have write access and the change is small.

## Editing on your own computer

Set up the environment once, as in the README (`.venv` in the repository folder). Then:

```
git pull                  # bring down changes made by others or in the browser
source .venv/bin/activate
mkdocs serve              # preview at http://127.0.0.1:8000
# edit files in docs/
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
- Every number needs a source: a reference in section 18, a scan, or a stated calculation.
- New references go at the end of the list in `docs/part-c/18-references.md`.
- Equations use `$$ ... \tag{n} $$`. Figures go in `docs/media/`.
- A new section needs a new file and a line in `nav:` in `mkdocs.yml`.

## Check before submitting

```
mkdocs build --strict
```

The build must finish without warnings. Also check the section on the **Whole guide (one page)** page, especially any equations.
