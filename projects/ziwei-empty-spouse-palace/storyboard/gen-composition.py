import sys
OUT = sys.argv[1]
RC = [(0,0),(0,1),(0,2),(0,3),(1,3),(2,3),(3,3),(3,2),(3,1),(3,0),(2,0),(1,0)]
CELL, GAP, X0, Y0 = 210, 22, 87, 360
def xy(i):
    r, c = RC[i]; return X0 + c*(CELL+GAP), Y0 + r*(CELL+GAP)
def ctr(i):
    x, y = xy(i); return x + CELL//2, y + CELL//2

def grid(prefix, empty=(), extra=lambda i: ""):
    out = []
    for i in range(12):
        x, y = xy(i)
        inner = f'<div class="fill"></div><div class="dash"></div>{extra(i)}'
        out.append(f'<div id="{prefix}{i}" class="abs cell" style="left:{x}px;top:{y}px">{inner}</div>')
    return "\n        ".join(out)

# S3 stars
targets = [0,0,2,3,4,4,5,6,6,7,9,10,10,11]
from collections import Counter
seen = Counter(); tot = Counter(targets)
stars = []; moves = []
for k, t in enumerate(targets):
    cx, cy = ctr(t)
    if tot[t] == 2:
        cx += -42 if seen[t] == 0 else 42
    seen[t] += 1
    px = 540 + (k % 7 - 3) * 60; py = 770 if k < 7 else 850
    stars.append(f'<div id="st{k}" class="abs star" style="left:{px-28}px;top:{py-28}px"></div>')
    moves.append(f'tl.to("#st{k}", {{ x: {cx-px}, y: {cy-py}, duration: 0.5, ease: "power2.inOut" }}, {10.64 + k*0.08:.2f});')

def s4extra(i):
    if i == 1:
        return '<div id="s4-lab1" class="abs clab">夫妻宮</div>'
    if i == 7:
        return '<div class="abs star" style="left:77px;top:36px"></div><div id="s4-lab7" class="abs clab" style="color:var(--bg)">官祿宮</div>'
    return ""
def s3extra(i):
    return '<div class="abs ktxt">空宮</div>' if i in (1, 8) else ""

c1, c7 = ctr(1), ctr(7)
rx, ry = xy(4)

html = f'''<!doctype html>
<html lang="zh-Hant" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="vendor/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Noto Sans TC"; font-weight: 400; src: url("fonts/NotoSansTC-Regular.otf"); }}
      @font-face {{ font-family: "Noto Sans TC"; font-weight: 700; src: url("fonts/NotoSansTC-Bold.otf"); }}
      @font-face {{ font-family: "Noto Sans TC"; font-weight: 900; src: url("fonts/NotoSansTC-Black.otf"); }}
      @font-face {{ font-family: "Noto Color Emoji"; src: url("fonts/NotoColorEmoji.ttf"); }}

      /* 品牌配色：brands/hao-starshome/brand.md（星夜金） */
      :root {{
        --bg: #1a1f3a; --ink: #f4f1e8; --hi: #fff6de; --muted: #a7abc4;
        --r1: #d9644a; --r2: #8fa8c8; --r3: #d9b36c; --r4: #6b7294;
        --soft: rgba(244, 241, 232, 0.1);
      }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--bg); }}
      body {{ font-family: "Noto Sans TC", "Noto Color Emoji", sans-serif; color: var(--ink); -webkit-font-smoothing: antialiased; }}
      #root {{ position: relative; width: 1080px; height: 1920px; background: var(--bg); overflow: hidden; }}
      #sky {{ position: absolute; inset: 0; opacity: 0.35;
        background-image:
          radial-gradient(2px 2px at 120px 140px, #fff6de 50%, transparent 51%),
          radial-gradient(3px 3px at 930px 260px, #fff6de 50%, transparent 51%),
          radial-gradient(2px 2px at 60px 1250px, #fff6de 50%, transparent 51%),
          radial-gradient(2px 2px at 1010px 1180px, #fff6de 50%, transparent 51%),
          radial-gradient(3px 3px at 300px 1700px, #fff6de 50%, transparent 51%),
          radial-gradient(2px 2px at 820px 1820px, #fff6de 50%, transparent 51%),
          radial-gradient(2px 2px at 520px 90px, #fff6de 50%, transparent 51%),
          radial-gradient(2px 2px at 1040px 700px, #fff6de 50%, transparent 51%),
          radial-gradient(2px 2px at 30px 620px, #fff6de 50%, transparent 51%); }}
      .scene {{ position: absolute; inset: 0; }}
      .abs {{ position: absolute; }}
      .emo {{ font-family: "Noto Color Emoji", sans-serif; line-height: 1; }}
      .title {{ left: 65px; right: 65px; top: 200px; font-size: 104px; font-weight: 900; letter-spacing: 0.02em; line-height: 1.2; }}
      .pill {{ display: inline-flex; align-items: center; gap: 12px; white-space: nowrap; background: var(--hi); color: var(--bg);
        border-radius: 999px; padding: 13px 37px; font-size: 44px; font-weight: 900; line-height: 1.2; }}
      .badge {{ width: 86px; height: 86px; border-radius: 50%; background: var(--hi); color: var(--bg);
        display: grid; place-items: center; font-size: 62px; font-weight: 900; line-height: 1; }}
      .card {{ background: var(--soft); border-radius: 36px; display: flex; flex-direction: column; align-items: center;
        justify-content: center; gap: 16px; text-align: center; }}
      .footnote {{ left: 76px; right: 76px; text-align: center; font-size: 40px; font-weight: 700; color: var(--muted); }}

      /* 命盤格（示意） */
      .cell {{ width: {CELL}px; height: {CELL}px; }}
      .cell .fill {{ position: absolute; inset: 0; border-radius: 26px; background: var(--r4); opacity: 0.45; }}
      .cell .dash {{ position: absolute; inset: 0; border-radius: 26px; border: 5px dashed var(--muted); opacity: 0; }}
      .cell.gold .fill {{ background: var(--r3); opacity: 1; }}
      .ktxt {{ left: 0; right: 0; top: 70px; text-align: center; font-size: 52px; font-weight: 900; color: var(--r3); opacity: 0; }}
      .clab {{ left: 0; right: 0; bottom: 20px; text-align: center; font-size: 44px; font-weight: 900; white-space: nowrap; }}
      .star {{ width: 56px; height: 56px; background: var(--r3);
        clip-path: polygon(50% 0%, 61% 39%, 100% 50%, 61% 61%, 50% 100%, 39% 61%, 0% 50%, 39% 39%); }}
      .cell.gold .star {{ background: var(--bg); }}
      .ring {{ border: 10px solid var(--hi); border-radius: 40px; }}

      .bubble {{ border-radius: 48px; padding: 44px 56px; font-size: 60px; font-weight: 900; line-height: 1.3; }}

      #captions {{ position: absolute; left: 76px; right: 76px; top: 1375px; height: 205px; }}
      #captions p {{ position: absolute; inset: 0; display: flex; align-items: flex-end; justify-content: center;
        text-align: center; font-size: 69px; font-weight: 700; line-height: 1.35; text-wrap: balance; opacity: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="49.6" data-width="1080" data-height="1920">
      <div id="sky"></div>

      <audio id="voice" src="voice.mp3" data-start="0" data-duration="48.59" data-track-index="9" data-volume="1"></audio>

      <!-- S1：問感情，先看工作（0–3.72） -->
      <section id="g1" class="clip scene" data-start="0" data-duration="3.72" data-track-index="1">
        <h1 id="s1-title" class="abs title">問感情，先看<span style="color:var(--r3)">工作</span></h1>
        <div id="s1-a" class="abs card" style="left:95px;top:600px;width:330px;height:380px">
          <span class="emo" style="font-size:150px">💞</span><span style="font-size:68px;font-weight:900">感情</span>
        </div>
        <div id="s1-arrow" class="abs" style="left:450px;top:770px;width:180px;height:44px">
          <div class="abs" style="left:0;right:36px;top:16px;height:12px;border-radius:6px;background:var(--r3)"></div>
          <div class="abs" style="right:0;top:0;width:0;height:0;border-top:22px solid transparent;border-bottom:22px solid transparent;border-left:40px solid var(--r3)"></div>
        </div>
        <div id="s1-b" class="abs card" style="left:655px;top:600px;width:330px;height:380px;background:var(--r3);color:var(--bg)">
          <span class="emo" style="font-size:150px">💼</span><span style="font-size:68px;font-weight:900">工作</span>
        </div>
      </section>

      <!-- S2：夫妻宮空的？（3.72–7.96）字幕為主 -->
      <section id="g2" class="clip scene" data-start="3.72" data-duration="4.24" data-track-index="1">
        <div id="s2-cell" class="abs" style="left:390px;top:560px;width:300px;height:300px">
          <div id="s2-fill" class="abs" style="inset:0;border-radius:36px;background:var(--r4);opacity:0.45"></div>
          <div id="s2-dash" class="abs" style="inset:0;border-radius:36px;border:6px dashed var(--muted)"></div>
          <div class="abs" style="left:0;right:0;top:112px;text-align:center;font-size:60px;font-weight:900">夫妻宮</div>
          <div id="s2-q" class="abs badge" style="right:-34px;top:-40px">?</div>
        </div>
        <div id="s2-emo" class="abs emo" style="left:740px;top:880px;font-size:130px">😰</div>
      </section>

      <!-- S3：14 主星 → 12 宮（7.96–17.88） -->
      <section id="g3" class="clip scene" data-start="7.96" data-duration="9.92" data-track-index="1">
        <h1 id="s3-title" class="abs title">14 主星 → 12 宮</h1>
        {grid("a", extra=s3extra)}
        {"".join(stars)}
        <div id="s3-ring" class="abs ring" style="left:{rx-17}px;top:{ry-17}px;width:{CELL+34}px;height:{CELL+34}px"></div>
        <div id="s3-fn" class="abs footnote" style="top:1290px">空宮很常見，不代表沒有感情</div>
      </section>

      <!-- S4：空宮 → 借對宮（17.88–29.78） -->
      <section id="g4" class="clip scene" data-start="17.88" data-duration="11.9" data-track-index="1">
        <h1 id="s4-title" class="abs title">空宮 → 借對宮</h1>
        {grid("b", extra=s4extra)}
        <svg id="s4-line" class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920">
          <line x1="{c7[0]-14}" y1="{c7[1]-115}" x2="{c1[0]+14}" y2="{c1[1]+115}" stroke="#d9b36c" stroke-width="10" stroke-dasharray="4 22" stroke-linecap="round" />
        </svg>
        <div id="s4-fly" class="abs star" style="left:{c7[0]-28}px;top:{c7[1]-28-41}px"></div>
        <div id="s4-eq" class="abs" data-layout-allow-overlap style="left:0;right:0;top:930px;text-align:center"><span class="pill">官祿宮 ＝ 工作</span></div>
        <div id="s4-fn" class="abs footnote" style="top:1290px">問感情，也看工作</div>
      </section>

      <!-- S5：換個問法（29.78–37.76） -->
      <section id="g5" class="clip scene" data-start="29.78" data-duration="7.98" data-track-index="1">
        <div id="s5-a" class="abs bubble" style="left:75px;top:480px;background:var(--r4);color:var(--ink)">什麼時候會有對象？
          <div id="s5-x" class="abs badge" style="right:-30px;top:-40px;background:var(--r1);color:var(--ink)">✕</div>
        </div>
        <div id="s5-b" class="abs bubble" style="right:75px;top:820px;background:var(--r3);color:var(--bg)">工作一忙，感情就冷？
          <div id="s5-v" class="abs badge" style="right:-30px;top:-40px">✓</div>
        </div>
      </section>

      <!-- S6：豪說星宅（37.76–42.80）字幕為主 -->
      <section id="g6" class="clip scene" data-start="37.76" data-duration="5.04" data-track-index="1">
        <div id="s6-name" class="abs" style="left:0;right:0;top:620px;text-align:center;font-size:130px;font-weight:900;color:var(--r3);letter-spacing:0.06em">豪說星宅</div>
        <div id="s6-sub" class="abs" style="left:0;right:0;top:820px;text-align:center;font-size:54px;font-weight:700;color:var(--muted)">紫微斗數・居家風水</div>
      </section>

      <!-- S7：CTA（42.80–49.60） -->
      <section id="g7" class="clip scene" data-start="42.8" data-duration="6.8" data-track-index="1">
        <div id="s7-name" class="abs" style="left:0;right:0;top:250px;text-align:center"><span class="pill" style="font-size:48px">豪說星宅</span></div>
        <div id="s7-q" class="abs" data-cta="question" style="left:212px;width:656px;top:400px;text-align:center;font-size:88px;font-weight:900;line-height:1.3">想知道你的命盤在說什麼嗎？</div>
        <div id="s7-card" class="abs" style="left:110px;top:720px;width:860px;height:380px;border-radius:48px;background:var(--hi);color:var(--bg);display:flex;align-items:center;justify-content:center;gap:28px">
          <span class="emo" style="font-size:110px">💬</span>
          <span style="font-size:84px;font-weight:900">留言</span>
          <span id="s7-kw" data-cta="keyword" style="display:inline-block;background:var(--r3);border-radius:40px;padding:10px 40px;font-size:130px;font-weight:900;line-height:1.15">命盤</span>
        </div>
        <div id="s7-act" class="abs" data-cta="action-tail" style="left:65px;right:65px;top:1160px;text-align:center;font-size:60px;font-weight:700">我私訊你預約方式！</div>
      </section>

      <div id="captions" class="clip" data-start="0" data-duration="49.6" data-track-index="5" data-hide-from="42.8">
        <!-- CAPTIONS:BEGIN -->
        <!-- CAPTIONS:END -->
      </div>
    </div>

    <script>
      const tl = gsap.timeline({{ paused: true }});
      const fadeUp = (s, t) => tl.fromTo(s, {{ opacity: 0, y: 22 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power2.out" }}, t);
      const slideIn = (s, t, dx = -54) => tl.fromTo(s, {{ opacity: 0, x: dx }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power2.out" }}, t);
      const pop = (s, t) => tl.fromTo(s, {{ opacity: 0, y: -86, scale: 0.6 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(2.2)" }}, t);
      const fadeIn = (s, t, d = 0.35) => tl.fromTo(s, {{ opacity: 0 }}, {{ opacity: 1, duration: d, ease: "none" }}, t);
      const fadeTo = (s, t, to) => tl.to(s, {{ opacity: to, duration: 0.35, ease: "none" }}, t);
      const breathe = (s, t, end, scale = 1.025) => {{
        const n = Math.max(1, Math.floor((end - t) / 1.1));
        tl.to(s, {{ scale, duration: 0.55, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }}, t);
      }};

      // S1（標題第 0 格就在）
      pop("#s1-a", 0.52);
      tl.fromTo("#s1-arrow", {{ opacity: 0, scaleX: 0, transformOrigin: "0% 50%" }}, {{ opacity: 1, scaleX: 1, duration: 0.45, ease: "power2.out" }}, 2.1);
      pop("#s1-b", 2.54);

      // S2
      gsap.set(["#s2-cell", "#s2-dash", "#s2-q", "#s2-emo"], {{ opacity: 0 }});
      pop("#s2-cell", 5.5);
      fadeTo("#s2-fill", 6.3, 0);
      fadeIn("#s2-dash", 6.3);
      pop("#s2-q", 6.3);
      pop("#s2-emo", 7.08);

      // S3
      fadeUp("#s3-title", 8.0);
      for (let i = 0; i < 12; i++) fadeIn("#a" + i, 8.3 + i * 0.05);
      gsap.set(".star[id^=st]", {{ opacity: 0 }});
      for (let k = 0; k < 14; k++) tl.fromTo("#st" + k, {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, 9.15 + k * 0.04);
      {chr(10).join("      "+m for m in moves).strip()}
      gsap.set(["#s3-ring", "#s3-fn"], {{ opacity: 0 }});
      fadeIn("#s3-ring", 13.14);
      breathe("#s3-ring", 13.4, 14.6, 1.03);
      fadeTo("#s3-ring", 14.6, 0);
      ["#a1", "#a8"].forEach((c) => {{ fadeTo(c + " .fill", 14.72, 0); fadeIn(c + " .dash", 14.72); fadeUp(c + " .ktxt", 15.88); }});
      fadeIn("#s3-fn", 15.18);

      // S4
      fadeUp("#s4-title", 17.92);
      for (let i = 0; i < 12; i++) fadeIn("#b" + i, 18.2 + i * 0.04);
      gsap.set("#b1 .fill", {{ opacity: 0 }});
      gsap.set("#b1 .dash", {{ opacity: 1 }});
      gsap.set(["#s4-line", "#s4-fly", "#s4-lab1", "#s4-lab7", "#s4-eq", "#s4-fn"], {{ opacity: 0 }});
      tl.to("#b7 .fill", {{ backgroundColor: "#d9b36c", opacity: 1, duration: 0.4 }}, 19.76);
      tl.to("#b7 .star", {{ backgroundColor: "#1a1f3a", duration: 0.4 }}, 19.76);
      fadeIn("#s4-line", 19.76, 0.5);
      tl.fromTo("#s4-fly", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 20.76);
      tl.to("#s4-fly", {{ x: {c1[0]-c7[0]}, y: {c1[1]-c7[1]}, duration: 0.9, ease: "power2.inOut" }}, 20.8);
      fadeTo("#s4-fly", 21.7, 0.6);
      fadeUp("#s4-lab1", 21.76);
      fadeUp("#s4-lab7", 23.92);
      pop("#s4-eq", 25.44);
      breathe("#b1", 26.94, 29.1, 1.06);
      breathe("#b7", 28.4, 29.6, 1.06);
      fadeIn("#s4-fn", 26.94);

      // S5
      slideIn("#s5-a", 30.74);
      gsap.set(["#s5-x", "#s5-v"], {{ opacity: 0 }});
      pop("#s5-x", 32.4);
      fadeTo("#s5-a", 32.6, 0.5);
      slideIn("#s5-b", 33.62, 54);
      pop("#s5-v", 36.6);

      // S6
      fadeUp("#s6-name", 38.16);
      fadeUp("#s6-sub", 39.68);

      // S7 CTA
      fadeUp("#s7-name", 42.85);
      fadeUp("#s7-q", 42.95);
      pop("#s7-card", 45.16);
      breathe("#s7-kw", 45.6, 49.5, 1.06);
      fadeUp("#s7-act", 46.48);

      // 字幕
      const hideFrom = +document.getElementById("captions").dataset.hideFrom || Infinity;
      document.querySelectorAll("#captions p").forEach((p) => {{
        const s = +p.dataset.s, e = Math.min(+p.dataset.e, hideFrom);
        if (s >= hideFrom) return;
        tl.set(p, {{ opacity: 1 }}, s);
        tl.set(p, {{ opacity: 0 }}, e);
      }});

      tl.set({{}}, {{}}, 49.6);
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT, "w", encoding="utf-8").write(html)
