#!/usr/bin/env python3
"""Build PawPortraits demo video (<=3:00) from slides + Piper TTS narration."""
import os, subprocess, textwrap, wave, contextlib
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.expanduser("~/workspace/hackathons/petfinder-ai-fur-good")
OUT = os.path.join(ROOT, "video")
SLIDES = os.path.join(OUT, "slides"); AUDIO = os.path.join(OUT, "audio")
os.makedirs(SLIDES, exist_ok=True); os.makedirs(AUDIO, exist_ok=True)
W, H = 1920, 1080
BG = (251, 243, 228); INK = (18, 52, 48); TEAL = (13, 122, 110)
CORAL = (242, 101, 74); GOLD = (244, 196, 48); CARD = (255, 252, 245)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEMO_URL = "tenguu0.github.io/pawportraits-ai-fur-good"

def font(size, bold=True):
    return ImageFont.truetype(FONT if bold else FONT_R, size)

def wrap(draw, text, f, maxw):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for wd in words:
            t = (cur + " " + wd).strip()
            if draw.textlength(t, font=f) <= maxw: cur = t
            else: lines.append(cur); cur = wd
        lines.append(cur)
    return lines

def paste_cover(img, path, box):
    x0, y0, x1, y1 = box; tw, th = x1 - x0, y1 - y0
    src = Image.open(path).convert("RGB")
    scale = max(tw / src.width, th / src.height)
    src = src.resize((int(src.width * scale), int(src.height * scale)))
    left = src.width - tw; top = max(0, (src.height - th) // 4)
    img.paste(src.crop((left, top, left + tw, top + th)), (x0, y0))

SLIDE_DEFS = [
    dict(kicker="PAWPORTRAITS — STORY-TO-SPONSOR",
         title="A better photo.\nA truer story.\nA sponsor sooner.",
         bullets=["Shelter photos scored by ML in your browser",
                  "Premium portrait cards from $3 (simulated)",
                  "Recurring sponsorship asks: $3 / $5 / $10",
                  "Almost zero running cost"],
         image="preview/cover.png",
         narr="This photo gets ignored. This one gets a monthly sponsor. PawPortraits turns shelter photos into recurring support, for almost zero running cost."),
    dict(kicker="THE PROBLEM",
         title="Bad photo =\nno attention =\nno sponsor",
         bullets=["Shelters need steady support for animals who wait longest",
                  "Dark, blurry photos get scrolled past",
                  "Staff rarely learn exactly what to fix",
                  "One-size-fits-all donation asks leave money behind"],
         image=None,
         narr="Shelters do not just need adopters. They need steady support for the animals who wait longest. But a dark, blurry photo gets scrolled past, and staff rarely learn what to fix."),
    dict(kicker="STEP 1 — PHOTO SCORE",
         title="Upload a photo.\nGet a score\nand fix-it tips.",
         bullets=["8 real pixel features computed on a canvas",
                  "Brightness, sharpness, colour, centre-subject energy",
                  "Ridge model gives a 0–100 PawScore",
                  "Tips target the weakest features first",
                  "Your photo never leaves the device"],
         image="preview/demo-desktop.png",
         narr="Upload a photo, and our browser-side machine learning model scores its quality instantly. No server, no waiting, no inference bill. And it tells you exactly what to fix: more light, move closer, centre the face."),
    dict(kicker="STEP 2 — PREMIUM PORTRAIT",
         title="Turn the photo\ninto a story card",
         bullets=["Shareable sponsor portrait card",
                  "$3 digital premium (simulated / sandbox)",
                  "The animal stops being a listing",
                  "…and starts being a story"],
         image="preview/cover.png",
         narr="Fix the photo, watch the score rise, and turn it into a shareable portrait card, our three-dollar digital premium. The animal stops being a listing, and starts being a story."),
    dict(kicker="STEP 3 — RECOMMENDED ASK",
         title="The right ask:\n$3, $5 or $10\na month",
         bullets=["Second model recommends by expected value",
                  "Uses engagement signals, not one number for everyone",
                  "A $3 sponsor who stays beats a visitor who leaves",
                  "Payment here is sandbox-simulated"],
         image=None,
         narr="Then a second model recommends the monthly ask: three, five, or ten dollars, based on engagement signals. A three-dollar sponsor who stays beats a visitor who leaves. Payment here is sandbox simulated."),
    dict(kicker="STEP 4 — COMMUNITY",
         title="Share. Vote.\nCome back.",
         bullets=["Supporters share cards and vote for favourites",
                  "Votes verified, rate-limited, deduplicated",
                  "Anti-bot model: AUC 0.986 (synthetic)",
                  "Bots do not get to pick the winner"],
         image=None,
         narr="Supporters share cards and vote for favourite portraits, so visitors come back. Votes are verified, rate limited, and deduplicated. Bots do not get to pick the winner."),
    dict(kicker="HONEST ML — PUBLIC NOTEBOOK",
         title="Reproducible.\nLabelled synthetic.\nNo scraping.",
         bullets=["Photo model: MAE 5.79, R² 0.643 vs baseline MAE 9.96",
                  "Donation-ask model: AUC 0.648 (synthetic)",
                  "Anti-bot model: AUC 0.986 (synthetic)",
                  "No live PetFinder.my data scraped or queried",
                  "We do not invent real conversion data"],
         image=None,
         narr="Everything is reproducible in our public notebook: baseline versus model, held-out validation, and a clearly labelled synthetic dataset for the donation ask logic, because we will not invent real conversion data."),
    dict(kicker="BUDGET DEPLOYMENT",
         title="$0–$0.50 per\n1,000 users",
         bullets=["Inference runs in the browser: $0 per visitor",
                  "Static hosting, no server to keep awake",
                  "Even 1% conversion ≈ $38.75/month net (simulated)",
                  "5% conversion ≈ $193.76/month net (simulated)",
                  "Support far above running cost"],
         image=None,
         narr="Because inference runs in the browser and hosting is static, one thousand users cost between zero and fifty cents a month. Even at one percent conversion, simulated net support stays far above running cost. That is Budget Deployment."),
    dict(kicker="TRY IT LIVE",
         title="PawPortraits\nStory-to-Sponsor",
         bullets=[f"Live demo: {DEMO_URL}",
                  "Public code: github.com/Tenguu0/pawportraits-ai-fur-good",
                  "Public notebook reproduces every number",
                  "A better photo. A truer story. A sponsor sooner."],
         image="preview/cover.png",
         narr="PawPortraits: story to sponsor, at almost zero cost. Try the live demo, link on screen. A better photo, a truer story, a sponsor sooner."),
]

def render(i, d):
    img = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(img)
    dr.rectangle([0, 0, W, 18], fill=TEAL)
    text_w = 1020 if d["image"] else 1640
    dr.text((110, 78), d["kicker"], font=font(34), fill=CORAL)
    y = 140
    for line in d["title"].split("\n"):
        dr.text((110, y), line, font=font(92), fill=INK); y += 112
    y += 26
    for b in d["bullets"]:
        dr.ellipse([112, y + 16, 134, y + 38], fill=GOLD)
        for j, ln in enumerate(wrap(dr, b, font(40, False), text_w - 60)):
            dr.text((158, y), ln, font=font(40, False), fill=INK); y += 54
        y += 14
    if d["image"]:
        paste_cover(img, os.path.join(ROOT, d["image"]), (1220, 120, 1830, 800))
        dr = ImageDraw.Draw(img)
        dr.rounded_rectangle([1220, 120, 1830, 800], radius=36, outline=TEAL, width=6)
    # burned-in subtitle bar
    dr.rectangle([0, H - 150, W, H], fill=(12, 34, 32))
    lines = wrap(dr, d["narr"], font(36, False), W - 220)[:2]
    sy = H - 150 + (150 - len(lines) * 48) // 2
    for ln in lines:
        tw = dr.textlength(ln, font=font(36, False))
        dr.text(((W - tw) / 2, sy), ln, font=font(36, False), fill=(255, 255, 255)); sy += 48
    path = os.path.join(SLIDES, f"slide-{i:02d}.png"); img.save(path); return path

def tts(i, text):
    wav = os.path.join(AUDIO, f"narr-{i:02d}.wav")
    env = dict(os.environ, PYTHONPATH="/home/hatch/.local/lib/python3.12/site-packages")
    subprocess.run(["/home/hatch/.local/bin/piper", "--model",
                    os.path.expanduser("~/workspace/hackathons/rpg/voice-models/en_US-ljspeech-medium.onnx"),
                    "--output_file", wav], input=text.encode(), check=True, env=env,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with contextlib.closing(wave.open(wav)) as w:
        return wav, w.getnframes() / w.getframerate()

segments, total = [], 0.0
for i, d in enumerate(SLIDE_DEFS):
    slide = render(i, d); wav, dur = tts(i, d["narr"]); dur += 0.7; total += dur
    seg = os.path.join(OUT, f"seg-{i:02d}.mp4"); frames = int(dur * 30)
    subprocess.run(["ffmpeg", "-y", "-loop", "1", "-i", slide, "-i", wav,
                    "-filter_complex",
                    f"[0:v]scale=1920:1080,fps=30[v];"
                    f"[1:a]apad[a]",
                    "-map", "[v]", "-map", "[a]", "-t", f"{dur:.2f}",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-ar", "48000", seg],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    segments.append(seg); print(i, f"{dur:.1f}s")
print("TOTAL", round(total, 1), "s")
with open(os.path.join(OUT, "concat.txt"), "w") as f:
    for s in segments: f.write(f"file '{s}'\n")
final = os.path.join(OUT, "pawportraits-demo.mp4")
subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
                os.path.join(OUT, "concat.txt"), "-c", "copy", final],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("WROTE", final)
