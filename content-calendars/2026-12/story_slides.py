"""Image Stories (1080x1920) in the photo-free brand style.
python3 story_slides.py -> carousels/<id>/carousel.html ; then shoot-carousel.cjs renders out/slide-N.png at 2x
Keeps the top ~250px and bottom ~340px light so Instagram's bars and reply field don't cover text.
"""
import os
from carousels import HEAD, HERE

CSS = """<style>
.st { position: relative; width: 1080px; height: 1920px; overflow: hidden; margin-bottom: 20px; background: #f7f4f3; color: var(--navy); }
.st .blob { position: absolute; border-radius: 50%; }
.st .b1 { width: 760px; height: 760px; right: -300px; top: -260px; background: rgba(148,180,218,0.32); }
.st .b2 { width: 680px; height: 680px; left: -300px; bottom: -260px; background: rgba(246,181,170,0.38); }
.st .k { font-size: 40px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase; color: #c76d62; }
.st h1 { font-size: 100px; font-weight: 800; line-height: 1.08; letter-spacing: -0.02em; text-wrap: balance; }
.st .hdl { position: absolute; left: 0; right: 0; bottom: 250px; text-align: center; font-size: 32px; font-weight: 700; color: rgba(0,31,63,0.65); }
.st .q { position: absolute; left: 90px; right: 90px; top: 300px; }
.st .q .k { margin-bottom: 34px; }
.st .hint { margin-top: 44px; font-size: 44px; font-weight: 700; font-style: italic; color: #c76d62; }
.st .zone { position: absolute; left: 140px; right: 140px; top: 1060px; height: 420px; border: 4px dashed rgba(0,31,63,0.16); border-radius: 36px; }
.st .a { position: absolute; left: 90px; right: 90px; top: 290px; bottom: 330px; display: flex; flex-direction: column; justify-content: center; gap: 30px; }
.st .a .k { margin-bottom: 6px; }
.st .card { border-radius: 32px; padding: 44px 52px 48px; }
.st .card .lb { display: flex; align-items: center; gap: 16px; font-size: 32px; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; margin-bottom: 16px; }
.st .card .lb i { font-style: normal; width: 52px; height: 52px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; font-size: 30px; letter-spacing: 0; }
.st .yes { background: var(--navy); color: #f7f4f3; }
.st .yes .lb { color: #f6b5aa; } .st .yes .lb i { background: #f6b5aa; color: var(--navy); }
.st .yes p { font-size: 84px; font-weight: 800; line-height: 1.05; }
.st .why { background: #fff; box-shadow: 0 14px 40px rgba(0,31,63,0.10); }
.st .why p { font-size: 48px; font-weight: 700; line-height: 1.32; text-wrap: pretty; }
.st .why p + p { margin-top: 26px; }
.st .why b { color: #c76d62; }
.st .pill { align-self: flex-start; font-size: 46px; padding: 10px 26px 14px; }
</style>"""

STORIES = {
    "s03-cortisol-quiz": [
        '<section class="slide st"><div class="blob b1"></div><div class="blob b2"></div>'
        '<div class="q"><div class="k">Quick quiz 🧠</div><h1>Which is more likely to spike your stress hormones?</h1>'
        '<div class="hint">Tap your answer below 👇</div></div>'
        '<div class="hdl">@laurelksanti</div></section>',
        '<section class="slide st"><div class="blob b1"></div><div class="blob b2"></div>'
        '<div class="a"><div class="k">The answer</div>'
        '<div class="card yes"><div class="lb"><i>✓</i>Correct answer</div><p>Skipping breakfast.</p></div>'
        '<div class="card why"><p>Hours on just coffee can keep your <b>stress hormones higher</b>, so you feel wired, then crash.</p>'
        '<p>A gentle 20-minute walk usually helps <b>bring them down</b>.</p></div>'
        '<div class="pill">Eat first, then coffee ☕</div></div>'
        '<div class="hdl">@laurelksanti</div></section>',
    ],
}

for sid, slides in STORIES.items():
    d = os.path.join(HERE, "carousels", sid)
    os.makedirs(os.path.join(d, "out"), exist_ok=True)
    open(os.path.join(d, "carousel.html"), "w").write(HEAD.replace("</head>", CSS + "</head>") + "\n".join(slides) + "</body></html>")
    print("wrote", sid)
