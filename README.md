# Ježkův test 🦔🔥

A small pelican-on-a-bicycle-style benchmark for LLMs, with an electronics twist.

**Prompt (always the same, no system prompt, default temperature):**

> Generate an SVG of a hedgehog soldering components onto an Arduino board.

Each model gets **3 attempts**. Attempts are scored **blind** on six criteria (0–2 points each, max 12),
and a model's result is the **median** of its three scores.

| # | Criterion | What we look at |
|---|-----------|-----------------|
| 1 | Hedgehog | Recognizable: spines, snout, a body that makes sense |
| 2 | Soldering iron | Tip + handle, and the hedgehog actually holds it |
| 3 | Arduino | Recognizable board: USB connector, headers, chip |
| 4 | Interaction | The iron tip touches a component or solder joint |
| 5 | Details | Solder wire, smoke, iron stand, components (resistor, LED…) |
| 6 | Overall | Composition makes sense, nothing floating or overlapping oddly |

An SVG that does not render scores 0.

## Running it yourself

```bash
cp .env.example .env          # add your OpenRouter key
python generate.py --check    # free: verifies model IDs and shows prices
python generate.py            # generates results/<model>/run1..3.svg
```

Only the Python standard library is needed. Re-running skips finished attempts and retries failed ones.

### Blind scoring

```bash
python anonymize.py           # copies SVGs to review/svgs/ under random IDs
```

Then open `review/review.html` in a browser and score each image (keys `0`/`1`/`2`, arrows to move).
Progress is kept in the browser; click **Uložit scores.json** to download the scores.
The ID → model mapping lives in `review/key.json`, which stays out of git until scoring is done.

### Results and gallery

```bash
python aggregate.py --round 1 --date 2026-12-19
```

Joins scores with models, computes medians and writes `site/results.json` plus the images.
`site/index.html` is the gallery; Netlify publishes the `site/` folder (see `netlify.toml`).

---

Made by [Milan Štěrba](https://milanbuilds.dev). Inspired by Simon Willison's pelican riding a bicycle.
