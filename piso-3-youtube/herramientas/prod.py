#!/usr/bin/env python3
"""Producción de un vídeo a partir de 02_guion.md y 03_escenas.md:
locución (Piper, local), subtítulos .srt, lista de cortes .csv y montaje provisional .mp4."""
import re, sys, os, json, wave, csv, subprocess, unicodedata
import numpy as np
from piper import PiperVoice
from piper.config import SynthesisConfig
from PIL import Image, ImageDraw, ImageFont

guion, escenas, out, titulo, canal, pal = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6]
BG, ACC = pal.split(",")
os.makedirs(out, exist_ok=True)
VOICE = os.path.join(os.path.dirname(__file__), "voices/es_MX-claude-high.onnx")
voice = PiperVoice.load(VOICE)
SR = voice.config.sample_rate
VEL = {"lenta": 1.15, "media": 1.0, "rápida": 0.9}
PAUSE = {"/": 0.3, "//": 0.7, "///": 1.5}

# ---------- 1. Leer el guion ----------
txt = open(guion, encoding="utf-8").read()
body = txt[txt.index("## 0:00"):txt.index("## Fuentes")]
paras = []  # {sec, vel, pantalla, text}
sec = ""
for block in re.split(r"\n\s*\n", body):
    block = block.strip()
    if not block or block.startswith("---"): continue
    if block.startswith("## "):
        sec = block[3:].split("\n")[0]; rest = block.split("\n", 1)[1:]
        if not rest: continue
        block = rest[0].strip()
    vel = re.search(r"\[VEL:\s*([^\]]+)\]", block); vel = vel.group(1).strip() if vel else "media"
    pan = re.search(r"\[PANTALLA:\s*([^\]]+)\]", block); pan = pan.group(1).strip() if pan else ""
    text = re.sub(r"\[[^\]]*\]", "", block).replace("**", "").replace("*", "")
    text = " ".join(text.split())
    if text: paras.append({"sec": sec, "vel": vel, "pantalla": pan, "text": text})

# ---------- 2. Locución por fragmentos ----------
audio = []; t = 0.0; chunks = []
def silence(s): return np.zeros(int(SR * s), dtype=np.int16)
for pi, p in enumerate(paras):
    p["start"] = t
    parts = re.split(r"\s(/{1,3})(?=\s|$)", " " + p["text"] + " ")
    pieces = []
    i = 0
    while i < len(parts):
        frag = parts[i].strip(); pause = 0.15
        if i + 1 < len(parts) and parts[i + 1] in PAUSE: pause = PAUSE[parts[i + 1]]; i += 2
        else: i += 1
        if frag: pieces.append((frag, pause))
        elif pieces: pieces[-1] = (pieces[-1][0], max(pieces[-1][1], pause))
    cfg = SynthesisConfig(length_scale=VEL.get(p["vel"], 1.0)*float(os.environ.get("SLOW","1")))
    for frag, pause in pieces:
        data = b"".join(c.audio_int16_bytes for c in voice.synthesize(frag, syn_config=cfg))
        a = np.frombuffer(data, dtype=np.int16)
        chunks.append({"start": t, "end": t + len(a) / SR, "text": frag, "para": pi})
        audio += [a, silence(pause)]; t += len(a) / SR + pause
    audio.append(silence(0.35)); t += 0.35
    p["end"] = t
audio.append(silence(1.0)); t += 1.0
wav = os.path.join(out, "locucion.wav")
with wave.open(wav, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.concatenate(audio).tobytes())
TOTAL = t

# ---------- 3. Subtítulos ----------
def ts(s): h=int(s//3600); m=int(s%3600//60); sec=s%60; return f"{h:02d}:{m:02d}:{int(sec):02d},{int(round((sec-int(sec))*1000)):03d}".replace(",1000",",999")
with open(os.path.join(out, "subtitulos.srt"), "w", encoding="utf-8") as f:
    for i, c in enumerate(chunks, 1): f.write(f"{i}\n{ts(c['start'])} --> {ts(c['end'])}\n{c['text']}\n\n")

# ---------- 4. Escenas y sincronización ----------
esc = open(escenas, encoding="utf-8").read(); scenes = []
for m in re.finditer(r"### Escena (\d+)[^\n]*\n(.*?)(?=\n### |\n---|\Z)", esc, re.S):
    b = m.group(2)
    g = re.search(r"\*\*Guion:\*\*\s*(.+)", b); pl = re.search(r"\*\*Plano:\*\*\s*(.+)", b); pr = re.search(r"\*\*Prompt:\*\*\s*(.+)", b)
    scenes.append({"n": int(m.group(1)), "guion": g.group(1) if g else "", "plano": pl.group(1) if pl else "", "prompt": pr.group(1) if pr else ""})
if not scenes:
    for line in esc.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 6 and re.fullmatch(r"\d{2}", cells[0]):
            scenes.append({"n": int(cells[0]), "guion": cells[2], "plano": cells[3], "prompt": cells[4]})
def norm(s): return [w for w in re.findall(r"\w+", unicodedata.normalize("NFD", s.lower()).encode("ascii","ignore").decode()) if len(w) > 3]
pw = [set(norm(p["text"])) for p in paras]
cur = 0
for s in scenes:
    q = norm(s["guion"]); best, bi = -1, cur
    for j in range(cur, min(len(paras), cur + 6)):
        sc = sum(1 for w in q if w in pw[j]) - 0.15 * (j - cur)
        if sc > best: best, bi = sc, j
    s["para"] = bi; cur = bi
for j in range(len(paras)):
    group = [s for s in scenes if s["para"] == j]
    if not group: continue
    a, b = paras[j]["start"], paras[j]["end"]
    for k, s in enumerate(group): s["start"] = a + (b - a) * k / len(group); s["end"] = a + (b - a) * (k + 1) / len(group)
scenes.sort(key=lambda s: s["start"])
for k in range(len(scenes)):  # sin huecos: cada escena dura hasta la siguiente
    scenes[k]["end"] = scenes[k + 1]["start"] if k + 1 < len(scenes) else TOTAL
scenes[0]["start"] = 0.0
with open(os.path.join(out, "lista_de_cortes.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["escena", "inicio", "fin", "duracion_s", "plano", "guion", "prompt"])
    for s in scenes: w.writerow([f"{s['n']:02d}", ts(s["start"])[:-4], ts(s["end"])[:-4], round(s["end"] - s["start"], 1), s["plano"], s["guion"], s["prompt"]])

# ---------- 5. Fotogramas provisionales ----------
FD = "/usr/share/fonts/truetype/dejavu/"
F = lambda sz, b=True: ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf"), sz)
def wrap(d, text, font, width):
    lines, line = [], ""
    for word in text.split():
        t2 = (line + " " + word).strip()
        if d.textlength(t2, font=font) <= width: line = t2
        else: lines.append(line); line = word
    if line: lines.append(line)
    return lines
fdir = os.path.join(out, "frames"); os.makedirs(fdir, exist_ok=True)
lst = open(os.path.join(fdir, "lista.txt"), "w")
for s in scenes:
    p = paras[s["para"]]
    im = Image.new("RGB", (1920, 1080), BG); d = ImageDraw.Draw(im)
    for y in range(1080):  # degradado
        k = y / 1080; d.line([(0, y), (1920, y)], fill=tuple(int(int(BG[i:i+2], 16) * (1 - 0.45 * k)) for i in (1, 3, 5)))
    d.rectangle([0, 0, 1920, 8], fill=ACC)
    d.text((80, 60), f"{canal}  ·  {titulo}", font=F(30, False), fill="#c9d4e0")
    d.text((80, 110), f"ESCENA {s['n']:02d}", font=F(64), fill=ACC)
    d.text((80, 190), p["sec"], font=F(30, False), fill="#c9d4e0")
    if p["pantalla"]:
        d.rounded_rectangle([1920 - 80 - 640, 60, 1840, 150], 14, fill="#000000")
        d.text((1920 - 80 - 620, 80), p["pantalla"][:32], font=F(40), fill="#ffffff")
    y = 300
    d.text((80, y), "PLANO", font=F(26), fill=ACC); y += 40
    for l in wrap(d, s["plano"], F(46), 1760)[:2]: d.text((80, y), l, font=F(46), fill="#ffffff"); y += 60
    y += 30; d.text((80, y), "PROMPT DE IMAGEN (sustituir este fotograma)", font=F(26), fill=ACC); y += 40
    for l in wrap(d, s["prompt"], F(30, False), 1760)[:6]: d.text((80, y), l, font=F(30, False), fill="#dfe7ef"); y += 42
    d.rounded_rectangle([60, 900, 1860, 1030], 16, fill="#000000")
    sub = re.sub(r"\s/{1,3}(?=\s|$)", "", p["text"])
    sl = wrap(d, s["guion"].strip('"“”«»') or sub, F(38), 1700)[:2]
    for i, l in enumerate(sl): d.text((960, 935 + i * 48), l, font=F(38), fill="#ffffff", anchor="mt")
    fn = os.path.join(fdir, f"escena_{s['n']:02d}.png"); im.save(fn)
    lst.write(f"file '{fn}'\nduration {s['end'] - s['start']:.3f}\n")
lst.write(f"file '{fn}'\n"); lst.close()

# ---------- 6. Montaje ----------
mp4 = os.path.join(out, "montaje_provisional.mp4")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(fdir, "lista.txt"), "-i", wav,
                "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-crf", "28",
                "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-shortest", mp4], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-ar", "48000", "-b:a", "192k", os.path.join(out, "locucion.mp3")], check=True)
print(json.dumps({"duracion": round(TOTAL, 1), "parrafos": len(paras), "subtitulos": len(chunks), "escenas": len(scenes)}))
