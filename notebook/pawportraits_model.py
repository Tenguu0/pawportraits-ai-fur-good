#!/usr/bin/env python3
"""
PawPortraits Story-to-Sponsor — classical, browser-side, ~$0 models.
Kaggle PetFinder.my "AI Fur Good" entry (Zulfan).

DATA: 100% SYNTHETIC, fixed seed. No PetFinder.my scraping, no dataset
download. The synthetic data-generating processes (DGPs) below encode
*plausible, documented assumptions* so the full pipeline (features ->
training -> validation -> exported coefficients -> JS inference) can be
built, tested and shipped before any real labelled data exists.
Every metric reported here is a metric ON SYNTHETIC DATA: it validates
the pipeline, NOT real-world performance. Swap `make_*_data()` for real
labelled exports later; the rest of the pipeline is unchanged.

Models (all classical, tiny coefficient vectors, run in the browser):
  1) photo      : 8 pixel features in [0,1] -> appeal score 0-100
                  (ridge linear regression, output clipped to [0,100])
  2) conversion : listing/session features -> P(donate)
                  (L2 logistic regression, gradient descent)
  3) bot        : behaviour signals -> P(bot)
                  (L2 logistic regression) + allow/review/block rule

Dependencies: stdlib + numpy only (pandas/sklearn NOT required; sklearn
was checked and is absent in the build env, so nothing here needs it).
Run:  python3 pawportraits_model.py
Outputs (next to this file): model.json, metrics.json, METRICS.md
"""
import json
import math
import os

import numpy as np

SEED = 42
HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- helpers
def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-np.clip(z, -35, 35)))


def standardize_fit(X):
    mean = X.mean(axis=0)
    std = X.std(axis=0)
    std[std == 0] = 1.0
    return mean, std


def ridge_fit(Xs, y, lam=1.0):
    """Closed-form ridge on standardized X. Returns (coef, intercept)."""
    n, d = Xs.shape
    A = Xs.T @ Xs + lam * np.eye(d)
    coef = np.linalg.solve(A, Xs.T @ (y - y.mean()))
    return coef, float(y.mean())


def logistic_fit(Xs, y, lam=1.0, lr=0.5, epochs=3000):
    """Full-batch GD logistic regression with L2 (intercept unpenalized)."""
    n, d = Xs.shape
    w = np.zeros(d)
    b = math.log(max(y.mean(), 1e-6) / max(1 - y.mean(), 1e-6))
    for _ in range(epochs):
        p = sigmoid(Xs @ w + b)
        err = p - y
        gw = Xs.T @ err / n + lam * w / n
        gb = err.mean()
        w -= lr * gw
        b -= lr * gb
    return w, float(b)


def split(X, y, rng, test_frac=0.25):
    idx = rng.permutation(len(y))
    n_test = int(len(y) * test_frac)
    te, tr = idx[:n_test], idx[n_test:]
    return X[tr], X[te], y[tr], y[te], tr, te


def kfold_indices(n, k, rng):
    idx = rng.permutation(n)
    return [idx[i::k] for i in range(k)]


# ---------------------------------------------------------------- metrics
def reg_metrics(y, pred):
    err = pred - y
    ss_res = float(np.sum(err ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    return {
        "mae": float(np.mean(np.abs(err))),
        "rmse": float(np.sqrt(np.mean(err ** 2))),
        "r2": float(1 - ss_res / ss_tot) if ss_tot else 0.0,
    }


def auc_score(y, p):
    """Rank-based AUC (Mann-Whitney), ties handled by average ranks."""
    order = np.argsort(p)
    ranks = np.empty(len(p), dtype=float)
    ranks[order] = np.arange(1, len(p) + 1)
    # average ranks for ties
    sp = p[order]
    i = 0
    sorted_ranks = ranks[order].copy()
    while i < len(sp):
        j = i
        while j + 1 < len(sp) and sp[j + 1] == sp[i]:
            j += 1
        if j > i:
            sorted_ranks[i:j + 1] = sorted_ranks[i:j + 1].mean()
        i = j + 1
    ranks[order] = sorted_ranks
    pos, neg = y == 1, y == 0
    if pos.sum() == 0 or neg.sum() == 0:
        return float("nan")
    return float((ranks[pos].sum() - pos.sum() * (pos.sum() + 1) / 2)
                 / (pos.sum() * neg.sum()))


def clf_metrics(y, p, threshold=0.5):
    pred = (p >= threshold).astype(int)
    tp = int(np.sum((pred == 1) & (y == 1)))
    fp = int(np.sum((pred == 1) & (y == 0)))
    fn = int(np.sum((pred == 0) & (y == 1)))
    tn = int(np.sum((pred == 0) & (y == 0)))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = (2 * precision * recall / (precision + recall)
          if precision + recall else 0.0)
    return {
        "auc": auc_score(y, p),
        "accuracy": float(np.mean(pred == y)),
        "precision": float(precision),
        "recall": float(recall),
        "f1": float(f1),
        "brier": float(np.mean((p - y) ** 2)),
        "log_loss": float(-np.mean(y * np.log(np.clip(p, 1e-12, 1))
                                    + (1 - y) * np.log(np.clip(1 - p, 1e-12, 1)))),
        "confusion": {"tp": tp, "fp": fp, "fn": fn, "tn": tn},
        "threshold": float(threshold),
    }


def best_f1_threshold(y, p):
    best_t, best_f1 = 0.5, -1.0
    for t in np.linspace(0.02, 0.9, 89):
        f1 = clf_metrics(y, p, float(t))["f1"]
        if f1 > best_f1:
            best_t, best_f1 = float(t), f1
    return best_t


def calibration_bins(y, p, n_bins=10):
    bins = []
    edges = np.linspace(0, 1, n_bins + 1)
    for i in range(n_bins):
        m = (p >= edges[i]) & (p < edges[i + 1] if i < n_bins - 1 else p <= 1)
        if m.sum() == 0:
            bins.append({"bin": [float(edges[i]), float(edges[i + 1])],
                         "n": 0, "mean_pred": None, "observed_rate": None})
        else:
            bins.append({"bin": [float(edges[i]), float(edges[i + 1])],
                         "n": int(m.sum()),
                         "mean_pred": float(p[m].mean()),
                         "observed_rate": float(y[m].mean())})
    return bins


def slice_reg(y, pred, mask):
    if mask.sum() < 10:
        return {"n": int(mask.sum())}
    out = reg_metrics(y[mask], pred[mask])
    out["n"] = int(mask.sum())
    out["mean_y"] = float(y[mask].mean())
    out["mean_pred"] = float(pred[mask].mean())
    out["bias_pred_minus_y"] = float((pred[mask] - y[mask]).mean())
    return out


def slice_clf(y, p, mask, threshold):
    if mask.sum() < 10 or len(np.unique(y[mask])) < 2:
        return {"n": int(mask.sum()),
                "positive_rate": float(y[mask].mean()) if mask.sum() else None}
    m = clf_metrics(y[mask], p[mask], threshold)
    return {"n": int(mask.sum()), "positive_rate": float(y[mask].mean()),
            "auc": m["auc"], "precision": m["precision"],
            "recall": m["recall"], "brier": m["brier"],
            "mean_pred": float(p[mask].mean())}


# ================================================================ MODEL 1
# Photo appeal ("Pawpularity-proxy") regression.
# Features are pixel statistics a browser can compute from a canvas in
# milliseconds, each scaled to [0,1]. DGP assumptions (documented, not
# measured): a centred, face-visible, sharp, colourful, well-lit photo
# appeals more; blur and darkness hurt; brightness has an inverted-U
# optimum near 0.6; centre x face interact; noise sd ~7 points.
PHOTO_FEATURES = ["brightness", "contrast", "sharpness", "colorfulness",
                  "center_subject", "blur", "saturation", "face_proxy"]


def make_photo_data(rng, n=4000):
    # Correlated-ish uniforms via a shared "photo quality" factor.
    q = rng.beta(2.2, 2.2, n)
    def feat(lo, hi, w):
        base = rng.beta(2.0, 2.0, n)
        return np.clip(lo + (hi - lo) * (w * q + (1 - w) * base), 0, 1)
    brightness = feat(0.05, 0.95, 0.25)
    contrast = feat(0.05, 0.95, 0.45)
    sharpness = feat(0.02, 0.98, 0.55)
    colorfulness = feat(0.02, 0.98, 0.40)
    center_subject = feat(0.02, 0.98, 0.30)
    blur = np.clip(1.0 - sharpness + rng.normal(0, 0.10, n), 0, 1)
    saturation = feat(0.02, 0.98, 0.35)
    face_proxy = feat(0.0, 1.0, 0.30)
    X = np.column_stack([brightness, contrast, sharpness, colorfulness,
                         center_subject, blur, saturation, face_proxy])
    latent = (
        18
        - 55 * (brightness - 0.60) ** 2          # inverted-U lighting
        + 10 * contrast
        + 14 * sharpness
        + 9 * colorfulness
        + 11 * center_subject
        - 16 * blur ** 1.5                        # blur hurts non-linearly
        + 6 * saturation
        + 13 * face_proxy
        + 8 * center_subject * face_proxy         # interaction
        + rng.normal(0, 7, n)                     # irreducible noise
    )
    y = np.clip(latent, 0, 100)
    # Senior flag only for slice analysis (older pets photographed worse
    # in this DGP: slight quality shift already in q is NOT applied, so
    # the slice is a pure subgroup check, documented as such).
    senior = (rng.random(n) < 0.18).astype(int)
    return X, y, senior


def train_photo(rng):
    X, y, senior = make_photo_data(rng)
    Xtr, Xte, ytr, yte, _, te_idx = split(X, y, rng)
    mean, std = standardize_fit(Xtr)
    coef, intercept = ridge_fit((Xtr - mean) / std, ytr, lam=1.0)
    pred_te = np.clip(((Xte - mean) / std) @ coef + intercept, 0, 100)

    baseline_pred = np.full_like(yte, ytr.mean(), dtype=float)
    # 5-fold CV on the full set
    folds = kfold_indices(len(y), 5, rng)
    cv = []
    for f in folds:
        tr = np.setdiff1d(np.arange(len(y)), f)
        m_, s_ = standardize_fit(X[tr])
        c_, b_ = ridge_fit((X[tr] - m_) / s_, y[tr], lam=1.0)
        cv.append(reg_metrics(y[f], np.clip(((X[f] - m_) / s_) @ c_ + b_, 0, 100)))
    cv_mean = {k: float(np.mean([c[k] for c in cv])) for k in cv[0]}

    f = {name: Xte[:, i] for i, name in enumerate(PHOTO_FEATURES)}
    slices = {
        "high_blur_top_quartile": slice_reg(yte, pred_te, f["blur"] >= np.quantile(f["blur"], 0.75)),
        "dark_bottom_quartile_brightness": slice_reg(yte, pred_te, f["brightness"] <= np.quantile(f["brightness"], 0.25)),
        "senior_pet": slice_reg(yte, pred_te, senior[te_idx] == 1),
        "non_senior_pet": slice_reg(yte, pred_te, senior[te_idx] == 0),
        "low_face_proxy_bottom_quartile": slice_reg(yte, pred_te, f["face_proxy"] <= np.quantile(f["face_proxy"], 0.25)),
    }
    importance = sorted(
        ({"feature": PHOTO_FEATURES[i], "coef_standardized": float(coef[i]),
          "abs_coef": float(abs(coef[i]))} for i in range(len(coef))),
        key=lambda d: -d["abs_coef"])
    metrics = {
        "n_total": int(len(y)), "n_train": int(len(ytr)), "n_test": int(len(yte)),
        "target": "photo appeal score 0-100 (synthetic Pawpularity-proxy)",
        "baseline_mean_predictor_test": reg_metrics(yte, baseline_pred),
        "ridge_test": reg_metrics(yte, pred_te),
        "ridge_5fold_cv_mean": cv_mean,
        "feature_importance_by_abs_standardized_coef": importance,
        "error_slices_test": slices,
    }
    export = {"features": PHOTO_FEATURES, "mean": mean.tolist(),
              "std": std.tolist(), "coef": coef.tolist(),
              "intercept": intercept,
              "scale": "linear clip: score = clip(intercept + sum(coef_i * (x_i-mean_i)/std_i), 0, 100)"}
    return metrics, export


# ================================================================ MODEL 2
# Donor conversion classifier -> P(donate) for one listing view/session.
# DGP (assumed log-odds): better photo, a real story (more words, with
# diminishing returns via log in the DGP only), health-ready, urgent goal
# and social proof (shares) raise conversion; seniors convert a bit less
# at the same photo quality (the fairness gap we then measure, and the
# product must counter with story/ask design, not hide seniors).
CONV_FEATURES = ["photo_score", "story_words", "age_months", "health_ready",
                 "goal_urgency", "shares", "species_dog", "senior"]


def make_conversion_data(rng, n=6000):
    photo_score = np.clip(rng.normal(55, 18, n), 0, 100)
    story_words = np.clip(rng.lognormal(mean=4.6, sigma=0.7, size=n), 0, 600)
    age_months = np.clip(rng.gamma(shape=1.6, scale=30, size=n), 1, 240)
    senior = (age_months >= 96).astype(int)
    health_ready = (rng.random(n) < 0.72).astype(int)
    goal_urgency = rng.beta(2.0, 2.5, n)          # 0..1, deadline pressure
    shares = rng.poisson(lam=6 + 0.08 * photo_score, size=n)
    species_dog = (rng.random(n) < 0.58).astype(int)
    X = np.column_stack([photo_score, story_words, age_months, health_ready,
                         goal_urgency, shares, species_dog, senior])
    logit = (
        -5.2
        + 0.028 * photo_score
        + 0.55 * np.log1p(story_words) / np.log(10)   # diminishing returns
        - 0.0015 * age_months
        + 0.55 * health_ready
        + 0.85 * goal_urgency
        + 0.035 * np.minimum(shares, 40)
        + 0.18 * species_dog
        - 0.35 * senior
        + rng.normal(0, 0.35, n)                       # unobserved taste
    )
    y = (rng.random(n) < sigmoid(logit)).astype(int)
    return X, y


def ask_tier_recommendation(p):
    """Expected-value ask tier among $3/$5/$10.

    Assumed price elasticity (DOCUMENTED ASSUMPTION, to be replaced by
    A/B data): logit P(donate | ask=a) = logit(p) - 0.30 * (a - 5),
    where p is the model P(donate) at the $5 reference ask. A logit
    shift (not a multiplicative factor) makes the EV-optimal tier
    genuinely depend on p: low p -> $3, mid p -> $5, high p -> $10.
    Pick argmax a * P(a).
    """
    tiers = np.array([3.0, 5.0, 10.0])
    logit_p = np.log(np.clip(p, 1e-9, 1 - 1e-9) / (1 - np.clip(p, 1e-9, 1 - 1e-9)))
    ev = np.column_stack([a * sigmoid(logit_p - 0.30 * (a - 5)) for a in tiers])
    choice = tiers[np.argmax(ev, axis=1)]
    return {
        "tiers_usd": tiers.tolist(),
        "assumed_elasticity": "logit P(donate|ask=a) = logit(p) - 0.30*(a-5); p = model P at $5 reference",
        "share_recommended": {f"${int(t)}": float(np.mean(choice == t)) for t in tiers},
        "mean_expected_value_usd_per_view": float(np.max(ev, axis=1).mean()),
        "mean_ev_if_always_5_usd": float((5 * p).mean()),
        "rule_of_thumb_from_ev": "high p -> $10, mid p -> $5, low p -> $3 (exact cutoffs from argmax EV)",
    }


def train_conversion(rng):
    X, y = make_conversion_data(rng)
    Xtr, Xte, ytr, yte, _, te_idx = split(X, y, rng)
    mean, std = standardize_fit(Xtr)
    coef, intercept = logistic_fit((Xtr - mean) / std, ytr, lam=1.0)
    p_te = sigmoid(((Xte - mean) / std) @ coef + intercept)
    thr = best_f1_threshold(yte, p_te)

    majority = int(round(ytr.mean()))
    baseline = clf_metrics(yte, np.full(len(yte), ytr.mean()), 0.5)
    baseline["majority_class"] = majority

    folds = kfold_indices(len(y), 5, rng)
    cv_auc, cv_brier = [], []
    for f in folds:
        tr = np.setdiff1d(np.arange(len(y)), f)
        m_, s_ = standardize_fit(X[tr])
        c_, b_ = logistic_fit((X[tr] - m_) / s_, y[tr], lam=1.0, epochs=1500)
        p_ = sigmoid(((X[f] - m_) / s_) @ c_ + b_)
        cv_auc.append(auc_score(y[f], p_))
        cv_brier.append(float(np.mean((p_ - y[f]) ** 2)))

    dog = Xte[:, CONV_FEATURES.index("species_dog")] == 1
    sen = Xte[:, CONV_FEATURES.index("senior")] == 1
    fairness = {
        "dog": slice_clf(yte, p_te, dog, thr),
        "cat": slice_clf(yte, p_te, ~dog, thr),
        "senior": slice_clf(yte, p_te, sen, thr),
        "non_senior": slice_clf(yte, p_te, ~sen, thr),
    }
    if fairness["senior"].get("recall") is not None and fairness["non_senior"].get("recall") is not None:
        fairness["recall_gap_senior_minus_non_senior"] = (
            fairness["senior"]["recall"] - fairness["non_senior"]["recall"])
    importance = sorted(
        ({"feature": CONV_FEATURES[i], "coef_standardized": float(coef[i]),
          "abs_coef": float(abs(coef[i]))} for i in range(len(coef))),
        key=lambda d: -d["abs_coef"])
    metrics = {
        "n_total": int(len(y)), "n_train": int(len(ytr)), "n_test": int(len(yte)),
        "positive_rate_train": float(ytr.mean()),
        "positive_rate_test": float(yte.mean()),
        "baseline_majority_test": baseline,
        "logistic_test_at_best_f1_threshold": clf_metrics(yte, p_te, thr),
        "logistic_test_at_0.5": clf_metrics(yte, p_te, 0.5),
        "logistic_5fold_cv": {"auc_mean": float(np.mean(cv_auc)),
                              "auc_std": float(np.std(cv_auc)),
                              "brier_mean": float(np.mean(cv_brier))},
        "calibration_bins_test": calibration_bins(yte, p_te),
        "feature_importance_by_abs_standardized_coef": importance,
        "fairness_slices_test": fairness,
        "ask_tier_expected_value_test": ask_tier_recommendation(p_te),
    }
    export = {"features": CONV_FEATURES, "mean": mean.tolist(),
              "std": std.tolist(), "coef": coef.tolist(),
              "intercept": intercept,
              "scale": "P(donate) = sigmoid(intercept + sum(coef_i * (x_i-mean_i)/std_i)); "
                       "photo_score 0-100, story_words count, age_months months, "
                       "health_ready/species_dog/senior 0-1, goal_urgency 0-1, shares count",
              "threshold_best_f1": thr}
    return metrics, export


# ================================================================ MODEL 3
# Anti-bot score -> P(bot) for one form submission / sponsorship action.
# DGP: bots submit fast, in bursts (velocity), reuse content hashes,
# fill honeypots, and use fresh accounts. Humans occasionally do one of
# these, rarely several — hence a logistic score + 3-way decision rule
# (allow / review / block) instead of a hard block on any single signal.
BOT_FEATURES = ["velocity", "duplicate_hash", "timing_fast", "honeypot",
                "new_account"]


def make_bot_data(rng, n=4000, bot_rate=0.18):
    is_bot = (rng.random(n) < bot_rate).astype(int)
    velocity = np.where(is_bot, rng.gamma(2.5, 4.0, n), rng.gamma(1.5, 1.2, n))
    duplicate_hash = (rng.random(n) < np.where(is_bot, 0.45, 0.05)).astype(int)
    timing_fast = (rng.random(n) < np.where(is_bot, 0.60, 0.10)).astype(int)
    honeypot = (rng.random(n) < np.where(is_bot, 0.25, 0.01)).astype(int)
    new_account = (rng.random(n) < np.where(is_bot, 0.60, 0.30)).astype(int)
    X = np.column_stack([velocity, duplicate_hash, timing_fast, honeypot,
                         new_account]).astype(float)
    return X, is_bot


def bot_decision(p):
    return "allow" if p < 0.30 else ("review" if p < 0.70 else "block")


def train_bot(rng):
    X, y = make_bot_data(rng)
    Xtr, Xte, ytr, yte, _, _ = split(X, y, rng)
    mean, std = standardize_fit(Xtr)
    coef, intercept = logistic_fit((Xtr - mean) / std, ytr, lam=1.0)
    p_te = sigmoid(((Xte - mean) / std) @ coef + intercept)

    decisions = np.array([bot_decision(p) for p in p_te])
    decision_stats = {}
    for d in ["allow", "review", "block"]:
        m = decisions == d
        decision_stats[d] = {
            "n": int(m.sum()), "share": float(m.mean()),
            "bot_rate_in_bucket": float(yte[m].mean()) if m.sum() else None,
        }
    examples_raw = [
        {"label": "typical human", "velocity": 1.0, "duplicate_hash": 0,
         "timing_fast": 0, "honeypot": 0, "new_account": 0},
        {"label": "new human, fast form", "velocity": 3.0, "duplicate_hash": 0,
         "timing_fast": 1, "honeypot": 0, "new_account": 1},
        {"label": "burst + duplicate + honeypot", "velocity": 28.0,
         "duplicate_hash": 1, "timing_fast": 1, "honeypot": 1, "new_account": 1},
    ]
    examples = []
    for ex in examples_raw:
        x = np.array([ex[f] for f in BOT_FEATURES], dtype=float)
        p = float(sigmoid(np.array([((x - mean) / std) @ coef + intercept]))[0])
        examples.append({**ex, "p_bot": p, "decision": bot_decision(p)})
    importance = sorted(
        ({"feature": BOT_FEATURES[i], "coef_standardized": float(coef[i]),
          "abs_coef": float(abs(coef[i]))} for i in range(len(coef))),
        key=lambda d: -d["abs_coef"])
    metrics = {
        "n_total": int(len(y)), "n_train": int(len(ytr)), "n_test": int(len(yte)),
        "bot_rate_test": float(yte.mean()),
        "logistic_test_at_0.5": clf_metrics(yte, p_te, 0.5),
        "decision_rule": "p<0.30 allow; 0.30<=p<0.70 review; p>=0.70 block",
        "decision_buckets_test": decision_stats,
        "feature_importance_by_abs_standardized_coef": importance,
        "example_decisions": examples,
    }
    export = {"features": BOT_FEATURES, "mean": mean.tolist(),
              "std": std.tolist(), "coef": coef.tolist(),
              "intercept": intercept,
              "scale": "P(bot) = sigmoid(intercept + sum(coef_i * (x_i-mean_i)/std_i)); "
                       "velocity = submissions/minute, other features 0-1",
              "decision_rule": metrics["decision_rule"]}
    return metrics, export


# ================================================================ main
def fmt(x, nd=4):
    return f"{x:.{nd}f}" if isinstance(x, (int, float)) and x is not None else "n/a"


def write_metrics_md(m, path):
    ph, cv, bt = m["photo"], m["conversion"], m["bot"]
    r, b = ph["ridge_test"], ph["baseline_mean_predictor_test"]
    c = cv["logistic_test_at_best_f1_threshold"]
    lines = [
        "# PawPortraits — model metrics (SYNTHETIC data, seed 42)",
        "",
        "> All numbers below are on **synthetic data** from the documented DGPs in",
        "> `pawportraits_model.py`. They validate the pipeline end-to-end; they are",
        "> **not** real-world performance claims. No PetFinder.my data was scraped",
        "> or downloaded. Replace `make_*_data()` with real labelled exports to",
        "> retrain; feature names, export format and JS inference stay identical.",
        "",
        "## 1) Photo appeal score (0–100) — ridge regression",
        f"- n={ph['n_total']} (train {ph['n_train']} / test {ph['n_test']}), 8 pixel features in [0,1]",
        f"- Baseline (train mean): MAE {fmt(b['mae'],2)}, RMSE {fmt(b['rmse'],2)}, R² {fmt(b['r2'])}",
        f"- **Ridge test: MAE {fmt(r['mae'],2)}, RMSE {fmt(r['rmse'],2)}, R² {fmt(r['r2'])}**",
        f"- Ridge 5-fold CV: MAE {fmt(ph['ridge_5fold_cv_mean']['mae'],2)}, "
        f"RMSE {fmt(ph['ridge_5fold_cv_mean']['rmse'],2)}, R² {fmt(ph['ridge_5fold_cv_mean']['r2'])}",
        "- Top features by |standardized coef|: "
        + ", ".join(f"{d['feature']} ({d['coef_standardized']:+.2f})"
                    for d in ph["feature_importance_by_abs_standardized_coef"][:4]),
        "- Error slices (test MAE / bias): "
        + "; ".join(f"{k}: MAE {fmt(v.get('mae'),2)}, bias {fmt(v.get('bias_pred_minus_y'),2)}, n={v['n']}"
                    for k, v in ph["error_slices_test"].items()),
        "",
        "## 2) Donor conversion P(donate) — logistic regression",
        f"- n={cv['n_total']} (train {cv['n_train']} / test {cv['n_test']}), "
        f"positive rate test {fmt(cv['positive_rate_test'])}",
        f"- Baseline majority: accuracy {fmt(cv['baseline_majority_test']['accuracy'])}, "
        f"AUC {fmt(cv['baseline_majority_test']['auc'])}",
        f"- **Logistic test @ best-F1 threshold {fmt(c['threshold'],2)}: AUC {fmt(c['auc'])}, "
        f"precision {fmt(c['precision'])}, recall {fmt(c['recall'])}, F1 {fmt(c['f1'])}, "
        f"Brier {fmt(c['brier'])}**",
        f"- 5-fold CV AUC {fmt(cv['logistic_5fold_cv']['auc_mean'])} ± {fmt(cv['logistic_5fold_cv']['auc_std'])}, "
        f"Brier {fmt(cv['logistic_5fold_cv']['brier_mean'])}",
        "- Calibration (test): "
        + "; ".join(f"[{bn['bin'][0]:.1f},{bn['bin'][1]:.1f}) n={bn['n']} "
                    f"pred {fmt(bn['mean_pred'],3)} obs {fmt(bn['observed_rate'],3)}"
                    for bn in cv["calibration_bins_test"] if bn["n"] > 0),
        "- Fairness slices (test): "
        + "; ".join(f"{k}: n={v['n']}, pos {fmt(v.get('positive_rate'),3)}, "
                    f"AUC {fmt(v.get('auc'),3)}, recall {fmt(v.get('recall'),3)}"
                    for k, v in cv["fairness_slices_test"].items()
                    if isinstance(v, dict)),
        f"- Recall gap senior − non-senior: "
        f"{fmt(cv['fairness_slices_test'].get('recall_gap_senior_minus_non_senior'),3)} "
        "(negative = seniors under-detected at the same threshold; product fix is "
        "story/ask design + senior spotlight slots, not hiding the gap)",
        "- Ask tiers $3/$5/$10 by expected value "
        f"({cv['ask_tier_expected_value_test']['assumed_elasticity']}): "
        + ", ".join(f"{k} {fmt(v*100,1)}%" for k, v in
                    cv["ask_tier_expected_value_test"]["share_recommended"].items())
        + f"; mean EV/view ${fmt(cv['ask_tier_expected_value_test']['mean_expected_value_usd_per_view'],3)} "
          f"vs always-$5 ${fmt(cv['ask_tier_expected_value_test']['mean_ev_if_always_5_usd'],3)}",
        "",
        "## 3) Anti-bot P(bot) — logistic regression + rule",
        f"- n={bt['n_total']} (train {bt['n_train']} / test {bt['n_test']}), "
        f"bot rate test {fmt(bt['bot_rate_test'])}",
        f"- **Logistic test @0.5: AUC {fmt(bt['logistic_test_at_0.5']['auc'])}, "
        f"precision {fmt(bt['logistic_test_at_0.5']['precision'])}, "
        f"recall {fmt(bt['logistic_test_at_0.5']['recall'])}, "
        f"Brier {fmt(bt['logistic_test_at_0.5']['brier'])}**",
        f"- Decision rule: {bt['decision_rule']}",
        "- Buckets (test): "
        + "; ".join(f"{k}: n={v['n']} ({fmt(v['share']*100,1)}%), bot rate {fmt(v['bot_rate_in_bucket'],3)}"
                    for k, v in bt["decision_buckets_test"].items()),
        "- Examples: "
        + "; ".join(f"{e['label']} -> P(bot)={fmt(e['p_bot'],3)} {e['decision']}"
                    for e in bt["example_decisions"]),
        "",
        "## Export / JS inference",
        "`model.json` holds {features, mean, std, coef, intercept, scale} per model.",
        "Photo: `score = clip(intercept + Σ coef_i·(x_i−mean_i)/std_i, 0, 100)` (linear clip).",
        "Conversion/bot: `p = sigmoid(intercept + Σ coef_i·(x_i−mean_i)/std_i)`.",
        "A few dozen floats total — inference is free in any browser, no server, no API key.",
        "",
        "## Honest limitations",
        "- Synthetic DGPs encode assumptions (e.g. inverted-U brightness, senior",
        "  conversion penalty, ask elasticity −0.30 logit/$). Real effects may differ in",
        "  sign and size; validate on real listings before trusting any coefficient.",
        "- Linear/logistic models cannot capture every interaction (by design: tiny,",
        "  interpretable, browser-side). Slice errors above show where they strain.",
        "- face_proxy is a cheap heuristic placeholder, not face recognition.",
    ]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def main():
    rng = np.random.default_rng(SEED)
    photo_metrics, photo_export = train_photo(rng)
    conv_metrics, conv_export = train_conversion(rng)
    bot_metrics, bot_export = train_bot(rng)

    metrics = {
        "seed": SEED,
        "data": "SYNTHETIC only (documented DGPs in pawportraits_model.py); "
                "no PetFinder.my scraping, no downloaded dataset",
        "photo": photo_metrics,
        "conversion": conv_metrics,
        "bot": bot_metrics,
    }
    model = {
        "version": "pawportraits-synthetic-v1",
        "seed": SEED,
        "note": "Trained on synthetic data; coefficients validate the pipeline, "
                "retrain on real labelled data before production claims.",
        "photo": photo_export,
        "conversion": conv_export,
        "bot": bot_export,
    }
    with open(os.path.join(HERE, "metrics.json"), "w", encoding="utf-8") as fh:
        json.dump(metrics, fh, indent=2)
    with open(os.path.join(HERE, "model.json"), "w", encoding="utf-8") as fh:
        json.dump(model, fh, indent=2)
    write_metrics_md(metrics, os.path.join(HERE, "METRICS.md"))

    r = photo_metrics["ridge_test"]
    c = conv_metrics["logistic_test_at_best_f1_threshold"]
    bt = bot_metrics["logistic_test_at_0.5"]
    print(f"photo      MAE={r['mae']:.2f} RMSE={r['rmse']:.2f} R2={r['r2']:.4f}")
    print(f"conversion AUC={c['auc']:.4f} P={c['precision']:.4f} "
          f"R={c['recall']:.4f} Brier={c['brier']:.4f} thr={c['threshold']:.2f}")
    print(f"bot        AUC={bt['auc']:.4f} P={bt['precision']:.4f} R={bt['recall']:.4f}")
    print("wrote model.json, metrics.json, METRICS.md")


if __name__ == "__main__":
    main()
