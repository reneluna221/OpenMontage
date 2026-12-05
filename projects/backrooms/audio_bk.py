# Diseño sonoro propio (síntesis, sin muestras de terceros): zumbido fluorescente, ventilación, pasos lejanos con reverberación.
import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf
SR=48000; DUR=122.4; N=int(SR*DUR); rng=np.random.default_rng(2026)
t=np.arange(N)/SR
def lp(x,f,o=2): return sg.sosfilt(sg.butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sg.sosfilt(sg.butter(o,f,'high',fs=SR,output='sos'),x)
def bp(x,a,b,o=2): return sg.sosfilt(sg.butter(o,[a,b],'band',fs=SR,output='sos'),x)
def env(points): # puntos (t,gain_db) -> curva lineal en dB
    ts,gs=zip(*points); return 10**(np.interp(t,ts,gs)/20)
FLICK=[5.25+0,5.4,15.6+8.0,15.6+11.45,31.0+10.15,47.3+9.35,58.3+2.3,58.3+12.05,77.9+10.6,92.4+9.2,112.6+6.3]
# 1 zumbido (60 Hz red EE. UU. → 120 Hz y armónicos)
hum=(np.sin(2*np.pi*120*t)*.5+np.sin(2*np.pi*240.4*t)*.22+np.sin(2*np.pi*360.9*t)*.12+np.sin(2*np.pi*481.2*t)*.05)
hum*= (1+.18*np.sin(2*np.pi*.23*t))
buzz=bp(rng.normal(0,1,N),1800,4200)*.05*(1+.5*np.sin(2*np.pi*.37*t))
hum=hum+buzz
gate=np.ones(N)
for f in FLICK:
    for a,b in ((f,f+.06),(f+.11,f+.18)): gate[int(a*SR):int(b*SR)]=.15
gate=lp(gate,200,1); hum*=gate
click=np.zeros(N)
for f in FLICK:
    for a in (f,f+.11):
        i=int(a*SR); click[i:i+300]+=rng.normal(0,1,300)*np.exp(-np.arange(300)/60)*.5
# 2 ventilación
vent=lp(rng.normal(0,1,N),420,2)*(.75+.25*np.sin(2*np.pi*.06*t+1))+bp(rng.normal(0,1,N),700,1300)*.12*(.6+.4*np.sin(2*np.pi*.045*t))
# 3 pasos lejanos
def step(amp=1.0):
    L=int(.35*SR);x=np.arange(L)/SR
    thump=np.sin(2*np.pi*(95-40*x*6)*x)*np.exp(-x*22)
    tick=hp(rng.normal(0,1,L),1500)*np.exp(-x*90)*.22
    return (thump+tick)*amp
steps=np.zeros(N)
def put(at,amp):
    s=step(amp);i=int(at*SR);steps[i:i+len(s)]+=s[:N-i]
for k in range(12): put(.7+k*.62,.55+.08*(k%2))              # recorrido inicial
for at in (36.6,52.9,53.5,99.0,99.65):                        # esporádicos
    put(at,.35)
for k in range(12): put(102.2+k*.62,.5+.08*(k%2))            # salida, marcha atrás
# reverberación sintética (cola ~2.4 s) solo para los pasos
L=int(2.6*SR);ir=rng.normal(0,1,L)*np.exp(-np.arange(L)/SR*2.6);ir=lp(ir,2800);ir[0]=0
rev=sg.fftconvolve(steps,ir*.012)[:N]
steps_w=steps*.35+rev*1.0
# 4 mezcla del lecho por secciones (dB relativos)
bed_gain=env([(0,-34),(6,-34),(6.5,-38),(30,-38),(31,-36),(88,-36),(88.6,-48),(92,-48),(92.7,-36),(112,-36),(112.6,-34),(119,-34),(121.2,-40),(122.4,-90)])
bed=(hum*.9+vent*.9)*bed_gain
fx=(click*.35+steps_w*.9)*10**(-30/20)
# 5 acento final: bajo grave que crece y corte del tubo
swell=np.sin(2*np.pi*55*t)*env([(0,-200),(119.8,-200),(120.6,-42),(121.4,-40),(121.9,-200)])
tick=np.zeros(N);i=int(121.55*SR);L2=int(.4*SR);x=np.arange(L2)/SR
tick[i:i+L2]=(np.sin(2*np.pi*80*x)*np.exp(-x*30)+hp(rng.normal(0,1,L2),900)*np.exp(-x*120)*.3)*10**(-26/20)
mono=bed+fx+swell+tick
# estéreo suave
d=int(.0007*SR); L_=mono+np.roll(vent,d)*bed_gain*.15; R_=mono+np.roll(vent,-d)*bed_gain*.15
st=np.stack([L_,R_],1); st/=np.abs(st).max()*1.2
wf.write('audio_bed.wav',SR,(st*32767).astype(np.int16)); print('ok',st.shape)
