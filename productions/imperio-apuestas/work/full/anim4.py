from anim3 import *
INKC=(.09,.09,.10); GRN=(.20,.42,.33); BRK=(.62,.20,.20); NAVY=(.22,.30,.50)
def light(c,a=(.94,.91,.85),b=(.85,.81,.73)): stage(c,a,b)
@reg
def era(c,g):
    u=g-117.9
    k=pr(u,9,15); top=mix((.13,.10,.085),(.06,.08,.115),k)
    stage(c,top,mix(top,(0,0,0),.5),floor=800); glow(c,960,520,760,mix((1,.7,.4),(.4,.6,1),k),.10)
    a=fade(u,0,6.2,d=.7)
    if a>0:
        clockface(c,960,420,200,.05*u+.012*u*u,a); txt(c,"CON EL PASO DE LAS DÉCADAS",960,720,32,CREAM,a*.9,BODY,True,"c",6)
    a=fade(u,5.6,12.2,d=.9)
    if a>0:
        venue(c,960,800,1.0-.10*pr(u,9.5,11.8),a,1.0)
        for i in range(5):
            s0=6.0+i*.75; p=lin(u,s0,s0+3.4)
            if 0<p<1:
                x=lerp(-60,935,pr(p,0,1)); body(c,x,800,300,col=INKC,acc=[GRN,BRK,NAVY,(.45,.36,.2),(.3,.3,.34)][i],walk=u*6.5+i,al=a*(1-pr(p,.88,1)),rw=2.4)
        txt(c,"ACUDIR A UN ESTABLECIMIENTO FÍSICO",960,870,28,CREAM,a*.85*pr(u,6.4,7.4),BODY,True,"c",5)
    a=fade(u,10.4,15.6,d=.8)
    if a>0:
        monitor(c,960,470,1.55-.25*pr(u,13.6,15.2),a,t=u-10.6); txt(c,"COMPUTADORAS",960,870,28,CREAM,a*.85,BODY,True,"c",5)
    a=fade(u,14.4,23.0,d=.8)
    if a>0:
        px=lerp(960,560,pr(u,20.0,21.4)); sc=lerp(1.55,1.05,pr(u,20.0,21.4)); py=470
        for i in range(3):
            r=((u*130+i*120)%360)+60; al_=a*(1-r/420)*.5; c.set_source_rgba(*CREAM,al_); c.set_line_width(3); c.arc(px,py,r*sc,0,2*math.pi); c.stroke()
        phone(c,px,py,sc,a,lines=pr(u,15.2,18.0),on=1.0); txt(c,"NUESTRO TELÉFONO",px,870,28,CREAM,a*.85*pr(u,17,18),BODY,True,"c",5)
    a=fade(u,20.0,23.0,d=1.0)
    if a>0:
        globe(c,1330,470,250*pr(u,20,21.6),a,rot=u*.5,nodes=NODES); txt(c,"LA TRANSFORMACIÓN NO OCURRIÓ ÚNICAMENTE EN MÉXICO",1330,870,24,CREAM,a*.9,BODY,True,"c",3)
    # línea de tiempo
    ys=948; xs=[260,740,1220,1700]; labs=["1947 · LEY FEDERAL","ESTABLECIMIENTO","COMPUTADORAS","TELÉFONO"]; ts=[0,6,10.5,14.5]
    prog=lin(u,0,17); line(c,xs[0],ys,xs[3],ys,CREAM,3,.25*fade(u,0,99,d=.6)); line(c,xs[0],ys,lerp(xs[0],xs[3],prog),ys,RED,5,fade(u,0,99,d=.6))
    for x,l,t in zip(xs,labs,ts):
        on=pr(u,t,t+.6); circ(c,x,ys,9+5*on,mix(GREY,RED,on),1); txt(c,l,x,ys+44,22,CREAM,.35+.6*on,BODY,True,"c",3)
    finish(c,g)
@reg
def teaser(c,g):
    u=g-74.5
    stage(c,(.12,.095,.08),None,floor=830); glow(c,960,380,820,(1,.7,.4),.11)
    # barras tras vidrio esmerilado
    for x,hh,l,lab in ((520,430,"A","ADOLESCENTES"),(1400,270,"B","ADULTOS")):
        a=fade(u,.2,99,d=.6)
        b=hh*pr(u,2.2,5.0)
        rect(c,x-90,830-b,180,b,RED if l=="A" else mix(GREY,CREAM,.4),a*.95,6)
        card(c,x-150,430,300,300,(.88,.85,.80),a*.82*(1-pr(u,5.6,6.2)*0),20); txt(c,"?",x,640,200,INKC,a*.85,HEAD,True,"c")
        txt(c,lab,x,880,28,CREAM,a*.9,BODY,True,"c",6)
    body(c,320,830,330,col=INKC,acc=(.30,.55,.40),al=fade(u,.4,99),sh=True); body(c,1650,830,470,col=INKC,acc=NAVY,al=fade(u,.4,99),face=-1,glass=True)
    a=fade(u,5.0,99,d=.7)
    if a>0:
        pill(c,"VOLVEREMOS A ESTE DATO",960,170,RED,CREAM,a,34,"c",34)
        # candado
        cx,cy=960,560; rect(c,cx-52,cy-14,104,84,CREAM,a,12); c.set_source_rgba(*CREAM,a); c.set_line_width(12); c.arc(cx,cy-14,30,math.pi,2*math.pi); c.stroke(); circ(c,cx,cy+26,10,INKC,a)
    finish(c,g)
@reg
def noncomp(c,g):
    u=g-199.0
    stage(c,(.075,.09,.085),None); glow(c,960,500,900,(.4,.7,.55),.08)
    ca=fade(u,0,10.8,d=.7)
    cards=[("ESTADOS UNIDOS","DÓLARES APOSTADOS EN EL AÑO",0),("BRASIL","PERSONAS REGISTRADAS EN PLATAFORMAS AUTORIZADAS",1),("MÉXICO","ENCUESTA NACIONAL: PROPORCIÓN QUE PARTICIPÓ",2)]
    for i,(h,sub,k) in enumerate(cards):
        x=190+i*550; a=ca*pr(u,.3+i*.7,1.2+i*.7); y=250+30*(1-pr(u,.3+i*.7,1.2+i*.7))
        card(c,x,y,440,540,(.94,.91,.85),a,18); txt(c,h,x+30,y+60,32,INKC,a,HEAD); rule(c,x+32,y+82,90,a)
        if k==0:
            for j in range(6): rect(c,x+50+j*58,y+400-j*30*pr(u,1.4,3),44,j*30*pr(u,1.4,3)+14,GRN,a,5)
        elif k==1: dots(c,x+70,y+170,6,5,56,15,lambda n:(mix(NAVY,RED,0.0) if n<27 else GREY,a*pr(u,1.8+n*.02,2.4+n*.02)))
        else:
            card(c,x+90,y+150,260,300,(.99,.97,.92),a,10,False)
            for j in range(5): rect(c,x+120,y+190+j*52,24,24,INKC,a*.6,4); rect(c,x+160,y+198+j*52,150*(.5+.5*((j*37)%5)/5),9,INKC,a*.3,4); 
            c.set_source_rgba(*RED,a); c.set_line_width(5); c.move_to(x+123,y+244); c.line_to(x+132,y+254); c.line_to(x+144,y+232); c.stroke()
        c.select_font_face(BODY,0,1)
        words=sub.split(); l1=" ".join(words[:len(words)//2+1]); l2=" ".join(words[len(words)//2+1:])
        txt(c,l1,x+30,y+488,17,INKC,a*.8,BODY,True,sp=1); txt(c,l2,x+30,y+512,17,INKC,a*.8,BODY,True,sp=1)
    for j,xx in enumerate((685,1235)): txt(c,"≠",xx,520,86,RED,ca*pr(u,3.0+j*.5,3.8+j*.5),HEAD,True,"c")
    for j,t in enumerate(["MERCADOS","POBLACIONES","REGULACIONES","MANERAS DE MEDIR"]): 
        pill(c,t,360+j*400,920,INKC if False else (.16,.16,.18),CREAM,ca*pr(u,4.0+j*1.3,4.8+j*1.3),22,"c",20)
    a=fade(u,10.5,99,d=.9)
    if a>0:
        globe(c,960,500,300*pr(u,10.8,12.6),a,rot=u*.55,nodes=NODES)
        for i in range(6): 
            r=((u*110+i*90)%500)+300; c.set_source_rgba(*CREAM,a*(1-(r-300)/520)*.25); c.set_line_width(2); c.arc(960,500,r,0,2*math.pi); c.stroke()
        txt(c,"LA ESCALA INTERNACIONAL",960,920,32,CREAM,a*.9*pr(u,11.4,12.4),BODY,True,"c",8)
    finish(c,g)
@reg
def parallel(c,g):
    u=g-221.1
    stage(c,(.075,.10,.085),None,floor=860,fcol=(.10,.09,.08)); glow(c,420,520,640,(1,.7,.4),.10); glow(c,1450,520,700,(.5,.7,1),.09)
    line(c,960,150,960,980,CREAM,2,.18)
    a=fade(u,0,99,d=.7)
    tag(c,"UNA PERSONA · UN PARTIDO",110,150,a,RED,22); tag(c,"LA EMPRESA · MUCHOS PARTIDOS A LA VEZ",1030,150,a*pr(u,2.0,3.0),RED,22)
    # sofá + aficionado + tele
    rect(c,120,690,420,180,(.18,.14,.11),a,26); rect(c,100,640,70,230,(.15,.11,.09),a,26); 
    body(c,330,860,380,col=INKC,acc=(.28,.5,.38),sit=True,al=a,rw=2.6)
    rect(c,590,420,300,200,(.04,.04,.05),a,10); pitch_top(c,598,428,284,184,a)
    bx=740+80*math.sin(u*1.7); by=520+40*math.sin(u*2.9+1); ball(c,bx,by,9,a); glow(c,740,520,260,(.6,.8,1),.16*a)
    rect(c,720,620,40,40,(.1,.1,.1),a)
    # reloj de 90 minutos
    cl=lin(u,.5,23); clockface(c,330,330,70,cl*0.9,a*.9,spin=1.0); txt(c,"90 MIN",330,440,20,CREAM,a*.8,BODY,True,"c",4)
    # burbuja
    b=fade(u,8.4,15.0,d=.5)
    if b>0:
        card(c,150,150+30,300,100,CREAM,b,26,False); txt(c,"¿QUIÉN GANARÁ?",300,240,26,INKC,b,HEAD,True,"c")
    # cuadrícula derecha
    for n in range(12):
        cx,cy=n%4,n//4; x=1010+cx*220; y=250+cy*170; t0=3.0+n*.35; aa=a*pr(u,t0,t0+.6)
        if aa<=0: continue
        pitch_top(c,x,y,196,120,aa)
        ph=n*1.3; ball(c,x+98+60*math.sin(u*1.4+ph),y+60+30*math.sin(u*2.3+ph),6,aa)
        if u>11.5+n*.1: 
            cc=RED if n%3==0 else (.8,.8,.75); rect(c,x,y+128,196*(.3+.6*abs(math.sin(u*.6+n))),8,cc,aa*pr(u,11.5+n*.1,12.5+n*.1)*.9,3)
    b=fade(u,9.5,99,d=.6)
    for j,t in enumerate(["PROBABILIDADES","OBLIGACIONES ECONÓMICAS","MILES DE DECISIONES SIMULTÁNEAS"]):
        pill(c,t,1030,830+j*0,(.16,.16,.18),CREAM,0,18) if False else None
    if u>10.0:
        for j,t in enumerate(["PROBABILIDADES","OBLIGACIONES","DECISIONES SIMULTÁNEAS"]):
            pill(c,t,1010+j*260 if j<2 else 1010+520,880,(.16,.16,.18),CREAM,pr(u,10+j*1.3,10.9+j*1.3)*a,18,"l",16)
    # cierre
    d=fade(u,19.0,99,d=.7)
    if d>0:
        arrow(c,560,300,560,230,RED,6,d); circ(c,560,200,34,RED,d,stroke=6); circ(c,560,200,16,RED,d,stroke=5); circ(c,560,200,4,RED,d)
        txt(c,"ACERTAR UN RESULTADO",330,160,22,CREAM,d,BODY,True,"c",3) if False else None
        card(c,1010,930,800,64,CREAM,d,32,False); txt(c,"UNA OPERACIÓN SOSTENIBLE ALREDEDOR DE LA INCERTIDUMBRE",1410,970,19,INKC,d,BODY,True,"c",2)
    finish(c,g)
@reg
def momio(c,g):
    u=g-266.1
    k=pr(u,3.0,4.0)
    stage(c,mix((.12,.11,.10),(.90,.86,.78),k),None); 
    a1=1-pr(u,2.6,3.6)
    ball(c,960,520,140*(1+.04*math.sin(u*3)),a1); txt(c,"?",960,570,150,INKC,a1*pr(u,.5,1.4),HEAD,True,"c")
    txt(c,"MOMIOS",960,820,64,CREAM,a1*pr(u,.2,1.0),HEAD,True,"c",10)
    a=pr(u,3.2,4.4)*(1-pr(u,5.9,6.6))
    if a>0:
        c.save(); c.translate(960,480); c.rotate(-.08); card(c,-300,-130,600,260,(.99,.97,.92),a,28); circ(c,-250,0,16,(.80,.76,.68),a); 
        txt(c,"EL PRECIO",30,-12,66,INKC,a,HEAD,True,"c"); txt(c,"DE LA INCERTIDUMBRE",30,70,40,RED,a,HEAD,True,"c"); c.restore()
    b=pr(u,5.6,6.4)
    if b>0: coin_obj(c,960,480,150*b,u*14,"",b); 
    finish(c,g)
@reg
def reality(c,g):
    u=g-346.7
    stage(c,(.945,.92,.865),(.86,.82,.74)); a=fade(u,0,99,d=.6)
    cx,cy,R=560,520,250
    n3=pr(u,4.2,5.6); uneq=pr(u,8.3,9.6)
    # sectores
    if n3<.01: angs=[0,math.pi,2*math.pi,2*math.pi]
    else:
        base=[0,math.pi,2*math.pi]
        three=[0,2*math.pi*(1/3),2*math.pi*(2/3),2*math.pi]
        s3=[0,2*math.pi*.42,2*math.pi*.42+2*math.pi*.17,2*math.pi]; target=[three[i]*(1-uneq)+s3[i]*uneq for i in range(4)]
        angs=[0,(math.pi*(1-n3)+target[1]*n3),(2*math.pi-0)*0+ (2*math.pi*(1-n3)+target[2]*n3) ,2*math.pi]
        angs=[0,target[1]*n3+math.pi*(1-n3),target[2]*n3+2*math.pi*(1-n3),2*math.pi]
    cols=[GRN,(.62,.60,.56),BRK]; labs=["LOCAL","EMPATE","VISITANTE"] if n3>.5 else ["CARA","CRUZ"]
    segs=[(angs[0],angs[1]),(angs[1],angs[2]),(angs[2],angs[3])]
    for i,(s0,s1) in enumerate(segs):
        if s1-s0<.01: continue
        grow=pr(u,.2+i*.2,1.0+i*.2)
        c.set_source_rgba(*cols[i if n3>.2 else (0 if i==0 else 2)],a*grow); c.move_to(cx,cy); c.arc(cx,cy,R*grow,s0-math.pi/2,s1-math.pi/2); c.close_path(); c.fill()
        m=(s0+s1)/2-math.pi/2; 
        if n3>.5 or i<2: txt(c,(["LOCAL","EMPATE","VISITANTE"] if n3>.5 else ["CARA","CRUZ"])[min(i,2)] if (n3>.5 or i<2) else "",cx+math.cos(m)*R*.62,cy+math.sin(m)*R*.62+8,22,CREAM,a*grow,BODY,True,"c",3)
    circ(c,cx,cy,R,INKC,a*.9,stroke=4); 
    # complejidad: enjambre de fichas en la primera frase
    sw=1-pr(u,3.2,4.4)
    for i in range(26):
        t=pr(u,.4+i*.12,1.4+i*.12)*sw; 
        if t>0: ang=i*2.4; r=R+70+40*math.sin(i); circ(c,cx+math.cos(ang+u*.4)*r,cy+math.sin(ang+u*.4)*r,9,mix(GRN,RED,(i%3)/2),a*t*.7)
    # pilas de dinero desiguales
    pil=pr(u,10.5,12.0)*(1-pr(u,20.8,21.6))
    if pil>0:
        hs=[7,3,5]
        for i,hh in enumerate(hs):
            for j in range(hh):
                t=pr(u,10.8+i*.3+j*.15,11.5+i*.3+j*.15)
                if t>0: rect(c,1040+i*190,820-j*34-(1-t)*80,150,26,cols[i],a*t,6)
            txt(c,["LOCAL","EMPATE","VISITANTE"][i],1115+i*190,870,18,INKC,a*pil,BODY,True,"c",2)
        txt(c,"NO SIEMPRE HAY LA MISMA CANTIDAD DE DINERO EN CADA RESULTADO",1330,330,20,INKC,a*pil,BODY,True,"c",1)
    # predicción vs precio
    pp=fade(u,15.4,21.6,d=.7)
    if pp>0:
        card(c,1020,170,420,130,(.99,.97,.92),pp*pr(u,15.6,16.4),22); txt(c,"PREDICCIÓN",1230,248,40,INKC,pp*pr(u,15.6,16.4),HEAD,True,"c")
        kk=pr(u,17.8,19.2); card(c,1020+kk*200,330,420,130,RED,pp*pr(u,17.0,17.8),22); txt(c,"PRECIO",1230+kk*200,408,40,CREAM,pp*pr(u,17.0,17.8),HEAD,True,"c")
        txt(c,"UNA CUOTA ES TAMBIÉN UN PRECIO",1330,560,24,INKC,pp*pr(u,19.0,20.0),BODY,True,"c",3)
    # relación riesgo-pago
    rr=fade(u,21.6,99,d=.7)
    if rr>0:
        for j in range(3): rect(c,1030+j*0,820-j*30,150,24,GRN,rr*pr(u,21.8+j*.2,22.5+j*.2),5)
        for j in range(7): rect(c,1400,820-j*30,150,24,RED,rr*pr(u,23+j*.18,23.6+j*.18),5)
        txt(c,"DINERO ARRIESGADO",1105,870,18,INKC,rr,BODY,True,"c",2); txt(c,"POSIBLE PAGO",1475,870,18,INKC,rr,BODY,True,"c",2)
        arrow(c,1200,700,1380,640,INKC,4,rr*pr(u,23.5,24.5))
    if n3>.5 and pil<.05: pass
    finish(c,g,.25,.05)
