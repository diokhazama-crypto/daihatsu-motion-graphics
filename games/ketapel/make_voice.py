"""Rekam semua kalimat Enci jadi file suara (butuh internet sekali saja): python3 make_voice.py"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from gtts import gTTS
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phrases import PHRASES, norm
os.chdir(os.path.dirname(os.path.abspath(__file__)))
idx = {}
def job(i_t):
    i, t = i_t; f = f'v{i:03d}.mp3'; raw = f'voice/_{f}'
    if not os.path.exists('voice/' + f):
        for _ in range(4):
            try: gTTS(t, lang='id').save(raw); break
            except Exception as e: err = e
        else: raise err
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-ac', '1', '-ar', '22050', '-b:a', '32k', 'voice/' + f], check=True); os.remove(raw)
    return norm(t), f
with ThreadPoolExecutor(8) as ex:
    for k, f in ex.map(job, enumerate(PHRASES)): idx[k] = f
json.dump(idx, open('voice/index.json', 'w'), ensure_ascii=False)
print('ok', len(idx))
