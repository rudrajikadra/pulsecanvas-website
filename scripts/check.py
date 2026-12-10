#!/usr/bin/env python3
"""Checks the built site (dist/) and the content before anything is published. Standard library only.

    python3 build.py && python3 scripts/check.py        # what CI runs; exit 1 on any error
    python3 build.py --preview && python3 scripts/check.py --preview   # owner placeholders allowed

Errors: broken internal links, missing title/description/canonical/h1, images without alt,
unfilled {{placeholders}}, owner [brackets] in a publishable build, banned health words.
Warnings: title or description length, scheduled posts still waiting for the health-editor.
"""
import argparse
import html as htmllib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"

# Copy rules from the app (spec §1, §11, §17 in the PulseCanvas repo) plus YMYL red flags.
BANNED = [
    (r"\bcortisol\b", "never 'cortisol' (spec §1)"),
    (r"\bblood pressure\b", "never 'blood pressure' (spec §1)"),
    (r"\bHealthKit\b", "say 'Apple Health' or 'the Health app', never 'HealthKit'"),
    (r"\bdetects? (illness|disease|infection|covid|afib|atrial)", "never claim detection"),
    (r"\b(cures?|heals?|treats?) (anxiety|stress|insomnia|depression|disease)", "no treatment claims"),
    (r"\bclinically (proven|validated)\b", "no clinical claims"),
    (r"\bmedical[- ]grade\b", "no medical-grade claims"),
    (r"\bguaranteed?\b", "no guarantees"),
    (r"\bApple Watches\b|\bWatches\b|\bApple Watch's\b|\bWatch's\b|\biPhones\b|\biPhone's\b", "no plurals or possessives of Apple Watch / iPhone"),
    (r"\bthe Apple Watch\b", "'Apple Watch', without 'the'"),
]
NEGATION = re.compile(r"\b(not|never|doesn't|don't|can't|cannot|no|isn't|won't)\b[^.]{0,40}$", re.I)
OWNER_BRACKETS = re.compile(r"\[(maker_name|legal_name|support_email|press_email|country|effective_date)\]")


def text_of(html):
    html = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S)
    return htmllib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)))


def target_exists(href):
    path = href.split("#", 1)[0].split("?", 1)[0]
    if not path or path == "/":
        return (DIST / "index.html").exists()
    p = DIST / path.lstrip("/")
    return (p / "index.html").exists() if path.endswith("/") else (p.exists() or (p / "index.html").exists())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true", help="allow owner [placeholders]")
    a = ap.parse_args()
    if not DIST.exists():
        sys.exit("dist/ is missing: run python3 build.py first")
    errors, warns = [], []
    pages = sorted(DIST.rglob("*.html"))
    for f in pages:
        rel = "/" + str(f.relative_to(DIST)).replace("index.html", "")
        h = f.read_text()
        t = re.search(r"<title>(.*?)</title>", h, re.S)
        d = re.search(r'<meta name="description" content="([^"]*)"', h)
        if not t:
            errors.append(f"{rel}: no <title>")
        elif not (20 <= len(t.group(1)) <= 70) and rel != "/404.html":
            warns.append(f"{rel}: title is {len(t.group(1))} chars (aim 30–65)")
        if not d:
            errors.append(f"{rel}: no meta description")
        elif not (70 <= len(d.group(1)) <= 165) and rel != "/404.html":
            warns.append(f"{rel}: description is {len(d.group(1))} chars (aim 120–160)")
        if 'rel="canonical"' not in h:
            errors.append(f"{rel}: no canonical link")
        if len(re.findall(r"<h1[ >]", h)) != 1:
            errors.append(f"{rel}: needs exactly one <h1>")
        for img in re.findall(r"<img\b[^>]*>", h):
            if " alt=" not in img:
                errors.append(f"{rel}: image without alt: {img[:80]}")
        if re.search(r"\{\{[a-z_]+\}\}", h):
            errors.append(f"{rel}: unfilled {{{{placeholder}}}}")
        if not a.preview and OWNER_BRACKETS.search(h):
            errors.append(f"{rel}: owner value missing: {OWNER_BRACKETS.search(h).group(0)}")
        for href in re.findall(r'href="(/[^"]*)"', h):
            if not target_exists(href):
                errors.append(f"{rel}: broken internal link {href}")
        body = text_of(h)
        for pat, why in BANNED:
            for m in re.finditer(pat, body, re.I if "Apple" not in pat and "iPhone" not in pat else 0):
                before = body[max(0, m.start() - 60):m.start()]
                if why.startswith("no treatment") or why.startswith("never claim"):
                    if NEGATION.search(before):
                        continue
                errors.append(f"{rel}: '{m.group(0)}': {why}")
        for m in re.finditer(r"diagnos\w*", body, re.I):
            if not NEGATION.search(body[max(0, m.start() - 60):m.start()]):
                errors.append(f"{rel}: '{m.group(0)}' without a negation: we never diagnose")

    for p in sorted((ROOT / "content" / "posts").glob("*.md")):
        head = p.read_text().split("\n---\n", 1)[0]
        rv = re.search(r"^reviewed:\s*(\d{4}-\d\d-\d\d)", head, re.M)
        up = re.search(r"^updated:\s*(\d{4}-\d\d-\d\d)", head, re.M)
        if rv and up and up.group(1) > rv.group(1) and not a.preview:
            errors.append(f"{p.name}: updated {up.group(1)} after its last review {rv.group(1)}: "
                          "run the health-editor before deploying")
        if "status: scheduled" in head and not rv:
            warns.append(f"{p.name}: scheduled but not reviewed yet (won't publish until the health-editor passes it)")

    for w in warns:
        print("  warn ", w)
    for e in errors:
        print("  ERROR", e)
    print(f"check: {len(pages)} pages, {len(errors)} errors, {len(warns)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
