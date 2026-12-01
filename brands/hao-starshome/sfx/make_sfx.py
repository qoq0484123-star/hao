"""合成品牌音效（不用外部素材，沒有版權問題）。
用法：python3 make_sfx.py <輸出資料夾>   → 產生 whoosh/pop/ding/wind/click/thud/sparkle/sweep.wav（44.1kHz 單聲道）
"""
import sys, wave, numpy as np
SR = 44100
rng = np.random.default_rng(7)
def t(d): return np.arange(int(SR * d)) / SR
def lowpass(x, fc):
    fc = np.broadcast_to(fc, x.shape); y = np.zeros_like(x); a = 0.0
    for i in range(len(x)):
        k = 1 - np.exp(-2 * np.pi * fc[i] / SR); a += k * (x[i] - a); y[i] = a
    return y
def norm(x, peak=0.9): return x / (np.abs(x).max() + 1e-9) * peak
def whoosh():
    d = 0.5; tt = t(d); env = np.sin(np.pi * tt / d) ** 2
    fc = 400 + 2600 * np.sin(np.pi * tt / d) ** 2
    return norm(lowpass(rng.standard_normal(len(tt)), fc) * env, 0.7)
def pop():
    tt = t(0.12); f = 700 * np.exp(-tt * 18) + 250
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 40))
def ding():
    tt = t(1.2)
    x = np.sin(2*np.pi*1318.5*tt) + 0.35*np.sin(2*np.pi*2637*tt) + 0.15*np.sin(2*np.pi*3955*tt)
    return norm(x * np.exp(-tt * 4.5) * (1 - np.exp(-tt * 400)), 0.8)
def wind():
    d = 1.4; tt = t(d); env = np.sin(np.pi * tt / d) ** 1.5
    fc = 300 + 500 * np.sin(np.pi * tt / d * 2) ** 2
    return norm(lowpass(rng.standard_normal(len(tt)), fc) * env, 0.8)
def click():
    tt = t(0.16); x = np.zeros(len(tt))
    for s, a in ((0, 1), (0.07, 0.6)):
        i = int(s * SR); n = int(0.012 * SR)
        x[i:i+n] += a * rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 300)
    return norm(x - lowpass(x, 800), 0.8)
def thud():
    tt = t(0.6); f = 90 * np.exp(-tt * 4) + 40
    x = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-tt * 7) + 0.3*lowpass(rng.standard_normal(len(tt)), 200) * np.exp(-tt*20)
    return norm(x, 0.95)
def sparkle():
    tt = t(1.4); x = np.zeros(len(tt))
    for k, f in enumerate((2093, 2637, 3136, 4186)):
        s = int(k * 0.07 * SR); tk = tt[: len(tt) - s]
        x[s:] += np.sin(2*np.pi*f*tk) * np.exp(-tk * 5) * (1 - np.exp(-tk*500))
    return norm(x, 0.7)
def sweep():
    d = 0.9; tt = t(d); f = 220 + 220 * tt / d
    return norm(np.sin(2*np.pi*np.cumsum(f)/SR) * np.sin(np.pi*tt/d)**2, 0.5)
def save(path, x):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
if __name__ == "__main__":
    out = sys.argv[1]
    for name, fn in dict(whoosh=whoosh, pop=pop, ding=ding, wind=wind, click=click, thud=thud, sparkle=sparkle, sweep=sweep).items():
        save(f"{out}/{name}.wav", fn())
    print("ok")
