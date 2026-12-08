import sys; sys.path.insert(0,"/home/user/OpenMontage/projects/imperio-apuestas/work/full")
import build2
from multiprocessing import Pool
if __name__=="__main__":
    with Pool(3) as p: print(p.map(build2.render_part,range(len(build2.PARTS))))
