# PawPortraits — Story-to-Sponsor

## The problem

Shelters do not only need adopters; they need steady, predictable support for the animals
who wait longest. A good photo is often the first step: it earns attention, shares, and
sponsors. Yet many shelter photos are dark, blurry, or badly framed, and staff rarely get
specific feedback on what to fix. At the same time, donation asks are usually one-size-fits-all,
even though a $3 monthly sponsor who stays is worth far more than a visitor who leaves.
PawPortraits connects these two gaps: improve the photo, turn it into a story card, and
recommend a recurring sponsorship amount the visitor is actually likely to accept — at
near-zero running cost.

## Product flow

1. **Upload a photo.** The visitor uploads a pet photo, or uses the generated example photo.
2. **Instant photo score and tips.** A browser-side classical ML model scores photo quality
   (a Pawpularity-style proxy) and returns concrete tips, such as improving light, moving
   closer, or centring the face.
3. **Premium portrait card.** The improved photo becomes a shareable sponsor/portrait card,
   offered as a $3 digital premium.
4. **Recommended recurring ask.** A second model recommends a monthly sponsorship of
   $3, $5, or $10 based on engagement signals, instead of showing the same ask to everyone.
5. **Community loop.** Supporters share cards and vote for favourite portraits through a
   verified, anti-bot-protected vote, giving shelters a reason for visitors to return.

The whole flow runs without an account, on a phone, and the payment step is a clearly
labelled sandbox simulation. No live PetFinder.my data is scraped or queried, and no raw
dataset is offered for download.

## ML models

**Photo-quality model.** Eight pixel features are extracted in the browser
(brightness, contrast, Laplacian sharpness, colourfulness, centre-subject energy, blur,
saturation, and a centre-plus-sharpness face proxy — a heuristic, not face recognition).
A ridge regression maps them to a 0–100 appeal score; the largest negative contributors
become the improvement tips, so advice is explainable. Training data for this submission is
**synthetic** (seed 42, documented generating process in the notebook): we deliberately did
not scrape live PetFinder.my, and we do not claim the model was trained on the Pawpularity
starter dataset (9,912 photos, 12 composition flags) or the Adoption Prediction starter
dataset (14,993 profiles). Those datasets define the feature vocabulary and the retraining
path: replace the synthetic generator with labelled exports and the export format, browser
inference, and tips stay identical.

**Donation-ask model.** There is no public dataset of real shelter donation conversions,
so we generated a clearly labelled **synthetic** conversion dataset: simulated visitors with
listing signals (photo score, story length, age, health readiness, goal urgency, shares, species, senior flag) and a simulated acceptance
outcome for $3/$5/$10 asks. A classical classifier recommends the ask with the best expected
value. This model demonstrates the decision logic; it does not claim real-world conversion
rates, and the notebook states the generating assumptions explicitly.

External assets, where used, are restricted to commercially licensed material
(CC0 / CC BY / MIT / Apache); no NC-licensed data or models are used.

## Validation

All validation is in the public, end-to-end Kaggle notebook, which is the single source of
every number below. For the photo model we report a held-out split against a simple
baseline: ridge test MAE 5.79, RMSE 7.41, R² 0.643 vs mean-baseline MAE 9.96, R² −0.001 (5-fold CV R² 0.641). Error slices are reported for high-blur, dark, senior, and low-face-proxy photos (MAE 5.55–5.79), including positive bias on senior (+1.14) and low-face-proxy (+1.39) slices.
For the ask model we validate on held-out synthetic visitors: AUC 0.648 (CV 0.675 ± 0.010), precision 0.295 / recall 0.760 at the best-F1 threshold, Brier 0.170, with calibration bins and fairness slices. Senior pets show a recall gap of −0.321 vs non-seniors at the same threshold; we report it rather than hide it, and the product answer is story/ask design plus senior spotlight slots. Expected-value ask selection ($3: 19.7%, $5: 80.3%, $10: 0.0% of test cases) gives mean EV $1.066/view vs $1.064 for always-$5 — a small honest lift, not a miracle. The anti-bot logistic model reaches AUC 0.986; its allow/review/block rule puts 79.8% of test traffic in allow (2.0% bot rate) and 15.9% in block (96.2% bot rate). We also check that the browser
model's scores match the notebook implementation on the same inputs: the demo embeds the exact coefficients exported to model.json (photo ridge, conversion logistic, anti-bot logistic, ask elasticity −0.30 logit/$), verified by re-running inference in Node against the notebook values. We deliberately do not report adoption or donation
outcomes, because we have no real outcome data — the Pawpularity score is a proxy for
attention, not proof of adoption.

## Anti-abuse

Community voting is the obvious abuse target, so votes require verification, are rate-limited
and deduplicated per supporter and portrait, and suspicious bursts are down-weighted rather
than counted at face value. Uploads are processed locally in the browser, so no visitor photo
needs to be stored on a server. The sandbox payment step cannot move real money, and the demo
labels every amount as simulated.

## Money flow (simulated)

A supporter chooses the recommended $3, $5, or $10 monthly sponsorship, optionally adding
the $3 premium portrait card. In production this would settle through a payment provider to
the shelter; here it is simulated in sandbox mode. Under conservative assumptions — 1,000
visitors, 1–5% converting to recurring sponsors, and an average ask of $4.30/month
(60% at $3, 30% at $5, 10% at $10) — gross recurring support is $43–$215 per month per
1,000 visitors. Card fees (simulated at 2.9% + $0.30) are deducted from donations, not from
hosting, and we show them openly: net support is about $38.75–$193.76 per month. The fixed
$0.30 fee hurts small donations most, so the product offers a donor-covers-fee option and
recommends the $5 ask when conversion signals are strong.

## Cost

PawPortraits is built for Budget Deployment. Inference costs $0 per visitor because the
classical ML model runs in the browser. The site is static, so hosting is $0–$0.50 per
1,000 users per month. There is no inference server to scale, secure, or keep awake during
judging. Even at the most conservative 1% conversion, net simulated support exceeds running
cost by a wide margin, so the platform needs no subsidy for shelters to receive funds.

## Limitations

The photo score is a Pawpularity proxy trained on synthetic data for this submission; it may encode our generating assumptions and cannot guarantee attention or adoption. The donation-ask model is trained on
synthetic data, so its recommendations demonstrate logic, not measured behaviour; real
deployment would need consented A/B testing with a partner shelter. Churn is not modelled.
Photo tips cover composition and quality, not animal welfare or medical needs. We did not
contact Malaysian shelters or use live PetFinder.my data, by design and by the rules.

## Links

- Live demo: https://tenguu0.github.io/pawportraits-ai-fur-good/
- Public code (MIT): https://github.com/Tenguu0/pawportraits-ai-fur-good
- Demo video: VIDEO_URL_TBD
- Notebook: PawPortraits_AI_Fur_Good.ipynb in the repository (also attached to this writeup)

## Deployment

The live demo above is a static GitHub Pages site that stays online through judging; the
notebook reproduces training and validation end-to-end, and all code is in the public
GitHub repository above under the MIT licence, with documentation under CC BY 4.0.
We used a generative AI coding assistant during development, as the rules allow; the design
decisions, validation, and limitations above are ours, and we can explain every part of the
code. If selected, we will deliver code, model weights, and documentation as required.
