"""Jalur kamera 45 detik, 7 babak sinematik (potongan antarbabak). Titik: (detik, ('uv'|'xy', a, b, tinggi dari pelataran), sasaran, lensa). Halus: spline kubik, tanpa goyang."""
import numpy as np, medan as md
from scipy.interpolate import CubicSpline
U=lambda u,v,h:('uv',u,v,h); X=lambda x,y,h:('xy',x,y,h)
BABAK=[      # nama, titik-titik
 ('kabut',[(0,X(-150,470,-58),X(-900,390,-66),23),(2.4,X(-190,395,-54),X(-900,345,-64),22.5),(4.8,X(-245,320,-54),X(-950,290,-64),22),(7,X(-310,255,-57),X(-1000,250,-62),22)]),
 ('gapura',[(7,('jl',848,.3,1.5),('jl',826,.6,1.2),24),(9.5,('jl',827,-.4,4.2),('jl',803,.5,1.6),23),(11.5,('jl',810,-.5,9.2),('jl',783,.4,1.6),22),(14,('jl',787,-.5,14),('jl',752,.2,3.),22)]),
 ('parkir',[(14,U(-97.5,-24.5,-3.4),U(-113,-13.5,-6.9),24),(17,U(-112,-29,-1.6),U(-111,-12.,-6.4),22),(20,U(-130,-27,2.2),U(-100,-7.5,-4.6),22)]),
 ('jalur',[(20,U(-97,.1,-1.6),U(-80,.4,-.2),22),(23,U(-74,0.,3.0),U(-52,.9,2.1),22),(26,U(-46,-.1,4.2),U(-20,2.2,1.6),22),(28,U(-28,-.3,5.2),U(6,8.5,.2),22)]),
 ('santai',[(28,U(-2.0,.15,.80),U(-4.4,3.9,.75),26),(30.5,U(-5.9,.3,1.45),U(-1.5,5.5,.95),24),(33,U(-9.2,-1.4,2.9),U(6,9.5,1.2),22)]),
 ('terbang',[(33,U(-3.6,-2.4,2.6),U(6.5,5.2,2.7),21),(36,U(9.5,-5.5,6.0),U(23,6.2,5.4),22),(39,U(33,-9,12.5),U(50,9,11.5),23)]),
 ('penutup',[(39,U(-17,-4.5,7),U(25,13,-3),22),(42,U(-41,-12,20),U(8,8,-3),22),(45,U(-74,-21,39),U(-4,6,-6),23)])]
TOT=45.
def titik(p):
    if p[0]=='uv': return (*md.xy(p[1],p[2]),md.ZP+p[3])
    if p[0]=='xy': return (p[1],p[2],md.ZP+p[3])
    i=int(p[1]); t=md.JL[i-6]-md.JL[i+6]; t=t/np.linalg.norm(t); n=np.array([-t[1],t[0]]); q=md.JL[i]+n*p[2]; return (*q,md.JZ[i]+p[3])
SPL=[(n,T[0][0],T[-1][0],CubicSpline([q[0] for q in T],np.array([[*titik(q[1]),*titik(q[2]),q[3]] for q in T],float),bc_type='natural')) for n,T in BABAK]
def kamera(t):
    for n,a,b,S in SPL:
        if t<b or b==TOT: r=S(min(max(t,a),b)); return n,r[:3],r[3:6],float(r[6])
