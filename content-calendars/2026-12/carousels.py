"""December 2026 carousels (1080x1350) in the awake-at-3am house style.
python3 carousels.py  -> carousels/<slug>/carousel.html ; then shoot.cjs renders out/slide-N.png
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

HEAD = """<!doctype html><html lang="en"><head><meta charset="UTF-8" /><style>
@font-face { font-family: "OS"; src: url("../../carousels-fonts/open-sans-latin-700-normal.woff2") format("woff2"); font-weight: 700; }
@font-face { font-family: "OS"; src: url("../../carousels-fonts/open-sans-latin-800-normal.woff2") format("woff2"); font-weight: 800; }
@font-face { font-family: "OS"; src: url("../../carousels-fonts/open-sans-latin-600-italic.woff2") format("woff2"); font-weight: 600; font-style: italic; }
:root { --box: #ebe6e5; --navy: #001f3f; }
* { margin: 0; padding: 0; box-sizing: border-box; }
body { background: #222; font-family: "OS", "Noto Color Emoji", sans-serif; }
.slide { position: relative; width: 1080px; height: 1350px; overflow: hidden; margin-bottom: 20px; background: #555; }
.slide img { position: absolute; inset: 0; width: 100%; height: 100%; display: block; object-fit: cover; }
.shade { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,20,40,0.28) 0%, rgba(0,20,40,0) 18%); }
.quote { position: absolute; left: 0; right: 0; top: 58px; text-align: center; font-style: italic; font-weight: 600; font-size: 46px; color: rgba(255,255,255,0.95);
  text-shadow: 0 0 2px rgba(0,20,40,0.6), 0 2px 14px rgba(0,20,40,0.55); }
.quote .t2 { display: block; color: #f6b5aa; margin-top: 6px; text-shadow: 0 0 2px rgba(0,20,40,0.9), 0 2px 12px rgba(0,20,40,0.75); }
.tx { position: absolute; left: 60px; right: 60px; text-align: center; font-weight: 800; color: var(--navy); }
.tx p { line-height: 1.28; }
.tx span { display: inline-block; background: var(--box); padding: 14px 28px 18px; border-radius: 22px; }
.up { text-transform: uppercase; font-size: 48px; text-wrap: balance; }
.sent { font-size: 42px; font-weight: 700; text-wrap: balance; }
.tx p + p { margin-top: 28px; }
.tx span.lbl { display: block; font-size: 36px; background: none; padding: 0; color: #fff; letter-spacing: 0.12em; text-transform: uppercase; text-shadow: 0 2px 12px rgba(0,0,0,0.75); margin-bottom: 8px; }
.tx span.lbl.h { color: #f4c2b8; margin-top: 30px; }
.cover .tx { left: 88px; right: 110px; text-align: left; }
.cover .tx p { font-size: 70px; font-weight: 700; line-height: 1.2; }
.pill { position: relative; display: inline-block; white-space: nowrap; background: var(--navy); color: #f7f4f3; font-weight: 700; font-size: 46px; border-radius: 16px; padding: 6px 18px 10px; }
.arrow { position: absolute; right: 52px; bottom: 54px; width: 230px; height: 70px; }
/* photo-free text slides */
.plain { background: #f7f4f3; color: var(--navy); }
.plain .blob { position: absolute; border-radius: 50%; }
.plain .b1 { width: 620px; height: 620px; right: -230px; top: -230px; background: rgba(148,180,218,0.32); }
.plain .b2 { width: 520px; height: 520px; left: -220px; bottom: -200px; background: rgba(246,181,170,0.38); }
.plain .pq { position: absolute; left: 0; right: 0; top: 64px; text-align: center; font-style: italic; font-weight: 600; font-size: 40px; color: #c76d62; }
.plain .num { position: absolute; left: 80px; top: 150px; display: flex; align-items: baseline; gap: 22px; }
.plain .num b { font-size: 200px; font-weight: 800; line-height: 1; letter-spacing: -0.04em; color: var(--navy); }
.plain .num span { font-size: 34px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase; color: #c76d62; }
.plain .cards { position: absolute; left: 80px; right: 80px; top: 420px; bottom: 170px; display: flex; flex-direction: column; justify-content: center; gap: 28px; }
.plain .card { border-radius: 28px; padding: 40px 48px 44px; }
.plain .card .k { display: flex; align-items: center; gap: 14px; font-size: 30px; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; margin-bottom: 14px; }
.plain .card .k i { font-style: normal; width: 46px; height: 46px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; font-size: 28px; letter-spacing: 0; }
.plain .mk { background: #fff; box-shadow: 0 14px 40px rgba(0,31,63,0.10); }
.plain .mk .k { color: #c76d62; } .plain .mk .k i { background: #c76d62; color: #fff; }
.plain .mk p { font-size: 54px; font-weight: 800; line-height: 1.22; text-wrap: balance; }
.plain .in { background: var(--navy); color: #f7f4f3; }
.plain .in .k { color: #f6b5aa; } .plain .in .k i { background: #f6b5aa; color: var(--navy); }
.plain .in p { font-size: 42px; font-weight: 700; line-height: 1.36; text-wrap: pretty; }
.plain .hdl { position: absolute; left: 80px; bottom: 66px; font-size: 30px; font-weight: 700; color: rgba(0,31,63,0.7); }
.plain .arrow path { stroke: var(--navy); }
.plain .ch { position: absolute; left: 80px; right: 80px; top: 330px; }
.plain .ch .k { font-size: 34px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase; color: #c76d62; margin-bottom: 26px; }
.plain .ch h1 { font-size: 104px; font-weight: 800; line-height: 1.08; letter-spacing: -0.02em; text-wrap: balance; }
.plain .ch .pill { margin-top: 44px; }
.plain .row { position: absolute; left: 80px; right: 80px; bottom: 170px; display: flex; gap: 16px; }
.plain .row div { flex: 1; height: 96px; border-radius: 20px; background: #fff; box-shadow: 0 10px 30px rgba(0,31,63,0.08); display: flex; align-items: center; justify-content: center; font-size: 44px; font-weight: 800; }
.plain .row div:last-child { background: var(--navy); color: #f7f4f3; }
.plain .cq { position: absolute; left: 0; right: 0; top: 64px; text-align: center; font-style: italic; font-weight: 600; font-size: 40px; color: #c76d62; line-height: 1.3; }
.plain .cq span { display: block; color: var(--navy); }
.plain .ct { position: absolute; left: 80px; right: 80px; top: 260px; bottom: 120px; display: flex; flex-direction: column; justify-content: center; gap: 34px; }
.plain .ct h1 { font-size: 88px; font-weight: 800; line-height: 1.08; letter-spacing: -0.02em; text-wrap: balance; }
.plain .ct .card p { font-size: 42px; font-weight: 700; line-height: 1.36; text-wrap: pretty; }
.plain .chips { display: flex; flex-wrap: wrap; gap: 12px; }
.plain .chips span { background: rgba(148,180,218,0.35); border-radius: 999px; padding: 6px 22px 9px; font-size: 32px; font-weight: 700; }
.plain .ct .pill { align-self: flex-start; font-size: 50px; padding: 10px 26px 14px; }
</style></head><body>
"""
ARROW = '<svg class="arrow" viewBox="0 0 230 70"><path d="M8 40 C 70 30, 140 30, 214 36 M 176 12 C 192 22, 204 30, 216 36 C 202 44, 190 52, 178 62" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def quote(q):
    if not q:
        return ""
    if isinstance(q, tuple):
        return f'<div class="quote">{q[0]}<span class="t2">{q[1]}</span></div>'
    return f'<div class="quote">{q}</div>'


def cover(img, pos, q, text, pill, top=760):
    return (f'<section class="slide cover"><img src="img/{img}" style="object-position:{pos}"/><div class="shade"></div>{quote(q)}'
            f'<div class="tx" style="top:{top}px"><p><span>{text}</span></p><div class="pill" style="margin-top:24px">{pill}</div></div>{ARROW}</section>')


def point(img, pos, q, lbl, head, lbl2, body, top=760):
    return (f'<section class="slide"><img src="img/{img}" style="object-position:{pos}"/><div class="shade"></div>{quote(q)}'
            f'<div class="tx" style="top:{top}px"><span class="lbl">{lbl}</span><p class="up"><span>{head}</span></p>'
            f'<span class="lbl h">{lbl2}</span><p class="sent"><span>{body}</span></p></div>{ARROW}</section>')


def cta(img, pos, q, head, body, pill, top=770):
    return (f'<section class="slide"><img src="img/{img}" style="object-position:{pos}"/><div class="shade"></div>{quote(q)}'
            f'<div class="tx" style="top:{top}px"><p class="up"><span>{head}</span></p><p class="sent"><span>{body}</span></p>'
            f'<div class="pill" style="margin-top:30px">{pill}</div></div></section>')


def tpoint(n, q, head, body):
    return (f'<section class="slide plain"><div class="blob b1"></div><div class="blob b2"></div><div class="pq">{q}</div>'
            f'<div class="num"><span>Mistake</span><b>{n}</b></div><div class="cards">'
            f'<div class="card mk"><div class="k"><i>✕</i>The habit</div><p>{head}</p></div>'
            f'<div class="card in"><div class="k"><i>✓</i>Instead</div><p>{body}</p></div></div>'
            f'<div class="hdl">@laurelksanti</div>{ARROW}</section>')


def tcover(q, kicker, head, pill):
    nums = "".join(f"<div>{i}</div>" for i in range(1, 6))
    return (f'<section class="slide plain"><div class="blob b1"></div><div class="blob b2"></div><div class="pq">{q}</div>'
            f'<div class="ch">{f'<div class="k">{kicker}</div>' if kicker else ''}<h1>{head}</h1><div class="pill">{pill}</div></div>'
            f'<div class="row">{nums}</div><div class="hdl">@laurelksanti</div>{ARROW}</section>')


def tcta(q, head, body, chips, pill):
    ch = "".join(f"<span>{c}</span>" for c in chips)
    return (f'<section class="slide plain"><div class="blob b1"></div><div class="blob b2"></div>'
            f'<div class="cq">{q[0]}<span>{q[1]}</span></div><div class="ct"><h1>{head}</h1>'
            f'<div class="card mk"><p>{body}</p></div><div class="chips">{ch}</div><div class="pill">{pill}</div></div>'
            f'<div class="hdl">@laurelksanti</div></section>')


Q1 = "“Why do I feel so off in December?”"
Q2 = "“What should I eat at the party?”"
Q3 = ""  # no top question on the 26 Dec carousel
Q4 = "“This year will be different…”"
P = "50% 64%"

CAROUSELS = {
    "holiday-habits": [
        tcover(Q1, "", "5 December habits quietly wrecking your hormones.", "and what to do instead →"),
        tpoint(1, Q1, "Skipping meals to “save” calories for the party.", "Eat a proper meal with protein before you go. You’ll arrive steady, not starving."),
        tpoint(2, Q1, "Running on coffee and cookies.", "Breakfast first, then coffee. Enjoy sweets after a meal, not on an empty stomach."),
        tpoint(3, Q1, "Cutting sleep to get it all done.", "Protect a wind-down hour. Short sleep can leave you hungrier and more stressed the next day."),
        tpoint(4, Q1, "Saying yes to everything.", "Pick the events that matter most. Constant rushing keeps your stress hormones high."),
        tpoint(5, Q1, "Waiting until January to deal with it.", "Your symptoms don’t take a holiday. Get answers now and start 2027 with a plan."),
        tcta(("“Feeling off already?”", "“Let’s find out why.”"), "That’s what my Hormone Assessment is for.",
             "We look at your meals, sleep, stress and cycle together, so you know exactly where to start.",
             ["1:1 virtual", "45 minutes", "3 action steps"], "Book via the link in bio"),
    ],
    "party-plate": [
        cover("s1.jpg", "50% 50%", Q2, "How to build a holiday party plate that won’t crash your blood sugar.", "- save this for your next party.", top=720),
        point("s5.jpg", P, Q2, "Step 1", "Start with protein.", "Why it helps",
              "Turkey, salmon, shrimp, eggs or cheese. Protein first helps keep your blood sugar steadier."),
        point("s5.jpg", P, Q2, "Step 2", "Fill half your plate with veg.", "Why it helps",
              "Salads, roasted veg, crudités. The fibre slows down how fast sugar reaches your blood."),
        point("s5.jpg", P, Q2, "Step 3", "Pick your favourite carb, not every carb.", "Why it helps",
              "Love the stuffing? Have the stuffing. Skip the bread roll you don’t really care about."),
        point("s5.jpg", P, Q2, "Step 4", "Eat slowly, then decide on seconds.", "Why it helps",
              "It takes around 20 minutes to feel full. Chat, put your fork down, then check in."),
        point("s5.jpg", P, Q2, "Step 5", "Dessert after the meal, not on an empty stomach.", "Why it helps",
              "Enjoy it! After protein and fibre, it’s gentler on your blood sugar."),
        cta("s5.jpg", P, ("“Want more like this?”", "“Follow along.”"), "Simple, real-life hormone tips.",
            "No food rules. No guilt. Just what actually helps women feel better.", "Follow @laurelksanti"),
    ],
    "lessons-2026": [
        cover("s5.jpg", "50% 82%", Q3, "5 hormone patterns I saw in women again and again in 2026.", "- number 1 surprises people."),
        point("s5.jpg", "50% 82%", Q3, "Pattern 1", "Most women aren’t eating too much. They’re eating too little, too late.", "What it looks like",
              "Coffee for breakfast, a small lunch, starving by 8pm. Eating more, earlier, changes everything.", top=680),
        point("s5.jpg", "50% 82%", Q3, "Pattern 2", "“It’s just your age” is never the full answer.", "What it looks like",
              "Age is part of the story. Blood sugar, sleep, stress and nutrients are the rest of it."),
        point("s5.jpg", "50% 82%", Q3, "Pattern 3", "Small changes beat perfect plans.", "What it looks like",
              "The women who do best don’t overhaul everything. They change one thing and keep it."),
        point("s5.jpg", "50% 82%", Q3, "Pattern 4", "Protein at breakfast changes more than people expect.", "What it looks like",
              "Fewer cravings, steadier energy, better mood. It’s the first thing I look at."),
        point("s5.jpg", "50% 82%", Q3, "Pattern 5", "No two women need the same plan.", "What it looks like",
              "Same symptoms, different causes. That’s why I never hand out a one-size-fits-all plan."),
        cta("s5.jpg", "50% 82%", ("“Ready for 2027?”", "“Let’s make it different.”"), "I’m calling in 5 women who want to feel like themselves again in 2027.",
            "Hormone Assessment, full blood work panel and a plan built around you.", "DM me “2027”"),
    ],
    "resolution-mistakes": [
        cover("s1.jpg", P, Q4, "Don’t start 2027 with these 5 hormone mistakes.", "- number 5 is the big one."),
        point("s2.jpg", P, Q4, "Mistake 1", "Crash dieting in January.", "Instead",
              "Eating too little can raise stress hormones and drain your energy. Eat enough, and eat regularly."),
        point("s3.jpg", P, Q4, "Mistake 2", "Cutting out entire food groups.", "Instead",
              "Unless you need to, you don’t have to. Balance beats restriction for your hormones."),
        point("s4.jpg", P, Q4, "Mistake 3", "Hours of cardio and no strength training.", "Instead",
              "After 40, muscle is your metabolism’s best friend. Lift something heavy 2–3 times a week."),
        point("s5.jpg", P, Q4, "Mistake 4", "Ignoring sleep and stress.", "Instead",
              "You can’t out-diet poor sleep. It affects hunger, cravings and blood sugar."),
        point("s6.jpg", P, Q4, "Mistake 5", "Guessing instead of testing.", "Instead",
              "Fatigue, weight gain and low mood can have very different causes. Blood work shows you which."),
        cta("s7.jpg", P, ("“Done guessing?”", "“Let’s get answers.”"), "Special pricing on lab testing for the new year.",
            "Full blood work panels plus your Hormone Assessment, so your 2027 plan is built on real data.", "DM me “LABS”"),
    ],
}

if __name__ == "__main__":
    for slug, slides in CAROUSELS.items():
        d = os.path.join(HERE, "carousels", slug)
        os.makedirs(os.path.join(d, "out"), exist_ok=True)
        open(os.path.join(d, "carousel.html"), "w").write(HEAD + "\n".join(slides) + "\n</body></html>\n")
        print("wrote", slug)
