"""把音效混進人聲。用法：python3 mix.py <人聲檔> <sfx 資料夾> <cues.txt> <輸出 wav> [--gain-db -18]
cues.txt 每行：秒數 音效名稱 [額外增益 dB]
"""
import sys, wave, subprocess, numpy as np
SR = 44100
voice_path, sfx_dir, cues_path, out = sys.argv[1:5]
gain_db = float(sys.argv[sys.argv.index("--gain-db") + 1]) if "--gain-db" in sys.argv else -18
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", voice_path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.int16).astype(np.float64) / 32767
cache = {}
def load(n):
    if n not in cache:
        with wave.open(f"{sfx_dir}/{n}.wav") as w:
            cache[n] = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32767
    return cache[n]
mix = v.copy()
for line in open(cues_path, encoding="utf-8"):
    p = line.split("#")[0].split()
    if not p: continue
    s, name = float(p[0]), p[1]; g = 10 ** ((gain_db + (float(p[2]) if len(p) > 2 else 0)) / 20)
    x = load(name) * g; i = int(s * SR); j = min(len(mix), i + len(x))
    if i < len(mix): mix[i:j] += x[: j - i]
peak = np.abs(mix).max()
if peak > 0.98: mix *= 0.98 / peak
with wave.open(out, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print(f"混入 {sum(1 for l in open(cues_path) if l.split('#')[0].strip())} 個音效 → {out}")
