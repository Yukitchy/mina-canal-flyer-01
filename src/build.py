#!/usr/bin/env python3
"""5案のチラシHTMLを書き出し、ヘッドレスChromeで1080x1350 PNGに撮る。 python3 src/build.py"""
import subprocess
from pathlib import Path
S = Path(__file__).parent; OUT = S.parent / "img"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
HEAD = """<!doctype html><meta charset=utf-8>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@500;700;800;900&display=swap" rel=stylesheet>
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Inter,sans-serif;position:relative;-webkit-font-smoothing:antialiased}
.d{font-family:Anton,sans-serif;font-weight:400;line-height:.88;letter-spacing:.01em;text-transform:uppercase}
img{display:block;object-fit:cover;width:100%;height:100%}
.cond li{list-style:none;display:flex;gap:16px;align-items:baseline}
@CSS@</style><body>@BODY@"""
P = lambda n: f'<img src="p/{n}.jpg">'
COND = '<ul class=cond><li><b>01</b>Photos will be taken by an Airbnb photographer</li><li><b>02</b>Please write a review after the tour</li></ul>'

V = {}
# 1 写真ヒーロー＋白パネル（王道・トマト赤）
V[1] = ("""
.hero{position:absolute;inset:0 0 auto 0;height:760px}
.tag{position:absolute;left:64px;top:64px;background:#fff;color:#E8452C;font-weight:900;font-size:28px;padding:12px 22px;letter-spacing:.08em}
.pan{position:absolute;left:0;right:0;bottom:0;height:590px;background:#fff;padding:56px 64px}
.free{color:#E8452C;font-size:200px;position:absolute;right:64px;top:-128px}
h1{font-size:88px;color:#1a1a1a;width:640px}
.info{margin-top:30px;font-size:32px;font-weight:700;color:#1a1a1a;line-height:1.45}
.info span{color:#E8452C}
.cond{margin-top:22px;font-size:25px;color:#555;line-height:1.6}.cond b{color:#E8452C}
.cta{position:absolute;left:64px;right:64px;bottom:52px;background:#E8452C;color:#fff;font-weight:900;font-size:36px;padding:24px 32px;display:flex;justify-content:space-between}
""", f"""<div class=hero>{P(34)}</div><div class=tag>CANAL PALACE RESIDENTS</div>
<div class=pan><div class="d free">Free</div><h1 class=d>Akihabara<br>Anime Tour</h1>
<div class=info>Sunday, December 13 · 11:00 AM – 2:00 PM<br>Meet at Canal Palace at 10:30 AM · <span>Only 4 spots!</span></div>
{COND}<div class=cta><span>Comment or DM to join!</span><span>→</span></div></div>""")

# 2 黄色地の6枚グリッド（賑やかさ担当）
V[2] = ("""
body{background:#FFD23F;padding:56px}
.top{display:flex;justify-content:space-between;align-items:flex-end}
h1{font-size:120px;color:#111}
.free{background:#111;color:#FFD23F;font-size:120px;padding:18px 26px 8px}
.grid{margin-top:34px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px;height:620px}
.grid div{overflow:hidden}
.row{margin-top:30px;display:grid;grid-template-columns:1fr 1fr;gap:12px 40px;font-size:30px;font-weight:800;color:#111;line-height:1.3}
.row small{display:block;font-size:20px;font-weight:700;letter-spacing:.12em;opacity:.6}
.cond{margin-top:24px;font-size:24px;font-weight:600;color:#111;line-height:1.55}
.cta{position:absolute;left:56px;right:56px;bottom:56px;border-top:4px solid #111;padding-top:18px;font-size:36px;font-weight:900;color:#111}
""", f"""<div class=top><h1 class=d>Akihabara<br>Anime Tour</h1><div class="d free">Free</div></div>
<div class=grid>{''.join(f'<div>{P(n)}</div>' for n in [202,206,223,254,262,36])}</div>
<div class=row><div><small>WHEN</small>Sun, Dec 13 · 11 AM – 2 PM</div><div><small>MEET</small>Canal Palace, 10:30 AM</div>
<div><small>SPOTS</small>Only 4 spots!</div><div><small>PRICE</small>FREE</div></div>{COND}
<div class=cta>Comment or DM to join!</div>""")

# 3 濃紺のチケット（限定感）
V[3] = ("""
body{background:#14213D;padding:60px}
.tk{background:#FBF7EE;height:1230px;border-radius:28px;overflow:hidden;position:relative}
.ph{height:560px}
.body{padding:44px 56px;position:relative}
.cut{position:absolute;left:0;right:0;top:0;border-top:4px dashed #14213D;opacity:.35}
.lab{font-size:22px;font-weight:800;letter-spacing:.16em;color:#E8452C}
h1{font-size:96px;color:#14213D;margin-top:12px}
.meta{display:grid;grid-template-columns:auto auto auto;gap:26px;margin-top:26px;font-size:28px;font-weight:800;color:#14213D;line-height:1.3}
.meta small{display:block;font-size:18px;letter-spacing:.14em;color:#8a8f9c}
.cond{margin-top:22px;font-size:23px;color:#444;line-height:1.55}.cond b{color:#E8452C}
.stamp{position:absolute;right:56px;top:-100px;width:200px;height:200px;border-radius:50%;background:#E8452C;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:76px}
.stamp small{font-family:Inter;font-size:20px;font-weight:800;letter-spacing:.12em;margin-top:6px}
.cta{position:absolute;left:56px;right:56px;bottom:40px;font-size:34px;font-weight:900;color:#14213D}
""", f"""<div class=tk><div class=ph>{P(145)}</div><div class=body><div class=cut></div>
<div class="d stamp">Free<small>4 SPOTS</small></div>
<div class=lab>ADMIT ONE · CANAL PALACE</div><h1 class=d>Akihabara<br>Anime Tour</h1>
<div class=meta><div><small>DATE</small>Sun, Dec 13</div><div><small>TIME</small>11 AM – 2 PM</div><div><small>MEET</small>10:30 AM<br>Canal Palace</div></div>
{COND}</div><div class=cta>Only 4 spots! — Comment or DM to join!</div></div>""")

# 4 全面写真の雑誌表紙（勢い）
V[4] = ("""
.bg{position:absolute;inset:0}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45) 0,rgba(0,0,0,0) 28%,rgba(0,0,0,0) 45%,rgba(0,0,0,.88) 78%)}
.free{position:absolute;left:56px;top:40px;font-size:300px;color:#fff}
.sub{position:absolute;left:62px;top:320px;color:#fff;font-size:30px;font-weight:800;letter-spacing:.14em}
.btm{position:absolute;left:56px;right:56px;bottom:56px;color:#fff}
h1{font-size:104px}
.info{margin-top:22px;font-size:31px;font-weight:700;line-height:1.45}
.cond{margin-top:16px;font-size:24px;line-height:1.55;opacity:.85}.cond b{color:#FFD23F}
.cta{margin-top:26px;display:inline-block;background:#FFD23F;color:#111;font-weight:900;font-size:34px;padding:18px 28px}
.spots{position:absolute;right:56px;top:72px;background:#FFD23F;color:#111;font-weight:900;font-size:30px;padding:14px 22px}
""", f"""<div class=bg>{P(206)}</div><div class=sh></div><div class="d free">Free</div>
<div class=sub>FOR CANAL PALACE RESIDENTS</div><div class=spots>ONLY 4 SPOTS!</div>
<div class=btm><h1 class=d>Akihabara Anime Tour</h1>
<div class=info>Sunday, December 13 · 11:00 AM – 2:00 PM<br>Meet at Canal Palace at 10:30 AM</div>
{COND}<div class=cta>Comment or DM to join!</div></div>""")

# 5 白地＋縦フィルム（ペライチの読みやすさ）
V[5] = ("""
body{background:#fff}
.film{position:absolute;right:0;top:0;bottom:0;width:430px;display:grid;grid-template-rows:repeat(4,1fr);gap:10px;background:#fff}
.film div{overflow:hidden}
.l{position:absolute;left:64px;top:64px;width:520px;height:1222px}
.lab{font-size:22px;font-weight:800;letter-spacing:.16em;color:#FF4F8B}
.free{font-size:220px;color:#FF4F8B;margin-top:18px}
h1{font-size:92px;color:#111;margin-top:10px}
dl{margin-top:48px;font-size:36px;font-weight:800;color:#111;line-height:1.3}
dt{font-size:21px;letter-spacing:.14em;color:#999;margin-top:30px}
.cond{margin-top:44px;font-size:27px;color:#444;line-height:1.55}.cond li{gap:12px}.cond b{color:#FF4F8B}
.cta{position:absolute;left:0;right:0;bottom:0;background:#111;color:#fff;font-weight:900;font-size:36px;padding:28px 30px}
""", f"""<div class=film>{''.join(f'<div>{P(n)}</div>' for n in [83,251,263,298])}</div>
<div class=l><div class=lab>CANAL PALACE · RESIDENTS ONLY</div><div class="d free">Free</div><h1 class=d>Akihabara<br>Anime Tour</h1>
<dl><dt>WHEN</dt><dd>Sunday, December 13<br>11:00 AM – 2:00 PM</dd><dt>MEET</dt><dd>Canal Palace at 10:30 AM</dd><dt>SPOTS</dt><dd>Only 4 spots!</dd></dl>
{COND}<div class=cta>Comment or DM to join!</div></div>""")

for k, (css, body) in V.items():
    h = S / f"{k}.html"; h.write_text(HEAD.replace("@CSS@", css).replace("@BODY@", body))
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--window-size=1080,1350", "--virtual-time-budget=4000",
                    f"--screenshot={OUT}/{k}.png", h.as_uri()], capture_output=True)
    print(k, (OUT / f"{k}.png").exists())
