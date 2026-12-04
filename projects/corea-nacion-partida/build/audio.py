"""Síntesis propia (sin muestras de terceros): música, ambientes y foley. 48 kHz estéreo float32."""
import numpy as np
SR=48000
rng=np.random.default_rng(1953)
def t_(d): return np.arange(int(d*SR))/SR
def st(x): return np.stack([x,x],1) if x.ndim==1 else x
def env(n,a=0.01,d=0.1,s=0.7,r=0.3,sr=SR):
    e=np.ones(n);A=int(a*sr);D=int(d*sr);R=int(r*sr)
    e[:A]=np.linspace(0,1,max(A,1))
    if D>0 and A+D<n: e[A:A+D]=np.linspace(1,s,D);e[A+D:]=s
    if R>0 and R<n: e[-R:]*=np.linspace(1,0,R)
    return e
def lp(x,fc):
    """paso bajo por FFT (suave)"""
    X=np.fft.rfft(x,axis=0);f=np.fft.rfftfreq(len(x),1/SR)
    g=1/np.sqrt(1+(f/fc)**4);return np.fft.irfft(X*(g[:,None] if x.ndim>1 else g),len(x),axis=0)
def hp(x,fc): return x-lp(x,fc)
def bp(x,a,b): return lp(hp(x,a),b)
def noise(d,color='white'):
    n=int(d*SR);x=rng.standard_normal(n)
    if color=='pink':
        X=np.fft.rfft(x);f=np.fft.rfftfreq(n,1/SR);f[0]=1;x=np.fft.irfft(X/np.sqrt(f),n);x/=np.abs(x).max()
    elif color=='brown':
        x=np.cumsum(x);x-=np.linspace(x[0],x[-1],n);x/=np.abs(x).max()
    return x
def reverb(x,rt=3.0,mix=0.3,pre=0.02):
    x=st(x);n=int(rt*SR);tt=np.arange(n)/SR
    ir=np.stack([rng.standard_normal(n)*np.exp(-6.9*tt/rt) for _ in range(2)],1)
    ir=lp(ir,6000)*np.linspace(0,1,n)[:,None]**0.1
    ir[:int(pre*SR)]=0;ir/=np.sqrt((ir**2).sum())+1e-9
    L=len(x)+n;F=1<<(L-1).bit_length()
    y=np.stack([np.fft.irfft(np.fft.rfft(x[:,c],F)*np.fft.rfft(ir[:,c],F),F)[:len(x)] for c in range(2)],1)
    return x*(1-mix)+y*mix*1.8
def pad(freqs,d,bright=0.5,swell=0.4,detune=0.004,gain=0.08):
    t=t_(d);y=np.zeros(len(t))
    for f in freqs:
        for k,dt in enumerate((-detune,0,detune)):
            ff=f*(1+dt);ph=rng.uniform(0,6.28)
            y+=sum(np.sin(2*np.pi*ff*h*t+ph)*(bright**(h-1))/h for h in range(1,7))
    y=lp(y,900+2500*bright)
    lfo=1-swell*0.5*(1+np.sin(2*np.pi*t/ max(d,1)*0.5-1.57))
    return y/len(freqs)*gain*env(len(t),d*0.35,0,1,d*0.4)*(0.6+0.4*np.sin(np.pi*t/d)**2)
def piano(f,d=3.0,vel=0.7,gain=0.12):
    t=t_(d);y=np.zeros(len(t))
    for h,amp in ((1,1),(2,.5),(3,.3),(4,.18),(5,.1),(6,.06)):
        dec=np.exp(-t*(1.1+0.9*h)/ (1+f/500));y+=amp*np.sin(2*np.pi*f*h*t*(1+0.0004*h*h))*dec
    ham=noise(d)*np.exp(-t*60)*0.04;y+=ham
    return y/2.2*gain*vel
def bell(f,d=4.0,gain=0.06):
    t=t_(d);y=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*dc) for r,a,dc in ((1,1,.9),(2.76,.45,1.6),(5.4,.2,2.8)))
    return y*gain
def impact(d=3.0,f0=70,gain=0.7):
    t=t_(d);f=f0*np.exp(-t*1.6)+28;ph=2*np.pi*np.cumsum(f)/SR
    y=np.sin(ph)*np.exp(-t*1.5)+0.25*lp(noise(d),500)*np.exp(-t*5)
    return y*gain
def thump(gain=0.6,d=0.6,f0=58):
    t=t_(d);f=f0*np.exp(-t*9)+34;ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*7)*gain
def paper(d=0.35,gain=0.12):
    x=bp(noise(d),1500,7000)*np.exp(-((t_(d)-d*0.35)/(d*0.25))**2);return x*gain
def wind(d,gain=0.05,gust=0.15):
    n=noise(d,'pink');t=t_(d);m=0.55+0.45*np.sin(2*np.pi*gust*t+rng.uniform(0,6))*np.sin(2*np.pi*gust*0.37*t)
    return bp(n,120,1400)*m*gain
def roomtone(d,gain=0.02): return lp(noise(d,'brown'),300)*gain*3+lp(noise(d,'pink'),1800)*gain*0.3
def birds(d,density=0.6,gain=0.025):
    y=np.zeros(int(d*SR));t0=rng.uniform(0.5,2.0)
    while t0<d-0.5:
        f0=rng.uniform(2800,4600);n=int(rng.uniform(0.08,0.18)*SR);tt=np.arange(n)/SR
        for k in range(rng.integers(2,5)):
            s=int((t0+k*0.16)*SR);ff=f0*(1+0.25*np.sin(2*np.pi*rng.uniform(8,14)*tt)+rng.uniform(-.1,.1))
            c=np.sin(2*np.pi*np.cumsum(ff)/SR)*np.sin(np.pi*tt/tt[-1])**2*gain
            if s+n<len(y): y[s:s+n]+=c
        t0+=rng.uniform(2.5,7)/density
    return y
def footsteps_snow(d,rate=1.7,gain=0.05):
    y=np.zeros(int(d*SR));t0=0.2
    while t0<d-0.3:
        n=int(0.22*SR);c=bp(noise(0.22),300,3500)*np.exp(-np.arange(n)/SR*14)*gain*rng.uniform(.6,1)
        s=int(t0*SR);y[s:s+n]+=c[:len(y)-s];t0+=1/rate*rng.uniform(.85,1.15)
    return y
def place(buf,x,at,gain=1.0):
    x=st(x);s=int(at*SR)
    if s<0: x=x[-s:];s=0
    e=min(len(buf),s+len(x))
    if e>s: buf[s:e]+=x[:e-s]*gain
def mono_to_stereo_pan(x,p): 
    l=np.sqrt((1-p)/2+0.5*0);return np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)
NOTE={n:440*2**((m-9)/12) for n,m in zip('C C# D D# E F F# G G# A A# B'.split(),range(12))}
def hz(name,octv):
    return NOTE[name]*2**(octv-4)
def duck_env(narr,thr=0.02,floor=0.28,att=0.15,rel=0.7):
    """envolvente de ducking a partir de la voz: 1 sin voz, floor con voz"""
    m=np.abs(narr if narr.ndim==1 else narr.mean(1));w=int(0.05*SR)
    e=np.convolve(m,np.ones(w)/w,'same')[::w];a=(e>thr).astype(float)
    k=int(att*1000/50);g=np.convolve(a,np.ones(max(1,int(rel*1000/50)))/max(1,int(rel*1000/50)),'same');g=np.clip(g*1.3,0,1)
    d=1-(1-floor)*g;return np.interp(np.arange(len(m))/SR,np.arange(len(d))*0.05,d)
def write(path,x):
    import wave
    x=np.clip(st(x),-1,1);pcm=(x*32767).astype('<i2')
    with wave.open(path,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes())
