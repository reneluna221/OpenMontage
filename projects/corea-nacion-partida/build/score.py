"""Biblioteca de partitura y ambientes (síntesis propia, sin muestras externas)."""
import numpy as np,subprocess,re
import audio as A
SR=A.SR
class Bus:
    def __init__(s,D): s.D=D;s.n=int(D*SR);s.b=np.zeros((s.n,2))
    def add(s,x,at,g=1.0): A.place(s.b,x,at,g)
    def gain(s,t0,t1,g0,g1=None):
        g1=g0 if g1 is None else g1;i0=int(t0*SR);i1=min(s.n,int(t1*SR));s.b[i0:i1]*=np.linspace(g0,g1,i1-i0)[:,None]
def midi(name):
    m=re.match(r'([A-G]#?)(\d)',name);return A.hz(m.group(1),int(m.group(2)))
def fade(x,a=0.5,r=1.0):
    x=A.st(x);n=len(x);e=np.ones(n);ia=int(a*SR);ir=int(r*SR)
    if ia>0: e[:min(ia,n)]=np.linspace(0,1,min(ia,n))**1.5
    if ir>0: e[-min(ir,n):]*=np.linspace(1,0,min(ir,n))**1.5
    return x*e[:,None]
def drone(bus,t0,t1,notes,gain=0.12,bright=0.45,a=3.0,r=3.0):
    bus.add(fade(A.pad([midi(n) for n in notes],t1-t0,bright,gain=gain),a,r),t0)
def strings(bus,t0,t1,notes,gain=0.10,bright=0.7,a=2.5,r=3.0):
    d=t1-t0;t=A.t_(d);vib=1+0.003*np.sin(2*np.pi*5.2*t)
    y=np.zeros(len(t))
    for n in notes:
        f=midi(n)
        for dt in (-0.006,0.0,0.006):
            ph=np.cumsum(f*(1+dt)*vib)/SR*2*np.pi
            y+=sum(np.sin(ph*h)*(bright**(h-1))/h for h in range(1,9))
    y=A.lp(y,1200+2500*bright)/len(notes)/3*gain*4
    bus.add(fade(y,a,r),t0)
def choir(bus,t0,t1,notes,gain=0.08,a=3.0,r=3.5):
    d=t1-t0;y=np.zeros(int(d*SR));t=A.t_(d)
    for n in notes:
        f=midi(n)
        for dt in (-0.004,0.0,0.004):
            ph=np.cumsum(f*(1+dt)*(1+0.004*np.sin(2*np.pi*4.6*t)))/SR*2*np.pi
            y+=sum(np.sin(ph*h)/h**0.9 for h in range(1,24))
    y=A.bp(y,420,900)*1.0+A.bp(y,900,1400)*0.7+A.bp(y,2200,2900)*0.3
    y=y/np.abs(y).max()*gain
    bus.add(fade(A.reverb(y,3.0,0.4),a,r),t0)
def piano(bus,notes,rv=3.5,mix=0.45,gain=1.0):
    """notes: [(t,'D4',dur,vel)]  → capa con reverb propia"""
    if not notes: return
    t_end=max(t for t,*_ in notes)+6;L=Bus(t_end)
    for t,nm,dur,vel in notes: L.add(A.piano(midi(nm),max(dur,2.5),vel),t)
    y=A.reverb(L.b,rv,mix);bus.add(y,0,gain)
def pulse(bus,t0,t1,bpm=54,gain=0.5,f0=58,accent=0):
    t=t0;k=0;step=60/bpm
    while t<t1:
        bus.add(A.st(A.thump(gain*(1.0 if k%2==0 else 0.55)*(1.3 if accent and k%accent==0 else 1),0.6,f0)),t);t+=step;k+=1
def taiko(bus,t,gain=0.8):
    bus.add(A.st(A.reverb(A.impact(2.0,95,gain),2.0,0.3)),t)
def roll(bus,t0,t1,gain=0.3):
    n=int((t1-t0)*SR);x=A.lp(A.noise(t1-t0),200)*np.linspace(0.1,1,n)**2*gain*3
    x+=A.st(np.sin(2*np.pi*55*A.t_(t1-t0)))[:,0]*np.linspace(0,1,n)**2*gain*0.5
    bus.add(A.st(x),t0)
def riser(bus,t0,t1,gain=0.18,top=2400):
    d=t1-t0;n=int(d*SR);x=A.bp(A.noise(d,'pink'),150,top)*np.linspace(0,1,n)**2.5
    f=60*np.exp(np.linspace(0,np.log(6),n));x+=0.5*np.sin(np.cumsum(f)/SR*2*np.pi)*np.linspace(0,1,n)**2.5
    bus.add(A.reverb(A.st(x*gain),2.5,0.2),t0)
def reverse_hit(bus,t_end,L=2.5,gain=0.25,f=146.8):
    y=A.reverb(A.st(A.pad([f,f*1.5,f*2],L,0.5,gain=1.0)),3,0.4)[::-1].copy()
    y*=np.linspace(0,1,len(y))[:,None]**2;bus.add(y*gain,t_end-L)
def swell_noise(bus,t0,t1,gain=0.2,lo=300):
    d=t1-t0;n=int(d*SR);x=A.lp(A.noise(d,'pink'),lo)*np.sin(np.linspace(0,np.pi,n))**2*gain;bus.add(A.st(x),t0)
def bells(bus,notes,gain=0.06):
    for t,nm,d in notes: bus.add(A.reverb(A.st(A.bell(midi(nm),d,gain)),4,0.45),t)
def tick(bus,t,g=0.12,hi=9000):
    x=A.bp(A.noise(0.05),2500,hi)*np.exp(-np.arange(int(0.05*SR))/SR*160)*g;bus.add(A.reverb(A.st(x),0.8,0.2),t)
def clock(bus,t0,t1,rate=1.0,g=0.08):
    t=t0
    while t<t1: tick(bus,t,g);t+=1/rate
def scratch(bus,t0,t1,g=0.10):
    d=t1-t0;n=int(d*SR);x=A.bp(A.noise(d),1800,6500)*(0.6+0.4*np.sin(np.linspace(0,d*38,n)))*np.sin(np.linspace(0,np.pi,n))**0.5*g;bus.add(A.st(x),t0)
def bed(bus,t0,t1,kind,gain=1.0,fade_s=1.5):
    d=t1-t0
    if kind=='room': y=A.st(A.roomtone(d,0.022))
    elif kind=='birds': y=A.st(A.roomtone(d,0.012))+A.st(A.birds(d,0.5,0.03))
    elif kind=='village': y=A.st(A.wind(d,0.04,0.12))+A.st(A.birds(d,0.8,0.035))+A.st(A.roomtone(d,0.01))
    elif kind=='wind': y=A.st(A.wind(d,0.10,0.2))
    elif kind=='wind_hard': y=A.st(A.wind(d,0.20,0.3))
    elif kind=='snow': y=A.st(A.wind(d,0.13,0.18))+A.st(A.footsteps_snow(d,1.5,0.05))
    elif kind=='border': y=A.st(A.wind(d,0.07,0.10))+A.st(insects(d,0.012))
    elif kind=='office': y=A.st(A.roomtone(d,0.03))+A.st(lamp_hum(d))
    elif kind=='war': y=A.st(A.lp(A.noise(d,'brown'),180)*0.12)+A.st(A.wind(d,0.05,0.1))
    elif kind=='city': y=A.st(A.lp(A.noise(d,'pink'),700)*0.03)+A.st(A.lp(A.noise(d,'brown'),160)*0.07)
    elif kind=='space': y=A.st(A.lp(A.noise(d,'brown'),90)*0.15)+A.st(shimmer(d))
    elif kind=='crowd': y=A.st(murmur(d))
    elif kind=='silence': return
    else: raise KeyError(kind)
    bus.add(fade(y,fade_s,fade_s),t0,gain)
def lamp_hum(d): t=A.t_(d);return (np.sin(2*np.pi*100*t)*0.006+np.sin(2*np.pi*200*t)*0.003)
def insects(d,g):
    t=A.t_(d);return A.bp(A.noise(d),3500,6500)*(0.5+0.5*np.sin(2*np.pi*7*t))*g*(0.4+0.6*np.sin(2*np.pi*0.1*t)**2)
def shimmer(d):
    t=A.t_(d);return sum(np.sin(2*np.pi*f*t+k)*0.004*(0.5+0.5*np.sin(2*np.pi*(0.05+0.03*k)*t)) for k,f in enumerate((880,1318,1760,2637)))
def murmur(d):
    y=0
    for k in range(5): y=y+A.bp(A.noise(d),200+k*40,900+k*90)*(0.5+0.5*np.sin(A.t_(d)*(0.3+0.17*k)+k))*0.018
    return y
def load_nar(path,pad_to,lead=0.0):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',path,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
    b=np.zeros(int(pad_to*SR));s=int(lead*SR);b[s:s+len(x)]=x[:len(b)-s];return b
def mix(nar,tracks,music_floor=0.30,mus_gain=0.62,amb_gain=0.9,fx_gain=0.9):
    """tracks: dict music/amb/fx (Bus). voz dominante: ducking sobre música y 50% sobre ambiente"""
    n=len(nar);L=min(n,tracks['music'].n)
    nd=A.duck_env(nar,floor=music_floor)[:L]
    mus=tracks['music'].b[:L]*nd[:,None];amb=tracks['amb'].b[:L]*(0.55+0.45*nd)[:,None];fx=tracks['fx'].b[:L]
    narS=np.stack([nar[:L],nar[:L]],1)
    return narS+mus*mus_gain+amb*amb_gain+fx*fx_gain
