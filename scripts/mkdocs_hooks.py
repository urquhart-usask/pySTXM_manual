"""MkDocs hook: stamp the build with the date and git commit.

In docs/index.md, the line

    Version 0.7<!-- build-info -->

shows only "Version 0.7" when the markdown is read directly (GitHub, MacDown).
When MkDocs builds the website or the PDF, the comment is replaced by the
date of the last commit and its short hash, for example

    Version 0.7, November 29, 2026 (commit 1a2b3c4)

with "plus uncommitted changes" added if the working copy has edits.
The version number itself is set by hand. Registered in mkdocs.yml (hooks:).
"""
import datetime
import subprocess

MARKER = "<!-- build-info -->"


def _git(*args):
    try:
        return subprocess.check_output(["git", *args], text=True,
                                       stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def build_info():
    commit = _git("rev-parse", "--short", "HEAD")
    if not commit:
        return ""
    d = datetime.date.fromisoformat(_git("log", "-1", "--format=%cs"))
    text = f", {d:%B} {d.day}, {d.year} (commit {commit}"
    if _git("status", "--porcelain", "--untracked-files=no"):
        text += ", plus uncommitted changes"
    return text + ")"


def on_page_markdown(markdown, page, config, files):
    if MARKER in markdown:
        markdown = markdown.replace(MARKER, build_info())
    return markdown
