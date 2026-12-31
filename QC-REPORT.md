# QC Report — PawPortraits (31 Dec 2026)

## Verified by coordinator
- [x] Official rules read (Kaggle rules + FAQ + PetFinder.my page): see research/RULES-AND-RESEARCH.md
- [x] Notebook pipeline runs end-to-end locally: `python3 notebook/pawportraits_model.py`
      exit 0 in ~1.9 s (stdlib+numpy; sklearn absent locally, not required)
      photo MAE 5.79 / R² 0.643 · conversion AUC 0.648 · anti-bot AUC 0.986 (synthetic, seed 42)
- [x] Notebook .ipynb is valid nbformat JSON; code cells reproduce identical metrics
- [x] Demo JS syntax OK (`node --check`); 0 external http references; no CDN/photos scraped
- [x] Demo coefficients synced EXACTLY with notebook/model.json (photo ridge, conversion
      logistic, anti-bot logistic, ask elasticity −0.30 logit/$) — coordinator patch
- [x] Fresh-input browser test (headless Chromium, generated example): PawScore 70;
      ask table $3 41.6% EV $1.25 / $5 28.1% EV $1.41 recommended / $10 8.0% EV $0.80;
      simulated receipt issued; premium $3 simulated unlock works
- [x] Inference agreement (Node, model.json): good photo 68.64; strong listing
      P(donate@ $5)=0.5176; burst+honeypot P(bot)=1.0000; clean human P(bot)=0.0011
- [x] Screenshots desktop + mobile rendered and visually inspected (preview/)
- [x] Cover image 1200×630 (preview/cover.png)
- [x] Writeup 1,214 words (≤1,500), metrics filled from notebook, synthetic-data honest,
      no false claim of training on starter datasets
- [x] Video script ≤3 min (target 2:50), metrics filled
- [x] Cost/1,000 users: hosting $0–$0.50, inference $0; net simulated recurring support
      $38.75 / $116.25 / $193.76 per month at 1%/3%/5% conversion (avg ask $4.30,
      after 2.9%+$0.30 processor fee deducted from donations)

## Honest gaps / risks
- Synthetic training data: metrics prove pipeline, not real conversion. Biggest judging
  risk vs entries trained on Pawpularity starter data. Mitigation path documented;
  optional upgrade before deadline: Zulfan accepts Kaggle rules, downloads starter data
  under his account, retrain photo model on real Pawpularity labels.
- Conversion AUC 0.648 and senior recall gap −0.321 are modest — reported openly.
- $10 ask never recommended on synthetic test (EV logic honest, tier exists in UI).
- Demo not yet deployed to a public URL; video not yet recorded/uploaded to YouTube;
  GitHub repo not yet published; Kaggle notebook not yet uploaded as public.
- Anti-bot is client-side in demo (production needs server-side enforcement).

## Submission checklist (owner taps)
1. Kaggle account login; join competition; accept rules BEFORE 22 Feb 2027 06:59 WIB
2. Deploy demo/ to GitHub Pages or Cloudflare Pages; keep online through judging (~30 Apr 2027)
3. Publish public GitHub repo (this folder) + public Kaggle notebook
4. Record ≤3-min YouTube demo from writeup/DEMO-VIDEO-SCRIPT.md
5. Submit ONE Kaggle Writeup (writeup/WRITEUP-DRAFT.md) with cover, screenshots, video,
   notebook, live demo link — BEFORE 1 Mar 2027 06:59 WIB. Drafts are not judged.
