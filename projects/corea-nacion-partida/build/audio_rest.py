import sys;sys.path.insert(0,'.')
from score import *
import audio as A
ROOT='/home/user/OpenMontage/projects/corea-nacion-partida/'
TAIL=1.2
def fin(nar,M,B,F,name,D,end_hit=None):
    out=mix(nar,dict(music=M,amb=B,fx=F),0.32,0.62)
    out[:int(0.05*SR)]*=np.linspace(0,1,int(0.05*SR))[:,None]
    out[-int(0.6*SR):]*=np.linspace(1,0,int(0.6*SR))[:,None]
    A.write(ROOT+f'work/audio/{name}.wav',out);return out
def c2():
    D=136.28+TAIL;M=Bus(D);B=Bus(D);F=Bus(D)
    drone(M,0,14.5,['D2','A2','C3'],0.11,0.4,2,3);pulse(M,3,14.4,58,0.30,50)
    piano(M,[(1.0,'A3',5,.5),(4.0,'F3',5,.5),(7.0,'E3',5,.5)])
    M.add(A.st(A.reverb(A.impact(3.5,62,0.5),3,0.3)),14.5)
    taiko(M,25.7,0.9);taiko(M,27.2,0.7);roll(M,25.0,25.7,0.2)
    drone(M,14.5,33,['D1','D2','A2','D#3'],0.13,0.35,1.5,3);pulse(M,15,33,72,0.38,50)
    strings(M,33.2,54.9,['D3','F3','A#3'],0.07,0.6,3,4);reverse_hit(M,33.2,3.0,0.28)
    drone(M,33.2,54.9,['D2','A2','D3'],0.11,0.4,2,3)
    bells(M,[(43.4,'D5',5),(44.8,'A4',5),(46.2,'F4',5)])
    # lamento (desplazados, familias)
    choir(M,54.9,75.5,['D3','F3','A3','C4'],0.07,3,4)
    piano(M,[(56,'A4',5,.6),(58.5,'F4',5,.55),(61,'D4',5,.55),(65,'C4',5,.5),(69,'A3',5,.5),(72,'F3',6,.5)])
    # armisticio: silencio relativo
    drone(M,75.5,90.8,['D2','A2'],0.05,0.3,2,3);piano(M,[(77,'D3',6,.4),(82,'F3',6,.4)])
    drone(M,90.8,104.9,['D2','A2','F3'],0.09,0.4,2,3);strings(M,92,104.9,['D3','F3','A3'],0.06,0.6,3,3)
    drone(M,104.9,119.3,['D2','A#2','F3'],0.10,0.4,2,2);pulse(M,106,118,54,0.30,50)
    piano(M,[(108,'A3',5,.5),(111,'G#3',5,.5),(114,'F3',5,.5)])
    # ascenso a órbita
    drone(M,119.3,D,['D2','A2','D3','F#3'],0.13,0.55,3,1.2);strings(M,124.3,134,['D3','A3','D4','F#4'],0.08,0.7,3,3)
    riser(M,124.3,134.5,0.18);M.add(A.st(A.reverb(A.impact(4.5,58,0.7),4,0.35)),135.0)
    bed(B,0,14.5,'wind',0.6);bed(B,14.5,33.5,'war',0.9);bed(B,33.5,43.5,'war',0.5);bed(B,43.5,54.9,'office',0.8)
    bed(B,54.9,63.9,'snow',0.9);bed(B,63.9,75.5,'crowd',0.8);bed(B,75.5,90.8,'room',0.8)
    bed(B,90.8,104.9,'border',0.8);bed(B,104.9,111.6,'wind',0.7);bed(B,111.6,124.3,'office',0.5);bed(B,124.3,D,'space',0.8)
    for t in (14.9,15.9,17.2,18.0): F.add(A.st(A.thump(0.5,0.7,45)),t)
    t=76.5
    while t<80: F.add(A.st(A.paper(0.3,0.12)),t);t+=1.3
    fin(load_nar(ROOT+'assets/audio/bloque2.mp3',D),M,B,F,'c2',D)
def c3():
    D=182.13+TAIL;M=Bus(D);B=Bus(D);F=Bus(D)
    drone(M,0,10.8,['D2','A2','C3'],0.09,0.35,2,3);piano(M,[(1,'F3',5,.5),(4,'E3',5,.5),(7.5,'D3',5,.5)])
    drone(M,10.8,29.2,['D2','A2','D3'],0.09,0.4,3,3);strings(M,12,29.2,['D3','F#3','A3'],0.06,0.6,3,3)
    # sur: armonías brillantes
    strings(M,29.2,62.9,['D3','F#3','A3','E4'],0.08,0.75,3,3);drone(M,29.2,62.9,['D2','A2'],0.09,0.5,3,3)
    piano(M,[(31,'D5',4,.55),(33,'F#5',4,.5),(35.5,'A5',4,.5),(40,'E5',4,.5),(45,'D5',4,.5),(50,'F#4',5,.5),(55,'A4',5,.5)])
    pulse(M,45.9,62.9,76,0.25,50)
    # norte: oscuro
    drone(M,62.9,97.1,['D1','A1','D#2'],0.14,0.3,3,3);pulse(M,70,97,48,0.30,50)
    strings(M,66,97.1,['D3','F3','G#3'],0.06,0.5,3,3)
    drone(M,97.1,130,['D2','A2','C3'],0.09,0.4,3,3);piano(M,[(100,'A3',6,.4),(106,'F3',6,.4),(112,'E3',6,.4),(120,'D3',6,.4)])
    # acercamiento orbital y revelado NASA a 144.6
    drone(M,130,144.6,['D2','A2','D3','F#3'],0.12,0.5,3,0.5);riser(M,130,144.4,0.20);roll(M,142,144.5,0.2)
    M.add(A.st(A.reverb(A.impact(5,52,0.8),4,0.35)),144.6);bells(M,[(144.7,'D4',6),(146.2,'A4',6),(148,'F#5',6)])
    F.add(A.st(A.click(0.05,0.3)) if hasattr(A,'click') else A.st(A.thump(0.05,0.3,900)),144.55)
    strings(M,144.6,167.4,['D3','A3','D4','F#4'],0.08,0.7,3,3)
    drone(M,144.6,D,['D2','A2','D3'],0.11,0.45,2,2.5)
    piano(M,[(156,'D4',5,.5),(159,'F#4',5,.5),(162,'A4',5,.5),(168,'D5',6,.5),(172,'A4',6,.5)])
    drone(M,167.4,D,['D2','A2','F3'],0.09,0.4,2,3)
    bed(B,0,10.8,'city',0.4);bed(B,10.8,29.2,'office',0.6);bed(B,29.2,62.9,'city',0.9);bed(B,62.9,97.1,'wind_hard',0.5)
    bed(B,62.9,97.1,'silence');bed(B,97.1,130,'wind',0.5);bed(B,130,D,'space',0.9)
    fin(load_nar(ROOT+'assets/audio/bloque3.mp3',D),M,B,F,'c3',D)
def c4():
    D=167.31+TAIL;M=Bus(D);B=Bus(D);F=Bus(D)
    piano(M,[(0.8,'D4',5,.6),(2.4,'F4',5,.55),(4.0,'A4',5,.55),(5.8,'G4',5,.55),(8.0,'F4',5,.55),(10.0,'D4',6,.5)])
    drone(M,0,29,['D2','A2','F3'],0.09,0.45,3,3)
    strings(M,11.7,29,['D3','F3','A3'],0.06,0.65,3,3);piano(M,[(14,'A4',5,.5),(18,'F4',5,.5),(22,'D5',5,.5),(26,'C5',5,.5)])
    bells(M,[(29.2,'D5',5),(30.8,'A5',5)]);strings(M,29,41.3,['D3','A3','D4','F#4'],0.08,0.75,2,3)
    drone(M,41.3,56,['D2','A2','C3'],0.11,0.35,2,3);pulse(M,42,55.6,50,0.30,50)
    piano(M,[(60.8,'D4',5,.6),(63,'F4',5,.5),(66,'A4',5,.55),(69,'D5',6,.5)])
    drone(M,55.9,75.5,['D2','A2','D3'],0.10,0.45,3,3);strings(M,60,75.5,['D3','F3','A3'],0.06,0.6,3,3)
    # reencuentro: cálido
    strings(M,75.5,91.5,['D3','F#3','A3','D4'],0.09,0.8,3,3);choir(M,76,91.5,['D3','A3','D4','F#4'],0.06,3,3)
    piano(M,[(77,'A4',6,.6),(80,'F#4',6,.55),(83,'D5',6,.55),(86,'E5',6,.55),(88.5,'F#5',6,.5)])
    # temporal: la puerta se cierra
    drone(M,91.5,102.7,['D2','A2','F3'],0.09,0.35,2,3);M.add(A.st(A.thump(0.5,0.9,45)),100.8)
    # constitución: disonancia fría
    drone(M,102.7,119.2,['D2','G#2','A#2','E3'],0.11,0.3,2,3);strings(M,104,119.2,['D3','G#3','A#3'],0.05,0.4,3,3)
    pulse(M,104,118.5,46,0.28,50)
    # generaciones: crece
    strings(M,119.2,135.8,['D3','A3','D4','F4'],0.08,0.7,3,3);piano(M,[(121,'D4',5,.55),(124,'F4',5,.5),(127,'A4',5,.5),(131,'D5',5,.5)])
    drone(M,135.8,141,['D2','A2'],0.10,0.4,1,2);reverse_hit(M,141.0,2.5,0.25)
    piano(M,[(141.5,'F4',6,.5),(146,'D4',6,.5),(150,'A3',6,.5),(153,'F3',7,.5)])
    drone(M,141,155.4,['D2','A2','F3'],0.09,0.4,3,3)
    M.add(A.st(A.reverb(A.impact(4.5,58,0.6),4,0.35)),155.6)
    strings(M,155.6,162.5,['D3','F3','A3'],0.05,0.5,2,3)
    # resolución
    drone(M,162.4,D,['D2','A2','D3','F#3'],0.12,0.5,1,1.5);bells(M,[(162.6,'D4',6),(164.2,'A4',6)])
    M.add(A.st(A.reverb(A.impact(4.5,60,0.6),4,0.35)),163.0)
    bed(B,0,11.7,'room',0.8);bed(B,11.7,29,'crowd',0.7);bed(B,41.3,56,'wind',0.5);bed(B,55.9,75.5,'border',0.8)
    bed(B,75.5,91.5,'birds',0.8);bed(B,91.5,102.7,'wind',0.6);bed(B,102.7,119.2,'office',0.6);bed(B,135.8,141,'border',0.7)
    bed(B,155.4,162.4,'wind',0.5)
    for t in (3.0,3.75,4.5,5.25,6.0,6.75,7.5,8.25,9.0): tick(F,t,0.05,4000)
    fin(load_nar(ROOT+'assets/audio/bloque4.mp3',D),M,B,F,'c4',D)
if __name__=='__main__':
    import time
    for n in sys.argv[1:]:
        t=time.time();globals()[n]();print(n,'audio',time.time()-t,flush=True)
