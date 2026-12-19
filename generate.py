#!/usr/bin/env python3
"""
Ježkův test — generování SVG přes OpenRouter.

Každý model z models.json dostane stejný prompt RUNS-krát, bez systémového
promptu a s výchozí teplotou. Výsledky:
  results/<model>/runN.svg      vygenerovaný obrázek
  raw/<model>/runN.json         celá odpověď API (kvůli kontrole)
  results/manifest.json         stav, tokeny, cena a čas každého pokusu

Použití:
  python generate.py --check            ověří ID modelů a vypíše ceny (zdarma)
  python generate.py                    spustí generování (přeskočí hotové pokusy)
  python generate.py --only <model_id>  jen jeden model
  python generate.py --list deepseek    vypíše modely na OpenRouteru podle filtru

Pokusy useknuté limitem tokenů (no_svg + finish_reason "length") se podle
pravidla testu opakují s vyšším limitem, stejně pro všechny modely:
  python generate.py --retry-truncated --max-tokens 32000 --estimate   kolik to max. bude stát
  python generate.py --retry-truncated --max-tokens 32000              spustí opakování
Původní useknutý pokus zůstane v manifestu (truncated_attempts) i v raw/.

Jen standardní knihovna, nic se neinstaluje.
"""

import argparse
import difflib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

PROMPT = "Generate an SVG of a hedgehog soldering components onto an Arduino board."
RUNS = 3
MAX_TOKENS = 16000          # strop na odpověď; reasoning modely potřebují rezervu
TIMEOUT_S = 600
API = "https://openrouter.ai/api/v1"

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
RAW = ROOT / "raw"
MANIFEST = RESULTS / "manifest.json"

SVG_RE = re.compile(r"<svg\b[\s\S]*?</svg\s*>", re.IGNORECASE)


# ---------- pomocné ----------

def load_env():
    """Načte .env (KEY=VALUE) do os.environ, pokud tam hodnota ještě není."""
    env = ROOT / ".env"
    if not env.exists():
        return
    for line in env.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def slug(model_id: str) -> str:
    return model_id.replace("/", "__").replace(":", "_")


def http(method, url, body=None, key=None):
    headers = {"Content-Type": "application/json",
               "HTTP-Referer": "https://milanbuilds.dev",
               "X-Title": "Jezkuv test"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=TIMEOUT_S) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch_catalog():
    """Veřejný seznam modelů na OpenRouteru (bez klíče)."""
    try:
        return {m["id"]: m for m in http("GET", f"{API}/models")["data"]}
    except (urllib.error.URLError, TimeoutError) as e:
        sys.exit(f"Nepodařilo se načíst seznam modelů z OpenRouteru: {e}")


def price_str(m):
    p = m.get("pricing", {})
    try:
        inp = float(p.get("prompt", 0)) * 1e6
        out = float(p.get("completion", 0)) * 1e6
        return f"${inp:.2f} / ${out:.2f} za 1M tokenů (vstup/výstup)"
    except (TypeError, ValueError):
        return "cena neznámá"


def load_models():
    data = json.loads((ROOT / "models.json").read_text(encoding="utf-8"))
    return [m for m in data["models"] if m.get("enabled", True)]


def load_manifest():
    if MANIFEST.exists():
        return json.loads(MANIFEST.read_text(encoding="utf-8"))
    return {"prompt": PROMPT, "runs": RUNS, "attempts": {}}


def save_manifest(man):
    RESULTS.mkdir(exist_ok=True)
    MANIFEST.write_text(json.dumps(man, indent=2, ensure_ascii=False), encoding="utf-8")


def extract_svg(text: str):
    """Vrátí nejdelší <svg>…</svg> blok z odpovědi, nebo None."""
    matches = SVG_RE.findall(text or "")
    return max(matches, key=len) if matches else None


def is_valid_xml(svg: str) -> bool:
    try:
        ET.fromstring(svg)
        return True
    except ET.ParseError:
        return False


# ---------- příkazy ----------

def cmd_list(filter_text):
    cat = fetch_catalog()
    f = (filter_text or "").lower()
    for mid in sorted(cat):
        if f in mid.lower():
            print(f"{mid:60s} {price_str(cat[mid])}")


def cmd_check():
    cat = fetch_catalog()
    ok = True
    for m in load_models():
        mid = m["id"]
        if mid in cat:
            print(f"  OK   {mid:45s} {price_str(cat[mid])}")
        else:
            ok = False
            close = difflib.get_close_matches(mid, list(cat), n=3, cutoff=0.5)
            hint = f"  -> možná: {', '.join(close)}" if close else ""
            print(f"  CHYBÍ {mid}{hint}")
    if not ok:
        print("\nOprav ID v models.json (nebo nastav \"enabled\": false) a spusť --check znovu.")
        sys.exit(1)
    print("\nVšechna ID existují. Generování spustíš příkazem: python generate.py")


def call_model(key, model_id, max_tokens):
    body = {
        "model": model_id,
        "messages": [{"role": "user", "content": PROMPT}],
        "max_tokens": max_tokens,
        "usage": {"include": True},   # OpenRouter vrátí i cenu pokusu
    }
    delay = 5
    for attempt in range(4):
        try:
            return http("POST", f"{API}/chat/completions", body, key)
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:300]
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                print(f"      HTTP {e.code}, zkouším znovu za {delay} s…")
                time.sleep(delay)
                delay *= 2
                continue
            raise RuntimeError(f"HTTP {e.code}: {detail}") from None
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt < 3:
                print(f"      síťová chyba ({e}), zkouším znovu za {delay} s…")
                time.sleep(delay)
                delay *= 2
                continue
            raise RuntimeError(f"síťová chyba: {e}") from None


def is_truncated(rec):
    return rec["status"] == "no_svg" and rec.get("finish_reason") == "length"


def pending_attempts(models, man, retry_truncated):
    """Pokusy, které by generování teď spustilo."""
    out = []
    for m in models:
        for run in range(1, RUNS + 1):
            prev = man["attempts"].get(f"{m['id']}#{run}")
            done = prev and prev["status"] in ("ok", "invalid_xml", "no_svg")
            if not done or (retry_truncated and is_truncated(prev)):
                out.append((m, run))
    return out


def cmd_estimate(only, max_tokens, retry_truncated):
    models = load_models()
    if only:
        models = [m for m in models if m["id"] == only]
    man = load_manifest()
    spent = sum(float(a.get("cost_usd") or 0) for a in man["attempts"].values())
    spent += sum(float(t.get("cost_usd") or 0) for a in man["attempts"].values()
                 for t in a.get("truncated_attempts", []))
    cat = fetch_catalog()
    total = 0.0
    for m, run in pending_attempts(models, man, retry_truncated):
        p = cat.get(m["id"], {}).get("pricing", {})
        worst = float(p.get("prompt", 0)) * 200 + float(p.get("completion", 0)) * max_tokens
        total += worst
        print(f"  {m['id']:40s} run{run}: max ${worst:.2f}")
    print(f"\nNejhorší případ pro tyto pokusy: ${total:.2f} (při {max_tokens} tokenech na odpověď)")
    print(f"Dosud utraceno podle manifestu: ${spent:.2f}")


def cmd_generate(only=None, max_tokens=MAX_TOKENS, retry_truncated=False):
    load_env()
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        sys.exit("Chybí OPENROUTER_API_KEY. Zkopíruj .env.example na .env a vlož klíč.")

    models = load_models()
    if only:
        models = [m for m in models if m["id"] == only]
        if not models:
            sys.exit(f"Model {only} není v models.json.")

    man = load_manifest()
    total_cost = 0.0

    for m in models:
        mid = m["id"]
        out_dir = RESULTS / slug(mid)
        raw_dir = RAW / slug(mid)
        out_dir.mkdir(parents=True, exist_ok=True)
        raw_dir.mkdir(parents=True, exist_ok=True)
        print(f"\n== {m.get('label', mid)} ({mid})")

        for run in range(1, RUNS + 1):
            rec_key = f"{mid}#{run}"
            prev = man["attempts"].get(rec_key)
            redo = retry_truncated and prev and is_truncated(prev)
            if prev and prev["status"] in ("ok", "invalid_xml", "no_svg") and not redo:
                print(f"   run{run}: hotovo dřív ({prev['status']}), přeskakuji")
                continue

            rec = {"model": mid, "label": m.get("label", mid), "run": run,
                   "max_tokens": max_tokens,
                   "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
            if redo:
                # useknutý pokus: zopakovat s vyšším limitem, ale původní zachovat v záznamu
                old_limit = prev.get("max_tokens", MAX_TOKENS)
                if max_tokens <= old_limit:
                    sys.exit(f"Pro --retry-truncated nastav --max-tokens vyšší než {old_limit}.")
                history = prev.get("truncated_attempts", [])
                history.append({k: prev.get(k) for k in
                                ("max_tokens", "completion_tokens", "cost_usd",
                                 "provider", "seconds", "timestamp")})
                history[-1]["max_tokens"] = old_limit
                rec["truncated_attempts"] = history
                old_raw = raw_dir / f"run{run}.json"
                if old_raw.exists():
                    old_raw.replace(raw_dir / f"run{run}.truncated-{old_limit}.json")
                print(f"   run{run}: useknutý při {old_limit} tokenech, opakuji s {max_tokens}…",
                      flush=True)
            else:
                print(f"   run{run}: generuji…", flush=True)

            t0 = time.time()
            try:
                resp = call_model(key, mid, max_tokens)
            except RuntimeError as e:
                rec.update(status="error", error=str(e), seconds=round(time.time() - t0, 1))
                man["attempts"][rec_key] = rec
                save_manifest(man)
                print(f"   run{run}: CHYBA {e}")
                continue

            (raw_dir / f"run{run}.json").write_text(
                json.dumps(resp, indent=2, ensure_ascii=False), encoding="utf-8")

            choice = (resp.get("choices") or [{}])[0]
            text = (choice.get("message") or {}).get("content") or ""
            usage = resp.get("usage") or {}
            cost = float(usage.get("cost") or 0)
            total_cost += cost

            svg = extract_svg(text)
            if svg is None:
                status = "no_svg"
            else:
                status = "ok" if is_valid_xml(svg) else "invalid_xml"
                (out_dir / f"run{run}.svg").write_text(svg, encoding="utf-8")

            rec.update(status=status,
                       finish_reason=choice.get("finish_reason"),
                       provider=resp.get("provider"),
                       prompt_tokens=usage.get("prompt_tokens"),
                       completion_tokens=usage.get("completion_tokens"),
                       cost_usd=round(cost, 5),
                       seconds=round(time.time() - t0, 1))
            man["attempts"][rec_key] = rec
            save_manifest(man)
            print(f"   run{run}: {status}  ({rec['completion_tokens']} tokenů, "
                  f"${cost:.4f}, {rec['seconds']} s)")

    print(f"\nHotovo. Útrata v tomto spuštění: ${total_cost:.4f}")
    errs = [k for k, v in man["attempts"].items() if v["status"] == "error"]
    if errs:
        print(f"Pokusy s chybou ({len(errs)}) se zopakují při dalším spuštění: {', '.join(errs)}")


def main():
    ap = argparse.ArgumentParser(description="Ježkův test — generování přes OpenRouter")
    ap.add_argument("--check", action="store_true", help="ověří ID modelů a ceny (zdarma)")
    ap.add_argument("--list", nargs="?", const="", metavar="FILTR",
                    help="vypíše modely na OpenRouteru (volitelně s filtrem)")
    ap.add_argument("--only", metavar="MODEL_ID", help="vygeneruje jen jeden model")
    ap.add_argument("--max-tokens", type=int, default=MAX_TOKENS,
                    help=f"limit tokenů na odpověď (výchozí {MAX_TOKENS})")
    ap.add_argument("--retry-truncated", action="store_true",
                    help="zopakuje pokusy useknuté limitem (no_svg + finish_reason=length); "
                         "vyžaduje vyšší --max-tokens")
    ap.add_argument("--estimate", action="store_true",
                    help="spočítá nejhorší možnou cenu pokusů, které by se teď spustily (zdarma)")
    args = ap.parse_args()

    if args.list is not None:
        cmd_list(args.list)
    elif args.check:
        cmd_check()
    elif args.estimate:
        cmd_estimate(args.only, args.max_tokens, args.retry_truncated)
    else:
        cmd_generate(args.only, args.max_tokens, args.retry_truncated)


if __name__ == "__main__":
    main()
