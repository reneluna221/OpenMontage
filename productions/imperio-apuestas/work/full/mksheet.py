import sys; sys.path.insert(0,"/home/user/OpenMontage/projects/imperio-apuestas/work/full")
import importlib; from PIL import Image
mod=importlib.import_module(sys.argv[1]); out=sys.argv[2]
items=[(a.split(":")[0],float(a.split(":")[1])) for a in sys.argv[3:]]
ims=[]
for n,g in items:
    p=f"/home/user/OpenMontage/projects/imperio-apuestas/work/full/prev/{n}_{g}.png"; mod.anim.still(n,g,p); ims.append(Image.open(p).resize((640,360)))
rows=(len(ims)+2)//3; sh=Image.new("RGB",(1920,360*rows))
for i,im in enumerate(ims): sh.paste(im,((i%3)*640,(i//3)*360))
sh.save(f"/home/user/OpenMontage/projects/imperio-apuestas/work/full/prev/{out}.png")
