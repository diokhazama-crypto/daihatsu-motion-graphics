import cv2, numpy as np
im=cv2.imread('assets/karakter_sheet.png')
# front figure region
x0,y0,x1,y1=40,60,320,1000
crop=im[y0:y1,x0:x1].copy()
h,w=crop.shape[:2]
mask=np.full((h,w),cv2.GC_PR_BGD,np.uint8)
mask[:15,:]=cv2.GC_BGD; mask[:,:10]=cv2.GC_BGD; mask[:,-10:]=cv2.GC_BGD; mask[-10:,:]=cv2.GC_BGD
# sure foreground: central body column
mask[int(h*.2):int(h*.9), int(w*.3):int(w*.7)]=cv2.GC_FGD
mask[int(h*.02):int(h*.15), int(w*.38):int(w*.62)]=cv2.GC_FGD
cv2.fillPoly(mask,[np.array([(68,95),(80,95),(88,200),(80,310),(62,310),(64,200)])],cv2.GC_FGD)
bg=np.zeros((1,65));fg=np.zeros((1,65))
cv2.grabCut(crop,mask,None,bg,fg,8,cv2.GC_INIT_WITH_MASK)
m=((mask==1)|(mask==3)).astype(np.uint8)*255
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
# waist-up crop, upscale 3.5x, smooth the alpha edge
S=3.5
rgb=crop[:560]; a=m[:560]
rgb=cv2.resize(rgb,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4)
a=cv2.resize(a,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
# buang kotak latar cokelat di atas rambut kanan atas
reg=(slice(40,170),slice(500,640))
px=rgb[reg].astype(int)  # BGR
bad=((px[:,:,2]-px[:,:,0])>18)&(px.max(axis=2)<120)
sub=a[reg]; sub[bad]=0; a[reg]=sub
a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
a=cv2.erode(a,np.ones((5,5),np.uint8))
a=cv2.GaussianBlur(a,(0,0),1.6)
a=np.clip((a.astype(np.float32)-110)*255/(200-110),0,255).astype(np.uint8)
blur=cv2.GaussianBlur(rgb,(0,0),1.4)
rgb=cv2.addWeighted(rgb,1.5,blur,-0.5,0)
out=cv2.cvtColor(rgb,cv2.COLOR_BGR2BGRA); out[:,:,3]=a
cv2.imwrite('public/majapahit/char.png',out)
print(out.shape)
