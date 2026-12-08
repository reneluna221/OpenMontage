import sys; sys.path.insert(0,"/home/user/OpenMontage/projects/imperio-apuestas/work/full")
import anim, anim2
sc,t0,t1,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
anim.render(sc,t0,t1,out)
