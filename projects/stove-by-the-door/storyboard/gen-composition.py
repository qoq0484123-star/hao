# 產生 composition/index.html（開門見灶）。用法：python3 gen-composition.py <輸出路徑>
import sys
OUT = sys.argv[1]
EYE = (540, 1205)
def cone(tx, ty, w=110):
    return f"{EYE[0]-14},{EYE[1]} {EYE[0]+14},{EYE[1]} {tx+w//2},{ty} {tx-w//2},{ty}"
def card(id_, x, y, emo, lab, bg, fg="var(--ink)", w=180, h=180):
    return (f'<div id="{id_}" class="abs obj" style="left:{x-w//2}px;top:{y-h//2}px;width:{w}px;height:{h}px;background:{bg};color:{fg}">'
            f'<span class="emo" style="font-size:72px">{emo}</span><span>{lab}</span></div>')
def plan(p, kitchen=False):
    s = [f'<div id="{p}-wall" class="abs wall"></div>',
         f'<div id="{p}-door" class="abs door"></div>',
         f'<div class="abs doorlab">大門</div>']
    if kitchen:
        s.append(f'<div id="{p}-kz" class="abs" style="left:98px;top:408px;width:884px;height:232px;border-radius:18px;background:rgba(217,179,108,0.22)"></div>')
    s += [card(f"{p}-stove", 540, 510, "🔥", "爐台", "var(--r1)"),
          card(f"{p}-sink", 245, 510, "🚰🧊", "流理台／冰箱", "var(--r4)", w=250),
          card(f"{p}-table", 250, 860, "🍽️", "餐桌", "rgba(217,179,108,0.35)"),
          card(f"{p}-sofa", 840, 1120, "🛋️", "客廳", "rgba(107,114,148,0.6)")]
    return "\n        ".join(s)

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
      :root {{ --bg: #1a1f3a; --ink: #f4f1e8; --hi: #fff6de; --muted: #a7abc4;
        --r1: #d9644a; --r2: #8fa8c8; --r3: #d9b36c; --r4: #6b7294; --soft: rgba(244,241,232,0.1); }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--bg); }}
      body {{ font-family: "Noto Sans TC", "Noto Color Emoji", sans-serif; color: var(--ink); -webkit-font-smoothing: antialiased; }}
      #root {{ position: relative; width: 1080px; height: 1920px; background: var(--bg); overflow: hidden; }}
      #sky {{ position: absolute; inset: 0; opacity: 0.35; background-image:
          radial-gradient(2px 2px at 120px 140px, #fff6de 50%, transparent 51%), radial-gradient(3px 3px at 930px 260px, #fff6de 50%, transparent 51%),
          radial-gradient(2px 2px at 60px 1350px, #fff6de 50%, transparent 51%), radial-gradient(3px 3px at 300px 1700px, #fff6de 50%, transparent 51%),
          radial-gradient(2px 2px at 820px 1820px, #fff6de 50%, transparent 51%), radial-gradient(2px 2px at 520px 90px, #fff6de 50%, transparent 51%); }}
      .scene {{ position: absolute; inset: 0; }}
      .abs {{ position: absolute; }}
      .emo {{ font-family: "Noto Color Emoji", sans-serif; line-height: 1; }}
      .title {{ left: 65px; right: 65px; top: 210px; font-size: 96px; font-weight: 900; letter-spacing: 0.02em; line-height: 1.2; white-space: nowrap; }}
      .pill {{ display: inline-flex; align-items: center; gap: 10px; white-space: nowrap; background: var(--hi); color: var(--bg);
        border-radius: 999px; padding: 12px 32px; font-size: 42px; font-weight: 900; line-height: 1.2; }}
      .badge {{ width: 86px; height: 86px; border-radius: 50%; background: var(--hi); color: var(--bg);
        display: grid; place-items: center; font-size: 62px; font-weight: 900; line-height: 1; }}
      .card {{ background: var(--soft); border-radius: 36px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px; text-align: center; }}
      .wall {{ left: 90px; top: 400px; width: 900px; height: 870px; border: 8px solid rgba(244,241,232,0.4); border-radius: 26px; }}
      .door {{ left: 470px; top: 1258px; width: 140px; height: 24px; background: var(--bg); border-left: 8px solid var(--r3); border-right: 8px solid var(--r3); }}
      .doorlab {{ left: 440px; width: 200px; top: 1286px; text-align: center; font-size: 38px; font-weight: 700; color: var(--muted); }}
      .obj {{ border-radius: 26px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; font-size: 36px; font-weight: 900; }}
      .lab {{ left: 660px; }}
      #captions {{ position: absolute; left: 76px; right: 76px; top: 1375px; height: 205px; }}
      #captions p {{ position: absolute; inset: 0; display: flex; align-items: flex-end; justify-content: center;
        text-align: center; font-size: 69px; font-weight: 700; line-height: 1.35; text-wrap: balance; opacity: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="55" data-width="1080" data-height="1920">
      <div id="sky"></div>
      <audio id="voice" src="voice.mp3" data-start="0" data-duration="55" data-track-index="9" data-volume="1"></audio>

      <!-- S1（0–3.24） -->
      <section id="g1" class="clip scene" data-start="0" data-duration="3.24" data-track-index="1">
        <h1 class="abs title">開門見廚＝不能買？</h1>
        {plan("p1", kitchen=True)}
        <div id="s1-q" class="abs badge" style="left:880px;top:350px">?</div>
      </section>

      <!-- S2（3.24–8.00） -->
      <section id="g2" class="clip scene" data-start="3.24" data-duration="4.76" data-track-index="1">
        <div id="s2-a" class="abs card" style="left:85px;top:560px;width:430px;height:440px">
          <span class="emo" style="font-size:150px">🙋</span><span style="font-size:58px;font-weight:900">自己介意？</span></div>
        <div id="s2-b" class="abs card" style="left:565px;top:560px;width:430px;height:440px">
          <span class="emo" style="font-size:120px">👴👵</span><span style="font-size:58px;font-weight:900">家人交代？</span></div>
      </section>

      <!-- S3（8.00–26.16） -->
      <section id="g3" class="clip scene" data-start="8" data-duration="18.16" data-track-index="1">
        <h1 id="s3-title" class="abs title">站在門口看第一眼</h1>
        {plan("p3")}
        <svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920">
          <polygon id="cone1" points="{cone(540, 600)}" fill="#d9b36c" fill-opacity="0.38" />
          <polygon id="cone2" points="{cone(260, 600, 150)}" fill="#d9b36c" fill-opacity="0.38" />
          <polygon id="cone3" points="{cone(320, 905)}" fill="#d9b36c" fill-opacity="0.38" />
        </svg>
        <div id="s3-eye" class="abs emo" style="left:500px;top:1170px;font-size:80px">👀</div>
        <div id="lab1" class="abs lab" style="top:700px"><span class="pill" style="background:var(--r1);color:var(--ink)">① 開門見灶</span></div>
        <div id="lab2" class="abs lab" style="top:800px"><span class="pill" style="background:var(--r4);color:var(--ink)">② 流理台／冰箱</span></div>
        <div id="lab3" class="abs lab" style="top:900px"><span class="pill" style="background:var(--r3)">③ 只看到餐桌</span></div>
      </section>

      <!-- S4（26.16–40.66） -->
      <section id="g4" class="clip scene" data-start="26.16" data-duration="14.5" data-track-index="1">
        <h1 id="s4-title" class="abs title">再多看兩件事</h1>
        {plan("p4")}
        <svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920">
          <path id="smoke-line" d="M 610 610 C 700 760, 760 900, 820 1020" fill="none" stroke="#a7abc4" stroke-width="9" stroke-dasharray="6 20" stroke-linecap="round" />
          <polygon id="cone4" points="{cone(540, 600)}" fill="#d9b36c" fill-opacity="0.38" />
          <polygon id="cone5" points="{cone(540, 1150, 60)}" fill="#d9b36c" fill-opacity="0.38" />
        </svg>
        <div id="s4-smoke" class="abs emo" style="left:600px;top:560px;font-size:80px">💨</div>
        <div id="s4-smlab" class="abs" style="left:640px;top:720px"><span class="pill" style="background:var(--r4);color:var(--ink)">油煙往哪跑？</span></div>
        <div id="s4-bag" class="abs emo" style="left:370px;top:1150px;font-size:80px">🛍️</div>
        <div id="s4-shelf" class="abs" style="left:110px;top:1080px;width:240px;height:150px;border:5px dashed var(--muted);border-radius:20px;display:grid;place-items:center;font-size:40px;font-weight:900;color:var(--muted)">放東西？</div>
        <div id="s4-cab" class="abs" style="left:430px;top:1080px;width:220px;height:70px;border-radius:14px;background:var(--r4);display:grid;place-items:center;font-size:38px;font-weight:900">玄關櫃</div>
        <div id="s4-cablab" class="abs" style="left:100px;top:980px"><span class="pill">玄關櫃擋視線</span></div>
      </section>

      <!-- S5（40.66–44.08） -->
      <section id="g5" class="clip scene" data-start="40.66" data-duration="3.42" data-track-index="1">
        <div id="s5-home" class="abs emo" style="left:0;right:0;top:640px;text-align:center;font-size:220px">🏠</div>
      </section>

      <!-- S6（44.08–48.72） -->
      <section id="g6" class="clip scene" data-start="44.08" data-duration="4.64" data-track-index="1">
        <div id="s6-name" class="abs" style="left:0;right:0;top:620px;text-align:center;font-size:130px;font-weight:900;color:var(--r3);letter-spacing:0.06em">豪說星宅</div>
        <div id="s6-sub" class="abs" style="left:0;right:0;top:820px;text-align:center;font-size:54px;font-weight:700;color:var(--muted)">紫微斗數・居家風水</div>
      </section>

      <!-- S7 CTA（48.72–55.00） -->
      <section id="g7" class="clip scene" data-start="48.72" data-duration="6.28" data-track-index="1">
        <div id="s7-name" class="abs" style="left:0;right:0;top:250px;text-align:center"><span class="pill" style="font-size:48px">豪說星宅</span></div>
        <div id="s7-q" class="abs" data-cta="question" style="left:212px;width:656px;top:400px;text-align:center;font-size:88px;font-weight:900;line-height:1.3">想讓我幫你看看家裡的格局嗎？</div>
        <div id="s7-card" class="abs" style="left:110px;top:780px;width:860px;height:380px;border-radius:48px;background:var(--hi);color:var(--bg);display:flex;align-items:center;justify-content:center;gap:28px">
          <span class="emo" style="font-size:110px">💬</span>
          <span style="font-size:84px;font-weight:900">留言</span>
          <span id="s7-kw" data-cta="keyword" style="display:inline-block;background:var(--r3);border-radius:40px;padding:10px 40px;font-size:130px;font-weight:900;line-height:1.15">格局</span>
        </div>
        <div id="s7-act" class="abs" data-cta="action-tail" style="left:65px;right:65px;top:1210px;text-align:center;font-size:60px;font-weight:700">我私訊你預約方式！</div>
      </section>

      <div id="captions" class="clip" data-start="0" data-duration="55" data-track-index="5" data-hide-from="48.72">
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
      const grow = (s, t) => tl.fromTo(s, {{ opacity: 0, scaleY: 0, transformOrigin: "50% 100%" }}, {{ opacity: 1, scaleY: 1, duration: 0.5, ease: "power2.out" }}, t);
      const breathe = (s, t, end, scale = 1.025) => {{
        const n = Math.max(1, Math.floor((end - t) / 1.1));
        tl.to(s, {{ scale, duration: 0.55, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }}, t);
      }};

      // S1：標題與平面圖第 0 格就在
      gsap.set(["#p1-kz", "#s1-q"], {{ opacity: 0 }});
      fadeIn("#p1-kz", 0.78);
      pop("#s1-q", 2.0);

      // S2
      pop("#s2-a", 5.16);
      pop("#s2-b", 6.36);

      // S3
      gsap.set(["#cone1", "#cone2", "#cone3", "#s3-eye", "#lab1", "#lab2", "#lab3"], {{ opacity: 0 }});
      fadeUp("#s3-title", 8.05);
      fadeIn("#g3 .wall", 8.2); fadeIn("#g3 .door", 8.2); fadeIn("#g3 .doorlab", 8.2);
      ["#p3-stove", "#p3-sink", "#p3-table", "#p3-sofa"].forEach((s, i) => fadeIn(s, 8.4 + i * 0.15));
      pop("#s3-eye", 9.16);
      grow("#cone1", 12.86);
      breathe("#p3-stove", 13.46, 16.6, 1.05);
      slideIn("#lab1", 15.6, 54);
      fadeTo("#cone1", 18.08, 0.12);
      grow("#cone2", 18.08);
      slideIn("#lab2", 18.6, 54);
      fadeTo("#cone2", 22.72, 0.12);
      grow("#cone3", 22.72);
      slideIn("#lab3", 23.34, 54);

      // S4
      gsap.set(["#smoke-line", "#cone4", "#cone5", "#s4-smoke", "#s4-smlab", "#s4-bag", "#s4-shelf", "#s4-cab", "#s4-cablab"], {{ opacity: 0 }});
      fadeUp("#s4-title", 26.2);
      pop("#s4-smoke", 30.3);
      fadeIn("#smoke-line", 30.9, 0.6);
      fadeUp("#s4-smlab", 31.6);
      breathe("#p4-sofa", 31.6, 32.9, 1.05);
      pop("#s4-bag", 33.82);
      fadeIn("#s4-shelf", 34.98);
      grow("#cone4", 37.42);
      slideIn("#s4-cab", 38.42);
      fadeTo("#cone4", 39.24, 0);
      fadeIn("#cone5", 39.24);
      fadeUp("#s4-cablab", 39.3);

      // S5、S6
      pop("#s5-home", 41.0);
      fadeUp("#s6-name", 44.44);
      fadeUp("#s6-sub", 45.72);

      // S7 CTA
      fadeUp("#s7-name", 48.76);
      fadeUp("#s7-q", 48.8);
      pop("#s7-card", 51.44);
      breathe("#s7-kw", 51.9, 54.9, 1.06);
      fadeUp("#s7-act", 52.38);

      const hideFrom = +document.getElementById("captions").dataset.hideFrom || Infinity;
      document.querySelectorAll("#captions p").forEach((p) => {{
        const s = +p.dataset.s, e = Math.min(+p.dataset.e, hideFrom);
        if (s >= hideFrom) return;
        tl.set(p, {{ opacity: 1 }}, s);
        tl.set(p, {{ opacity: 0 }}, e);
      }});
      tl.set({{}}, {{}}, 55);
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT, "w", encoding="utf-8").write(html)
