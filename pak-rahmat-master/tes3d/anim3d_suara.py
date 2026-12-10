"""Suara untuk klip animasi 3D Aron (8 dtk): musik ukulele + langkah + tendangan + sorak + SIUUU."""
import os, sys, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
import numpy as np
import sfx_alat as S
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'kerja', 'anim3d', 'suara.wav')
DUR = 8.0
sunyi = os.path.join(os.path.dirname(OUT), 'sunyi.wav')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(DUR), sunyi], check=True)
S.mulai(DUR)
S.musik([(0.0, 3.5, S.section(3.9, 124, S.C, S.CB, S.FULL, 1.0)), (3.5, 6.1, S.section(2.9, 124, S.F, S.FB, S.FULL, 1.05)),
         (6.1, DUR, S.section(2.2, 124, S.C, S.CB, S.FULL, 1.1))])
for k in range(14): S.put(S.click()[:int(.07 * S.SR)], .1 + k * .2, .14)            # langkah lari
for k in range(5): S.put(S.thud()[:int(.06 * S.SR)], .2 + k * .6, .12)              # sentuhan bola
S.put(S.whoosh(.5), 3.2, .25); S.put(S.thud(), 3.6, .6); S.put(S.whoosh(.6), 3.62, .3)  # ancang-ancang & tendangan kiri
S.put(S.thud(), 4.45, .35)                                                          # bola masuk jaring
n = S.rng.standard_normal(int(3.0 * S.SR)); env = np.minimum(1, S.T(3.0) / .25) * np.minimum(1, (3.0 - S.T(3.0)) / 1.0)
S.put(S.lowpass(n, 1600) * env * .9, 4.4, .55)                                      # sorak penonton
S.put(S.confetti_pop(), 4.5, .3)
for k in range(6): S.put(S.click()[:int(.07 * S.SR)], 5.0 + k * .18, .12)
S.put(S.whoosh(.4), 6.05, .25); S.put(S.chime(), 6.2, .45); S.put(S.sparkle(), 6.25, .4); S.put(S.thud(), 6.75, .4)
S.put(S.lowpass(n[:int(1.6 * S.SR)], 1600) * .6, 6.2, .45)
S.put_amb(S.birds(DUR, 8), 0.0, .05)
S.campur(sunyi, OUT); print(OUT)
