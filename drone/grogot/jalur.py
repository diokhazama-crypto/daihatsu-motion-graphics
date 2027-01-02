"""Gerakan kamera 45 detik: menyusuri Sungai Kandilo, naik lewat siring & jalan raya, mengitari air mancur, menembus gapura kanan,
memutari sisi kanan & belakang masjid sambil naik, ditutup pandangan serong dari belakang: kompleks masjid dengan Sungai Kandilo di latar. Satu gerakan menyambung, dihaluskan supaya tanpa getar."""
import numpy as np
K=[ # detik, posisi kamera, titik pandang, lensa
(0.0,(-196,-172,2.4),(-110,-148,3.0),25),(3.5,(-164,-172,2.6),(-70,-128,5),25),(7.0,(-130,-172,3.2),(-32,-60,10),24),(10.0,(-102,-167,5.5),(-14,-20,13),23),
(13.0,(-78,-150,11.5),(-10,-25,12),22),(16.0,(-62,-124,16.5),(-12,-45,7),21),(18.5,(-54,-100,14.0),(-16,-66,4),21),(21.0,(-47,-76,9.5),(-15,-66,4),21),
(23.5,(-33,-52,7.0),(-6,-52,4),21),(25.5,(-14,-40,5.6),(16,-36,5),21),(27.3,(7,-34.6,4.6),(38,-33.5,5.6),20),(29.2,(28,-34.3,4.4),(58,-26,7),20),
(30.5,(41,-32.5,6.4),(63,-10,10),20),(32.2,(52,-19,13),(48,16,15),20),(34.2,(57,10,23),(20,24,15),21),(36.4,(58,48,33),(4,24,9),21),(38.6,(40,86,40),(0,20,7),21),
(40.8,(0,106,44),(-6,8,6),21),(42.9,(-38,106,46),(-8,-8,4),21),(45.0,(-66,96,47),(-10,-24,2),21)]
SG=.85; _t=np.arange(-6,51.001,1/120.); _a=np.array([[k[0],*k[1],*k[2],k[3]] for k in K],float)
def _lin(c):
    v=np.interp(_t,_a[:,0],_a[:,c]); m0=(_a[1,c]-_a[0,c])/(_a[1,0]-_a[0,0]); m1=(_a[-1,c]-_a[-2,c])/(_a[-1,0]-_a[-2,0])
    return np.where(_t<0,_a[0,c]+m0*_t,np.where(_t>45,_a[-1,c]+m1*(_t-45),v))
_g=np.exp(-.5*(np.arange(-int(4*SG*120),int(4*SG*120)+1)/(SG*120))**2); _g/=_g.sum()
_H=np.stack([np.convolve(np.pad(_lin(c),len(_g)//2,mode='edge'),_g,'valid') for c in range(1,8)],1)
def kamera(t): v=[float(np.interp(t,_t,_H[:,i])) for i in range(7)]; return tuple(v[:3]),tuple(v[3:6]),v[6]
