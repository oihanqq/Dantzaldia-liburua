"""Graba con VoxCPM2 (Apache 2.0) las frases de escenas.json, siempre con el mismo timbre.
Uso: python grabar.py <carpeta del Short> [tomas] [frases, p. ej. 1,8]   (necesita: pip install voxcpm soundfile torch==2.11.0)"""
import sys,json,time
from pathlib import Path
import torch,soundfile as sf
torch.set_num_threads(4)
from voxcpm import VoxCPM
aqui=Path(__file__).parent; d=Path(sys.argv[1]); tomas=int((sys.argv[2:] or [2])[0])
solo=[int(x) for x in sys.argv[3].split(',')] if sys.argv[3:] else None
datos=json.loads((d/"escenas.json").read_text()); frases=datos["escenas"]; timbre=aqui.parent/datos.get("timbre","produccion/voz/vigilante.wav"); out=d/"tomas"; out.mkdir(exist_ok=True)
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False); sr=m.tts_model.sample_rate
for n in range(tomas):
    for i,e in enumerate(frases):
        f=out/f"{i:02d}_{n}.wav"
        if f.exists() or (solo and i not in solo): continue
        t=time.time(); torch.manual_seed(100*n+i)
        nota=e.get("tono","")
        w=m.generate(text=(f"({nota})" if nota else "")+e["voz"],reference_wav_path=str(timbre),cfg_value=2.0,inference_timesteps=10)
        sf.write(f,w,sr); print(f.name,round(len(w)/sr,1),"s de audio en",round(time.time()-t),"s",flush=True)
