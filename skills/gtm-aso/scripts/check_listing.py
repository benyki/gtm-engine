#!/usr/bin/env python3
"""Check an App Store or Google Play listing against the store rules.

    python3 check_listing.py listing.md
    python3 check_listing.py store.config.json        # an EAS metadata file
    python3 check_listing.py listing.md --locale en-US
    python3 check_listing.py fastlane/metadata          # a fastlane metadata folder

listing.md holds one section per locale and store:

    ## en-US
    title: Brand: Main Thing
    subtitle: The benefit, in words
    keywords: word,word,word
    promo: What's new this month

    ## en-US (play)
    title: Brand: Main Thing
    short: The benefit, in a sentence

Prints PASS, FAIL or HINT per check and exits 1 when anything fails, so a
draft can be blocked on it. Standard library only. The rules and their
sources: ../references/store-rules.md.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

LIMITS = {
    "ios": {"title": 30, "subtitle": 30, "keywords": 100, "promo": 170, "description": 4000, "whatsnew": 4000},
    "play": {"title": 30, "short": 80, "description": 4000},
}
# Words that end in "s" but aren't plurals, or whose plural is what people type.
NOT_PLURAL = {"news", "series", "species", "glasses", "lens", "physics", "maths", "chess", "bus", "gas",
              "ios", "always", "analytics", "economics", "aids", "pants", "jeans", "scissors", "headphones",
              "earphones", "kids", "sales", "notes", "tips", "lyrics", "stats", "vitals", "pros"}
PLACEHOLDER = re.compile(r"<[^<>]{1,80}>")
PLAY_BANNED = {"best", "top", "#1", "free", "no ads", "download now", "install now", "update now"}
WORD = re.compile(r"[^\W_]+(?:['’][^\W_]+)*|#1", re.UNICODE)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]")


def words(text: str) -> list[str]:
    return WORD.findall(unicodedata.normalize("NFC", text or "").lower())


def singular(word: str) -> str:
    """An English plural guess: good enough to flag, never applied silently."""
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) > 3 and word.endswith("s") and not word.endswith(("ss", "us", "is")):
        return word[:-1]
    return word


def brand(title: str) -> str:
    first = re.split(r"[:\-–—|]", title or "", maxsplit=1)[0]
    ws = words(first)
    return ws[0] if ws else ""


def check(locale: str, store: str, f: dict) -> list[tuple[str, str, str]]:
    out: list[tuple[str, str, str]] = []
    english = locale.lower().startswith("en")
    norm = singular if english else (lambda w: w)

    over = [f"{k} {len(f[k])}/{n}" for k, n in LIMITS[store].items() if k in f and len(f[k]) > n]
    out.append(("FAIL", "Limits", "over: " + ", ".join(over)) if over else ("PASS", "Limits", "every field fits"))

    if store == "ios":
        kws = [k.strip() for k in (f.get("keywords") or "").split(",") if k.strip()]
        seen: dict[str, str] = {}
        repeated = []
        for field, ws in (("title", words(f.get("title", ""))), ("subtitle", words(f.get("subtitle", ""))), ("keywords", [w for k in kws for w in words(k)])):
            for w in ws:
                n = norm(w)
                if n in seen and (seen[n] != field or field == "keywords"):
                    repeated.append((w, f"{w} ({seen[n]}, {field})"))
                seen.setdefault(n, field)
        # Short function words ("the", "que", "che") repeat in natural copy and
        # are likely ignored as stop words: worth a look, not a block.
        long_r = [t for w, t in repeated if len(w) > 3]
        short_r = [t for w, t in repeated if len(w) <= 3]
        if long_r:
            out.append(("FAIL", "Each word once", "repeated: " + ", ".join(long_r)))
        elif short_r:
            out.append(("HINT", "Each word once", "short words repeated, likely stop words: " + ", ".join(short_r)))
        else:
            out.append(("PASS", "Each word once", "no repeats across title, subtitle, keywords"))

        raw = f.get("keywords") or ""
        out.append(("FAIL", "Keyword commas", "spaces after commas waste characters") if re.search(r",\s", raw) else ("PASS", "Keyword commas", "no spaces"))

        if english:
            # A hint, not a block: Apple doesn't document plural matching, and
            # the plural is sometimes what people type. Try the singular in one
            # change and read the ranks.
            plural = [f"{k} -> {singular(k.lower())}" for k in kws
                      if " " not in k and k.lower() not in NOT_PLURAL and singular(k.lower()) != k.lower()]
            out.append(("HINT", "Singular keywords", ", ".join(plural) + f" (would free {len(plural)})") if plural else ("PASS", "Singular keywords", "all singular"))

        kw_words = [w for k in kws for w in words(k)]
        if "app" in kw_words:
            out.append(("FAIL", "No app", '"app" is wasted: every result is an app'))
        else:
            out.append(("PASS", "No app", "none"))
        if "free" in kw_words:
            out.append(("HINT", "No free", '"free" rarely earns its 5 characters; leave it only if the app is free and it ranks'))

        b = brand(f.get("title", ""))
        out.append(("FAIL", "Name not in keywords", f'"{b}" is already indexed from the title') if b and b in kw_words else ("PASS", "Name not in keywords", "not repeated"))

        used = len(raw)
        if "keywords" in f:
            out.append(("HINT", "Keyword space", f"{100 - used} characters unused") if used < 90 else ("PASS", "Keyword space", f"{used}/100 used"))
    else:
        title = f.get("title", "")
        bad = []
        if EMOJI.search(title):
            bad.append("emoji")
        if re.search(r"\b[A-Z]{4,}\b", title):
            bad.append("all caps (fine only if it is the brand)")
        low = title.lower()
        bad += [f'"{p}"' for p in sorted(PLAY_BANNED) if re.search(rf"(?<!\w){re.escape(p)}(?!\w)", low)]
        out.append(("FAIL", "Play title", "rejected for: " + ", ".join(bad)) if bad else ("PASS", "Play title", "no banned claims"))
        short = f.get("short", "").lower()
        bad_short = [f'"{p}"' for p in sorted(PLAY_BANNED) if re.search(rf"(?<!\w){re.escape(p)}(?!\w)", short)]
        out.append(("FAIL", "Play short description", "rejected for: " + ", ".join(bad_short)) if bad_short else ("PASS", "Play short description", "no banned claims"))
    return out


def parse_md(text: str) -> list[tuple[str, str, dict]]:
    """'## <locale>' sections, 'key: value' lines. A value runs on over the
    lines that follow until the next key or heading, so a full description
    fits. An unknown heading ends the section, with a warning, instead of
    letting its lines overwrite the one before."""
    sections, cur, key = [], None, None
    keys = r"(title|subtitle|keywords|promo|short|description|whatsnew)"
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            h = re.match(r"^##\s+([A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,4})?)\s*(\((play|google play|ios|app store)\))?\s*$", stripped, re.I)
            if h:
                store = "play" if (h.group(3) or "").lower() in ("play", "google play") else "ios"
                cur, key = (h.group(1), store, {}), None
                sections.append(cur)
            else:
                if cur and not stripped.startswith("# "):
                    print(f"warning: skipped the section under '{stripped}': write it as '## <locale>' or '## <locale> (play)'", file=sys.stderr)
                cur, key = None, None
            continue
        m = re.match(rf"^{keys}\s*:\s?(.*)$", stripped, re.I)
        if cur and m:
            key = m.group(1).lower()
            cur[2][key] = m.group(2).strip()
        elif cur and key and stripped:
            cur[2][key] += "\n" + stripped
        elif cur and key and not stripped and key == "description":
            cur[2][key] += "\n"
    for _, _, f in sections:
        for k in f:
            f[k] = f[k].strip()
    return sections


def parse_eas(data: dict) -> list[tuple[str, str, dict]]:
    info = (data.get("apple") or {}).get("info") or {}
    out = []
    for loc, e in info.items():
        kw = e.get("keywords")
        out.append((loc, "ios", {
            "title": e.get("title", ""),
            "subtitle": e.get("subtitle", ""),
            "keywords": ",".join(kw) if isinstance(kw, list) else (kw or ""),
            "promo": e.get("promoText", ""),
            "description": e.get("description", ""),
            "whatsnew": e.get("releaseNotes", ""),
        }))
    return out


def parse_fastlane(folder: Path) -> list[tuple[str, str, dict]]:
    names = {"name.txt": "title", "subtitle.txt": "subtitle", "keywords.txt": "keywords",
             "promotional_text.txt": "promo", "description.txt": "description", "release_notes.txt": "whatsnew"}
    out = []
    for loc in sorted(p for p in folder.iterdir() if p.is_dir() and re.match(r"^[a-z]{2}(-[A-Za-z]{2,4})?$", p.name)):
        f = {v: (loc / k).read_text(encoding="utf-8").strip() for k, v in names.items() if (loc / k).is_file()}
        if f:
            out.append((loc.name, "ios", f))
    return out


def main() -> int:
    p = argparse.ArgumentParser(description="Check a store listing against the store rules.")
    p.add_argument("path", help="listing.md, or an EAS store.config.json")
    p.add_argument("--locale", help="check one locale only")
    a = p.parse_args()

    path = Path(a.path)
    if path.is_dir():
        sections = parse_fastlane(path)
    else:
        text = path.read_text(encoding="utf-8")
        sections = parse_eas(json.loads(text)) if path.suffix == ".json" else parse_md(text)
    if a.locale:
        sections = [s for s in sections if s[0].lower() == a.locale.lower()]
    if not sections:
        print("No listing found. listing.md needs '## <locale>' sections with 'title:' lines.", file=sys.stderr)
        return 2
    holes = [f"{loc} {k}" for loc, _, f in sections for k, v in f.items() if PLACEHOLDER.search(v or "")]
    if holes:
        print("Still placeholders, fill them in first: " + ", ".join(holes), file=sys.stderr)
        return 2

    failed = 0
    for loc, store, fields in sections:
        print(f"\n{loc} ({'App Store' if store == 'ios' else 'Google Play'})")
        for status, name, detail in check(loc, store, fields):
            failed += status == "FAIL"
            print(f"  {status:<4}  {name}: {detail}")
    print(f"\n{failed} failing" if failed else "\nAll checks pass")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
