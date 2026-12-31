# PawPortraits — Story-to-Sponsor (demo)

A single-file, mobile-first static demo for the Kaggle **PetFinder.my — AI Fur Good**
challenge. It turns a shelter pet photo into a scored, sponsor-ready portrait card
and a story with a data-backed sponsorship ask — entirely in the visitor's browser.

**Open it:** just open `index.html` in any modern browser. No build step, no server,
no dependencies, no external CDN, no external photos. Pet illustrations are original
SVG art drawn in code; all shelter pets and payments in the demo are synthetic /
simulated and labelled as such.

## What's inside

1. **Photo score** — upload (file picker or drag-and-drop) or use the generated
   example. Real pixel features are computed on a canvas: brightness, contrast,
   sharpness (Laplacian variance), colourfulness (Hasler–Süsstrunk), saturation,
   centre-subject gradient energy, and a blur proxy. An embedded logistic model
   (coefficients documented at the top of the `<script>`) produces a 0–100 PawScore
   plus fix-it tips targeted at the weakest features. Dark/blurry photos still get
   a score and specific tips; non-image files are rejected with a clear message.
2. **Premium portrait** — warm / vivid / mono canvas filters, a 900×1200 sponsor
   card with pet name + story + PawScore badge, PNG download. The $3 unlock is a
   clearly labelled **simulated** checkout.
3. **Story-to-Sponsor** — six synthetic shelter pets (SVG profiles, age, need,
   goal). A short-story form feeds an embedded logistic conversion model that
   predicts P(donate) for $3 / $5 / $10 monthly asks and recommends the ask with
   the highest expected value. Simulated checkout raises the goal progress and
   issues a receipt. **No real payment is ever taken.**
4. **Community** — Web Share API with copy-link fallback; "Boost" voting with real
   client-side anti-bot checks: hidden honeypot field, <800 ms timing flag,
   duplicate-vote hash in `localStorage`, and a per-minute velocity limit. The UI
   shows the allow / review / block decision and the bot score behind it.
5. **Cost panel** — interactive calculator: static hosting $0, browser inference
   $0, amortised domain only, for a total of roughly **$0–$0.50 per 1,000 users**,
   versus sponsorship funds under conversion scenarios.

Accessibility: semantic landmarks, labels on every control, `aria-live` result
regions, visible focus rings, progressbar roles, `prefers-reduced-motion` support,
and colour contrast chosen for the cream/teal palette.

## Deploy for free (static)

The demo is one static file, so any static host works and costs $0 at demo scale.

### GitHub Pages
1. Put `index.html` (and this README) in a public GitHub repository, e.g. at the
   repo root or in a `docs/` folder.
2. Repo → **Settings → Pages** → Source: *Deploy from a branch* → pick the branch
   and folder → **Save**.
3. Your demo appears at `https://<username>.github.io/<repo>/` within a minute or two.
   Cost: **$0** (public repos; 100 GB/month soft bandwidth limit is far above demo traffic).

### Cloudflare Pages
1. Cloudflare dashboard → **Workers & Pages → Create → Pages → Upload assets**
   (or connect the GitHub repo for auto-deploys on push).
2. Drag in the `demo/` folder (or just `index.html`), name the project, deploy.
3. Your demo appears at `https://<project>.pages.dev/`.
   Cost: **$0** on the free plan (unlimited bandwidth for static assets).

### Cost summary
| Item | Cost |
|---|---|
| Static hosting (GitHub / Cloudflare Pages) | $0 |
| Photo scoring + conversion inference (visitor's browser) | $0 |
| Database / backend | none needed — $0 |
| Custom domain (optional) | ~$10–15/year |
| **Total per 1,000 users** | **~$0–0.50** (domain amortisation only) |

If real donations are added later, budget payment-processor fees separately
(typically ~2.9% + $0.30 per transaction) and re-verify votes server-side —
client-side anti-bot checks raise the cost of abuse but do not replace a server.

## Notes for the coordinator

- Logistic coefficients for both models are documented in a comment block at the
  top of the `<script>` in `index.html`; sync them with `notebook/model.json` if
  the trained model differs.
- The PawScore computed in section 1 feeds the conversion model in section 3, so
  the demo tells one continuous story: better photo → better story → better ask.
- No data leaves the browser: uploaded photos are analysed locally and never uploaded.
