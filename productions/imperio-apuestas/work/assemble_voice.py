import subprocess, numpy as np, json, wave
sr=44100
def pcm(f, ss=None, to=None):
    c=["ffmpeg","-v","error"]+(["-ss",str(ss)] if ss is not None else [])+(["-to",str(to)] if to is not None else [])+["-i",f,"-f","f32le","-ac","1","-ar",str(sr),"-"]
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,dtype=np.float32).copy()
def fade(a, ms=12, head=False, tail=True):
    n=int(sr*ms/1000)
    if tail: a[-n:]*=np.linspace(1,0,n)
    if head: a[:n]*=np.linspace(0,1,n)
    return a
def sil(s): return np.zeros(int(round(s*sr)),dtype=np.float32)
CUT_B2=229.95  # dentro del silencio entre «beneficios,» y la repetición «porque detrás…»
plan=[("b1",None,None,0.60),("b2",None,CUT_B2,0.12),("b2c",None,None,1.40),("b3",None,None,0.90),("b4",None,None,0.0)]
out=[]; t=0.0; tl=[]
for name,ss,to,gap in plan:
    a=pcm(f"{name}.mp3",ss,to); a=fade(a,12,head=(len(out)>0 and name=="b2c")) 
    tl.append({"src":name,"start":round(t,3),"end":round(t+len(a)/sr,3),"src_in":ss or 0,"src_out":to or round(len(a)/sr,3)})
    out.append(a); t+=len(a)/sr
    if gap: out.append(sil(gap)); t+=gap
y=np.concatenate(out)
pk=np.max(np.abs(y)); print("duración %.3f s  pico %.2f dBFS"%(len(y)/sr,20*np.log10(pk)))
with wave.open("voz_master.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes())
json.dump({"sr":sr,"duration":len(y)/sr,"segments":tl,"cut_b2":CUT_B2,"removed_b2_tail":[CUT_B2,233.169],"gaps":{"b1>b2":0.60,"b2>b2c":0.12,"b2c>b3":1.40,"b3>b4":0.90}},open("../work/voice_timeline.json","w"),indent=1)
print(json.dumps(tl))
