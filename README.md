# PawPortraits — Story-to-Sponsor

Entry for Kaggle **PetFinder.my — AI Fur Good** (deadline entry 21 Feb 2027 23:59 UTC;
final submission 28 Feb 2027 23:59 UTC). Not submitted yet — submission is the account
owner's tap.

A better photo, a truer story, a sponsor sooner: browser-side classical ML scores a pet
photo from real pixels, gives fix-it tips, builds a premium sponsor portrait card ($3
simulated), recommends a $3/$5/$10 monthly sponsorship ask by expected value, and
protects community voting with an anti-bot model. Inference runs in the browser ($0);
hosting is static ($0–$0.50 per 1,000 users/month).

## Layout
- `demo/index.html` — single-file static demo, no CDN, no external assets, simulated payments
- `notebook/` — reproducible end-to-end pipeline (`.py` + Kaggle `.ipynb`), `model.json`, metrics
- `writeup/` — Kaggle writeup draft (≤1,500 words) + ≤3-minute demo video script
- `research/RULES-AND-RESEARCH.md` — official rules checklist, rubric, cost table
- `preview/` — cover + screenshots; `QC-REPORT.md` — verification log

## Honesty note
Training data is **synthetic** (seed 42, documented DGP in the notebook). No live
PetFinder.my data was scraped or queried. Metrics validate the pipeline, not real-world
performance. Retrain on labelled data (e.g. Pawpularity starter exports) before
production claims; feature names and export format stay identical.

## Run
Demo: open `demo/index.html` in any browser, or deploy the `demo/` folder to GitHub
Pages / Cloudflare Pages (see `demo/README.md`).
Notebook pipeline: `python3 notebook/pawportraits_model.py` (stdlib + numpy, ~2 s).

Code licence: MIT (see `LICENSE`). Documentation: CC BY 4.0.
