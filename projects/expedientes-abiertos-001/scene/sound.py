# Diseño sonoro sintetizado (numpy puro, CC0 propio): ambientes por lugar + foley ligado a acciones.
import numpy as np, wave, sys
SR=44100; DUR=179.0; N=int(SR*DUR); rng=np.random.default_rng(1998)
L=np.zeros(N); R=np.zeros(N)
def tt(d): return np.arange(int(d*SR))/SR
def noise(d): return rng.standard_normal(int(d*SR))
def filt(x,lo=None,hi=None):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); m=np.ones_like(f)
    if lo: m*=1/(1+(lo/np.maximum(f,1e-3))**4)
    if hi: m*=1/(1+(f/hi)**4)
    return np.fft.irfft(X*m,len(x))
def env(n,a,r): 
    e=np.ones(n); na=int(a*SR); nr=int(r*SR)
    if na>0: e[:na]=np.linspace(0,1,na)
    if nr>0: e[-nr:]=np.minimum(e[-nr:],np.linspace(1,0,nr))
    return e
def put(x,t0,g=1.0,pan=0.0):
    i=int(t0*SR); 
    if i>=N or i<0: return
    x=x[:N-i]; L[i:i+len(x)]+=x*g*(1-max(0,pan)); R[i:i+len(x)]+=x*g*(1+min(0,pan))
def seg(a,b,x,g,pan=0): put(x[:int((b-a)*SR)]*env(min(len(x),int((b-a)*SR)),1.2,1.2),a,g,pan)
def hit(f0=55,d=1.6,g=1,bright=0.3):
    t=tt(d); x=np.sin(2*np.pi*(f0+40*np.exp(-t*9))*t)*np.exp(-t*3.2)+bright*filt(noise(d),lo=80,hi=900)*np.exp(-t*12); return x
def click(d=.03,f=2200): t=tt(d); return np.sin(2*np.pi*f*t)*np.exp(-t*220)+.3*noise(d)*np.exp(-t*300)
def thud(d=.5,f=70): t=tt(d); return np.sin(2*np.pi*f*t)*np.exp(-t*14)+.4*filt(noise(d),hi=300)*np.exp(-t*20)
def drone(a,b,fs,g):
    d=b-a; t=tt(d); x=sum(np.sin(2*np.pi*f*t+i)*(0.6+0.4*np.sin(2*np.pi*(0.05+0.03*i)*t)) for i,f in enumerate(fs)); seg(a,b,x/len(fs),g)
def wind(a,b,g,pan=0):
    d=b-a; x=filt(noise(d),lo=120,hi=900)*(0.55+0.45*np.sin(2*np.pi*.11*tt(d)+1)**2); seg(a,b,x,g,pan)
def room(a,b,g): d=b-a; seg(a,b,filt(noise(d),lo=40,hi=260),g)
def water(a,b,g):
    d=b-a; t=tt(d); x=filt(noise(d),lo=200,hi=1800)*(0.5+0.5*np.sin(2*np.pi*.23*t)*np.sin(2*np.pi*.37*t+1))**1.5; seg(a,b,x,g)
def crackle(a,b,g,dens=40):
    for _ in range(int((b-a)*dens)):
        t0=a+rng.random()*(b-a); d=.02+rng.random()*.03; x=filt(noise(d),lo=1200)*np.exp(-tt(d)*120)*(0.3+rng.random()); put(x,t0,g*(0.4+rng.random()),rng.uniform(-.5,.5))
def heart(a,b,g,bpm=62):
    p=60/bpm; t=a
    while t<b: put(thud(.35,52),t,g); put(thud(.3,46),t+.28,g*.7); t+=p
def jingle(t0,n,g):
    for i in range(n): put(np.sin(2*np.pi*rng.uniform(3200,6200)*tt(.25))*np.exp(-tt(.25)*22),t0+i*rng.uniform(.03,.09),g*rng.uniform(.4,1),rng.uniform(-.6,.6))
def glass(t0,g):
    put(click(.05,3800)*2,t0,g); put(filt(noise(.25),lo=2500)*np.exp(-tt(.25)*30),t0,g)
    for i in range(14): put(np.sin(2*np.pi*rng.uniform(2800,7200)*tt(.3))*np.exp(-tt(.3)*18),t0+.05+i*rng.uniform(.04,.18),g*.35*rng.random(),rng.uniform(-.7,.7))
def creak(a,b,g):
    d=b-a; t=tt(d); f=180+60*np.sin(2*np.pi*.9*t)+40*t; ph=np.cumsum(f)/SR*2*np.pi; x=(np.sign(np.sin(ph))*.5+np.sin(ph*2.01)*.3)*(0.5+0.5*np.sin(2*np.pi*7*t))**2; x=filt(x,lo=200,hi=2200)*env(len(x),.3,.5); put(x,a,g)

# --- ambientes y foley, tiempos absolutos de la narración ajustada ---
room(0,4.0,.5); creak(.6,2.6,.5); put(thud(.6,60),2.6,.5)
drone(0,15.5,[55,82.5,110.5],.10); put(hit(48,2.5,.15),9.3,.45)
for i,t0 in enumerate([9.9,10.75,11.6]): put(thud(.5,64-i*6),t0+0.0,.45)
# E1 ámbar
put(hit(46,2.2,.2),15.5,.4); drone(15.5,74.2,[55,82.4,110,164.8],.09); wind(18.7,32,.5); wind(32,74,.18)
crackle(0,0,0)
for k in range(8): put(filt(noise(.4),lo=1500,hi=6000)*np.exp(-tt(.4)*8),28.3+k*.35,.16,rng.uniform(-.5,.5))   # papel que sale del bolsillo
put(thud(.4,90),23.9,.3)                                                                                         # marcador sobre el suelo
for c in range(31): put(click(.03,1800+c*9),32.5+ (c/31)*11.6,.18)                                               # conteo de líneas
for t0 in (32.7,38.7): put(filt(noise(5),lo=800,hi=2500)*np.sin(np.linspace(0,np.pi,int(5*SR)))*.3,t0,.05)     # roce de escaneo
for k in range(12): put(click(.02,900),44.5+k*.46,.16)                                                           # tic del tiempo (1999→2011)
put(hit(42,2.8,.3),55.6,.55); put(thud(.5,70),54.3,.3)                                                           # 2011
put(hit(40,2.5,.35),68.7,.6)                                                                                    # sello SIN SOLUCIÓN
heart(66,74,.18,52)
# E2 cian
put(hit(44,2.2,.2),74.2,.35); drone(74.2,122,[49,73.4,98,146.8],.08)
t=tt(6); party=sum(np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*2*t)>0) for f in (261,329,392)); seg(77.9,82.6,filt(party,hi=700)*.2,.12,.3)  # fiesta lejana, apagada
seg(77.9,83,filt(noise(5),lo=300,hi=1500),.08)
room(82,122,.35)
t=tt(5); eng=filt(np.sign(np.sin(2*np.pi*(38+10*np.sin(t))*t))*.6+noise(5)*.1,hi=260); put(eng*np.concatenate([np.linspace(0,1,int(3.4*SR)),np.linspace(1,0,int(1.6*SR))]),84.1,.35,-.3)
put(thud(.5,85),87.5,.3); put(click(.04,900),88.2,.2)
seg(89.9,96.7,np.sin(2*np.pi*740*tt(6.8))*0.2,.012)                    # silencio habitado: un único tono muy tenue
put(thud(.5,60),91.7,.18); put(thud(.5,60),93.0,.18); put(thud(.5,60),94.3,.18)
put(thud(.55,95),97.05,.55); put(thud(.4,130),98.15,.45); put(filt(noise(.5),lo=2000,hi=7000)*np.exp(-tt(.5)*8),99.25,.3); jingle(100.25,6,.35); put(np.sin(2*np.pi*1800*tt(.5))*np.exp(-tt(.5)*30)+np.sin(2*np.pi*2650*tt(.5))*np.exp(-tt(.5)*40),101.35,.3)
t=tt(7); hum=(np.sin(2*np.pi*100*t)+.5*np.sin(2*np.pi*200*t)+.2*np.sin(2*np.pi*50*t)); seg(102.6,109.6,hum*.05,1)
glass(105.2,.6)
for k in range(5): put(click(.03,400),106.9+k*.07,.12)
for t0 in (115.6,117.6,119.6): put(click(.05,520)*2,t0,.4); put(thud(.3,60),t0,.2)   # interruptores
heart(120.3,122.1,.16,50)
# E3 violeta
put(hit(41,2.4,.2),122.2,.35); drone(122.2,166.4,[41.2,61.7,82.4,123.5],.09); water(122,166.4,.35)
crackle(129.4,136.3,.45,60); crackle(134,137,.2,30); room(136.7,144.4,.2)
for k in range(20): put(click(.02,3000),137.2+k*.18,.04)
put(hit(38,2.5,.35),141.4,.6)
jingle(144.6,18,.4); put((np.sin(2*np.pi*2400*tt(1.2))+np.sin(2*np.pi*3600*tt(1.2))*.5)*np.exp(-tt(1.2)*4),147.4,.22)
for k,t0 in enumerate([154.6,155.4,156.1,157.0,157.9]): put(np.sin(2*np.pi*(700+k*140)*tt(.3))*np.exp(-tt(.3)*14),t0,.12,rng.uniform(-.6,.6))
heart(159,171,.22,56)
# cierre
put(hit(52,2.0,.2),166.4,.35); heart(171,176,.2,60)
put(hit(34,4.5,.45),175.0,.9); put(filt(noise(3),hi=500)*np.exp(-tt(3)*1.2),175.0,.2)
pk=max(abs(L).max(),abs(R).max()); L/=pk; R/=pk
s=(np.stack([L,R],1)*32767*.9).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes()); w.close()
