import subprocess,numpy as np
w,h=270,480
d=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",""+__import__("sys").argv[1]+"","-vf",f"scale={w}:{h}:flags=area,format=rgb24","-f","rawvideo","-"],capture_output=True).stdout,np.uint8).reshape(-1,h,w,3).astype(np.float32)
print(d.shape)
m=d.mean((1,2));dm=np.abs(m[1:-1]-(m[:-2]+m[2:])/2).max(1)
r=np.array([np.abs(d[i]-(d[i-1]+d[i+1])/2).mean() for i in range(1,len(d)-1)])
med=np.array([np.median(r[max(0,i-8):i+9]) for i in range(len(r))]);q=r/med
print("kecerahan loncat maks",dm.max(),dm.argmax()+1);
for i in np.argsort(-q)[:10]:print(i+1,"t=%.2f"%((i+1)/30),"r=%.2f med=%.2f rasio=%.2f"%(r[i],med[i],q[i]))
for a,b in((0,10),(5,10)):print("sisa",a,r[np.arange(1,len(d)-1)%10==a].mean())
print("umum",r.mean())
