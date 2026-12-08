#!/usr/bin/env python3
"""案11〜15。写真を1枚のベタ焼きでなくコラージュにする（集合＋アニメ要素＋ショッピング＋ゲームセンター）。
素材は全部このリポジトリ既存の src/p・src/y（既存チラシ/ギャラリーで使用済み）。
FREE と下の行の左右端を JS で一致させるのは build10.py と同じ。
python3 src/build11.py  → img10/11..15.png と check11.txt"""
import subprocess
from pathlib import Path
from PIL import Image
S = Path(__file__).parent; OUT = S.parent / "img10"; OUT.mkdir(exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# tile: (フォルダ, ファイル名, object-position)
GROUP = {
    11: ("y", "000", "50% 25%"), 12: ("y", "037", "50% 30%"), 13: ("y", "047", "50% 30%"),
    14: ("y", "108", "50% 30%"), 15: ("y", "175", "50% 25%"),
}
ANIME = {
    11: ("p", "251", "50% 40%"),  # ポケモンストア・ピカチュウ駅員
    12: ("p", "252", "50% 35%"),  # 光るピカチュウの壁
    13: ("p", "223", "50% 20%"),  # ポケモンカード
    14: ("p", "36", "50% 30%"),   # SPY×FAMILY・フリーレン単行本
    15: ("p", "83", "50% 35%"),   # アキバの看板・壁画
}
SHOP = {
    11: ("p", "204", "50% 30%"),  # 戦利品を見せる
    12: ("p", "262", "50% 25%"),  # ぬいぐるみ購入
    13: ("p", "263", "40% 50%"),  # ガチャの壁
    14: ("p", "298", "50% 25%"),  # 紙袋さげて街を歩く
    15: ("p", "204", "50% 30%"),
}
GAME = {
    11: ("p", "151", "60% 55%"),  # ゲーセン筐体
    12: ("p", "206", "50% 55%"),  # クレーンゲーム前でハイタッチ
    13: ("p", "206", "50% 55%"),
    14: ("p", "151", "60% 55%"),
    15: ("p", "206", "50% 55%"),
}

# (アクセント色, アクセント上の文字色, FREEサイズ, グリッドのレイアウト名, 出典)
# レイアウトは全部「FREEの巨大文字とグラデ暗転は画面下側に来る」設計に合わせ、
# アニメ/ショッピング/ゲーセンの3枚は必ず上側（文字と被らない）に置く。暗くなる/文字が被るのは集合写真だけ。
V = {
 11: ("#FFD23F", "#111", 270, "row3-a-wide", "ポケモンストア＋戦利品＋ゲーセン＋集合"),
 12: ("#FF4F8B", "#fff", 270, "hero-left",   "集合＋光るピカチュウ＋ぬいぐるみ＋クレーンゲーム"),
 13: ("#2EC4B6", "#111", 270, "grid2x2",     "集合＋ポケモンカード＋ガチャ＋クレーンゲーム"),
 14: ("#E8452C", "#fff", 270, "row3-even",   "マンガ＋ショッピング街歩き＋ゲーセン＋集合"),
 15: ("#8B5CF6", "#fff", 270, "row3-c-wide", "アキバの街並み＋戦利品＋クレーンゲーム＋集合"),
}

LAYOUT_CSS = {
 "hero-left": """.bg{grid-template-columns:1.5fr 1fr;grid-template-rows:1fr 1fr 1fr;
   grid-template-areas:"hero a" "hero b" "hero c"}""",
 "grid2x2": """.bg{grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;
   grid-template-areas:"hero a" "b c"}""",
 "row3-even": """.bg{grid-template-columns:1fr 1fr 1fr;grid-template-rows:38% 62%;
   grid-template-areas:"a b c" "hero hero hero"}""",
 "row3-a-wide": """.bg{grid-template-columns:1.4fr 0.8fr 0.8fr;grid-template-rows:38% 62%;
   grid-template-areas:"a b c" "hero hero hero"}""",
 "row3-c-wide": """.bg{grid-template-columns:0.8fr 0.8fr 1.4fr;grid-template-rows:38% 62%;
   grid-template-areas:"a b c" "hero hero hero"}""",
}

HEAD = """<!doctype html><meta charset=utf-8>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@500;700;800;900&display=swap" rel=stylesheet>
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Inter,sans-serif;position:relative;-webkit-font-smoothing:antialiased;color:#fff;background:#0d0d0d}
.d{font-family:Anton,sans-serif;font-weight:400;line-height:.88;letter-spacing:.01em}
.bg{position:absolute;left:0;right:0;top:0;height:860px;display:grid;gap:5px;background:#0d0d0d}
.bg div{overflow:hidden;position:relative}
.bg img{display:block;width:100%;height:100%;object-fit:cover}
.bg .hero{grid-area:hero}.bg .a{grid-area:a}.bg .b{grid-area:b}.bg .c{grid-area:c}
@LAYOUT@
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
</style><body class="@CLS@"><div class=bg>
<div class=hero><img src="@HERO_DIR@/@HERO@.jpg" style="object-position:@HERO_POS@"></div>
<div class=a><img src="@A_DIR@/@A@.jpg" style="object-position:@A_POS@"></div>
<div class=b><img src="@B_DIR@/@B@.jpg" style="object-position:@B_POS@"></div>
<div class=c><img src="@C_DIR@/@C@.jpg" style="object-position:@C_POS@"></div>
</div><div class=sh></div>
<div class=spots>ONLY 4 SPOTS!</div>
<div class=btm><div class="d free">FREE</div><span class=sub>FOR CANAL PALACE RESIDENTS</span>
<h1 class=d>AKIHABARA ANIME TOUR</h1>
<div class=info>Sunday, December 13 · 11:00 AM – 2:00 PM<br>Meet at Canal Palace at 10:30 AM</div>
<ul class=cond><li><b>01</b>Photos will be taken by an Airbnb photographer</li><li><b>02</b>Please write a review after the tour</li></ul>
<div class=cta>Comment or DM to join!</div></div>
<script>
document.fonts.ready.then(()=>{
  const c=document.createElement('canvas').getContext('2d');
  const ink=(el,ls)=>{const s=getComputedStyle(el);c.font=`${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;c.letterSpacing=ls||s.letterSpacing;
    const m=c.measureText(el.textContent);return[-m.actualBoundingBoxLeft,m.actualBoundingBoxRight];};
  const f=document.querySelector('.free'),s=document.querySelector('.sub');
  const [fl,fr]=ink(f),[sl0,sr0]=ink(s,'0px'),n=s.textContent.length;
  const L=((fr-fl)-(sr0-sl0))/(n-1);
  s.style.letterSpacing=L+'px';const [sl]=ink(s);
  const [hl]=ink(document.querySelector('h1'));
  f.style.marginLeft=(hl-fl)+'px';s.style.marginLeft=(hl-sl)+'px';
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
for k, (ac, at, fs, layout, src) in V.items():
    hdir, himg, hpos = GROUP[k]
    adir, aimg, apos = ANIME[k]
    bdir, bimg, bpos = SHOP[k]
    cdir, cimg, cpos = GAME[k]
    base = (HEAD.replace("@LAYOUT@", LAYOUT_CSS[layout])
            .replace("@AC@", ac).replace("@AT@", at).replace("@FS@", str(fs))
            .replace("@HERO_DIR@", hdir).replace("@HERO@", himg).replace("@HERO_POS@", hpos)
            .replace("@A_DIR@", adir).replace("@A@", aimg).replace("@A_POS@", apos)
            .replace("@B_DIR@", bdir).replace("@B@", bimg).replace("@B_POS@", bpos)
            .replace("@C_DIR@", cdir).replace("@C@", cimg).replace("@C_POS@", cpos))
    h = S / f"v{k}.html"; h.write_text(base.replace("@CLS@", "")); shoot(h, OUT / f"{k}.png")
    c = S / f"v{k}-check.html"; c.write_text(base.replace("@CLS@", "check")); shoot(c, "/tmp/canal10/chk.png")
    b = rows("/tmp/canal10/chk.png")
    (fl, fr), (sl, sr) = ink_cols("/tmp/canal10/chk.png", *b[0]), ink_cols("/tmp/canal10/chk.png", *b[1])
    c.unlink()
    log.append(f"{k}: FREE {fl}-{fr}  SUB {sl}-{sr}  ずれ 左{sl-fl:+d}px 右{sr-fr:+d}px  コラージュ {src}")
    print(log[-1])
(OUT / "check11.txt").write_text("\n".join(log) + "\n")
