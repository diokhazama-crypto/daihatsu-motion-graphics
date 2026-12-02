"""Rekam semua kalimat Enci jadi file suara (butuh internet sekali saja): python3 make_voice.py"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from gtts import gTTS
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phrases import PHRASES, norm
os.chdir(os.path.dirname(os.path.abspath(__file__)))
idx = {}
def job(i_t):
    i, t = i_t; f = f'v{i:03d}.mp3'; src = f'voice/src/{f}'
    if not os.path.exists(src):
        for _ in range(4):
            try: gTTS(t, lang='id').save(src); break
            except Exception as e: err = e
        else: raise err
    # suara anak perempuan kecil: nada dinaikkan (+4 nada), kecepatan tetap normal
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', 'asetrate=24000*1.3,aresample=22050,atempo=0.84,volume=1.3',
                    '-ac', '1', '-ar', '22050', '-b:a', '24k', 'voice/' + f], check=True)
    return norm(t), f
with ThreadPoolExecutor(8) as ex:
    for k, f in ex.map(job, enumerate(PHRASES)): idx[k] = f
json.dump(idx, open('voice/index.json', 'w'), ensure_ascii=False)
print('ok', len(idx))
