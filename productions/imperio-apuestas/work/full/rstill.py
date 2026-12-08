import sys; sys.path.insert(0,"/home/user/OpenMontage/projects/imperio-apuestas/work/full")
import anim, anim2
sc=sys.argv[1]; 
for g in sys.argv[2:]: anim.still(sc,float(g),f"/home/user/OpenMontage/projects/imperio-apuestas/work/full/prev/{sc}_{g}.png")
