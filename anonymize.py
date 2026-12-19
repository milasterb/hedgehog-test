#!/usr/bin/env python3
"""
Ježkův test — anonymizace výsledků pro hodnocení naslepo.

Vezme results/<model>/runN.svg a zkopíruje je do review/svgs/<ID>.svg
s náhodnými ID a v náhodném pořadí. Z SVG odstraní komentáře a <metadata>,
kdyby se v nich model podepsal.

  review/svgs/<ID>.svg   anonymní obrázky
  review/items.js        pořadí pro hodnoticí stránku
  review/key.json        TAJNÉ: ID -> model a pokus (je v .gitignore)

Pak otevři review/review.html v prohlížeči. Do results/ ani key.json se nedívej.

Použití:
  python anonymize.py            vytvoří review/ (odmítne přepsat existující klíč)
  python anonymize.py --force    přegeneruje vše (dosavadní hodnocení přestane sedět!)
"""

import argparse
import json
import random
import re
import secrets
import shutil
import string
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
MANIFEST = RESULTS / "manifest.json"
REVIEW = ROOT / "review"
SVGS = REVIEW / "svgs"
KEY = REVIEW / "key.json"
ITEMS = REVIEW / "items.js"

ALPHABET = string.ascii_uppercase.replace("O", "").replace("I", "") + "23456789"

COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")
METADATA_RE = re.compile(r"<metadata\b[\s\S]*?</metadata\s*>", re.IGNORECASE)


def slug(model_id: str) -> str:
    return model_id.replace("/", "__").replace(":", "_")


def new_id(used):
    while True:
        i = "J-" + "".join(secrets.choice(ALPHABET) for _ in range(4))
        if i not in used:
            used.add(i)
            return i


def clean_svg(svg: str) -> str:
    svg = COMMENT_RE.sub("", svg)
    svg = METADATA_RE.sub("", svg)
    return svg


def main():
    ap = argparse.ArgumentParser(description="Anonymizace výsledků Ježkova testu")
    ap.add_argument("--force", action="store_true", help="přepíše existující review/")
    args = ap.parse_args()

    if not MANIFEST.exists():
        sys.exit("Chybí results/manifest.json. Nejdřív spusť: python generate.py")

    if KEY.exists() and not args.force:
        sys.exit("review/key.json už existuje. Přepsáním by přestalo sedět dosavadní hodnocení.\n"
                 "Pokud to opravdu chceš, spusť: python anonymize.py --force")

    man = json.loads(MANIFEST.read_text(encoding="utf-8"))
    attempts = list(man["attempts"].values())

    errors = [a for a in attempts if a["status"] == "error"]
    if errors:
        names = ", ".join(f"{a['model']}#{a['run']}" for a in errors)
        sys.exit(f"Některé pokusy skončily chybou API: {names}\n"
                 "Spusť znovu python generate.py (zopakuje je), pak anonymizuj.")

    if SVGS.exists():
        shutil.rmtree(SVGS)
    SVGS.mkdir(parents=True)

    used, key, items = set(), {}, []
    auto_zero = 0
    for a in attempts:
        if a["status"] == "no_svg":
            auto_zero += 1          # bez SVG = 0 bodů, hodnotit není co
            continue
        src = RESULTS / slug(a["model"]) / f"run{a['run']}.svg"
        if not src.exists():
            print(f"  varování: chybí soubor {src.relative_to(ROOT)}, přeskakuji")
            continue
        i = new_id(used)
        (SVGS / f"{i}.svg").write_text(clean_svg(src.read_text(encoding="utf-8")),
                                       encoding="utf-8")
        key[i] = {"model": a["model"], "label": a.get("label", a["model"]), "run": a["run"]}
        items.append(i)

    random.SystemRandom().shuffle(items)

    KEY.write_text(json.dumps(key, indent=2, ensure_ascii=False), encoding="utf-8")
    ITEMS.write_text("window.ITEMS = " + json.dumps(items) + ";\n", encoding="utf-8")

    print(f"Připraveno {len(items)} obrázků k hodnocení v review/.")
    if auto_zero:
        print(f"{auto_zero} pokus(ů) nevrátilo žádné SVG, ty mají automaticky 0 bodů.")
    print("Otevři review/review.html v prohlížeči. Do results/ ani review/key.json nekoukej.")


if __name__ == "__main__":
    main()
