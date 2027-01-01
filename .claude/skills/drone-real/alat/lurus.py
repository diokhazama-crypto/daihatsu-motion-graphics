"""Luruskan bidang persegi pada foto: lurus.py foto keluar "x,y x,y x,y x,y" lebar tinggi (px hasil)"""
import sys,numpy as np
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); src=[tuple(map(float,p.split(','))) for p in sys.argv[3].split()]; W,H=int(sys.argv[4]),int(sys.argv[5]); ox,oy=W,int(H*1.6)
dst=[(ox,oy),(ox+W,oy),(ox+W,oy+H),(ox,oy+H)]; A=[];B=[]
for (x,y),(u,v) in zip(dst,src): A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
im.transform((W*4,int(H*3)),Image.PERSPECTIVE,tuple(np.linalg.solve(np.array(A),np.array(B))),Image.BICUBIC).save(sys.argv[2]); print('bidang acuan di',dst)
