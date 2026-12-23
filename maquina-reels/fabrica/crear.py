#!/usr/bin/env python3
"""Crea un reel vertical a partir de un guion:  python3 fabrica/crear.py guiones/fila.json

Necesita ffmpeg, node con playwright y Piper (variables PIPER y VOZ con sus rutas).
"""
import json, os, pathlib, re, struct, subprocess, sys, tempfile, wave
import math, random
R = pathlib.Path(__file__).resolve().parent.parent
FPS = 30
PIPER, VOZ = os.environ.get("PIPER", "piper"), os.environ.get("VOZ", "voz.onnx")

def voz(texto, f):
    subprocess.run([PIPER, "-m", VOZ, "--length-scale", "0.92", "--sentence-silence", "0.12", "-f", f], input=texto.encode(), check=True, capture_output=True)
    with wave.open(str(f)) as w: return w.getnframes() / w.getframerate()

def subtitulos(texto, ini, dur):
    trozos, act = [], ""
    for p in texto.split():
        if act and len(act) + len(p) + 1 > 30: trozos.append(act); act = p
        else: act = (act + " " + p).strip()
        if re.search(r"[.?!:]$", act): trozos.append(act); act = ""
    if act: trozos.append(act)
    total, t, out = sum(len(x) + 4 for x in trozos), ini, []
    for x in trozos:
        d = dur * (len(x) + 4) / total
        out.append({"t": x, "ini": t, "fin": t + d}); t += d
    return out

def musica(dur, cambios, f, sr=22050):
    """Base sencilla propia (sin derechos de nadie): notas de marimba y un golpe en cada cambio."""
    n = int(dur * sr); b = [0.0] * n; notas = [262, 330, 392, 330, 294, 349, 440, 349]; paso = .27
    def nota(t, hz, vol, cae):
        i0 = int(t * sr)
        for i in range(min(int(cae * 4 * sr), n - i0)):
            s = i / sr; b[i0 + i] += vol * math.exp(-s / cae) * (math.sin(6.2832 * hz * s) + .25 * math.sin(6.2832 * hz * 4 * s) * math.exp(-s * 30))
    k = 0
    while k * paso < dur - .1:
        nota(k * paso, notas[k % 8] * (1 if (k // 16) % 2 == 0 else .75), .05, .09)
        if k % 4 == 0: nota(k * paso, notas[(k // 4) % 2 * 4] / 2, .09, .2)
        k += 1
    for t in cambios: nota(t, 784, .12, .07); nota(t + .06, 1047, .1, .08)
    with wave.open(str(f), "w") as w:
        w.setparams((1, 2, sr, n, "NONE", "")); w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v)) * 32000)) for v in b))

def main(guion, salida):
    g = json.loads(pathlib.Path(guion).read_text("utf-8"))
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d); t = 0; audios = []
        for i, e in enumerate(g["escenas"]):
            f = d / f"{i}.wav"; dur = voz(e["voz"], f); audios.append((f, t))
            e["ini"], e["subs"] = t, subtitulos(e.get("sub", e["voz"]), t, dur)
            t += dur + e.get("pausa", .18); e["fin"] = t
        g["dur"] = t
        (d / "g.json").write_text(json.dumps(g), "utf-8")
        musica(t, [e["ini"] for e in g["escenas"][1:]], d / "m.wav")
        ent = [x for f, _ in audios for x in ("-i", f)]
        filtro = "".join(f"[{i + 2}:a]aresample=44100,adelay={int(s * 1000)}:all=1[v{i}];" for i, (_, s) in enumerate(audios))
        filtro += "".join(f"[v{i}]" for i in range(len(audios))) + f"amix={len(audios)}:normalize=0[voz];[1:a]aresample=44100[m];[voz][m]amix=2:normalize=0,loudnorm=I=-15:TP=-1.5,aresample=44100[a]"
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-", "-i", d / "m.wav", *ent, "-filter_complex", filtro, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", f"{t:.2f}", salida], stdin=subprocess.PIPE)
        subprocess.run(["node", R / "fabrica/fotogramas.js", d / "g.json", str(FPS)], stdout=ff.stdin, check=True)
        ff.stdin.close()
        if ff.wait(): sys.exit("ffmpeg falló")
    print(f"{salida}: {t:.1f} s")

if __name__ == "__main__":
    s = R / "videos"; s.mkdir(exist_ok=True)
    main(sys.argv[1], str(s / (pathlib.Path(sys.argv[1]).stem + ".mp4")))
