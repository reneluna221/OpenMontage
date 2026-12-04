import sys;sys.path.insert(0,'.')
import importlib,time
from PIL import Image
def probe(mod,spec,out,cols=3,w=640):
    M=importlib.import_module(mod);ims=[]
    for sid,times in spec:
        cap={}
        M.render_scene=lambda o,fr,d,cap=cap:cap.setdefault('fr',fr)
        getattr(M,sid)('x',10.0)
        for t in times:
            t0=time.time();im=cap['fr'](t,int(t*30));ims.append(im.resize((w,int(w*9/16))));print(sid,t,round(time.time()-t0,2),'s')
    rows=(len(ims)+cols-1)//cols;S=Image.new('RGB',(cols*w,rows*int(w*9/16)))
    for k,im in enumerate(ims): S.paste(im,((k%cols)*w,(k//cols)*int(w*9/16)))
    S.save(out)
if __name__=='__main__':
    spec=eval(sys.argv[2]);probe(sys.argv[1],spec,sys.argv[3])
