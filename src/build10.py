#!/usr/bin/env python3
"""案4（雑誌の表紙）ベースの10案。写真は全部ユウキが写ったツアー写真。
FREE と FOR CANAL PALACE RESIDENTS の文字の左右端（インク端）を JS で一致させる。
python3 src/build10.py  → img10/1..10.png と、幅揃えの実測 check.txt"""
import subprocess
from pathlib import Path
from PIL import Image
S = Path(__file__).parent; OUT = S.parent / "img10"; OUT.mkdir(exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# (写真, アクセント色, アクセント上の文字色, 写真の位置, 出典)
V = {
 1: ("000", "#FFD23F", "#111", "50% 30%", "2026-12-06 Victor さん・Ines さん・Daniela さん"),
 2: ("027", "#FF4F8B", "#fff", "50% 40%", "2026-11-25 Victor さん"),
 3: ("037", "#FFD23F", "#111", "50% 40%", "2026-11-22 Pamela さん"),
 4: ("047", "#2EC4B6", "#111", "50% 40%", "2026-11-19 Michaela さん"),
 5: ("064", "#E8452C", "#fff", "50% 30%", "2026-11-17 Valeska さん"),
 6: ("093", "#FFD23F", "#111", "50% 35%", "2026-11-03 Samuel さん・Victor さん"),
 7: ("108", "#FF4F8B", "#fff", "50% 35%", "2026-10-27 Emma さん"),
 8: ("122", "#FFD23F", "#111", "50% 40%", "2026-10-24 Matt さん・Brian さん"),
 9: ("142", "#E8452C", "#fff", "50% 35%", "2026-10-09 Alejandra さん"),
 10: ("175", "#2EC4B6", "#111", "50% 30%", "2026-09-19 King さんご家族"),
}

HEAD = """<!doctype html><meta charset=utf-8>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@500;700;800;900&display=swap" rel=stylesheet>
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Inter,sans-serif;position:relative;-webkit-font-smoothing:antialiased;color:#fff;background:#0d0d0d}
.d{font-family:Anton,sans-serif;font-weight:400;line-height:.88;letter-spacing:.01em}
.bg{position:absolute;left:0;right:0;top:0;height:860px}.bg img{display:block;width:100%;height:100%;object-fit:cover;object-position:@POS@}
.sh{position:absolute;left:0;right:0;top:0;height:862px;background:linear-gradient(180deg,rgba(0,0,0,.3) 0,rgba(0,0,0,0) 12%,rgba(0,0,0,0) 62%,#0d0d0d 100%)}
.spots{position:absolute;right:56px;top:56px;background:@AC@;color:@AT@;font-weight:900;font-size:30px;padding:14px 22px;letter-spacing:.04em}
.btm{position:absolute;left:56px;right:56px;bottom:52px}
.free{font-size:@FS@px;color:@AC@;display:inline-block;white-space:nowrap}
.sub{display:block;white-space:nowrap;font-size:28px;font-weight:800;margin-top:16px}
h1{font-size:84px;margin-top:30px;white-space:nowrap}
.info{margin-top:18px;font-size:31px;font-weight:700;line-height:1.45}
.cond{margin-top:14px;font-size:24px;line-height:1.55;opacity:.88}
.cond li{list-style:none;display:flex;gap:16px;align-items:baseline}.cond b{color:@AC@}
.cta{margin-top:24px;display:inline-block;background:@AC@;color:@AT@;font-weight:900;font-size:34px;padding:18px 28px}
body.check .bg,body.check .sh,body.check h1,body.check .info,body.check .cond,body.check .cta,body.check .spots{visibility:hidden}
body.check .free{color:#fff}
</style><body class="@CLS@"><div class=bg><img src="y/@IMG@.jpg"></div><div class=sh></div>
<div class=spots>ONLY 4 SPOTS!</div>
<div class=btm><div class="d free">FREE</div><span class=sub>FOR CANAL PALACE RESIDENTS</span>
<h1 class=d>AKIHABARA ANIME TOUR</h1>
<div class=info>Sunday, December 13 · 11:00 AM – 2:00 PM<br>Meet at Canal Palace at 10:30 AM</div>
<ul class=cond><li><b>01</b>Photos will be taken by an Airbnb photographer</li><li><b>02</b>Please write a review after the tour</li></ul>
<div class=cta>Comment or DM to join!</div></div>
<script>
// FREE と下の行のインク端（左右）を一致させる：下の行の字間を解いて決め、左のずれを margin で消す
document.fonts.ready.then(()=>{
  const c=document.createElement('canvas').getContext('2d');
  const ink=(el,ls)=>{const s=getComputedStyle(el);c.font=`${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;c.letterSpacing=ls||s.letterSpacing;
    const m=c.measureText(el.textContent);return[-m.actualBoundingBoxLeft,m.actualBoundingBoxRight];};
  const f=document.querySelector('.free'),s=document.querySelector('.sub');
  const [fl,fr]=ink(f),[sl0,sr0]=ink(s,'0px'),n=s.textContent.length;
  const L=((fr-fl)-(sr0-sl0))/(n-1);
  s.style.letterSpacing=L+'px';const [sl]=ink(s);
  const [hl]=ink(document.querySelector('h1'));
  f.style.marginLeft=(hl-fl)+'px';s.style.marginLeft=(hl-sl)+'px';  // 見出しの左端にも揃える
});
</script>"""


def shoot(html, png):
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--window-size=1080,1350",
                    "--virtual-time-budget=5000", f"--screenshot={png}", html.as_uri()], capture_output=True)


def ink_cols(png, y0, y1):
    im = Image.open(png).convert("L"); w = im.width; px = im.load()
    xs = [x for x in range(w) if any(px[x, y] > 128 for y in range(y0, y1))]
    return xs[0], xs[-1]


def rows(png):
    """白文字の帯（FREE と下の行）を縦方向に探す"""
    im = Image.open(png).convert("L"); px = im.load()
    lit = [any(px[x, y] > 128 for x in range(0, im.width, 2)) for y in range(im.height)]
    bands, y = [], 0
    while y < im.height:
        if lit[y]:
            y0 = y
            while y < im.height and lit[y]: y += 1
            bands.append((y0, y))
        y += 1
    return bands


log = []
for k, (img, ac, at, pos, src) in V.items():
    base = (HEAD.replace("@IMG@", img).replace("@AC@", ac).replace("@AT@", at)
            .replace("@POS@", pos).replace("@FS@", "270"))
    h = S / f"v{k}.html"; h.write_text(base.replace("@CLS@", "")); shoot(h, OUT / f"{k}.png")
    c = S / f"v{k}-check.html"; c.write_text(base.replace("@CLS@", "check")); shoot(c, "/tmp/canal10/chk.png")
    b = rows("/tmp/canal10/chk.png")
    (fl, fr), (sl, sr) = ink_cols("/tmp/canal10/chk.png", *b[0]), ink_cols("/tmp/canal10/chk.png", *b[1])
    c.unlink()
    log.append(f"{k}: FREE {fl}-{fr}  SUB {sl}-{sr}  ずれ 左{sl-fl:+d}px 右{sr-fr:+d}px  写真 {src}")
    print(log[-1])
(OUT / "check.txt").write_text("\n".join(log) + "\n")
