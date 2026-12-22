"""Voix off française locale et gratuite (Supertonic 3, licence MIT, via sherpa-onnx). pip install sherpa-onnx soundfile"""
import os, subprocess
import numpy as np

MODELE = "sherpa-onnx-supertonic-3-tts-int8-2026-05-11"
URL = f"https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/{MODELE}.tar.bz2"
CACHE = os.path.expanduser("~/.cache/voix")
SR = 44100


def dire(lignes, sid=5, vitesse=1.0):
    """Une piste float32 à 44,1 kHz par ligne, silences de bord coupés. sid 0-4 : femmes, 5-9 : hommes."""
    import sherpa_onnx as s
    d = f"{CACHE}/{MODELE}"
    if not os.path.exists(d + "/voice.bin"):
        os.makedirs(CACHE, exist_ok=True)
        subprocess.run(f"curl -fsSL {URL} | tar xj -C {CACHE}", shell=True, check=True)
    m = s.OfflineTtsSupertonicModelConfig(d + "/duration_predictor.int8.onnx", d + "/text_encoder.int8.onnx", d + "/vector_estimator.int8.onnx",
                                          d + "/vocoder.int8.onnx", d + "/tts.json", d + "/unicode_indexer.bin", d + "/voice.bin")
    tts = s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(num_threads=2, supertonic=m)))
    assert tts.sample_rate == SR
    res = []
    for l in lignes:
        g = s.GenerationConfig(); g.sid, g.num_steps, g.speed, g.extra = sid, 16, vitesse, {"lang": "fr"}
        x = np.array(tts.generate(l, g).samples, np.float32)
        fort = np.where(np.abs(x) > .015)[0]
        assert len(fort), l
        res.append(x[max(0, fort[0] - 1500):fort[-1] + 4000])
    return res


def mots(ligne, duree):
    """Répartit les mots dans le temps selon leur longueur et la ponctuation : [(mot, début, fin)]."""
    m = [w for w in ligne.split() if w not in (":", "?", "!")]
    p = [len(w) + 1.5 + (5 if w[-1] == "." else 2.5 if w[-1] == "," else 0) for w in m]
    p[-1] -= 5 if m[-1][-1] == "." else 0
    k = np.concatenate([[0], np.cumsum(p)]) / sum(p) * duree
    return [(w, k[i], k[i + 1]) for i, w in enumerate(m)]
