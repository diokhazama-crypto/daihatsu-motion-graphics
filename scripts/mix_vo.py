"""Pasang narasi di atas musik: python mix_vo.py musik.wav folder_vo out.wav"""
import sys, numpy as np, soundfile as sf
mus, SR = sf.read(sys.argv[1]); N = len(mus); vo = np.zeros(N)
AT = {'1': .1, '2': 3.08, '3': 6.6, '4': 10.2, '5': 13.12, '6': 16.6, '7': 20.1, '8a': 24.15, '8b': 25.75, '9': 27.15}
def eq(x):                                              # buang dengung, tambah kejernihan
    F = np.fft.rfft(x, len(x)+SR); f = np.fft.rfftfreq(len(x)+SR, 1/SR)
    g = 1/np.sqrt(1+(95/np.maximum(f, 1))**6)*(1+.4*np.exp(-(np.log2(np.maximum(f, 1)/3800))**2)); return np.fft.irfft(F*g)[:len(x)]
for k, t in AT.items():
    s, r = sf.read(f'{sys.argv[2]}/vo{k}.wav'); n = int(len(s)*SR/r); s = np.interp(np.arange(n)*r/SR, np.arange(len(s)), s); s = eq(s)
    env = np.sqrt(np.convolve(s**2, np.ones(1200)/1200, 'same'))+1e-4; a = np.percentile(env, 85); s = s*(np.maximum(env, a*.25)/a)**-.35
    s *= .16/np.sqrt(np.mean(s[env > a*.3]**2)); s[:200] *= np.linspace(0, 1, 200); s[-600:] *= np.linspace(1, 0, 600)
    i = int(t*SR); m = min(n, N-i); vo[i:i+m] += s[:m]
act = (np.convolve(np.abs(vo), np.ones(4800)/4800, 'same') > .006).astype(float); w = np.hanning(9600); act = np.clip(np.convolve(act, w/w.sum(), 'same'), 0, 1)
x = mus*(.62-.34*act)[:, None]+vo[:, None]; x = np.tanh(x*1.5)/1.5; x *= .87/np.abs(x).max(); sf.write(sys.argv[3], x, SR)
