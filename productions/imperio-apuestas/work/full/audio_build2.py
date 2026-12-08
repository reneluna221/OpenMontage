import sys, json, subprocess, re, wave, numpy as np, random, os
from scipy.signal import lfilter, butter, sosfilt
sys.path.insert(0,"/home/user/OpenMontage/cloud-x/audio"); import mp_sfx
sys.path.insert(0,"/home/user/OpenMontage/projects/imperio-apuestas/work/full"); import anim
P="/home/user/OpenMontage/projects/imperio-apuestas"; A=f"{P}/work/full/audio"; sr=48000; DUR=1394.70; N=int(DUR*sr)
db=lambda x:10**(x/20)
inv=json.load(open(f"{P}/work/assets.json")); V={v["id"]:v["path"] for v in inv["videos"]}
def dec(path,ss=0,t=None):
    c=["ffmpeg","-v","error","-ss",str(ss)]+(["-t",str(t)] if t else [])+["-i",path,"-f","f32le","-ac","1","-ar",str(sr),"-"]
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,dtype=np.float32).copy()
def put(buf,y,at,g=0,fi=0,fo=0):
    y=y.astype(np.float32)*db(g); n=len(y)
    if fi: k=min(n,int(fi*sr)); y[:k]*=np.linspace(0,1,k)
    if fo: k=min(n,int(fo*sr)); y[-k:]*=np.linspace(1,0,k)
    s=int(at*sr); e=min(len(buf),s+n)
    if s<len(buf) and e>s and s>=0: buf[s:e]+=y[:e-s]
def sfx(i): return mp_sfx.load("snd."+i,sr)
def loopx(y,dur,xf=0.6):
    k=int(xf*sr); out=np.zeros(int(dur*sr)+len(y),np.float32); pos=0; first=True
    while pos<int(dur*sr):
        seg=y.copy()
        if not first: seg[:k]*=np.linspace(0,1,k); out[pos:pos+k]*=np.linspace(1,0,k)
        out[pos:pos+len(seg)]+=seg; pos+=len(seg)-k; first=False
    return out[:int(dur*sr)]
# ------------------------------------------------------------- voz
voice=np.zeros(N,np.float32); v=dec(f"{P}/audio/voz_master.wav"); voice[:min(N,len(v))]=v[:N]
vend=len(v)/sr; print("voz",vend)
hop=480; nf=N//hop; fr_=np.sqrt((voice[:nf*hop].reshape(nf,hop)**2).mean(1))
act=(fr_>db(-44)).astype(np.float32); ker=np.hanning(41); ker/=ker.sum()
sm=np.convolve(act,ker,mode="same")
def curve(depth_db,att=None):
    c=1-(1-db(depth_db))*sm; return np.interp(np.arange(N)/hop,np.arange(nf)+0.5,c).astype(np.float32)
duck_m=curve(-8); duck_a=curve(-5)
vrms=float(np.sqrt((voice[fr_.repeat(hop)[:N]>db(-44)]**2).mean())) if False else float(np.sqrt((voice**2).sum()/max(1,(act.sum()*hop))))
print("rms voz activa",20*np.log10(vrms))
# ------------------------------------------------------------- música sintética propia
rng=random.Random(2025); mL=np.zeros(N,np.float32); mR=np.zeros(N,np.float32)
mf=lambda m:440*2**((m-69)/12)
def pad(notes,dur,bright=1800,vib=0.18):
    n=int(dur*sr); t=np.arange(n)/sr; y=np.zeros(n)
    for m in notes:
        f=mf(m)
        for d in (-0.07,0.0,0.06):
            ff=f*2**(d/12); ph=2*np.pi*ff*t+0.8*np.sin(2*np.pi*vib*t+rng.random()*6)
            for h in range(1,6): y+=np.sin(h*ph)/h**1.3
    y/=max(1,len(notes))*3*1.5
    sos=butter(2,bright,fs=sr,output="sos"); y=sosfilt(sos,y)
    a=int(min(3.5,dur*0.4)*sr); env=np.ones(n); env[:a]=np.linspace(0,1,a)**1.5; env[-a:]=np.linspace(1,0,a)**1.5
    return (y*env).astype(np.float32)
def pluck(m,dur=3.0,g=0.996,bright=0.5):
    f=mf(m); L=int(sr/f); x=np.zeros(int(dur*sr)); x[:L+1]=np.random.RandomState(int(m*13)).randn(L+1)
    a=np.zeros(L+2); a[0]=1; a[L]=-bright*g; a[L+1]=-(1-bright)*g
    y=lfilter([1],a,x); y/=max(1e-6,np.abs(y).max()); k=int(0.35*sr); y[-k:]*=np.linspace(1,0,k); return y.astype(np.float32)
def fmkey(m,dur=3.5,idx=2.2):
    f=mf(m); t=np.arange(int(dur*sr))/sr; e=np.exp(-t*1.1); y=np.sin(2*np.pi*f*t+idx*e*np.sin(2*np.pi*f*t))*e
    y+=0.4*np.sin(2*np.pi*f*2*t)*np.exp(-t*2.5); k=int(0.2*sr); y[-k:]*=np.linspace(1,0,k); return (y/1.4).astype(np.float32)
def bell(m,dur=2.5):
    f=mf(m); t=np.arange(int(dur*sr))/sr; y=np.sin(2*np.pi*f*t)*np.exp(-t*2.2)+0.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*4.5); return y.astype(np.float32)
def sub(m,dur):
    n=int(dur*sr); t=np.arange(n)/sr; a=int(min(2,dur*.3)*sr); env=np.ones(n); env[:a]=np.linspace(0,1,a); env[-a:]=np.linspace(1,0,a)
    return (np.sin(2*np.pi*mf(m)*t)*env).astype(np.float32)
def st(buf_l,buf_r,y,at,g,pan=0.0):
    put(buf_l,y,at,g+(-pan*3 if pan>0 else 0)); put(buf_r,y,at,g+(pan*3 if pan<0 else 0))
PROG={"mx":[([57,60,64,67],[45]),([53,57,60,64],[41]),([55,60,64,67],[48]),([55,59,62,67],[43])],
      "ec":[([50,57,59,66],[38]),([47,54,57,62],[35]),([43,50,54,59],[43]),([45,52,57,61],[45])],
      "ps":[([52,59,62,66],[40]),([48,55,59,64],[36]),([45,52,55,59],[45]),([50,57,60,64],[38])],
      "te":[([50,54,57,61],[38]),([50,54,57,59],[38]),([47,54,57,62],[35]),([50,55,59,62],[38])],
      "cl":[([57,60,64,67],[45]),([53,57,60,64],[41]),([55,60,64,67],[48]),([55,59,62,67],[43])]}
MOOD=[(0,80,"mx"),(80,275.4,"ec"),(275.4,589.1,"ec"),(589.1,955,"ps"),(955,1224.3,"te"),(1224.3,1298,"ps"),(1298,1394.7,"cl")]
BLK=8.0
def compose(t0,t1,mood):
    prog=PROG[mood]; t=t0; i=0
    while t<t1-0.5:
        notes,bass=prog[i%4]; d=min(BLK+3.0,t1-t+3.0)
        y=pad(notes,d,bright={"te":1300,"ec":1900,"mx":2100,"ps":1500,"cl":2300}[mood])
        put(mL,y,t,-2.0); put(mR,np.roll(y,int(0.011*sr)),t,-2.0)
        b=sub(bass[0],min(BLK+1.0,t1-t+1.0)); st(mL,mR,b,t,-4.0)
        # figuras según el carácter del tema
        s=t
        if mood in("mx","cl"):
            step=0.75 if mood=="mx" else 1.0; k=0
            while s<min(t+BLK,t1):
                m=notes[[1,2,3,2][k%4]]+12*(k%8==7); vel=-17-3*rng.random(); y=pluck(m); st(mL,mR,y,s,vel,pan=((k%3)-1)*0.6); s+=step; k+=1
        elif mood=="ec":
            for k in range(4):
                m=notes[rng.choice([1,2,3])]+12; st(mL,mR,bell(m),s+k*2.0+rng.random()*0.3,-21,pan=rng.random()-0.5)
        elif mood=="ps":
            for k in range(3):
                m=notes[rng.choice([1,2,3])]+12*rng.choice([0,1]); st(mL,mR,fmkey(m),s+0.5+k*2.7,-18-2*rng.random(),pan=rng.random()-0.5)
        elif mood=="te":
            for k in range(16):
                m=[74,78,81,85][rng.randint(0,3)]+rng.choice([0,12]) ; st(mL,mR,bell(m,1.2)*0.5,s+k*0.5,-30,pan=rng.random()*2-1)
        t+=BLK; i+=1
for a,b,m in MOOD: compose(a,b,m); print("música",m,a,b,flush=True)
# final de la película: acorde de do mayor largo
fin=pad([48,55,60,64,67],10.0,2400); put(mL,fin,1384.5,-4); put(mR,fin,1384.5,-4)
# nivel de la música respecto de la voz
mus=np.stack([mL,mR]); mrms=float(np.sqrt((mus[:,:int(vend*sr)]**2).mean()))
mus*= (vrms*db(-15))/max(mrms,1e-9)
# silencios intencionales de la música (antes de revelaciones)
dips=[(337.0,1.2),(344.6,0.9),(389.9,0.8),(476.5,0.0),(977.0,1.0),(1271.0,1.4),(1386.2,1.2),(1370.0,0.0),(722.3,2.0),(739.6,1.0),(297.2,0)]
dipc=np.ones(N,np.float32)
for t,d in dips:
    if d<=0: continue
    a=int(t*sr); n=int(d*sr); ramp=int(0.25*sr); c=np.ones(n+2*ramp); c[:ramp]=np.linspace(1,db(-16),ramp); c[ramp:ramp+n]=db(-16); c[ramp+n:]=np.linspace(db(-16),1,ramp)
    e=min(N,a+len(c)); dipc[a:e]=np.minimum(dipc[a:e],c[:e-a])
# ------------------------------------------------------------- ambientes y foley
amb=np.zeros(N,np.float32); fx=np.zeros(N,np.float32)
def A_(i,t0,t1,g,fi=1.0,fo=1.0): put(amb,loopx(sfx(i),t1-t0),t0,g,fi,fo)
# cold open (como el piloto)
put(amb,np.tile(sfx("amb.crowd"),2)[:int(9*sr)],0,-17,fi=0.05,fo=0.8)
put(amb,sfx("crowd.cheer_synth"),0.62,-20,fi=.1,fo=1.2); put(amb,dec(V["v12"],0,4.62),8.42,-21,fi=.5,fo=.9)
put(amb,np.tile(sfx("amb.crowd_murmur"),3)[:int(4.6*sr)],15.6,-23,fi=1.2,fo=.2); put(amb,sfx("amb.tension_drone"),2.2,-30,fi=1.2,fo=1.4)
put(fx,sfx("drum.dhol_low"),0.52,-9); put(fx,sfx("device.loading_tick"),3.02,-14); put(fx,sfx("device.loading_tick"),3.62,-14); put(fx,sfx("foley.coin_drop"),7.52,-12)
# capítulo I
A_("amb.crowd_murmur",20.3,38.0,-27,1.5,1.5); put(fx,sfx("device.phone_buzz"),38.9,-17); put(fx,sfx("device.notify_soft"),41.0,-22)
A_("amb.tension_drone",55.3,71.3,-33,2,2); put(fx,sfx("ui.count_run"),55.3,-24); put(fx,sfx("hit.soft"),68.9,-20)
A_("amb.vinyl_crackle",89.4,111.7,-33,1.5,1.5); put(fx,sfx("foley.typewriter"),95.5,-20); put(fx,sfx("foley.stamp"),98.2,-17)
put(fx,sfx("device.keyboard_mech_soft"),130.0,-22); put(fx,sfx("device.notify_ding"),133.6,-26)
for k,(nm,_) in enumerate(anim.ORDER.items()): put(fx,sfx("ui.tick"),151.05+_*0.14,-24)
put(fx,sfx("ui.count_run"),167.7,-23); put(fx,sfx("ui.count_run"),176.5,-23); put(fx,sfx("hit.soft"),180.7,-18)
put(fx,sfx("ui.count_run"),189.4,-26); put(fx,sfx("hit.soft"),198.5,-18)
for t in (203.8,205.0,206.9,208.0): put(fx,sfx("ui.pop"),t,-24)
A_("amb.office",221.1,245.0,-31,1.5,1.5); A_("trailer.heartbeat_loop",262.5,275.4,-32,2,0.5)
put(fx,sfx("foley.coin_drop"),275.9,-14)
# capítulo II: la moneda
put(fx,sfx("foley.coin_drop"),283.1,-15)
for t in (292.7,293.5): put(fx,sfx("paper.rustle"),t,-17)
put(fx,sfx("foley.coin_drop"),294.9,-16); put(fx,sfx("ui.pop"),297.7,-22); put(fx,sfx("ui.pop"),298.6,-22); put(fx,sfx("ui.success"),304.2,-24)
put(fx,sfx("hw.click_latch"),310.8,-18); put(fx,sfx("paper.rustle"),313.4,-18); put(fx,sfx("ui.pop"),318.0,-21)
put(fx,sfx("foley.coin_drop"),325.2,-12); put(fx,sfx("paper.rustle"),326.3,-18); put(fx,sfx("ui.pop"),327.5,-22); put(fx,sfx("ui.pop"),328.7,-22)
put(fx,sfx("ui.tick"),333.2,-22); put(fx,sfx("ui.tick"),335.3,-22); put(fx,sfx("hit.low_thump"),338.2,-10); put(fx,sfx("hit.cinema"),345.3,-15)
put(fx,sfx("device.card_flip"),346.8,-22); put(fx,sfx("paper.card_riffle"),357.4,-24)
put(fx,sfx("ui.pop"),380.6,-22); put(fx,sfx("ui.pop"),382.3,-22); put(fx,sfx("ui.pop"),384.0,-22); put(fx,sfx("ui.pop"),390.6,-23); put(fx,sfx("ui.pop"),392.3,-23); put(fx,sfx("ui.pop"),394.0,-23); put(fx,sfx("hit.soft"),398.7,-15)
put(fx,sfx("hit.soft"),408.2,-18); put(fx,sfx("hit.low_thump"),409.6,-13)
A_("amb.crowd",415.7,430.0,-35,2,2); put(fx,sfx("hit.soft"),418.2,-18); put(fx,sfx("hit.soft"),422.8,-18); put(fx,sfx("hit.low_thump"),427.1,-13)
put(fx,sfx("ui.pop"),443.0,-22); put(fx,sfx("ui.pop"),447.0,-22); put(fx,sfx("ui.pop"),450.4,-22); put(fx,sfx("hit.soft"),460.6,-18)
put(fx,sfx("ui.count_run"),473.2,-23); put(fx,sfx("ui.count_run"),479.0,-26)
for i in range(10): put(fx,sfx("ui.tick"),486.8+i*0.4,-23)
for t in (491.9,496.0,500.0): put(fx,sfx("ui.toggle_off"),t,-21)
for t in (500.8,502.2,503.6,505.0,506.4,507.8,509.2): put(fx,sfx("ui.drop_snap"),t,-22)
for t in (516.2,517.7,519.2): put(fx,sfx("ui.pop"),t,-22)
put(fx,sfx("hit.soft"),519.9,-15)
A_("amb.city",533.3,559.2,-33,2,2); put(fx,sfx("ui.type_key"),523.5,-26)
A_("amb.crowd",572.0,589.5,-38,6,0.3)
# capítulo III
A_("amb.crowd",589.5,599.0,-29,0.5,0.3); put(fx,sfx("hit.soft"),599.0,-16); put(amb,sfx("crowd.cheer_synth"),599.2,-12,fi=.05,fo=1.5)
put(amb,dec(V["v09"],0,7.4),600.9,-24,fi=.4,fo=.8)
A_("amb.applause",608.4,616.3,-30,1,1.5); A_("trailer.heartbeat_loop",626.2,651.0,-33,3,2)
put(fx,sfx("hit.low_thump"),722.9,-12); put(amb,sfx("crowd.aww_synth"),724.0,-30,fi=.1,fo=1.0); A_("trailer.heartbeat_loop",731.5,745.0,-31,1,1.5); put(fx,sfx("hit.sub_drop"),740.2,-14)
put(fx,sfx("device.notify_soft"),801.8,-22); put(fx,sfx("device.message_received"),802.9,-22); put(fx,sfx("foley.paper_tear"),824.6,-26)
put(fx,sfx("device.progress_fill"),878.4,-24); put(fx,sfx("device.progress_fill"),887.4,-24); put(fx,sfx("hit.soft"),893.2,-17)
for t in (898.0,902.0): put(fx,sfx("ui.toggle_off"),t,-21)
for t in (963.2,964.2,965.2,966.6): put(fx,sfx("ui.tick"),t,-21)
put(fx,sfx("ui.stream_tick"),970.7,-22); put(fx,sfx("riser.noise_1bar"),974.0,-30); put(fx,sfx("hit.sub_drop"),977.5,-13)
# capítulo IV
put(fx,sfx("foley.paper_tear"),1016.0,-27); put(fx,sfx("foley.stamp"),1021.1,-17)
put(fx,sfx("device.progress_fill"),1043.2,-24); put(fx,sfx("hit.soft"),1047.4,-16); put(fx,sfx("ui.pop"),1059.8,-22); put(fx,sfx("ui.pop"),1066.5,-22); put(fx,sfx("hit.low_thump"),1072.2,-13)
A_("amb.server_hum",1114.3,1260.0,-34,3,3); put(fx,sfx("hit.soft"),1120.1,-20)
put(fx,sfx("ui.stream_tick"),1177.3,-22); put(fx,sfx("hit.soft"),1181.1,-16)
for t in (1184.0,1186.0,1188.4): put(fx,sfx("ui.pop"),t,-22)
for t in (1338.5,1341.2,1344.2): put(fx,sfx("ui.pop"),t,-23)
A_("amb.city",1224.3,1268.0,-34,2,2)
put(fx,sfx("hit.low_thump"),1271.8,-11)
A_("amb.crowd",1298.1,1331.0,-30,2,2)
for t in (1315.0,1318.2,1321.9,1325.9): put(fx,sfx("ui.pop"),t,-23)
put(fx,sfx("hw.power_off"),1367.3,-15); A_("amb.crowd_murmur",1369.9,1380.0,-30,1,3)
put(fx,sfx("cartoon.whistle"),1383.8,-13); put(fx,sfx("foley.coin_drop"),1386.9,-12); put(fx,sfx("hit.cinema"),1388.6,-14)
# ------------------------------------------------------------- mezcla
mix=np.zeros((2,N),np.float32)
for ch in (0,1): mix[ch]=voice+mus[ch]*duck_m*dipc+amb*duck_a*dipc*0.9+fx*0.9
mix[:,-int(1.8*sr):]*=np.linspace(1,0,int(1.8*sr))
print("nan",np.isnan(mix).any(),"pico previo",float(np.abs(mix).max()))
def meas(path):
    o=subprocess.run(["ffmpeg","-nostats","-hide_banner","-i",path,"-af","ebur128=peak=true","-f","null","-"],capture_output=True).stderr.decode(); o=o[o.rindex("Summary"):]
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",o)[-1]),float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS",o)[-1])
def render(g):
    y=(mix*db(g)).T.astype(np.float32)
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(sr),"-ac","2","-i","-","-af","alimiter=limit=0.85:attack=4:release=60:level=0","-c:a","pcm_s16le",f"{A}/master_audio_v2.wav"],input=y.tobytes(),check=True)
    return meas(f"{A}/master_audio_v2.wav")
g=-14-(-20.0)
for _ in range(4):
    L,pk=render(g); print("ganancia %.2f dB -> %.2f LUFS, pico %.2f dBFS"%(g,L,pk),flush=True)
    if abs(L+14)<=0.3: break
    g+=-14-L
json.dump({"gain_db":g,"lufs":L,"peak":pk},open(f"{A}/master_audio_v2.json","w"))
