import numpy as np, wave
sr=48000; dur=141.0; n=int(sr*dur); t=np.arange(n)/sr
rng=np.random.default_rng(7)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/sr); y=np.zeros_like(x); s=0.0
    # simple one-pole
    from scipy.signal import lfilter
    return lfilter([1-a],[1,-a],x)
# drone pad: A1 stack, slow LFO, evolves
f0=[55,82.4,110,164.8,220.5]
pad=np.zeros(n)
for i,f in enumerate(f0):
    for d in (-0.25,0.0,0.31):
        lfo=0.5+0.5*np.sin(2*np.pi*(0.02+0.013*i)*t+i*1.7)
        pad+=np.sin(2*np.pi*(f+d)*t+i)*(0.5/(i+1))*(0.4+0.6*lfo)
pad*=0.35
# brown noise rumble
w=rng.standard_normal(n); br=lp(w,90); br/=np.abs(br).max(); rum=br*0.25
# dark shimmer (filtered noise high, very quiet, slow swell)
sh=lp(w,5000)-lp(w,2500); sh/=np.abs(sh).max(); shim=sh*0.05*(0.5+0.5*np.sin(2*np.pi*0.05*t))
bed=pad+rum+shim
# section gain envelope: intensity per scene
env=np.interp(t,[0,3,14,28,46,56,67,80,92,100,109,111.5,113,125,135.5,141],
              [.55,.9,.7,.65,.6,.55,.7,.8,.6,.55,.12,.5,.8,.7,.35,.15])
bed*=env
def ev(x,at,sig):
    i=int(at*sr);m=min(len(sig),n-i);x[i:i+m]+=sig[:m]
def sub_boom(f=42,d=3.0,g=.9):
    tt=np.arange(int(d*sr))/sr; return np.sin(2*np.pi*(f+30*np.exp(-tt*2.5))*tt)*np.exp(-tt*1.3)*g
def tone(f,d=3.5,g=.12,att=.02):
    tt=np.arange(int(d*sr))/sr; e=np.minimum(tt/att,1)*np.exp(-tt*1.1)
    return (np.sin(2*np.pi*f*tt)+.4*np.sin(2*np.pi*f*2.01*tt)+.2*np.sin(2*np.pi*f*3*tt))*e*g
def glint(f,g=.05):
    tt=np.arange(int(1.4*sr))/sr; return np.sin(2*np.pi*f*tt)*np.exp(-tt*4.5)*g*(1+0.3*np.sin(2*np.pi*13*tt))
ev(bed,0.1,sub_boom())            # hook impact (the strongest accent besides finale)
ev(bed,14.5,sub_boom(48,2.2,.35)) # planet appears
ev(bed,29.0,tone(220,4,.07)); ev(bed,43.3,tone(329.6,5,.12)); ev(bed,43.3,sub_boom(55,2.5,.4))  # hollows reveal
for k,at in enumerate([57.6,58.9,60.5,62.2,63.6]): ev(bed,at,glint(1800+k*210,.025))  # volatiles escaping
for k,at in enumerate([73.0,74.6,75.4,76.9,77.6,78.5]): ev(bed,at,glint(2400+k*330,.04)) # ice crystals
ev(bed,80.5,tone(196,4,.07)); ev(bed,99.5,tone(146.8,4.5,.07))
ev(bed,111.6,tone(261.6,5,.08)); ev(bed,117.6,tone(392,4,.07)) # arrival / capture
ev(bed,135.9,sub_boom(40,4,.5)); ev(bed,135.9,tone(174.6,5,.08))   # final line
bed=bed/np.abs(bed).max()*0.6
# narration
import subprocess
subprocess.run(['ffmpeg','-v','error','-y','-i','src/narr.mp3','-ar','48000','-ac','1','work/narr.wav'],check=True)
with wave.open('work/narr.wav') as wf: nv=np.frombuffer(wf.readframes(wf.getnframes()),dtype=np.int16).astype(float)/32768
voice=np.zeros(n); voice[:len(nv)]=nv
# duck bed under voice (smoothed envelope)
e=np.abs(voice); e=lp(e,6); e/=max(e.max(),1e-6); duck=1-0.55*np.clip(e*3,0,1)
bed=bed*duck*0.5
def save(x,name):
    x=np.clip(x,-1,1); 
    with wave.open(name,'wb') as w2: w2.setnchannels(1);w2.setsampwidth(2);w2.setframerate(sr);w2.writeframes((x*32767).astype(np.int16).tobytes())
save(bed,'work/bed.wav'); save(voice,'work/voice.wav')
