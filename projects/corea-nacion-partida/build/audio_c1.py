import sys;sys.path.insert(0,'.')
from score import *
from words import wt
import audio as A
ROOT='/home/user/OpenMontage/projects/corea-nacion-partida/'
NARR=131.08;TAIL=1.2;D=NARR+TAIL
def w(p,k=0): return wt(1,p,k)
def build():
    M=Bus(D);B=Bus(D);F=Bus(D)
    # ---- música ----
    drone(M,0,13,['D2','A2','D3','F3'],0.12,0.5,3,3)
    piano(M,[(0.9,'A4',4,.8),(2.3,'F4',4,.7),(4.1,'E4',4,.7),(5.6,'D4',4,.8),(7.9,'A3',4,.6),(9.6,'D3',5,.7),(12.0,'F4',4,.5),(15.3,'A3',4,.5),(23.5,'F3',5,.5),(26.0,'E3',5,.5)])
    drone(M,13,24,['A#2','F3','D4'],0.10,0.45,3,4)
    pulse(M,14.3,21.0,54,0.30)
    roll(M,w('Entre ellos'),w('Entre ellos')+1.8,0.12)
    M.add(A.st(A.reverb(A.impact(3.5,64,0.45),3,0.3)),w('Una frontera que')-1.2)
    strings(M,21.5,34,['D3','A3','D4'],0.07,0.6,3,4)
    reverse_hit(M,34.4,3.5,0.30,146.8)
    drone(M,34.4,49,['D1','D2','A2'],0.14,0.4,1.0,3)
    bells(M,[(34.5,'D4',5),(34.5+1.2,'A4',5)])
    drone(M,35.7,49,['D2','A2','D#3'],0.11,0.35,2,3)
    pulse(M,36,48.6,36,0.28,50)
    strings(M,43,49.5,['D3','F3','A3'],0.06,0.6,3,2)
    drone(M,48.6,61,['F2','C3','A3'],0.09,0.55,2.5,3)
    piano(M,[(49.5,'F4',4,.7),(50.8,'A4',4,.6),(52.1,'C5',4,.55),(53.6,'E4',4,.6),(55.0,'A3',5,.6),(56.5,'F4',4,.55),(58.0,'C4',4,.5),(59.0,'A3',5,.5)])
    drone(M,60,70.5,['D2','G#2','D3'],0.11,0.4,2,2)
    pulse(M,60,69.8,60,0.40,50);riser(M,w('Mientras las fuerzas soviéticas'),69.8,0.16)
    drone(M,69.9,81.5,['D2','A2'],0.05,0.35,2,3)
    piano(M,[(72.0,'D3',5,.4),(75.0,'F3',5,.4),(78.0,'E3',5,.45)])
    drone(M,81,99,['D2','A2','C3'],0.10,0.4,3,3)
    scratch(M,w('paralelo 38')-0.3,w('paralelo 38')+1.9,0.0)
    M.add(A.st(A.reverb(A.impact(3.5,70,0.5),3,0.3)),w('una coordenada'))
    piano(M,[(90.0,'A3',5,.5),(93.0,'F3',5,.55),(96.0,'E3',5,.5)])
    M.add(A.st(A.thump(0.5,0.8,50)),w('Era una solución militar'))
    pulse(M,98,107.4,66,0.36,50);strings(M,98,108,['D3','F3','A3'],0.07,0.6,2,2)
    strings(M,107.4,127,['D3','F3','A#3'],0.08,0.6,2,3)
    piano(M,[(w('Los coreanos habían')+0.3,'A4',4,.6),(w('Los coreanos habían')+1.8,'D5',4,.55)])
    drone(M,121,127.2,['D2','A2'],0.13,0.4,2,0.8)
    M.add(A.st(A.reverb(A.impact(4.5,60,0.7),4,0.35)),128.7)
    drone(M,128.7,D,['D2','A2','D3'],0.12,0.4,0.5,1.0)
    M.gain(126.2,127.7,1.0,0.0);M.gain(127.7,128.6,0.0)
    # ---- ambientes ----
    bed(B,0,12.5,'birds',1.0);bed(B,14.0,35.5,'wind',0.8);bed(B,35.0,49,'war',0.7)
    bed(B,48.4,60.5,'village',1.0);bed(B,59.8,70.5,'war',0.6);bed(B,69.5,81,'office',1.0)
    bed(B,80.5,98.5,'office',0.4);bed(B,98,D,'wind',0.5)
    # ---- foley ----
    for t,g in ((0.45,.22),(2.7,.16),(5.9,.12)): F.add(A.st(A.paper(0.4,g)),t)
    t=11.65
    while t<13.9:
        tick(F,t,0.12);t+=max(0.05,0.30*(1-(t-11.65)/2.4)**1.4+0.05)
    t=28.6
    while t<33.6:
        tick(F,t,0.09);t+=0.5-0.42*((t-28.6)/5.0)**1.2
    t=49.0
    while t<54.3: tick(F,t,0.05,6000);t+=0.55
    scratch(F,72.2,74.2,0.07);scratch(F,76.6,78.4,0.06);F.add(A.st(A.paper(0.5,0.12)),79.0)
    scratch(F,w('paralelo 38')+0.1,w('paralelo 38')+1.6,0.13)
    nar=load_nar(ROOT+'assets/audio/bloque1.mp3',D)
    out=mix(nar,dict(music=M,amb=B,fx=F),0.32,0.62)
    out[:int(0.05*SR)]*=np.linspace(0,1,int(0.05*SR))[:,None]
    out[-int(0.5*SR):]*=np.linspace(1,0,int(0.5*SR))[:,None]
    A.write(ROOT+'work/audio/c1.wav',out);return out
if __name__=='__main__':
    import time;t=time.time();build();print('c1 audio',time.time()-t)
