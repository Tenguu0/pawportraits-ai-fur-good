# PawPortraits — model metrics (SYNTHETIC data, seed 42)

> All numbers below are on **synthetic data** from the documented DGPs in
> `pawportraits_model.py`. They validate the pipeline end-to-end; they are
> **not** real-world performance claims. No PetFinder.my data was scraped
> or downloaded. Replace `make_*_data()` with real labelled exports to
> retrain; feature names, export format and JS inference stay identical.

## 1) Photo appeal score (0–100) — ridge regression
- n=4000 (train 3000 / test 1000), 8 pixel features in [0,1]
- Baseline (train mean): MAE 9.96, RMSE 12.41, R² -0.0010
- **Ridge test: MAE 5.79, RMSE 7.41, R² 0.6430**
- Ridge 5-fold CV: MAE 5.81, RMSE 7.33, R² 0.6407
- Top features by |standardized coef|: blur (-3.01), face_proxy (+2.77), center_subject (+2.39), sharpness (+2.07)
- Error slices (test MAE / bias): high_blur_top_quartile: MAE 5.55, bias 0.47, n=250; dark_bottom_quartile_brightness: MAE 5.79, bias 0.55, n=250; senior_pet: MAE 5.68, bias 1.14, n=181; non_senior_pet: MAE 5.81, bias 0.05, n=819; low_face_proxy_bottom_quartile: MAE 5.57, bias 1.39, n=250

## 2) Donor conversion P(donate) — logistic regression
- n=6000 (train 4500 / test 1500), positive rate test 0.2307
- Baseline majority: accuracy 0.7693, AUC 0.5000
- **Logistic test @ best-F1 threshold 0.17: AUC 0.6482, precision 0.2952, recall 0.7601, F1 0.4252, Brier 0.1699**
- 5-fold CV AUC 0.6748 ± 0.0095, Brier 0.1584
- Calibration (test): [0.0,0.1) n=217 pred 0.073 obs 0.092; [0.1,0.2) n=563 pred 0.150 obs 0.187; [0.2,0.3) n=423 pred 0.246 obs 0.267; [0.3,0.4) n=198 pred 0.343 obs 0.323; [0.4,0.5) n=71 pred 0.443 obs 0.465; [0.5,0.6) n=24 pred 0.536 obs 0.417; [0.6,0.7) n=4 pred 0.637 obs 0.250
- Fairness slices (test): dog: n=894, pos 0.255, AUC 0.657, recall 0.759; cat: n=606, pos 0.195, AUC 0.634, recall 0.763; senior: n=169, pos 0.213, AUC 0.632, recall 0.472; non_senior: n=1331, pos 0.233, AUC 0.649, recall 0.794
- Recall gap senior − non-senior: -0.321 (negative = seniors under-detected at the same threshold; product fix is story/ask design + senior spotlight slots, not hiding the gap)
- Ask tiers $3/$5/$10 by expected value (logit P(donate|ask=a) = logit(p) - 0.30*(a-5); p = model P at $5 reference): $3 19.7%, $5 80.3%, $10 0.0%; mean EV/view $1.066 vs always-$5 $1.064

## 3) Anti-bot P(bot) — logistic regression + rule
- n=4000 (train 3000 / test 1000), bot rate test 0.1900
- **Logistic test @0.5: AUC 0.9861, precision 0.9148, recall 0.8474, Brier 0.0310**
- Decision rule: p<0.30 allow; 0.30<=p<0.70 review; p>=0.70 block
- Buckets (test): allow: n=798 (79.8%), bot rate 0.020; review: n=43 (4.3%), bot rate 0.488; block: n=159 (15.9%), bot rate 0.962
- Examples: typical human -> P(bot)=0.003 allow; new human, fast form -> P(bot)=0.337 review; burst + duplicate + honeypot -> P(bot)=1.000 block

## Export / JS inference
`model.json` holds {features, mean, std, coef, intercept, scale} per model.
Photo: `score = clip(intercept + Σ coef_i·(x_i−mean_i)/std_i, 0, 100)` (linear clip).
Conversion/bot: `p = sigmoid(intercept + Σ coef_i·(x_i−mean_i)/std_i)`.
A few dozen floats total — inference is free in any browser, no server, no API key.

## Honest limitations
- Synthetic DGPs encode assumptions (e.g. inverted-U brightness, senior
  conversion penalty, ask elasticity −0.30 logit/$). Real effects may differ in
  sign and size; validate on real listings before trusting any coefficient.
- Linear/logistic models cannot capture every interaction (by design: tiny,
  interpretable, browser-side). Slice errors above show where they strain.
- face_proxy is a cheap heuristic placeholder, not face recognition.
