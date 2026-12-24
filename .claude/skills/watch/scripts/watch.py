#!/usr/bin/env python3
"""Transcripción con marcas de tiempo y fotogramas de cambio de escena de un vídeo."""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

VENV = Path.home() / ".cache" / "watch-venv"
BIN = VENV / ("Scripts" if os.name == "nt" else "bin")
PY = BIN / ("python.exe" if os.name == "nt" else "python")
ROOT = Path(tempfile.gettempdir()) / "claude-watch"
PREFIX = "run-"
STALE_SECONDS = 24 * 3600

# Se ejecuta dentro del entorno aislado, donde está faster-whisper.
WHISPER = """
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
# ffmpeg decodifica: faster-whisper falla con algunas versiones de PyAV.
pcm = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], "-vn", "-ac", "1",
                      "-ar", "16000", "-f", "s16le", "-"], stdout=subprocess.PIPE, check=True).stdout
audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
model = WhisperModel(sys.argv[2], device="cpu", compute_type="int8")
segments, info = model.transcribe(audio, vad_filter=True)
out = [[s.start, s.text.strip()] for s in segments]
json.dump({"lang": info.language, "cues": out}, open(sys.argv[3], "w"))
"""


def run(cmd, what):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError(f"{what}: {(r.stderr or r.stdout).strip()[-1500:]}")
    return r


def pip(*packages):
    if not PY.exists():
        run([sys.executable, "-m", "venv", VENV], "No se pudo crear el entorno")
    run([PY, "-m", "pip", "install", "-q", "--upgrade", *packages], "Fallo de pip")


def ytdlp(*args):
    if not PY.exists() or subprocess.run([str(PY), "-c", "import yt_dlp"],
                                         capture_output=True).returncode:
        print("Instalando yt-dlp...", file=sys.stderr)
        pip("yt-dlp[default]")
    # YouTube exige un motor de JavaScript; yt-dlp solo activa deno por defecto.
    js = ["--js-runtimes", "node"] if shutil.which("node") and not shutil.which("deno") else []
    return run([PY, "-m", "yt_dlp", "--no-playlist", "--no-warnings", *js, *args], "yt-dlp")


def seconds(text):
    if not re.fullmatch(r"\d+(:\d{1,2}){0,2}(\.\d+)?", text):
        raise argparse.ArgumentTypeError("usa SS, MM:SS o H:MM:SS")
    total = 0.0
    for part in text.split(":"):
        total = total * 60 + float(part)
    return total


def stamp(t, ms=False):
    n = int(round(t * 1000))
    base = f"{n // 3600000}:{n // 60000 % 60:02}:{n // 1000 % 60:02}"
    return f"{base}.{n % 1000:03}" if ms else base


def pick_subs(info, lang):
    """Prefiere subtítulos manuales; después los automáticos en el idioma original."""
    manual = {k: v for k, v in (info.get("subtitles") or {}).items() if k != "live_chat"}
    auto = info.get("automatic_captions") or {}
    original = next((k for k in auto if k.endswith("-orig")), None)
    want = lang or info.get("language") or (original or "").removesuffix("-orig")

    def match(tracks):
        if want in tracks:
            return want
        return next((k for k in tracks if want and k.split("-")[0] == want.split("-")[0]), None)

    if key := match(manual):
        return key, "manuales"
    if not lang and original:
        return original, "automáticos"
    if key := match(auto):
        return key, "automáticos"
    if manual and not lang:
        return next(iter(manual)), "manuales"
    return None, None


def parse_json3(path):
    cues = []
    for e in json.loads(path.read_text(encoding="utf-8")).get("events", []):
        text = " ".join("".join(s.get("utf8", "") for s in e.get("segs") or []).split())
        if text:
            cues.append([e.get("tStartMs", 0) / 1000, text])
    return cues


def write_transcript(cues, path, a):
    """Agrupa en líneas de unos 15 s para no gastar contexto en marcas de tiempo."""
    lines, last = [], None
    for t, text in cues:
        if t < a.start or (a.end is not None and t >= a.end):
            continue
        if last is None or t - last >= 15:
            lines.append(f"[{stamp(t)}] {text}")
            last = t
        else:
            lines[-1] += " " + text
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(lines)


def whisper(media, work, model):
    if subprocess.run([str(PY), "-c", "import faster_whisper"], capture_output=True).returncode \
            if PY.exists() else True:
        print("Instalando faster-whisper...", file=sys.stderr)
        pip("faster-whisper")
    print(f"Transcribiendo con el modelo {model}...", file=sys.stderr)
    out = work / "whisper.json"
    run([PY, "-c", WHISPER, media, model, out], "faster-whisper")
    data = json.loads(out.read_text())
    return data["cues"], f"faster-whisper {model} (idioma detectado: {data['lang']})"


def frames(video, work, a):
    out = work / "frames"
    out.mkdir()
    # El primer fotograma muestra la escena inicial, que no tiene corte de entrada.
    vf = (f"select='eq(n,0)+gt(scene,{a.threshold})',metadata=print:file=-,"
          f"scale='min({a.width},iw)':-2")
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-ss", a.start]
    if a.end is not None:
        cmd += ["-t", a.end - a.start]
    log = run([*cmd, "-i", video, "-an", "-vf", vf, "-fps_mode", "passthrough",
               "-q:v", 4, out / "%06d.jpg"], "ffmpeg").stdout
    times = [float(x) + a.start for x in re.findall(r"pts_time:([\d.]+)", log)]
    scores = [float(x) for x in re.findall(r"scene_score=([\d.]+)", log)]
    files = sorted(out.glob("*.jpg"))
    if not len(files) == len(times) == len(scores):
        raise RuntimeError(f"ffmpeg: {len(files)} imágenes, {len(times)} tiempos, "
                           f"{len(scores)} puntuaciones")
    if scores:
        scores[0] = float("inf")  # el inicial no compite con los cortes: siempre se queda
    shots = list(zip(times, scores, files))
    keep = shots
    if len(shots) > a.max_frames:
        # Un fotograma por tramo de tiempo, el del corte más marcado: cubre todo el vídeo.
        span = (times[-1] - times[0]) or 1
        best = {}
        for s in shots:
            slot = min(int((s[0] - times[0]) / span * a.max_frames), a.max_frames - 1)
            if slot not in best or s[1] > best[slot][1]:
                best[slot] = s
        # Los tramos sin cortes dejan huecos libres: se rellenan con los más marcados.
        rest = sorted(set(shots) - set(best.values()), key=lambda s: -s[1])
        keep = sorted([*best.values(), *rest[:a.max_frames - len(best)]])
    kept = {s[2] for s in keep}
    for f in files:
        if f not in kept:
            f.unlink()
    result = []
    for t, _, f in keep:
        name = out / f"{stamp(t, ms=True).replace(':', '-')}.jpg"
        f.rename(name)
        result.append((t, name))
    return result, len(shots)


def clean(path):
    target = Path(path).resolve()
    if target.parent != ROOT.resolve() or not target.name.startswith(PREFIX):
        sys.exit(f"No se borra: {target} no es una carpeta de watch")
    if target.exists():
        shutil.rmtree(target)
    print(f"Borrado: {target}")


def analyse(a, work):
    local = Path(a.source).expanduser()
    is_file = local.is_file()
    if is_file:
        info, media = {"title": local.name}, local.resolve()
    elif re.match(r"https?://", a.source):
        info, media = json.loads(ytdlp("-J", "--", a.source).stdout), None
    else:
        raise RuntimeError(f"No es una URL ni un archivo: {a.source}")

    print(f"Título: {info.get('title')}")
    if not is_file:
        print(f"Canal: {info.get('channel') or info.get('uploader')}")
        print(f"Duración: {stamp(info.get('duration') or 0)}")
    print(f"Carpeta: {work}")

    if not a.no_transcript:
        try:
            cues, origin = [], None
            key, kind = pick_subs(info, a.lang)
            if key:
                try:
                    ytdlp("--skip-download", "--write-subs", "--write-auto-subs", "--sub-langs",
                          f"^{re.escape(key)}$", "--sub-format", "json3", "-o", work / "subs",
                          "--", a.source)
                    path = next(work.glob("subs*.json3"), None)
                    cues, origin = (parse_json3(path) if path else []), f"subtítulos {kind} ({key})"
                except RuntimeError as e:
                    print(f"Aviso: fallaron los subtítulos: {e}")
            if not cues:
                audio = media
                if not is_file:
                    ytdlp("-f", "ba/b", "-o", work / "audio.%(ext)s", "--", a.source)
                    audio = next(work.glob("audio.*"))
                cues, origin = whisper(audio, work, a.whisper_model)
                if not is_file:
                    audio.unlink()
            n = write_transcript(cues, work / "transcript.txt", a)
            print(f"Transcripción: {work / 'transcript.txt'} | {origin} | {n} líneas")
        except RuntimeError as e:
            print(f"ERROR en la transcripción: {e}")
            a.failed = True

    if not a.no_frames:
        if not is_file:
            ytdlp("-f", "bv[height<=720]/b[height<=720]/bv/b", "-o", work / "video.%(ext)s",
                  "--", a.source)
            media = next(work.glob("video.*"))
        try:
            shots, total = frames(media, work, a)
        finally:
            if not is_file:
                media.unlink()
        print(f"Fotogramas: {len(shots)} de {total} (inicio + cortes con scene > {a.threshold})")
        if total < 4:
            print("Aviso: casi no hay cortes; prueba --threshold 0.1 si importa lo visual.")
        for t, f in shots:
            print(f"  {stamp(t, ms=True)}  {f}")
    print(f"Al terminar: --clean {work}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", nargs="?")
    p.add_argument("--start", type=seconds, default=0.0)
    p.add_argument("--end", type=seconds)
    p.add_argument("--threshold", type=float, default=0.3)
    p.add_argument("--max-frames", type=int, default=40)
    p.add_argument("--width", type=int, default=640)
    p.add_argument("--lang")
    p.add_argument("--whisper-model", default="small")
    p.add_argument("--no-frames", action="store_true")
    p.add_argument("--no-transcript", action="store_true")
    p.add_argument("--clean", metavar="CARPETA")
    p.add_argument("--update", action="store_true", help="actualiza yt-dlp")
    a = p.parse_args()
    a.failed = False
    if a.clean:
        return clean(a.clean)
    if a.update:
        pip("yt-dlp[default]")
        return print("yt-dlp actualizado")
    if not a.source:
        p.error("falta la URL o el archivo")
    if a.max_frames < 1 or (a.end is not None and a.end <= a.start):
        p.error("--max-frames debe ser positivo y --end posterior a --start")
    if not shutil.which("ffmpeg"):
        sys.exit("Falta ffmpeg. Instálalo con brew, winget o apt (pide permiso antes).")

    ROOT.mkdir(mode=0o700, exist_ok=True)
    for old in ROOT.glob(PREFIX + "*"):  # restos de sesiones interrumpidas
        if time.time() - old.stat().st_mtime > STALE_SECONDS:
            shutil.rmtree(old, ignore_errors=True)
    work = Path(tempfile.mkdtemp(prefix=PREFIX, dir=ROOT))
    try:
        analyse(a, work)
    except BaseException as e:
        shutil.rmtree(work, ignore_errors=True)
        if isinstance(e, RuntimeError):
            sys.exit(f"ERROR: {e}")
        raise
    if a.failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
