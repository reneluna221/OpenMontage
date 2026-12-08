# Biblioteca V2.1: personajes editoriales (siluetas con luz de contorno, sombras, grano) y utilería
import sys, math
sys.path.insert(0,"/home/user/OpenMontage/projects/imperio-apuestas/work/full")
import numpy as np, cairo
import anim2
from anim2 import *
import anim
RIM=(1.0,.80,.52); RIMC=(.55,.78,1.0)
_G=[None]
def _grain():
    if _G[0] is None:
        rng=np.random.default_rng(11); n=(rng.random((H+80,W+80))**2*255).astype(np.uint8)
        _G[0]=cairo.ImageSurface.create_for_data(bytearray(n.tobytes()),cairo.FORMAT_A8,W+80,H+80,W+80)
    return _G[0]
def finish(c,g,vig=.40,gr=.07):
    p=cairo.RadialGradient(W/2,H/2,H*.40,W/2,H/2,H*1.02); p.add_color_stop_rgba(0,0,0,0,0); p.add_color_stop_rgba(1,0,0,0,vig); c.set_source(p); c.paint()
    k=int(g*30); ox=-((k*37)%80); oy=-((k*53)%80)
    c.set_source_rgba(0,0,0,gr); c.mask_surface(_grain(),ox,oy)
def stage(c,top,bot=None,floor=None,fcol=None):
    bot=bot or mix(top,(0,0,0),.35)
    p=cairo.LinearGradient(0,0,0,H); p.add_color_stop_rgb(0,*top); p.add_color_stop_rgb(1,*bot); c.set_source(p); c.paint()
    if floor:
        fc=fcol or mix(top,(0,0,0),.45); p=cairo.LinearGradient(0,floor,0,H); p.add_color_stop_rgb(0,*fc); p.add_color_stop_rgb(1,*mix(fc,(0,0,0),.5)); c.set_source(p); c.rectangle(0,floor,W,H-floor); c.fill()
        p=cairo.LinearGradient(0,floor-3,0,floor+14); p.add_color_stop_rgba(0,1,1,1,.10); p.add_color_stop_rgba(1,1,1,1,0); c.set_source(p); c.rectangle(0,floor-3,W,17); c.fill()
def glow(c,x,y,r,col,a=.5):
    p=cairo.RadialGradient(x,y,0,x,y,r); p.add_color_stop_rgba(0,col[0],col[1],col[2],a); p.add_color_stop_rgba(1,col[0],col[1],col[2],0); c.set_source(p); c.arc(x,y,r,0,2*math.pi); c.fill()
def shadow(c,x,y,w,h,a=.38):
    c.save(); c.translate(x,y); c.scale(w,h); p=cairo.RadialGradient(0,0,0,0,0,1); p.add_color_stop_rgba(0,0,0,0,a); p.add_color_stop_rgba(1,0,0,0,0); c.set_source(p); c.arc(0,0,1,0,2*math.pi); c.fill(); c.restore()
def ik(S,T,l1,l2,bend):
    dx,dy=T[0]-S[0],T[1]-S[1]; L=math.hypot(dx,dy) or 1e-3; d=min(L,l1+l2-1e-3)
    a=(l1*l1-l2*l2+d*d)/(2*d); h=math.sqrt(max(0,l1*l1-a*a)); ux,uy=dx/L,dy/L
    return (S[0]+ux*a-uy*h*bend, S[1]+uy*a+ux*h*bend), (S[0]+ux*d,S[1]+uy*d)
def taper(c,p,q,w1,w2):
    dx,dy=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L
    c.move_to(p[0]+nx*w1/2,p[1]+ny*w1/2); c.line_to(q[0]+nx*w2/2,q[1]+ny*w2/2); c.line_to(q[0]-nx*w2/2,q[1]-ny*w2/2); c.line_to(p[0]-nx*w1/2,p[1]-ny*w1/2); c.close_path(); c.fill()
    c.arc(p[0],p[1],w1/2,0,2*math.pi); c.fill(); c.arc(q[0],q[1],w2/2,0,2*math.pi); c.fill()
def _lim(c,S,T,l1,l2,bend,w1,w2,w3):
    E,T2=ik(S,T,l1,l2,bend); taper(c,S,E,w1,w2); taper(c,E,T2,w2,w3); return T2
def _dark(col,k): return tuple(max(0,v*k) for v in col)
def body(c,x,y,h=500,col=(.10,.10,.115),acc=None,skin=(.78,.60,.48),hair=(.06,.055,.055),hands=None,sit=False,walk=None,lean=0.0,glass=False,al=1.0,face=1,rim=RIM,rw=3.2,bob=0.0,wide=1.0,gray=False,sh=True,legcol=None,head=True):
    """silueta editorial de cuerpo entero. y = suelo. face=+1 mira a la derecha. hands={'L':(x,y),'R':(x,y)}"""
    legcol=legcol or _dark(col,.8)
    if sh: shadow(c,x,y+4,h*.30,h*.035,.40*al)
    y0=y+bob
    hw=.125*h*wide; sy=y0-.80*h; hy=y0-(.30*h if sit else .50*h); hx=.075*h
    lx=x+lean*h
    sh_top=(lx,sy)
    hands=hands or {}
    def hang(side,ph): return (lx+side*.15*h+math.sin(ph)*.05*h*face, y0-.47*h+(abs(math.sin(ph)))*0.0)
    ph=walk if walk is not None else 0
    def arms(col_,pass_):
        for side,key in ((-1,'L'),(1,'R')):
            S=(lx+side*hw*.92,sy+.02*h)
            T=hands.get(key) or ((lx+side*.16*h,y0-.45*h) if walk is None else (lx+side*.07*h+side*math.sin(ph)*.13*h*face, y0-.50*h))
            if sit and key not in hands: T=(lx+face*.20*h,y0-.40*h)
            bend=-side
            c.set_source_rgba(*col_,al)
            h_=_lim(c,S,T,.185*h,.175*h,bend,.062*h,.052*h,.040*h)
            if pass_=="main":
                c.set_source_rgba(*skin,al); c.arc(h_[0],h_[1],.034*h,0,2*math.pi); c.fill()
            else:
                c.set_source_rgba(*col_,al); c.arc(h_[0],h_[1],.034*h,0,2*math.pi); c.fill()
    def legs(col_):
        c.set_source_rgba(*col_,al)
        for side in (-1,1):
            Hh=(x+side*hx,hy)
            if sit:
                K=(x+face*.22*h+side*.0,hy+.01*h); F=(K[0]+.02*h*face,y0-.012*h)
                taper(c,Hh,K,.095*h,.075*h); taper(c,K,F,.075*h,.055*h)
                c.arc(F[0]+face*.03*h,F[1],.03*h,0,2*math.pi); c.fill()
            else:
                if walk is None: F=(x+side*.06*h,y0)
                else:
                    pp=ph+(0 if side<0 else math.pi); F=(x+math.sin(pp)*.17*h*face,y0-max(0,math.cos(pp))*.05*h)
                K,F2=ik(Hh,F,.255*h,.245*h,-face)
                taper(c,Hh,K,.095*h,.072*h); taper(c,K,F2,.072*h,.050*h); c.arc(F2[0]+face*.03*h,F2[1]-.01*h,.032*h,0,2*math.pi); c.fill()
    def torso(fill):
        top=sy; bot=hy+.02*h
        c.move_to(lx-hw,top+.03*h); c.curve_to(lx-hw*1.05,top-.02*h,lx-hw*.45,top-.035*h,lx-.032*h,top-.03*h)
        c.line_to(lx+.032*h,top-.03*h); c.curve_to(lx+hw*.45,top-.035*h,lx+hw*1.05,top-.02*h,lx+hw,top+.03*h)
        c.curve_to(lx+hw*.95,top+.14*h,lx+hx*1.35,bot-.06*h,lx+hx*1.25,bot); c.line_to(x-hx*1.25,bot); c.curve_to(x-hx*1.35,bot-.06*h,lx-hw*.95,top+.14*h,lx-hw,top+.03*h); c.close_path()
        c.set_source(fill); c.fill()
    def headp(col_,pass_):
        hr=.066*h; cx=lx+face*.008*h; cy=y0-.915*h
        c.set_source_rgba(*(_dark(skin,.7) if pass_=="main" else col_),al); taper(c,(lx,sy-.03*h),(cx,cy+.03*h),.05*h,.045*h)
        if pass_=="rim": c.set_source_rgba(*col_,al); c.save(); c.translate(cx,cy); c.scale(.86,1.06); c.arc(0,0,hr,0,2*math.pi); c.restore(); c.fill(); return
        g=cairo.LinearGradient(cx-hr,0,cx+hr,0); g.add_color_stop_rgba(0,*skin,al); g.add_color_stop_rgba(.5,*_dark(skin,.55),al); g.add_color_stop_rgba(1,*_dark(skin,.28),al)
        c.save(); c.translate(cx,cy); c.scale(.86,1.06); c.arc(0,0,hr,0,2*math.pi); c.restore(); c.set_source(g); c.fill()
        hc=(.62,.60,.58) if gray else hair
        c.set_source_rgba(*hc,al); c.save(); c.translate(cx,cy-.02*h); c.scale(.90,1.0); c.arc(0,0,hr*1.0,math.pi*1.06,math.pi*1.94); c.restore(); c.fill()
        c.save(); c.translate(cx-face*hr*.55,cy-hr*.1); c.scale(.55,1); c.arc(0,0,hr*.95,0,2*math.pi); c.restore(); c.set_source_rgba(*hc,al*.9); c.fill()
        if glass:
            c.set_source_rgba(.92,.9,.85,al*.8); c.set_line_width(max(1.5,.004*h))
            for dx in (-.026,.026): c.arc(cx+dx*h+face*.012*h,cy-.002*h,.021*h,0,2*math.pi); c.stroke()
    # pasada de luz de contorno
    c.save(); c.translate(-rw*face*-1,-rw*.45)
    arms(rim,"rim"); legs(rim); torso(cairo.SolidPattern(*rim,al)) if False else None
    c.restore()
    # ropa
    legs(legcol)
    a=acc or col
    g=cairo.LinearGradient(0,sy-.03*h,0,hy); g.add_color_stop_rgba(0,*mix(a,(1,1,1),.12),al); g.add_color_stop_rgba(1,*_dark(a,.62),al)
    # contorno de luz del torso
    c.save(); c.translate(-rw*face*-1,-rw*.45); torso(cairo.SolidPattern(*rim,al*.9)); c.restore()
    torso(g)
    arms(acc or col,"main")
    if head: 
        c.save(); c.translate(-rw*face*-1,-rw*.45); headp(rim,"rim"); c.restore(); headp(col,"main")
    return {"head":(lx,y0-.915*h),"L":None}
def _hand_pts(x,y,h,face): return {}
# ------------------------------------------------------------- busto editorial (reemplaza al personaje plano)
def person2d(c,x,y,s=1.0,shirt=(.20,.42,.33),skin=(.86,.68,.55),hair=(.13,.09,.07),armL=0.0,armR=0.0,bob=0.0,suit=False,glass=False,al=1.0,look=0.0,smile=0.5,hl=None,hr=None):
    yb=y+bob
    sh_=mix(shirt,(0,0,0),.25) if not suit else (.10,.10,.12)
    def torso(fill,ox=0,oy=0):
        c.save(); c.translate(ox,oy)
        c.move_to(x-98*s,yb+70*s); c.curve_to(x-104*s,yb-40*s,x-96*s,yb-140*s,x-70*s,yb-172*s); c.curve_to(x-52*s,yb-190*s,x-30*s,yb-192*s,x-20*s,yb-198*s)
        c.line_to(x+20*s,yb-198*s); c.curve_to(x+30*s,yb-192*s,x+52*s,yb-190*s,x+70*s,yb-172*s); c.curve_to(x+96*s,yb-140*s,x+104*s,yb-40*s,x+98*s,yb+70*s); c.close_path(); c.set_source(fill); c.fill(); c.restore()
    torso(cairo.SolidPattern(*RIM,al*.85),-3,-2)
    g=cairo.LinearGradient(0,yb-190*s,0,yb+60*s); g.add_color_stop_rgba(0,*mix(sh_,(1,1,1),.10),al); g.add_color_stop_rgba(1,*_dark(sh_,.55),al); torso(g)
    if suit:
        c.set_source_rgba(.93,.91,.86,al); c.move_to(x-24*s,yb-196*s); c.line_to(x+24*s,yb-196*s); c.line_to(x,yb-118*s); c.close_path(); c.fill()
        c.set_source_rgba(*RED,al); c.move_to(x-7*s,yb-190*s); c.line_to(x+7*s,yb-190*s); c.line_to(x+10*s,yb-134*s); c.line_to(x,yb-114*s); c.line_to(x-10*s,yb-134*s); c.close_path(); c.fill()
    # cuello y cabeza
    c.set_source_rgba(*_dark(skin,.6),al); taper(c,(x,yb-205*s),(x,yb-228*s),38*s,34*s)
    hr_=46*s; cx=x+look*3*s; cy=yb-262*s
    c.save(); c.translate(cx-3,cy-2); c.scale(.88,1.06); c.arc(0,0,hr_,0,2*math.pi); c.restore(); c.set_source_rgba(*RIM,al*.85); c.fill()
    gg=cairo.LinearGradient(cx-hr_,0,cx+hr_,0); gg.add_color_stop_rgba(0,*skin,al); gg.add_color_stop_rgba(.55,*_dark(skin,.58),al); gg.add_color_stop_rgba(1,*_dark(skin,.30),al)
    c.save(); c.translate(cx,cy); c.scale(.88,1.06); c.arc(0,0,hr_,0,2*math.pi); c.restore(); c.set_source(gg); c.fill()
    c.set_source_rgba(*hair,al); c.save(); c.translate(cx,cy-3*s); c.scale(.92,1.0); c.arc(0,0,hr_*1.06,math.pi*1.02,math.pi*1.98); c.restore(); c.fill()
    c.save(); c.translate(cx-hr_*.5,cy-hr_*.1); c.scale(.5,1); c.arc(0,0,hr_*.95,0,2*math.pi); c.restore(); c.set_source_rgba(*hair,al*.9); c.fill()
    if glass:
        c.set_source_rgba(.92,.9,.85,al*.85); c.set_line_width(2.6*s)
        for dx in (-17,17): c.arc(cx+dx*s+look*4*s,cy-2*s,12.5*s,0,2*math.pi); c.stroke()
        line(c,cx-5*s+look*4*s,cy-4*s,cx+5*s+look*4*s,cy-4*s,(.92,.9,.85),2.4*s,al*.85)
    if smile>0.7:
        c.set_source_rgba(.20,.08,.06,al*.8); c.set_line_width(3*s); c.arc(cx+look*4*s,cy+10*s,12*s,math.pi*0.15,math.pi*0.85); c.stroke()
    hands=[]
    for side,arm,ov in ((-1,armL,hl),(1,armR,hr)):
        S=(x+side*84*s,yb-160*s)
        T=ov or (lerp(x+side*128*s,x+side*140*s,arm), lerp(yb-12*s,yb-300*s,arm))
        c.set_source_rgba(*RIM,al*.8)
        E,T2=ik((S[0]-2,S[1]-1),(T[0]-2,T[1]-1),104*s,100*s,-side); taper(c,(S[0]-2,S[1]-1),E,40*s,32*s); taper(c,E,T2,32*s,26*s)
        c.set_source_rgba(*mix(sh_,(1,1,1),.04),al)
        E,T2=ik(S,T,104*s,100*s,-side); taper(c,S,E,40*s,32*s); taper(c,E,T2,32*s,26*s)
        c.set_source_rgba(*skin,al); c.arc(T2[0],T2[1],17*s,0,2*math.pi); c.fill(); hands.append(T2)
    return hands
anim2.person2d=person2d
# ------------------------------------------------------------- utilería
def card(c,x,y,w,h,col=CREAM,al=1.0,r=14,sh=True):
    if sh: rect(c,x+6,y+12,w,h,(0,0,0),al*.28,r)
    rect(c,x,y,w,h,col,al,r)
def pill(c,s,x,y,col=INK,fg=CREAM,al=1.0,size=22,anchor="l",padx=22):
    c.select_font_face(BODY,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w=sum(c.text_extents(ch).x_advance+3 for ch in s)+padx*2
    x0=x-w/2 if anchor=="c" else x
    rect(c,x0,y-size-12,w,size+26,col,al,(size+26)/2); txt(c,s,x0+padx,y,size,fg,al,BODY,True,sp=3); return w
def concept_tag(c,al=1.0,s="ILUSTRACIÓN CONCEPTUAL · NO ES UNA MEDICIÓN",y=H-44):
    txt(c,s,W-70,y,18,CREAM,.75*al,BODY,True,"r",3)
def phone(c,x,y,s=1.0,al=1.0,screen=(.10,.13,.18),on=1.0,rot=0.0,lines=0.0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    rect(c,-95+10,-190+16,190,380,(0,0,0),al*.35,28); rect(c,-95,-190,190,380,(.05,.05,.06),al,28)
    gg=cairo.LinearGradient(0,-176,0,176); gg.add_color_stop_rgba(0,*mix(screen,(1,1,1),.16*on),al); gg.add_color_stop_rgba(1,*screen,al); c.set_source(gg)
    c.new_sub_path(); r=20; c.arc(80-r,-176+r,r,-math.pi/2,0); c.arc(80-r,176-r,r,0,math.pi/2); c.arc(-80+r,176-r,r,math.pi/2,math.pi); c.arc(-80+r,-176+r,r,math.pi,1.5*math.pi); c.close_path(); c.fill()
    for i in range(5): rect(c,-58,-110+i*44,116*(.5+.5*((i*37)%7)/7)*(min(1,max(0,lines*5-i))),14,CREAM,al*.35*on,7)
    rect(c,-26,-182,52,8,(.02,.02,.03),al,4); c.restore()
def monitor(c,x,y,s=1.0,al=1.0,t=0.0,scr=(.09,.14,.12)):
    c.save(); c.translate(x,y); c.scale(s,s)
    rect(c,-190,-150,380,300,(.74,.70,.62),al,18); rect(c,-165,-126,330,230,scr,al,8)
    glow(c,0,-10,230,(.5,.9,.7),.12*al)
    for i in range(7):
        w=(90+((i*53)%140)); rect(c,-145,-104+i*30,w*min(1,max(0,(t*1.6-i*.18))),9,(.45,.9,.65),al*.6,4)
    rect(c,-40,150,80,30,(.62,.58,.50),al); rect(c,-130,178,260,18,(.55,.51,.44),al,6); rect(c,-170,205,340,26,(.70,.66,.58),al,8)
    c.restore()
def venue(c,x,y,s=1.0,al=1.0,warm=1.0,sign=""):
    c.save(); c.translate(x,y); c.scale(s,s)
    rect(c,-300,-380,600,380,(.17,.14,.12),al,6); rect(c,-300,-380,600,34,(.12,.10,.09),al)
    rect(c,-250,-330,500,70,(.80,.76,.68),al*.92,6)
    if sign: txt(c,sign,0,-282,34,INK,al,HEAD,True,"c",4)
    for i in range(3):
        rect(c,-240+i*180,-220,140,110,(.25,.19,.12),al,4); glow(c,-170+i*180,-165,120,(1,.78,.4),.35*warm*al)
        rect(c,-236+i*180,-216,132,102,mix((.28,.22,.14),(.98,.80,.42),.55*warm),al,3)
    rect(c,-52,-250+110,104,140,(.07,.06,.055),al,4); rect(c,-46,-138,92,134,mix((.1,.08,.06),(.95,.74,.36),.7*warm),al*.9,3)
    for k in range(7): line(c,-300+k*100,-346,-300+k*100+40,-346+34,(.9,.2,.2),0,0)
    c.restore()
def globe(c,x,y,r,al=1.0,rot=0.0,col=CREAM,nodes=None):
    c.set_source_rgba(col[0],col[1],col[2],.10*al); c.arc(x,y,r,0,2*math.pi); c.fill()
    c.set_line_width(2); c.set_source_rgba(col[0],col[1],col[2],.55*al); c.arc(x,y,r,0,2*math.pi); c.stroke()
    for k in range(4):
        a=rot+k*math.pi/4; c.save(); c.translate(x,y); c.scale(abs(math.cos(a))*1.0+.02,1); c.set_source_rgba(col[0],col[1],col[2],.28*al); c.set_line_width(1.6); c.arc(0,0,r,0,2*math.pi); c.restore(); c.stroke()
    for lat in (-.55,0,.55):
        yy=y+lat*r; ww=r*math.sqrt(1-lat*lat); c.save(); c.translate(x,yy); c.scale(1,.18); c.set_source_rgba(col[0],col[1],col[2],.28*al); c.set_line_width(1.6); c.arc(0,0,ww,0,2*math.pi); c.restore(); c.stroke()
    if nodes:
        for i,(la,lo) in enumerate(nodes):
            th=lo+rot; zz=math.cos(la)*math.cos(th)
            if zz>-.1: circ(c,x+r*math.cos(la)*math.sin(th),y-r*math.sin(la),5+3*max(0,zz),RED,al*(.5+.5*max(0,zz)))
NODES=[(.5,.2),(.3,1.4),(-.2,2.2),(.1,-.8),(.7,-1.6),(-.5,.7),(.2,3.0),(-.4,-2.0),(.55,2.6)]
def pitch_top(c,x,y,w,h,al=1.0,col=(.10,.30,.20),ln=(.92,.92,.88)):
    rect(c,x,y,w,h,col,al,10)
    for i in range(8):
        if i%2==0: rect(c,x+i*w/8,y,w/8,h,(1,1,1),al*.04)
    c.set_source_rgba(*ln,al*.8); c.set_line_width(3); c.rectangle(x+14,y+14,w-28,h-28); c.stroke()
    c.move_to(x+w/2,y+14); c.line_to(x+w/2,y+h-14); c.stroke(); c.arc(x+w/2,y+h/2,h*.13,0,2*math.pi); c.stroke()
    for sd in (0,1):
        bx=x+14 if sd==0 else x+w-14-w*.13; c.rectangle(bx,y+h*.28,w*.13,h*.44); c.stroke()
def ball(c,x,y,r,al=1.0):
    shadow(c,x,y+r*.9,r*1.1,r*.28,.35*al); circ(c,x,y,r,(.95,.94,.92),al); circ(c,x,y,r,(.15,.15,.15),al*.6,stroke=max(1.5,r/10))
    for k in range(5):
        a=k*2*math.pi/5-math.pi/2; circ(c,x+math.cos(a)*r*.55,y+math.sin(a)*r*.55,r*.2,(.12,.12,.13),al*.85)
    circ(c,x,y,r*.22,(.12,.12,.13),al*.85)
def adpanel(c,x,y,w,h,al=1.0,hot=0.0,col=(.9,.9,.88)):
    rect(c,x+5,y+9,w,h,(0,0,0),al*.3,8); rect(c,x,y,w,h,(.08,.08,.09),al,8)
    p=cairo.LinearGradient(x,y,x+w,y+h); p.add_color_stop_rgba(0,*mix((.22,.22,.24),RED,hot*.7),al); p.add_color_stop_rgba(1,*mix((.12,.12,.14),RED,hot*.4),al); c.set_source(p)
    c.new_sub_path(); c.rectangle(x+8,y+8,w-16,h-16); c.fill()
    for i in range(3): rect(c,x+w*.14,y+h*(.28+i*.2),w*(.72-i*.2),h*.07,col,al*.28,4)
    if hot>0: glow(c,x+w/2,y+h/2,max(w,h)*.8,RED,.28*hot*al)
def dots(c,x0,y0,cols,rows,sp,r,fn):
    for i in range(cols*rows):
        cc,rr=i%cols,i//cols; col,al=fn(i)
        if al>0: circ(c,x0+cc*sp,y0+rr*sp,r,col,al)
def arrow(c,x1,y1,x2,y2,col=CREAM,w=5,al=1.0,head=20,dash=None):
    line(c,x1,y1,x2,y2,col,w,al,dash); a=math.atan2(y2-y1,x2-x1)
    c.set_source_rgba(*col,al); c.move_to(x2,y2); c.line_to(x2-head*math.cos(a-.45),y2-head*math.sin(a-.45)); c.line_to(x2-head*math.cos(a+.45),y2-head*math.sin(a+.45)); c.close_path(); c.fill()
def bill(c,x,y,w=120,h=58,val="",col=(.24,.46,.36),al=1.0,rot=0.0): sheet(c,x,y,w,h,val,col,al,rot)
def clockface(c,x,y,r,t,al=1.0,col=CREAM,spin=1.0):
    circ(c,x,y,r,col,al*.08); circ(c,x,y,r,col,al*.8,stroke=3)
    for k in range(12):
        a=k*math.pi/6; line(c,x+math.sin(a)*r*.86,y-math.cos(a)*r*.86,x+math.sin(a)*r*.96,y-math.cos(a)*r*.96,col,3,al*.8)
    a=t*spin*2*math.pi; line(c,x,y,x+math.sin(a)*r*.78,y-math.cos(a)*r*.78,col,4,al); a2=a/12; line(c,x,y,x+math.sin(a2)*r*.5,y-math.cos(a2)*r*.5,RED,6,al); circ(c,x,y,7,col,al)
SC={}
def reg(f): SC[f.__name__]=f; anim.SCENES[f.__name__]=f; return f
