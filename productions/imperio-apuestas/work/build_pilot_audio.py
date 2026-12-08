import sys, json, subprocess, wave, numpy as np, re
sys.path.insert(0,"/home/user/OpenMontage/cloud-x/audio"); import mp_sfx
P="/home/user/OpenMontage/projects/imperio-apuestas"; sr=48000; DUR=20.30; N=int(DUR*sr)
inv=json.load(open(f"{P}/work/assets.json")); V={v["id"]:v["path"] for v in inv["videos"]}
def dec(path,ss=0,t=None,sr=sr):
    c=["ffmpeg","-v","error","-ss",str(ss)]+(["-t",str(t)] if t else [])+["-i",path,"-f","f32le","-ac","1","-ar",str(sr),"-"]
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,dtype=np.float32).copy()
def put(buf,y,at,g=0,fi=0,fo=0):
    y=y.copy()*10**(g/20); n=len(y)
    if fi: k=int(fi*sr); y[:k]*=np.linspace(0,1,min(k,n))[:min(k,n)]
    if fo: k=int(fo*sr); y[-k:]*=np.linspace(1,0,min(k,n))[:min(k,n)]
    s=int(at*sr); e=min(N,s+n)
    if e>s: buf[s:e]+=y[:e-s]
db=lambda x:10**(x/20)
voice=np.zeros(N,np.float32); v=dec(f"{P}/audio/voz_master.wav",0,DUR); voice[:min(N,len(v))]=v[:N]
voice[-int(.18*sr):]*=np.linspace(1,0,int(.18*sr))
# envolvente de la voz → ducking suave de las capas
env=np.sqrt(np.convolve(voice**2,np.ones(int(.06*sr))/int(.06*sr),mode="same")); act=(env>db(-42)).astype(np.float32)
duck=1-(1-db(-7))*np.convolve(act,np.hanning(int(.35*sr))/np.hanning(int(.35*sr)).sum(),mode="same")
bed=np.zeros(N,np.float32); fx=np.zeros(N,np.float32)
# estadio: multitud desde el primer instante (síntesis CC0) → audio ambiente del propio plano v12 (sin voces detectadas) cuando aparece
crowd=mp_sfx.load("snd.amb.crowd",sr); cl=np.tile(crowd,4)[:int(9*sr)]
put(bed,cl,0,-17,fi=0.05,fo=0.8)
put(bed,mp_sfx.load("snd.crowd.cheer_synth",sr),0.62,-20,fi=.1,fo=1.2)        # el golpe + la respiración del estadio
put(bed,dec(V["v12"],0,4.62),8.42,-21,fi=.5,fo=.9)                              # ambiente propio del plano del estadio
put(bed,np.tile(mp_sfx.load("snd.amb.crowd_murmur",sr),3)[:int(4.6*sr)],15.6,-23,fi=1.2,fo=.2)  # sala de casa, murmullo lejano
put(bed,mp_sfx.load("snd.amb.tension_drone",sr),2.2,-30,fi=1.2,fo=1.4)           # tensión sutil durante la contradicción
# foley
put(fx,mp_sfx.load("snd.drum.dhol_low",sr),0.52,-9)                                # golpe al balón
put(fx,mp_sfx.load("snd.device.loading_tick",sr),3.02,-14); put(fx,mp_sfx.load("snd.device.loading_tick",sr),3.62,-14)  # moneda
put(fx,mp_sfx.load("snd.foley.coin_drop",sr),7.52,-12)                              # la moneda cae sobre «negocio»
print("nan voice",np.isnan(voice).any(),"bed",np.isnan(bed).any(),"duck",np.isnan(duck).any(),"fx",np.isnan(fx).any(), float(np.abs(voice).max()), float(np.abs(bed).max()))
mix=voice+bed*duck+fx*0.9
mix[-int(.18*sr):]*=np.linspace(1,0,int(.18*sr))
# ganancia común hasta −14 LUFS (voz sin procesar)
def lufs(x):
    with wave.open("_t.wav","wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes())
    p=subprocess.run(["ffmpeg","-nostats","-hide_banner","-i","_t.wav","-af","ebur128=peak=true","-f","null","-"],capture_output=True).stderr.decode()
    p=p[p.rindex("Summary"):]
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",p)[-1]),float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS",p)[-1])
def limit(x,gain_db):
    y=(x*db(gain_db)).astype(np.float32)
    r=subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(sr),"-ac","1","-i","-","-af","alimiter=limit=0.85:attack=4:release=60:level=0","-c:a","pcm_s16le","pilot_audio.wav"],input=y.tobytes(),capture_output=True)
    o=subprocess.run(["ffmpeg","-nostats","-hide_banner","-i","pilot_audio.wav","-af","ebur128=peak=true","-f","null","-"],capture_output=True).stderr.decode(); o=o[o.rindex("Summary"):]
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",o)[-1]),float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS",o)[-1])
L,pk=lufs(mix); g=-14-L
for _ in range(3):
    L2,pk2=limit(mix,g); print("ganancia %.2f -> %.1f LUFS, pico %.1f dBFS"%(g,L2,pk2))
    if abs(L2+14)<=0.4: break
    g+= -14-L2
