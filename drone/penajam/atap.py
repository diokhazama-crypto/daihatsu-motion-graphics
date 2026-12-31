# detail atap dealer yang terlihat saat kamera mengitari gedung dari atas
AT=Batch(); ax0,ax1,ay0,ay1=XL+.62,XR-.82,YF+.22,YB-.22; hz=HT
MT.update(membran=halus_mat('membran',(.60,.62,.63),(.52,.54,.56),.35,.62,.10,60), sambung=mat('sambung',(.44,.46,.48),.6), solar=mat('solar',(.012,.020,.055),.12,coat=1), seng2=mat('seng2',(.62,.64,.66),.32,metal=.7))
AT.box('membran',ax0,ax1,ay0,ay1,hz,hz+.006); [AT.box('sambung',x-.035,x+.035,ay0,ay1,hz+.006,hz+.010) for x in np.arange(ax0+1.0,ax1,1.0)]; [AT.box('sambung',ax0,ax1,y-.03,y+.03,hz+.006,hz+.011) for y in (ay0+4.7,ay0+9.6)]
for a in ((ax0,ax1,ay0,ay0+.10),(ax0,ax1,ay1-.10,ay1),(ax0,ax0+.10,ay0,ay1),(ax1-.10,ax1,ay0,ay1)): AT.box('sambung',*a,hz+.006,hz+.09)
for x,y in ((ax0+.5,ay1-.5),(-1.5,ay1-.45),(6.0,ay1-.5),(ax1-.5,ay1-.45)): AT.cyl('besi',x,y,.13,.13,hz+.01,hz+.02,20); AT.cyl('besi',x,y,.10,.03,hz+.02,hz+.12,12)
for x,y,h in ((-4.6,18.4,.55),(1.2,21.7,.75),(4.4,28.3,.45),(12.4,19.8,.65)): AT.cyl('pvc',x,y,.055,.055,hz,hz+h,12); AT.cyl('pvc',x,y,.11,.09,hz+h,hz+h+.05,14); AT.cyl('sambung',x,y,.16,.07,hz+.006,hz+.09,14)
hx,hy=9.9,19.6; AT.box('cat',hx-.6,hx+.6,hy-.6,hy+.6,hz,hz+.42); AT.box('seng2',hx-.66,hx+.66,hy-.66,hy+.66,hz+.42,hz+.47); cap(AT,'besi',(hx-.15,hy-.5,hz+.52),(hx+.15,hy-.5,hz+.52),.015,.015,8)      # lubang akses atap
for x,y,s_ in ((-1.8,24.4,1.0),(-.4,24.5,.92),(13.6,24.2,1.05)):                 # unit luar AC lantai 2
    AT.box('beton2',x-.5,x+.5,y-.24,y-.12,hz,hz+.09); AT.box('beton2',x-.5,x+.5,y+.12,y+.24,hz,hz+.09); AT.box('putihcat',x-.46*s_,x+.46*s_,y-.18,y+.18,hz+.09,hz+.09+.62*s_); AT.box('abu',x-.36*s_,x+.12*s_,y-.187,y-.18,hz+.14,hz+.64*s_); cap(AT,'karet',(x+.46*s_,y,hz+.25),(x+.62,y+.1,hz+.03),.022,.022,8)
for a,b_ in (((-1.2,24.4),(-1.2,27.0)),((-1.2,27.0),(6.4,27.0)),((13.0,24.2),(9.1,26.4))): cap(AT,'pvc',(*a,hz+.10),(*b_,hz+.10),.028,.028,8)
for x in np.arange(-1.0,6.2,1.4): AT.box('beton2',x-.10,x+.10,26.9,27.1,hz,hz+.07)
for sx,xw in ((1,XR-.6),(-1,XL+.4)):                                             # dinding samping: sambungan panel, talang air, kabel & unit AC
    for y in np.arange(YF+3.0,YB-1,3.0): AT.box('sambung',*sorted((xw,xw+sx*.004)),y-.007,y+.007,F1+.05,HT-.02)
    AT.box('sambung',*sorted((xw,xw+sx*.004)),YF,YB,F1+2.85,F1+2.865); AT.box('cat',*sorted((xw,xw+sx*.05)),YF,YB,F1-.14,F1+.06)
    for y in (YF+.9,YB-1.1): cap(AT,'pvc',(xw+sx*.09,y,H0+.1),(xw+sx*.09,y,HT-.25),.05,.05,12); AT.box('pvc',*sorted((xw,xw+sx*.20)),y-.12,y+.12,HT-.32,HT-.08); [AT.box('abu',*sorted((xw,xw+sx*.15)),y-.065,y+.065,z_,z_+.03) for z_ in np.arange(H0+1.2,HT-.6,1.9)]
for x in np.arange(XL+3.4,XR-1,3.0): AT.box('sambung',x-.007,x+.007,YB,YB+.004,F1+.08,HT-.02)      # sambungan panel dinding belakang
AT.box('sambung',XL+.4,XR-.6,YB,YB+.004,F1+2.85,F1+2.865)
AT.box('cat',XL+.35,XR-.55,YB,YB+.05,F1-.14,F1+.06)
cap(AT,'besi',(ax0+1.0,ay0+.6,hz),(ax0+1.0,ay0+.6,hz+2.3),.022,.014,8); [cap(AT,'besi',(ax0+1.0-l,ay0+.6,hz+1.5+i*.16),(ax0+1.0+l,ay0+.6,hz+1.5+i*.16),.008,.008,6) for i,l in enumerate((.42,.36,.30,.24,.18))]    # antena
AT.build('atapdealer',True,('besi','pvc'))
