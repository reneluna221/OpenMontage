import sys; sys.path.insert(0,"/home/user/OpenMontage/projects/imperio-apuestas/work/full")
import cairo; from anim import *
D="/home/user/OpenMontage/projects/imperio-apuestas/work/full/reel/"
def lab(name,l1,l2,col):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    t=l1+"  ·  "+l2; c.select_font_face(BODY,0,1); c.set_font_size(26); w=c.text_extents(t).x_advance+110
    rect(c,60,40,w,60,(0.03,0.03,0.035),0.82,30); circ(c,92,70,10,col)
    txt(c,l1,116,80,26,CREAM,1,BODY,True,"l",3); c.set_font_size(26); w1=sum(c.text_extents(ch).x_advance+3 for ch in l1); txt(c,"·  "+l2,116+w1+14,80,24,CREAM,0.85,BODY,False)
    s.write_to_png(D+name)
lab("ov_antes_math.png","ANTES","V1 · Matemáticas",(0.6,0.6,0.6)); lab("ov_desp_math.png","DESPUÉS","V2 · Matemáticas",RED)
lab("ov_antes_psy.png","ANTES","V1 · Psicología",(0.6,0.6,0.6)); lab("ov_desp_psy.png","DESPUÉS","V2 · Psicología",RED)
lab("ov_antes_uk.png","ANTES","V1 · Investigación británica",(0.6,0.6,0.6)); lab("ov_desp_uk.png","DESPUÉS","V2 · Investigación británica",RED)
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); bg(c,CARB,0.4)
txt(c,"ARCHIVO NEXO · SEGUNDA PASADA",960,470,30,CREAM,0.9,BODY,True,"c",10); rule(c,880,505,160); txt(c,"V1 → V2",960,640,120,CREAM,1,HEAD,True,"c"); txt(c,"Matemáticas · Psicología · Investigación británica",960,720,34,RED,1,BODY,True,"c")
s.write_to_png(D+"title.png")
