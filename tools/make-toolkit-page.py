#!/usr/bin/env python3
"""Render a student's Beginner AI Toolkit into ONE self-contained HTML file.

The file is the thing you send the student. It opens in any browser, from an
email attachment or a Downloads folder, with no network and no sidecar files —
the stylesheet, both fonts, and the header banner are all inlined as data URIs.
It is styled from the same brand values as the intake form, so it reads as the
same product.

    python tools/make-toolkit-page.py --id M101 \
        --body students/M101/work/beginner-toolkit.body.html

Writes `beginner-toolkit-<ID>.html` beside the body fragment unless --out says
otherwise. The fragment is the editable source: change it and re-run. Never
hand-edit the generated HTML — the next run overwrites it.

The same shell also renders generic (non-student) handouts — e.g. the Session 1
homework page that goes to every student. Omit --id and give the two things the
ID would otherwise supply, a title and an output path:

    python tools/make-toolkit-page.py \
        --title "Session 1 — Homework & Practice" \
        --body sessions/session-1-homework.body.html \
        --out ../ai-coaching-intake/session-1-homework.html

Why a script instead of writing the HTML directly: the inlined assets are ~400KB
of base64. That is not something to type, paste, or trust an editor with.

Stdlib only. No pip install, no network.
"""

from __future__ import annotations

import argparse
import base64
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

SHELL = REPO / "tools" / "toolkit" / "shell.html"
STYLE = REPO / "tools" / "toolkit" / "toolkit.css"
BANNER = REPO / "assets" / "images" / "wolfpack-intake-header.png"

# Only the latin subsets. The intake form serves the full set because a web page
# can lazy-load what it needs; a single attached file pays for every byte it
# carries, and no toolkit has ever needed Cyrillic.
FONTS = [
    # (family, weight, file). Montserrat's latin subset is one variable file that
    # covers 400/500/600 — declare it three times, embed the bytes once.
    ("Montserrat", 400, REPO / "assets" / "fonts" / "montserrat-latin.woff2"),
    ("Montserrat", 500, REPO / "assets" / "fonts" / "montserrat-latin.woff2"),
    ("Montserrat", 600, REPO / "assets" / "fonts" / "montserrat-latin.woff2"),
    ("Roboto", 700, REPO / "assets" / "fonts" / "roboto-700-latin.woff2"),
]

# Last-name initial + a 3-digit global enrollment counter that starts at 101.
# Must agree with tools/new-student.py, which is what actually mints them.
ID_RE = re.compile(r"^[A-Z]\d{3}$")


def die(msg: str) -> "None":
    sys.exit(f"make-toolkit-page: {msg}")


def data_uri(path: Path, mime: str) -> str:
    if not path.is_file():
        die(f"missing asset: {path}")
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def font_css() -> str:
    # Cache the base64 per file so Montserrat's bytes are encoded once even though
    # three @font-face rules point at them. (The data URI is repeated in the CSS
    # text, but the browser fetches and decodes each distinct URI once.)
    cache: dict[Path, str] = {}
    out = []
    for family, weight, path in FONTS:
        if path not in cache:
            cache[path] = data_uri(path, "font/woff2")
        out.append(
            "@font-face {\n"
            f"  font-family: '{family}';\n"
            "  font-style: normal;\n"
            f"  font-weight: {weight};\n"
            "  font-display: swap;\n"
            f"  src: url({cache[path]}) format('woff2');\n"
            "}"
        )
    return "\n".join(out)


def check_body(body: str) -> list[str]:
    """Catch the four ways a fragment goes wrong before it reaches a student."""
    problems = []

    leftovers = sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", body)))
    if leftovers:
        problems.append(
            "unfilled placeholder(s) left in the body: " + ", ".join(leftovers)
        )

    # The template's build notes are addressed to Claude, not the student.
    if "build note" in body or "»" in body:
        problems.append(
            "a '» build note:' line leaked into the body — those are instructions "
            "for whoever builds the page, never text for the student"
        )

    # Standalone means standalone: one external reference and the page is broken
    # the moment it's opened offline, or it phones home from the student's machine.
    external = re.findall(r'(?:src|href)\s*=\s*["\'](https?:)?//[^"\']+', body)
    if external:
        problems.append(
            f"{len(external)} external reference(s) in the body — a sent file must "
            "carry everything it needs. Inline it, or drop it."
        )

    if "<script" in body.lower():
        problems.append("a <script> tag in the body — this page has no interactivity")

    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--id", help="student ID, e.g. M101 (omit for a generic handout)")
    ap.add_argument(
        "--body", required=True, type=Path, help="the HTML fragment holding the sections"
    )
    ap.add_argument("--out", type=Path, help="output path (default: beside --body)")
    ap.add_argument(
        "--title", help="page title (default: 'Beginner AI Toolkit — <ID>')"
    )
    ap.add_argument(
        "--force",
        action="store_true",
        help="render even if the body fails a check (prints the problems anyway)",
    )
    args = ap.parse_args()

    if args.id:
        if not ID_RE.match(args.id):
            die(f"'{args.id}' is not a student ID — expected a letter and 3 digits, e.g. M101")
    elif not (args.title and args.out):
        die("without --id, both --title and --out are required")

    if not args.body.is_file():
        die(f"no body fragment at {args.body}")

    body = args.body.read_text(encoding="utf-8")

    problems = check_body(body)
    if problems:
        for p in problems:
            print(f"  ! {p}", file=sys.stderr)
        if not args.force:
            die("body failed its checks (above). Fix it, or re-run with --force.")
        print("  … rendering anyway (--force)\n", file=sys.stderr)

    out = args.out or args.body.parent / f"beginner-toolkit-{args.id}.html"

    html = SHELL.read_text(encoding="utf-8")
    for token, value in {
        "{{TITLE}}": args.title or f"Beginner AI Toolkit — {args.id}",
        "{{FONTS}}": font_css(),
        "{{STYLE}}": STYLE.read_text(encoding="utf-8"),
        "{{BANNER}}": data_uri(BANNER, "image/png"),
        "{{BODY}}": body,
    }.items():
        # .replace, not .format — the CSS is full of braces.
        html = html.replace(token, value)

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")

    kb = len(html.encode("utf-8")) / 1024
    print(f"wrote {out}  ({kb:.0f} KB, self-contained)")
    print("open it in a browser before sending it.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
