#!/usr/bin/env python3
"""
Ježkův test — spojí hodnocení s modely a připraví data pro galerii.

Vstupy:
  results/manifest.json   pokusy z generate.py
  review/key.json         anonymní ID -> model a pokus (z anonymize.py)
  review/scores.json      hodnocení z review.html

Výstupy (vše v site/, co se nasazuje na Netlify):
  site/results.json       data pro galerii
  site/results.js         totéž jako window.RESULTS (aby šla galerie otevřít i z disku)
  site/img/<model>/runN.svg

Pravidla:
  - skóre pokusu = součet šesti kritérií (0–12)
  - pokus bez SVG = 0 bodů (včetně těch, které nedoběhly ani v konečném limitu tokenů)
  - výsledek modelu = medián tří pokusů, při shodě rozhoduje průměr

Použití:
  python aggregate.py
  python aggregate.py --round 1 --date 2026-12-19
"""

import argparse
import json
import shutil
import statistics
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
MANIFEST = RESULTS / "manifest.json"
KEY = ROOT / "review" / "key.json"
SCORES = ROOT / "review" / "scores.json"
SITE = ROOT / "site"

CRITERIA = ["Ježek", "Pájka", "Arduino", "Interakce", "Detaily", "Celkový dojem"]


def slug(model_id: str) -> str:
    return model_id.replace("/", "__").replace(":", "_")


def load(path, hint):
    if not path.exists():
        sys.exit(f"Chybí {path.relative_to(ROOT)}. {hint}")
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser(description="Výsledky Ježkova testu pro galerii")
    ap.add_argument("--round", type=int, default=1, help="číslo kola (výchozí 1)")
    ap.add_argument("--date", default=None, help="datum kola, např. 2026-12-19 (výchozí dnes)")
    args = ap.parse_args()

    man = load(MANIFEST, "Nejdřív spusť python generate.py.")
    key = load(KEY, "Nejdřív spusť python anonymize.py.")
    scores = load(SCORES, "Ulož hodnocení z review.html jako review/scores.json.")["scores"]
    models_cfg = {m["id"]: m for m in
                  json.loads((ROOT / "models.json").read_text(encoding="utf-8"))["models"]}

    # kontrola: je všechno ohodnocené?
    missing = [i for i in key if i not in scores or any(v is None for v in scores[i]["c"])]
    if missing:
        sys.exit(f"Neohodnocené obrázky ({len(missing)}): {', '.join(missing)}\n"
                 "Dohodnoť je v review.html a znovu ulož scores.json.")
    errors = [k for k, a in man["attempts"].items() if a["status"] == "error"]
    if errors:
        sys.exit(f"V manifestu jsou pokusy s chybou API: {', '.join(errors)}. "
                 "Spusť znovu python generate.py.")

    by_attempt = {(v["model"], v["run"]): i for i, v in key.items()}

    if SITE.joinpath("img").exists():
        shutil.rmtree(SITE / "img")

    final_limit = max((a.get("max_tokens") or 16000) for a in man["attempts"].values())
    out_models = []
    for mid in dict.fromkeys(a["model"] for a in man["attempts"].values()):
        atts = sorted((a for a in man["attempts"].values() if a["model"] == mid),
                      key=lambda a: a["run"])
        rows = []
        for a in atts:
            anon = by_attempt.get((mid, a["run"]))
            history = a.get("truncated_attempts", [])
            cost = (a.get("cost_usd") or 0) + sum(h.get("cost_usd") or 0 for h in history)
            row = {
                "run": a["run"],
                "status": a["status"],
                "finish_reason": a.get("finish_reason"),
                "completion_tokens": a.get("completion_tokens"),
                "max_tokens": a.get("max_tokens") or 16000,
                "seconds": a.get("seconds"),
                "cost_usd": round(cost, 4),
                "retried": bool(history),
                "img": None,
                "criteria": None,
                "score": 0,
                "note": "",
            }
            if anon is not None:
                s = scores[anon]
                row["criteria"] = s["c"]
                row["score"] = sum(s["c"])
                row["note"] = (s.get("note") or "").strip()
                row["review_id"] = anon
                src = RESULTS / slug(mid) / f"run{a['run']}.svg"
                if src.exists():
                    dst = SITE / "img" / slug(mid) / f"run{a['run']}.svg"
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(src, dst)
                    row["img"] = dst.relative_to(SITE).as_posix()
            elif a["status"] == "no_svg":
                row["reason"] = ("nedoběhl v limitu tokenů" if a.get("finish_reason") == "length"
                                 else "nevrátil SVG")
            rows.append(row)

        pts = [r["score"] for r in rows]
        med = statistics.median(pts)
        # obrázek pro medián: pokus se skóre rovným mediánu, přednostně s obrázkem
        cand = [r for r in rows if r["score"] == med]
        cand.sort(key=lambda r: (r["img"] is None, r["run"]))
        median_run = cand[0]["run"] if cand else None

        cfg = models_cfg.get(mid, {})
        out_models.append({
            "id": mid,
            "label": cfg.get("label") or atts[0].get("label") or mid,
            "median": med,
            "mean": round(statistics.mean(pts), 2),
            "median_run": median_run,
            "attempts": rows,
            "total_cost_usd": round(sum(r["cost_usd"] for r in rows), 4),
            "avg_tokens": round(statistics.mean(r["completion_tokens"] or 0 for r in rows)),
            "criteria_avg": [round(statistics.mean(r["criteria"][i] if r["criteria"] else 0
                                                   for r in rows), 2)
                             for i in range(len(CRITERIA))],
        })

    out_models.sort(key=lambda m: (-m["median"], -m["mean"], m["label"]))
    prev, rank = None, 0
    for pos, m in enumerate(out_models, start=1):
        keyv = (m["median"], m["mean"])
        if keyv != prev:
            rank = pos
        m["rank"] = rank
        prev = keyv

    data = {
        "round": args.round,
        "date": args.date or date.today().isoformat(),
        "prompt": man.get("prompt"),
        "runs": man.get("runs", 3),
        "final_max_tokens": final_limit,
        "criteria": CRITERIA,
        "total_cost_usd": round(sum(m["total_cost_usd"] for m in out_models), 2),
        "models": out_models,
    }

    SITE.mkdir(exist_ok=True)
    js = json.dumps(data, indent=2, ensure_ascii=False)
    (SITE / "results.json").write_text(js, encoding="utf-8")
    (SITE / "results.js").write_text("window.RESULTS = " + js + ";\n", encoding="utf-8")

    print(f"Kolo #{data['round']}, {len(out_models)} modelů, celkem ${data['total_cost_usd']}\n")
    print(f"{'#':>2}  {'model':24s} {'medián':>6}  {'pokusy':12s}")
    for m in out_models:
        runs = " ".join(f"{r['score']:>2}" if r["img"] or r["criteria"] else " ×"
                        for r in m["attempts"])
        print(f"{m['rank']:>2}  {m['label']:24s} {m['median']:>6}  {runs}")
    print("\nGalerie: site/index.html (stačí otevřít v prohlížeči)")


if __name__ == "__main__":
    main()
