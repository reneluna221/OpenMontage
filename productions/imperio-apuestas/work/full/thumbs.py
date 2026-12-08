import sys; sys.path.insert(0,"/home/user/OpenMontage/projects/imperio-apuestas/work/full")
import anim, cairo
from anim import *
Q="/home/user/OpenMontage/projects/imperio-apuestas/work/full/qa/"; O="/home/user/OpenMontage/projects/imperio-apuestas/entregables/miniaturas/"
def mk(src,out,l1,l2,l3=None,scrim=True):
    s=cairo.ImageSurface.create_from_png(src); c=cairo.Context(s)
    if scrim:
        p=cairo.LinearGradient(0,300,0,H); p.add_color_stop_rgba(0,0,0,0,0); p.add_color_stop_rgba(1,0.03,0.03,0.035,0.88); c.set_source(p); c.paint()
    txt(c,l1,100,830 if l3 is None else 790,150,CREAM,1,HEAD); txt(c,l2,100,990 if l3 is None else 930,150,RED,1,HEAD)
    rule(c,104,1010 if False else 1040,260)
    s.write_to_png(out)
mk(Q+"ta.png",O+"miniatura_A_estadio.png","EL NEGOCIO QUE","SIEMPRE GANA")
mk(Q+"tb.png",O+"miniatura_B_moneda.png","UNA MONEDA.","DOS RESULTADOS.")
mk(Q+"tc.png",O+"miniatura_C_margen.png","EL PRECIO DE LA","INCERTIDUMBRE")
