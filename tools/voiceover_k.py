import sys, os, wave, subprocess, re
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

K = Kokoro("/home/claude/kokoro_onnx/kokoro-v1.0.onnx", "/home/claude/kokoro_onnx/voices-v1.0.bin")
SR = 44100
S = lambda l, s=None: (l, s or l)
VIDEOS = {
 "centime": dict(dir="/home/claude/build/out", final="Un centime double chaque jour - voix naturelle.mp4", segs=[
  (0.25, 3.0, "Si je te donne un centime doublé chaque jour, combien au bout d'un mois ?", "Un centime doublé chaque jour, combien au bout d'un mois ?"),
  (3.1, 5.0, "Devine. Cent euros ? Dix mille euros ?", None),
  (5.1, 8.0, "Regarde. Jour dix : cinq euros. Rien du tout.", None),
  (8.3, 14.0, "Mais le temps travaille pour toi.", None),
  (14.3, 18.0, "Jour vingt : cinq mille euros. Jour vingt-cinq : cent soixante-sept mille !", "Cinq mille euros, puis cent soixante mille !"),
  (18.55, 21.7, "Jour trente : plus de cinq millions d'euros !", "Cinq millions d'euros !"),
  (21.9, 24.0, "Avec un seul centime.", None),
  (24.3, 25.9, "Au début, rien ne bouge.", None),
  (26.0, 27.6, "À la fin, tout explose.", None),
  (27.8, 30.0, "Abonne-toi pour la suite !", None)]),
 "cafe": dict(dir="/home/claude/build/out2", final="Ton cafe a 3 euros - voix naturelle.mp4", segs=[
  (0.25, 3.0, "Ton café à trois euros, te coûte cent dix mille euros.", None),
  (3.1, 5.7, "Trois euros par jour : quatre-vingt-dix par mois.", "Quatre-vingt-dix euros par mois."),
  (5.9, 8.0, "Sur trente ans : trente-deux mille quatre cents euros.", "Trente-deux mille euros."),
  (8.1, 10.1, "Mais si tu les investis,", None),
  (10.3, 12.6, "chaque mois, à sept pour cent par an,", None),
  (12.8, 15.6, "Dix ans : quinze mille cinq cents euros.", "Dix ans, quinze mille euros."),
  (15.8, 18.4, "Vingt ans : quarante-six mille euros.", "Vingt ans, quarante-six mille."),
  (18.55, 21.0, "Trente ans : cent dix mille euros !", "Cent dix mille euros !"),
  (21.1, 24.2, "Tu en as mis trente-deux mille. Le temps, soixante-dix-sept mille.", "Le temps a ajouté soixante-dix-sept mille."),
  (24.3, 25.9, "Commence petit.", None),
  (26.0, 27.6, "Commence tôt.", None),
  (27.7, 30.0, "Abonne-toi ! Prochain Short : l'abonnement oublié.", "Abonne-toi pour la suite !")]),
}

def gen(text, speed):
    s, sr = K.create(text, voice="ff_siwis", speed=speed, lang="fr-fr")
    s = np.asarray(s, dtype=np.float64)
    # trim silence
    thr = 0.01 * np.max(np.abs(s)); idx = np.where(np.abs(s) > thr)[0]
    s = s[max(0, idx[0]-int(0.02*sr)): idx[-1]+int(0.06*sr)]
    return s, sr

def to44(s, sr, tmpwav):
    sf.write(tmpwav, s, sr)
    raw = subprocess.check_output(["ffmpeg","-v","error","-i",tmpwav,"-af","aresample=%d"%SR,"-f","s16le","-ac","1","-"])
    return np.frombuffer(raw, dtype=np.int16).astype(np.float64)/32768

def run(key):
    cfg = VIDEOS[key]; d = cfg["dir"]; tmp = f"/home/claude/vo/k_{key}"; os.makedirs(tmp, exist_ok=True)
    N = 30*SR; vo = np.zeros(N)
    for i,(t0,t1,long_t,short_t) in enumerate(cfg["segs"]):
        slot = t1 - t0
        chosen = None
        for text in [long_t] + ([short_t] if short_t else []):
            text = text.replace("…", ",")
            s, sr = gen(text, 1.0); du = len(s)/sr
            sp = max(1.0, du/slot*1.02)
            if sp <= 1.28 or text == (short_t or long_t):
                chosen = (text, sp); break
        text, sp = chosen
        sp = min(sp, 1.6)
        if sp > 1.0:
            s, sr = gen(text, sp)
        du = len(s)/sr
        x = to44(s, sr, f"{tmp}/s{i}.wav")
        x = x/(np.max(np.abs(x))+1e-9)*0.9
        i0 = int(t0*SR); j0 = min(N, i0+len(x)); vo[i0:j0] += x[:j0-i0]
        print(key, i, f"speed={sp:.2f} dur={du:.2f} slot={slot:.2f} end={t0+du:.2f} |", text)
    sfx = np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f"{d}/sound.wav","-f","s16le","-ac","1","-ar",str(SR),"-"]), dtype=np.int16).astype(np.float64)/32768
    sfx = np.pad(sfx,(0,max(0,N-len(sfx))))[:N]
    env = np.convolve(np.abs(vo), np.ones(int(0.15*SR))/int(0.15*SR), mode="same"); duck = 1-0.6*np.clip(env*4,0,1)
    mix = np.tanh((vo + sfx*0.5*duck)*1.05); mix = mix/np.max(np.abs(mix))*0.9
    mixwav = f"{tmp}/mix.wav"
    with wave.open(mixwav,"wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
    tmpf = f"{d}/tmp_k.mp4"
    subprocess.check_call(["ffmpeg","-y","-loglevel","error","-i",f"{d}/video_silent.mp4","-i",mixwav,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-shortest",tmpf])
    os.rename(tmpf, f"{d}/{cfg['final']}"); print("OK", cfg["final"])

for k in sys.argv[1:]: run(k)
