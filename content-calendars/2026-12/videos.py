"""December 2026 Reels + Stories for @laurelksanti.

Each video = a background clip from the iCloud album (cropped, never stretched)
+ one static text overlay (text stays on screen the whole time, per PREFERENCES.md).
The overlay is an HTML page screenshotted to a transparent PNG, then composited
with ffmpeg. Output: renders/<id>.mp4 (gitignored).

Usage: python3 videos.py <clips_dir> [id ...]
"""
import os, subprocess, sys, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.abspath(os.path.join(HERE, "../.."))

CSS = """
@font-face { font-family: "OS"; src: url("../carousels-fonts/open-sans-latin-800-normal.woff2") format("woff2"); font-weight: 800; }
@font-face { font-family: "OS"; src: url("../carousels-fonts/open-sans-latin-700-normal.woff2") format("woff2"); font-weight: 700; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: transparent; }
body { position: relative; font-family: Inter, "Noto Color Emoji", sans-serif; }
.blk { position: absolute; left: 0; right: 0; padding: 0 60px; display: flex; flex-direction: column; align-items: center; text-align: center; }

/* style 1: white text, navy outline (native text reel) */
.outline { color: #fff; font-weight: 800; letter-spacing: -0.01em; -webkit-text-stroke: 9px #001f3f; paint-order: stroke fill; text-shadow: 0 4px 18px rgba(0,20,40,0.35); gap: 10px; }
.outline .h { font-size: 64px; line-height: 1.1; text-wrap: balance; }
.outline .s { font-size: 46px; line-height: 1.2; text-wrap: balance; }
.outline .li { font-size: 42px; line-height: 1.2; text-wrap: balance; }
.outline .c { font-size: 42px; line-height: 1.2; text-wrap: balance; }

/* style 2: brand boxes (navy on #ebe6e5, like the carousels) */
.box { font-family: "OS", "Noto Color Emoji", sans-serif; color: #001f3f; font-weight: 800; gap: 22px; }
.box p { line-height: 1.5; text-wrap: balance; }
.box span { background: #ebe6e5; padding: 3px 16px 7px; border-radius: 14px; -webkit-box-decoration-break: clone; box-decoration-break: clone; }
.box .h { font-size: 56px; }
.box .s { font-size: 44px; font-weight: 700; }
.box .s span { background: #001f3f; color: #f7f4f3; }

/* style 3: Instagram text-tool look (personal Stories) */
.note { gap: 18px; }
.note p { font-size: 42px; font-weight: 600; line-height: 1.52; color: #111; max-width: 940px; text-wrap: balance; }
.note p span { background: #fff; padding: 4px 14px; border-radius: 10px; -webkit-box-decoration-break: clone; box-decoration-break: clone; }
.note p.big { font-size: 54px; font-weight: 800; }
.note p span.kw { background: #001f3f; color: #fff; }

.scrim { position: absolute; inset: 0; }
"""

# scrims keep white text readable without covering her face
SCRIM_TOP = "linear-gradient(180deg, rgba(0,31,63,0.45) 0%, rgba(0,31,63,0) 30%)"
SCRIM_LIST = "linear-gradient(180deg, rgba(0,31,63,0.42) 0%, rgba(0,31,63,0) 26%, rgba(0,31,63,0) 54%, rgba(0,31,63,0.48) 62%, rgba(0,31,63,0.48) 90%, rgba(0,31,63,0) 97%)"
SCRIM_MID = "linear-gradient(180deg, rgba(0,31,63,0) 52%, rgba(0,31,63,0.42) 56%, rgba(0,31,63,0.42) 68%, rgba(0,31,63,0) 72%)"
SCRIM_TOPBOT = "linear-gradient(180deg, rgba(0,31,63,0.45) 0%, rgba(0,31,63,0) 30%, rgba(0,31,63,0) 66%, rgba(0,31,63,0.4) 76%, rgba(0,31,63,0.4) 90%, rgba(0,31,63,0) 98%)"


def ol(top, *lines):
    """outline block; lines are (cls, text)"""
    inner = "".join(f'<div class="{c}">{t}</div>' for c, t in lines)
    return f'<div class="blk outline" style="top:{top}px">{inner}</div>'


def bx(top, *lines):
    inner = "".join(f'<p class="{c}"><span>{t}</span></p>' for c, t in lines)
    return f'<div class="blk box" style="top:{top}px">{inner}</div>'


def nt(top, *lines):
    """note block; lines are (cls, text); text may contain <span class=kw> via [[KW]] marker"""
    out = []
    for c, t in lines:
        t = t.replace("[[", '</span><span class="kw">').replace("]]", "</span><span>")
        out.append(f'<p class="{c}"><span>{t}</span></p>')
    return f'<div class="blk note" style="top:{top}px">{"".join(out)}</div>'


# id, clip, start, duration(out), speed(>1 = slow-mo), zoom, x-shift, y-shift, scrim, blocks
VIDEOS = [
    # ---------------- REELS ----------------
    dict(id="r01-undereating", clip="019", ss=43, dur=12, zoom=1.3, ydir="bottom", scrim=SCRIM_MID, blocks=[
        ol(1075, ("h", "Under-eating is the fastest way to stay overweight while always feeling hungry.")),
    ]),
    dict(id="r02-stress-signs", clip="107", ss=0.5, dur=14, zoom=1.0, scrim=SCRIM_LIST, blocks=[
        ol(210, ("h", "Signs stress is running your hormones this December:")),
        ol(1215, ("li", "Wired at night, tired all day"), ("li", "Waking up at 3am"), ("li", "Craving sugar by 4pm"),
           ("li", "Bloated by the evening"), ("li", "Snapping at people you love")),
        ol(1610, ("c", "Sound familiar? Book your Hormone Assessment. Link in bio.")),
    ]),
    dict(id="r03-protein", clip="104", ss=12, dur=13, zoom=1.0, scrim=None, blocks=[
        bx(1180, ("h", "Ignoring protein is the fastest way to lose muscle while always craving sugar."),
           ("s", "Aim for 25–30g at every meal")),
    ]),
    dict(id="r04-be-good", clip="049", ss=0, dur=12.5, speed=1.2, zoom=1.0, scrim=None, blocks=[
        nt(220, ("big", "Why I never tell my clients to “be good” over the holidays 🎄")),
        nt(1180, ("", "“Being good” usually means skipping meals all day… then feeling out of control at night."),
           ("", "Enjoy the dinner, the cookies and the people. Then go back to your normal meals the next day."),
           ("", "No guilt. No “starting Monday.”")),
    ]),
    dict(id="r05-rest-signs", clip="009", ss=8, dur=12, zoom=1.0, scrim=SCRIM_LIST, blocks=[
        ol(200, ("h", "Shortest day of the year. Signs your body needs rest, not more discipline:")),
        ol(1215, ("li", "Tired but wired at bedtime"), ("li", "Can’t function without coffee"),
           ("li", "Workouts drain you instead of energize you"), ("li", "Catching every cold going"),
           ("li", "Craving salt or sugar all day")),
        ol(1640, ("c", "Which one is you? Tell me below 👇")),
    ]),
    dict(id="r06-coffee", clip="070", ss=0, dur=12, zoom=1.0, scrim=None, blocks=[
        bx(210, ("h", "Living on coffee is the fastest way to feel exhausted while always feeling wired.")),
        bx(1560, ("s", "Eat first. Coffee second.")),
    ]),
    dict(id="r07-calling-in-5", clip="145", ss=47, dur=14, zoom=1.0, scrim=None, blocks=[
        nt(215, ("big", "I’m calling in 5 women who want to start 2027 with answers, not guesses.")),
        nt(1170, ("", "✓ Your Hormone Assessment"), ("", "✓ A full blood work panel"), ("", "✓ A plan built around your body"),
           ("", "DM me [[2027]] to grab a spot")),
    ]),
    dict(id="r08-resolutions", clip="144", ss=10, dur=14, zoom=1.0, scrim=SCRIM_LIST, blocks=[
        ol(200, ("h", "New Year’s resolutions your hormones will actually thank you for:")),
        ol(1215, ("li", "Protein at every meal"), ("li", "Lift weights twice a week"), ("li", "Morning light before your phone"),
           ("li", "Caffeine before noon"), ("li", "Get your blood work done")),
        ol(1610, ("c", "Follow for more in 2027 🤍")),
    ]),
    # ---------------- STORIES ----------------
    dict(id="s01-energy-poll", clip="024", ss=11, dur=12, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "Real talk 👇")),
        nt(1250, ("", "How’s your energy holding up this December?")),
    ]),
    dict(id="s02-client-story", clip="031", ss=0.5, dur=12, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "A client said this to me this week:")),
        nt(1110, ("", "“I eat like a bird and I still can’t lose weight.”"),
           ("", "Her body wasn’t broken. It was in survival mode. So we started with breakfast."),
           ("", "Sound like you? DM me [[HORMONE]]")),
    ]),
    dict(id="s03-cortisol-quiz", clip="047", ss=23, dur=12, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "Quick quiz 🧠")),
        nt(1180, ("", "Which is more likely to spike your stress hormones?")),
    ]),
    dict(id="s04-plate-poll", clip="117", ss=8, dur=11, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "Holiday table 🦃")),
        nt(1100, ("", "Be honest… what goes on your plate first?")),
    ]),
    dict(id="s05-lab-offer", clip="078", ss=0, dur=12, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "Something new 🤍")),
        nt(1100, ("", "I’m now offering special pricing on lab testing, including full blood work panels."),
           ("", "Real answers before the new year, not guesswork."),
           ("", "DM me [[LABS]] for details")),
    ]),
    dict(id="s06-saturday-reset", clip="032", ss=26, dur=11, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "Saturday reset ☀️")),
        nt(1100, ("", "Protein breakfast. Long walk. Phone off till 10."),
           ("", "What’s your weekend non-negotiable?")),
    ]),
    dict(id="s07-calling-in-5", clip="137", ss=0, dur=12, speed=1.45, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "I’m calling in 5 women 🤍")),
        nt(1120, ("", "who want to feel like themselves again in 2027."),
           ("", "Hormone Assessment + full blood work panel + a plan you can actually follow."),
           ("", "DM me [[2027]] to enquire")),
    ]),
    dict(id="s08-christmas-eve", clip="050", ss=0, dur=12, speed=1.5, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "Merry Christmas Eve 🎄")),
        nt(1240, ("", "Eat the food. Enjoy the people. Rest."),
           ("", "Your hormones will be fine. January can wait."), ("", "With love, Laurel 🤍")),
    ]),
    dict(id="s09-2027-poll", clip="176", ss=0, dur=12, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "Planning 2027 👀"), ("", "What do you want to fix first?")),
    ]),
    dict(id="s10-lab-results", clip="092", ss=0, dur=12, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "Reading lab results 📋")),
        nt(1120, ("", "Blood work shows what guesswork can’t: iron, thyroid, blood sugar, vitamin D and more."),
           ("", "My end-of-year testing offer is still open."), ("", "DM me [[LABS]] for details")),
    ]),
    dict(id="s11-how-it-works", clip="129", ss=0, dur=10.5, speed=2.0, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "Thinking about it? 🤔")),
        nt(1100, ("", "Here’s how it works:"), ("", "1. DM me [[2027]]"), ("", "2. A quick chat to see if it’s a fit"),
           ("", "3. Your assessment, labs and a plan")),
    ]),
    dict(id="s12-goodbye-2026", clip="120", ss=2.5, dur=10, speed=1.0, zoom=1.0, scrim=None, story=True, blocks=[
        nt(215, ("big", "Goodbye 2026 ✨")),
        nt(1230, ("", "Thank you for being here this year."), ("", "What’s one word for your 2027?")),
    ]),
]


def overlay_html(v):
    scrim = f'<div class="scrim" style="background:{v["scrim"]}"></div>' if v.get("scrim") else ""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{scrim}{"".join(v["blocks"])}</body></html>'


def main():
    clips = sys.argv[1]
    only = set(sys.argv[2:])
    odir = os.path.join(HERE, "overlays"); os.makedirs(odir, exist_ok=True)
    rdir = os.path.join(HERE, "renders"); os.makedirs(rdir, exist_ok=True)
    todo = [v for v in VIDEOS if not only or v["id"] in only]
    for v in todo:
        open(os.path.join(odir, v["id"] + ".html"), "w").write(overlay_html(v))
    subprocess.run(["node", os.path.join(HERE, "shoot-overlays.cjs"), WS, odir] + [v["id"] for v in todo], check=True)
    for v in todo:
        z = v.get("zoom", 1.0); sp = v.get("speed", 1.0)
        W, H = round(1080 * z / 2) * 2, round(1920 * z / 2) * 2
        x = (W - 1080) // 2
        y = 0 if v.get("ydir") == "top" else (H - 1920) if v.get("ydir") == "bottom" else (H - 1920) // 2
        src_len = v["dur"] / sp + 0.2
        vf = f"scale={W}:{H}:flags=lanczos,crop=1080:1920:{x}:{y},setsar=1"
        if sp != 1.0:
            vf += f",setpts={sp}*PTS,minterpolate=fps=30:mi_mode=blend"
        vf += f",fps=30,tpad=stop_mode=clone:stop_duration=2"
        fc = f"[0:v]{vf}[bg];[bg][1:v]overlay=0:0,format=yuv420p[o]"
        out = os.path.join(rdir, v["id"] + ".mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(v["ss"]), "-t", f"{src_len:.2f}", "-i", os.path.join(clips, v["clip"] + ".mp4"),
                        "-i", os.path.join(odir, v["id"] + ".png"), "-filter_complex", fc, "-map", "[o]", "-t", str(v["dur"]),
                        "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-movflags", "+faststart", "-an", out], check=True)
        print("built", v["id"])


if __name__ == "__main__":
    main()
