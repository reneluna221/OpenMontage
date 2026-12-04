import sys;sys.path.insert(0,'.')
from shots import *
import audio as A,numpy as np,pilot,subprocess
P=ROOT+'work/pilot/'
# re-render s2,s3 con colas extra para fundidos que no desplazan la sincronía
pilot_s=pilot
acc=concat_xfade([P+'s1.mp4',P+'s2.mp4',P+'s3.mp4',P+'s4.mp4'],[7.4,4.5,3.2,5.7],[0,0.4,0.4],P+'video.mp4')
print('video dur',acc)
# ---------- audio ----------
D=20.0;n=int(D*A.SR);mus=np.zeros((n,2));amb=np.zeros((n,2));fx_=np.zeros((n,2))
nar=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',ROOT+'assets/audio/bloque1.mp3','-t','18.9','-f','f32le','-ac','1','-ar',str(A.SR),'-'],capture_output=True).stdout,np.float32)
nar=nar*np.concatenate([np.ones(len(nar)-int(0.25*A.SR)),np.linspace(1,0,int(0.25*A.SR))])
narS=np.zeros((n,2));A.place(narS,nar,0)
# música: pad Dm + piano disperso
A.place(mus,A.pad([A.hz('D',2),A.hz('A',2),A.hz('D',3),A.hz('F',3)],12,0.5,gain=0.12),0)
A.place(mus,A.pad([A.hz('A#',2),A.hz('F',3),A.hz('D',4)],10,0.45,gain=0.10),9.0)
for t_,nm,o,v in ((0.9,'A',4,.8),(2.3,'F',4,.7),(4.1,'E',4,.7),(5.6,'D',4,.8),(7.9,'A',3,.6),(9.6,'D',3,.7),(12.0,'F',4,.5),(15.3,'A',3,.5)):
    A.place(mus,A.reverb(A.piano(A.hz(nm,o),4.0,v),3.5,0.45),t_)
A.place(mus,A.reverb(A.piano(A.hz('D',2),6.0,0.9,gain=0.2),4,0.35),18.3)
mus=A.reverb(mus,4.0,0.25)
# ambientes
amb[:int(12.5*A.SR)]+=A.st(A.roomtone(12.5,0.022))*np.linspace(1,1,int(12.5*A.SR))[:,None]
A.place(amb,A.st(A.birds(11.5,0.5,0.03)),0.3)
A.place(amb,A.st(A.wind(D-13.5,0.10,0.2)),13.5)
amb[int(11.3*A.SR):int(12.5*A.SR)]*=np.linspace(1,0.0,int(12.5*A.SR)-int(11.3*A.SR))[:,None]*0+1
# foley
A.place(fx_,A.st(A.paper(0.4,0.22)),0.45);A.place(fx_,A.st(A.paper(0.3,0.16)),2.7);A.place(fx_,A.st(A.paper(0.3,0.12)),5.9)
# ticks de contador (aceleran) 11.55-14.0
t=11.65;k=0
while t<13.9:
    tick=A.bp(A.noise(0.05),2500,9000)*np.exp(-np.arange(int(0.05*A.SR))/A.SR*160)*0.12
    A.place(fx_,A.reverb(tick,0.8,0.25),t);t+=max(0.05,0.30*(1-(t-11.65)/2.4)**1.4+0.05)
# swell + impacto en la línea
sw=A.lp(A.noise(3.5,'pink'),600)*np.linspace(0,1,int(3.5*A.SR))**3*0.25
A.place(fx_,sw,15.0);A.place(fx_,A.st(A.impact(3.5,64,0.5)),17.55)
# sidechain
nd=A.duck_env(nar if len(nar)==n else np.pad(nar,(0,n-len(nar))),floor=0.30)
mus*=nd[:,None];amb*=(0.5+0.5*nd)[:,None]
musg=0.55;mix=narS*1.0+mus*musg+amb*0.9+fx_*0.9
mix[:int(0.05*A.SR)]*=np.linspace(0,1,int(0.05*A.SR))[:,None];mix[-int(0.6*A.SR):]*=np.linspace(1,0,int(0.6*A.SR))[:,None]
A.write(P+'mix_raw.wav',mix)
subprocess.run(f"ffmpeg -v error -y -i {P}mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 {P}mix.wav",shell=True,check=True)
subprocess.run(f"ffmpeg -v error -y -i {P}video.mp4 -i {P}mix.wav -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest {ROOT}work/PILOTO_COREA_1080p.mp4",shell=True,check=True)
print('listo')
