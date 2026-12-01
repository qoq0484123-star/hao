# 產生 composition/index.html（擺床先看 3 處）。用法：python3 gen-composition.py <輸出路徑>
import sys, os
OUT = sys.argv[1]
ICON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../brands/hao-starshome/icons")
ic = lambda n: open(f"{ICON}/{n}.svg").read()
DUR = 55.3
RX, RY, RW, RH = 100, 420, 880, 780          # 房間
BX, BY, BS = 290, 430, 300                    # 床（bed.svg 300x300）
BG_A = ("background-color:#1a1f3a;background-image:"
  "linear-gradient(rgba(143,168,200,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(143,168,200,.07) 2px,transparent 2px),"
  "linear-gradient(rgba(143,168,200,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(143,168,200,.035) 1px,transparent 1px),"
  "radial-gradient(ellipse at 50% 30%,#26305a 0%,#1a1f3a 60%,#12152a 100%);"
  "background-size:120px 120px,120px 120px,30px 30px,30px 30px,100% 100%")
BG_C = ('<svg class="abs" style="left:0;top:0" width="1080" height="1920"><defs>'
 '<filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 .95  0 0 0 0 .85  0 0 0 .09 0"/></filter>'
 '<radialGradient id="glow" cx="85%" cy="8%" r="55%"><stop offset="0" stop-color="#d9b36c" stop-opacity=".28"/><stop offset="1" stop-color="#d9b36c" stop-opacity="0"/></radialGradient>'
 '<radialGradient id="glow2" cx="5%" cy="95%" r="50%"><stop offset="0" stop-color="#8fa8c8" stop-opacity=".16"/><stop offset="1" stop-color="#8fa8c8" stop-opacity="0"/></radialGradient>'
 '<radialGradient id="vig" cx="50%" cy="45%" r="80%"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient></defs>'
 '<rect width="1080" height="1920" fill="#1a1f3a"/><rect width="1080" height="1920" fill="url(#glow)"/><rect width="1080" height="1920" fill="url(#glow2)"/>'
 '<rect width="1080" height="1920" filter="url(#n)"/><rect width="1080" height="1920" fill="url(#vig)"/></svg>')

room = f'''<div class="abs" style="left:{RX}px;top:{RY}px;width:{RW}px;height:{RH}px;border:8px solid rgba(244,241,232,.4);border-radius:22px"></div>
        <div id="win" class="abs" style="left:300px;top:{RY-6}px;width:280px;height:20px;background:#1a1f3a;border:5px solid #8fa8c8;border-left-width:8px;border-right-width:8px"></div>
        <div class="abs" style="left:300px;width:280px;top:{RY-58}px;text-align:center;font-size:36px;font-weight:700;color:var(--muted)">窗</div>
        <div class="abs" style="left:360px;top:{RY+RH-8}px;width:160px;height:16px;background:#1a1f3a"></div>
        <svg id="door" class="abs" style="left:0;top:0;overflow:visible" width="1080" height="1920">
          <path d="M360 {RY+RH} V{RY+RH-150}" stroke="#d9b36c" stroke-width="8" stroke-linecap="round"/>
          <path d="M360 {RY+RH-150} A160 160 0 0 1 520 {RY+RH}" stroke="#d9b36c" stroke-width="5" stroke-dasharray="4 14" fill="none"/>
        </svg>
        <div class="abs" style="left:540px;top:{RY+RH+14}px;font-size:36px;font-weight:700;color:var(--muted)">房門</div>
        <div id="bed" class="abs" style="left:{BX}px;top:{BY}px;width:{BS}px;height:{BS}px">{ic("bed")}</div>
        <div id="beam" class="abs" style="left:{RX+8}px;top:468px;width:{RW-16}px;height:52px;border:5px dashed #a7abc4;border-radius:6px"></div>
        <div class="abs" style="left:{RX+20}px;top:476px;font-size:32px;font-weight:700;color:var(--muted)">橫樑</div>'''

def badge(id_, x, y, n): return f'<div id="{id_}" class="abs seal" style="left:{x-42}px;top:{y-42}px">{n}</div>'
def label(id_, y, txt, bg, fg="var(--ink)"): return f'<div id="{id_}" class="abs" style="left:610px;top:{y}px"><span class="pill" style="background:{bg};color:{fg}">{txt}</span></div>'
def mini(id_, x, icon, txt): return (f'<div id="{id_}" class="abs card" style="left:{x}px;top:560px;width:290px;height:380px">'
    f'<div style="width:190px;height:190px">{ic(icon)}</div><span style="font-size:48px;font-weight:900">{txt}</span></div>')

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
      :root {{ --bg: #1a1f3a; --ink: #f4f1e8; --hi: #fff6de; --muted: #a7abc4;
        --r1: #d9644a; --r2: #8fa8c8; --r3: #d9b36c; --r4: #6b7294; --soft: rgba(244,241,232,0.08); }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--bg); }}
      body {{ font-family: "Noto Sans TC", sans-serif; color: var(--ink); -webkit-font-smoothing: antialiased; }}
      #root {{ position: relative; width: 1080px; height: 1920px; background: var(--bg); overflow: hidden; }}
      .scene {{ position: absolute; inset: 0; }}
      .abs {{ position: absolute; }}
      svg {{ display: block; }}
      .title {{ left: 65px; right: 65px; top: 210px; font-size: 100px; font-weight: 900; letter-spacing: 0.02em; line-height: 1.2; white-space: nowrap; }}
      .pill {{ display: inline-flex; align-items: center; white-space: nowrap; border-radius: 999px; padding: 12px 30px; font-size: 42px; font-weight: 900; line-height: 1.2; }}
      .seal {{ width: 84px; height: 84px; border-radius: 50%; background: var(--r3); color: var(--bg); display: grid; place-items: center; font-size: 50px; font-weight: 900; }}
      .card {{ background: var(--soft); border: 3px solid rgba(217,179,108,.35); border-radius: 36px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 20px; }}
      .ripple {{ width: 120px; height: 120px; border-radius: 50%; border: 6px solid var(--r3); }}
      #captions {{ position: absolute; left: 76px; right: 76px; top: 1375px; height: 205px; }}
      #captions p {{ position: absolute; inset: 0; display: flex; align-items: flex-end; justify-content: center;
        text-align: center; font-size: 69px; font-weight: 700; line-height: 1.35; text-wrap: balance; opacity: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <audio id="voice" src="voice-sfx.m4a" data-start="0" data-duration="54.5" data-track-index="9" data-volume="1"></audio>

      <section id="bgA" class="clip scene" data-start="0" data-duration="43.52" data-track-index="0" style="{BG_A}"></section>
      <section id="bgC" class="clip scene" data-start="43.52" data-duration="{DUR-43.52:.2f}" data-track-index="0">{BG_C}</section>

      <!-- S1＋S2：平面圖（0–32.34） -->
      <section id="g1" class="clip scene" data-start="0" data-duration="32.34" data-track-index="1">
        <h1 class="abs title">擺床先看 3 處</h1>
        {room}
        <svg id="fx" class="abs" style="left:0;top:0" width="1080" height="1920">
          <polygon id="light" points="300,428 580,428 545,700 335,700" fill="#d9b36c" fill-opacity=".2"/>
          <g id="wind" stroke="#8fa8c8" stroke-width="6" fill="none" stroke-linecap="round">
            <path d="M370 440 q-15 30 0 60 t0 60"/><path d="M440 440 q-15 30 0 60 t0 60"/><path d="M510 440 q-15 30 0 60 t0 60"/></g>
          <rect id="foot" x="342" y="640" width="196" height="68" rx="10" fill="#d9b36c" fill-opacity=".35"/>
          <polygon id="dcone" points="425,{RY+RH-10} 455,{RY+RH-10} 535,712 345,712" fill="#d9b36c" fill-opacity=".3"/>
        </svg>
        <div id="eye" class="abs" style="left:395px;top:540px;width:90px;height:90px">{ic("eye")}</div>
        <div id="rp1" class="abs ripple" style="left:380px;top:525px"></div>
        <div id="rp2" class="abs ripple" style="left:380px;top:525px"></div>
        <div id="arrows" class="abs" style="left:340px;top:590px;width:200px;text-align:center;font-size:54px;font-weight:900;color:var(--r1);letter-spacing:14px">↓↓↓</div>
        {badge("b1", 650, 420, "①")}{badge("b2", 440, 1258, "②")}{badge("b3", 930, 494, "③")}
        {label("l1", 760, "① 床頭靠窗", "var(--r2)", "var(--bg)")}
        {label("l2", 860, "② 腳對房門", "var(--r3)", "var(--bg)")}
        {label("l3", 960, "③ 床頭壓樑", "var(--r1)")}
        <div id="n1" class="abs" style="left:610px;top:1080px"><span class="pill" style="background:var(--hi);color:var(--bg);font-size:38px">床頭要靠實牆</span></div>
        <div id="n2" class="abs" style="left:610px;top:1080px"><span class="pill" style="background:var(--hi);color:var(--bg);font-size:38px">開門就看到床</span></div>
      </section>

      <!-- S3：避不開也有辦法（32.34–40.26） -->
      <section id="g3" class="clip scene" data-start="32.34" data-duration="7.92" data-track-index="1">
        <h1 id="s3-title" class="abs title">避不開也有辦法</h1>
        {mini("m1", 55, "curtain", "遮光窗簾")}{mini("m2", 395, "drape", "門口拉簾")}{mini("m3", 735, "beambox", "包樑")}
      </section>

      <!-- S4（40.26–43.52） -->
      <section id="g4" class="clip scene" data-start="40.26" data-duration="3.26" data-track-index="1">
        <div id="s4-t" class="abs" style="left:0;right:0;top:700px;text-align:center;font-size:110px;font-weight:900">小調整 <span style="color:var(--r3)">＞</span> 換房子</div>
      </section>

      <!-- S5（43.52–48.68） -->
      <section id="g5" class="clip scene" data-start="43.52" data-duration="5.16" data-track-index="1">
        <div id="s5-name" class="abs" style="left:0;right:0;top:620px;text-align:center;font-size:130px;font-weight:900;color:var(--r3);letter-spacing:0.06em">豪說星宅</div>
        <div id="s5-sub" class="abs" style="left:0;right:0;top:820px;text-align:center;font-size:54px;font-weight:700;color:var(--muted)">紫微斗數・居家風水</div>
      </section>

      <!-- S6 CTA（48.68–55.30） -->
      <section id="g6" class="clip scene" data-start="48.68" data-duration="{DUR-48.68:.2f}" data-track-index="1">
        <div id="s6-name" class="abs" style="left:0;right:0;top:250px;text-align:center"><span class="pill" style="background:var(--hi);color:var(--bg);font-size:48px">豪說星宅</span></div>
        <div id="s6-q" class="abs" data-cta="question" style="left:212px;width:656px;top:400px;text-align:center;font-size:88px;font-weight:900;line-height:1.3">想讓我幫你看看家裡的格局嗎？</div>
        <div id="s6-card" class="abs" style="left:110px;top:780px;width:860px;height:380px;border-radius:48px;background:var(--hi);color:var(--bg);display:flex;align-items:center;justify-content:center;gap:28px">
          <span style="font-size:84px;font-weight:900">留言</span>
          <span id="s6-kw" data-cta="keyword" style="display:inline-block;background:var(--r3);border-radius:40px;padding:10px 40px;font-size:130px;font-weight:900;line-height:1.15">格局</span>
        </div>
        <div id="s6-act" class="abs" data-cta="action-tail" style="left:65px;right:65px;top:1210px;text-align:center;font-size:60px;font-weight:700">我私訊你預約方式！</div>
      </section>

      <div id="captions" class="clip" data-start="0" data-duration="{DUR}" data-track-index="5" data-hide-from="48.68">
        <!-- CAPTIONS:BEGIN -->
        <!-- CAPTIONS:END -->
      </div>
    </div>

    <script>
      const tl = gsap.timeline({{ paused: true }});
      const fadeUp = (s, t) => tl.fromTo(s, {{ opacity: 0, y: 22 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power2.out" }}, t);
      const slideIn = (s, t, dx = 54) => tl.fromTo(s, {{ opacity: 0, x: dx }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power2.out" }}, t);
      const pop = (s, t) => tl.fromTo(s, {{ opacity: 0, y: -60, scale: 0.6 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(2.2)" }}, t);
      const stamp = (s, t) => tl.fromTo(s, {{ opacity: 0, scale: 2.2 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.6)" }}, t);
      const fadeIn = (s, t, d = 0.35) => tl.fromTo(s, {{ opacity: 0 }}, {{ opacity: 1, duration: d, ease: "none" }}, t);
      const fadeTo = (s, t, to) => tl.to(s, {{ opacity: to, duration: 0.35, ease: "none" }}, t);
      const breathe = (s, t, end, scale = 1.04) => {{
        const n = Math.max(1, Math.floor((end - t) / 1.1));
        tl.to(s, {{ scale, duration: 0.55, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }}, t);
      }};

      // S1
      gsap.set(["#b1", "#b2", "#b3", "#eye", "#rp1", "#rp2", "#light", "#wind", "#foot", "#dcone", "#arrows", "#l1", "#l2", "#l3", "#n1", "#n2"], {{ opacity: 0 }});
      stamp("#b1", 1.92); stamp("#b2", 2.10); stamp("#b3", 2.28);
      pop("#eye", 4.64);
      [["#rp1", 5.94], ["#rp2", 6.4]].forEach(([s, t]) => tl.fromTo(s, {{ opacity: 0.9, scale: 0.6 }}, {{ opacity: 0, scale: 4, duration: 1.2, ease: "power1.out", immediateRender: false }}, t));
      // S2 ①
      tl.to(["#b1", "#b2", "#b3", "#eye"], {{ opacity: 0, duration: 0.3 }}, 7.34);
      tl.to("#win", {{ backgroundColor: "#8fa8c8", duration: 0.4 }}, 9.5);
      slideIn("#l1", 9.5);
      fadeUp("#n1", 12.0);
      tl.fromTo("#wind", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 30, duration: 1.0, ease: "sine.inOut" }}, 13.74);
      tl.to("#wind", {{ opacity: 0, duration: 0.5 }}, 15.0);
      fadeIn("#light", 14.44, 0.5);
      // ②
      fadeTo("#n1", 15.64, 0); fadeTo("#light", 15.64, 0.25);
      fadeIn("#foot", 17.78);
      slideIn("#l2", 19.22);
      tl.fromTo("#dcone", {{ opacity: 0, scaleY: 0, transformOrigin: "50% 100%" }}, {{ opacity: 1, scaleY: 1, duration: 0.5, ease: "power2.out" }}, 22.8);
      fadeUp("#n2", 23.3);
      // ③
      fadeTo("#n2", 26.2, 0); fadeTo("#dcone", 25.6, 0.3); fadeTo("#foot", 25.6, 0.3);
      tl.to("#beam", {{ borderColor: "#d9644a", backgroundColor: "rgba(217,100,74,.3)", borderStyle: "solid", duration: 0.4 }}, 28.1);
      slideIn("#l3", 28.1);
      tl.to("#beam", {{ y: 16, duration: 0.18, ease: "power2.in" }}, 31.24);
      tl.to("#beam", {{ y: 0, duration: 0.5, ease: "elastic.out(1,0.4)" }}, 31.42);
      fadeIn("#arrows", 31.3);

      // S3
      fadeUp("#s3-title", 32.4);
      pop("#m1", 35.48); pop("#m2", 37.4); pop("#m3", 38.78);
      // S4
      tl.fromTo("#s4-t", {{ opacity: 0, scale: 0.85 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, 40.5);
      // S5
      tl.fromTo("#s5-name", {{ opacity: 0, scale: 0.9, filter: "blur(8px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.6, ease: "power2.out" }}, 43.88);
      fadeUp("#s5-sub", 45.4);
      // S6
      fadeUp("#s6-name", 48.72); fadeUp("#s6-q", 48.76);
      pop("#s6-card", 51.26); breathe("#s6-kw", 51.7, 55.2, 1.06); fadeUp("#s6-act", 52.42);

      const hideFrom = +document.getElementById("captions").dataset.hideFrom || Infinity;
      document.querySelectorAll("#captions p").forEach((p) => {{
        const s = +p.dataset.s, e = Math.min(+p.dataset.e, hideFrom);
        if (s >= hideFrom) return;
        tl.set(p, {{ opacity: 1 }}, s);
        tl.set(p, {{ opacity: 0 }}, e);
      }});
      tl.set({{}}, {{}}, {DUR});
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT, "w", encoding="utf-8").write(html)
