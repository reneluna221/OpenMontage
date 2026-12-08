import json, subprocess, sys, os, hashlib, shutil
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots2 import S,END,OV,PARTS
P="/home/user/OpenMontage/projects/imperio-apuestas"; F=f"{P}/work/full"; FPS=30; OVER=12; HE=OVER//2
PYC="/root/.venvs/nexo-manim/bin/python"
inv=json.load(open(f"{P}/work/assets.json")); V={v["id"]:v["path"] for v in inv["videos"]}; I={i["id"]:i["path"] for i in inv["images"]}
CLIPLEN=7.90
GR={"mx":"eq=contrast=1.05:saturation=1.0,colorbalance=rs=.02:bs=-.02:rm=.03:bm=-.03","ec":"eq=contrast=1.04:saturation=0.92",
    "ps":"eq=contrast=1.03:saturation=0.98:brightness=0.01,colorbalance=rm=.04:bm=-.04","te":"eq=contrast=1.06:saturation=0.9,colorbalance=bm=.04:rm=-.02",
    "cl":"eq=contrast=1.04:saturation=1.0,colorbalance=rm=.02:bm=-.02:gm=.01"}
def default_grade(t):
    if t<80: return "mx"
    if t<275.4: return "ec"
    if t<565: return "ec"
    if t<955: return "ps"
    return "ec"
fr=lambda t:int(round(t*FPS))
starts=[s[0] for s in S]; N=len(S)
F0=[fr(t) for t in starts]; F1=F0[1:]+[fr(END)]
def spec(k):
    t,kind,src,o=S[k]
    he=HE if o.get("D") else 0
    te=HE if (k+1<N and S[k+1][3].get("D")) else 0
    n=F1[k]-F0[k]+he+te
    return dict(t=t,kind=kind,src=src,o=o,he=he,te=te,n=n)
import glob
import importlib
_old=importlib.import_module("build_v1")
_ANIM="".join(open(f"{F}/{m}.py").read() for m in ("anim","anim2","anim3","anim4","anim5","anim6","anim7","anim8","anim9","anim10"))
_ANIM=open(f"{F}/anim_src_frozen.txt").read()
os.makedirs(f"{F}/clips2",exist_ok=True); os.makedirs(f"{F}/parts2",exist_ok=True)
_oldidx={(s[0],s[1],s[2],json.dumps(s[3],sort_keys=True)):i for i,s in enumerate(_old.S)}
def clip_path(k):
    sp=spec(k)
    if sp["kind"]!="A":
        ok=(S[k][0],S[k][1],S[k][2],json.dumps(S[k][3],sort_keys=True))
        if ok in _oldidx:
            ko=_oldidx[ok]
            if _old.spec(ko)==sp and os.path.exists(_old.clip_path(ko)): return _old.clip_path(ko)
    h=hashlib.sha1((json.dumps(sp,sort_keys=True)+"v4"+_ANIM*(sp["kind"]=="A")).encode()).hexdigest()[:12]
    return f"{F}/clips2/{sp['src']}_{int(round(sp['t']*100)):06d}_{h}.mp4"
VENC=["-c:v","libx264","-preset","veryfast","-crf","15","-pix_fmt","yuv420p","-r",str(FPS),"-g","30","-threads","2","-an"]
def render_shot(k):
    sp=spec(k); out=clip_path(k)
    if os.path.exists(out): return out
    o=sp["o"]; n=sp["n"]; g=GR[o.get("g") or default_grade(sp["t"])]
    t0=sp["t"]-sp["he"]/FPS; tmp=out+".part.mp4"
    if sp["kind"]=="A":
        subprocess.run([PYC,f"{F}/render_scene.py",sp["src"],str(t0),str(t0+n/FPS),tmp],check=True)
    elif sp["kind"]=="V":
        ss=max(0,o.get("ss",0)-sp["he"]/FPS); z=o.get("z",1.0)
        if ss+n/FPS>CLIPLEN+0.05: print("AVISO clip corto",k,sp["src"],ss+n/FPS,flush=True)
        crop=f"crop=iw/{z}:ih/{z}," if z!=1.0 else ""
        vf=f"{crop}scale=1920:1080:flags=lanczos,fps={FPS},{g},unsharp=5:5:0.4,setsar=1,format=yuv420p"
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{ss:.3f}","-i",V[sp["src"]],"-vf",vf,"-frames:v",str(n)]+VENC+[tmp],check=True)
    else:
        m=o.get("m","pi"); zi=0.10
        if m=="pi": z=f"1+{zi}*on/{n}"; x="iw/2-(iw/zoom/2)"; y="ih/2-(ih/zoom/2)"
        elif m=="po": z=f"1+{zi}-{zi}*on/{n}"; x="iw/2-(iw/zoom/2)"; y="ih/2-(ih/zoom/2)"
        elif m=="pl": z="1.12"; x=f"(iw-iw/zoom)*(1-on/{n})"; y="ih/2-(ih/zoom/2)"
        elif m=="pr": z="1.12"; x=f"(iw-iw/zoom)*on/{n}"; y="ih/2-(ih/zoom/2)"
        else: z="1.12"; x="iw/2-(iw/zoom/2)"; y=f"(ih-ih/zoom)*(1-on/{n})"
        vf=f"scale=3200:1800:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={n}:s=1920x1080:fps={FPS},{g},unsharp=5:5:0.5,setsar=1,format=yuv420p"
        subprocess.run(["ffmpeg","-v","error","-y","-i",I[sp["src"]],"-vf",vf,"-frames:v",str(n)]+VENC+[tmp],check=True)
    os.rename(tmp,out); return out
def render_clips():
    ks=[k for k in range(N) if not os.path.exists(clip_path(k))]
    print("clips por renderizar:",len(ks),"de",N,flush=True)
    with Pool(3) as p:
        for i,_ in enumerate(p.imap_unordered(render_shot,ks)):
            if i%10==0: print("  clips",i+1,"/",len(ks),flush=True)
def part_bounds():
    b=[fr(t) for t in PARTS]+[fr(END)]; res=[]
    for i in range(len(PARTS)):
        ks=[k for k in range(N) if b[i]<=F0[k]<b[i+1]]; assert F0[ks[0]]==b[i] and not S[ks[0]][3].get("D"),(i,ks[0]); res.append((b[i],b[i+1],ks))
    return res
def render_part(i):
    f0,f1,ks=part_bounds()[i]; out=f"{F}/parts2/part{i}.mp4"
    if os.path.exists(out): return out
    runs=[]; cur=[]
    for k in ks:
        if S[k][3].get("D") and cur: runs.append(cur); cur=[]
        cur.append(k)
    runs.append(cur); rf=[]
    for j,r in enumerate(runs):
        lst=f"{F}/parts2/p{i}_r{j}.txt"; open(lst,"w").write("".join(f"file '{clip_path(k)}'\n" for k in r)); rp=f"{F}/parts2/p{i}_r{j}.mp4"
        subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",rp],check=True); rf.append((rp,sum(spec(k)["n"] for k in r)))
    ins=[];fc=[]
    for j,(rp,nn) in enumerate(rf): ins+=["-i",rp]; fc.append(f"[{j}:v]settb=AVTB,fps={FPS},setpts=PTS-STARTPTS[r{j}]")
    cur="[r0]"; acc=rf[0][1]
    for j in range(1,len(rf)):
        fc.append(f"{cur}[r{j}]xfade=transition=fade:duration={OVER/FPS:.4f}:offset={(acc-OVER)/FPS:.4f}[x{j}]"); cur=f"[x{j}]"; acc+=rf[j][1]-OVER
    assert acc==f1-f0,(acc,f1-f0)
    nin=len(rf); ovs=[(a,b,st,ln) for (a,b,st,ln) in OV if fr(a)>=f0 and fr(a)<f1]
    sys.path.insert(0,F)
    for q,(a,b,st,ln) in enumerate(ovs):
        png=f"{F}/ov/{hashlib.sha1((st+'|'.join(ln)).encode()).hexdigest()[:10]}.png"
        if not os.path.exists(png): subprocess.run([PYC,"-c",f"import sys;sys.path.insert(0,'{F}');import anim;anim.overlay({st!r},{ln!r},{png!r})"],check=True)
        d=b-a; s0=a-f0/FPS
        ins+=["-loop","1","-framerate",str(FPS),"-t",f"{d:.3f}","-i",png]
        fc.append(f"[{nin+q}:v]format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st={d-0.4:.3f}:d=0.4:alpha=1,setpts=PTS-STARTPTS+{s0:.3f}/TB[o{q}]")
        fc.append(f"{cur}[o{q}]overlay=0:0:eof_action=pass:enable='between(t,{s0:.3f},{s0+d:.3f})'[y{q}]"); cur=f"[y{q}]"
    fc.append(f"{cur}format=yuv420p[vout]")
    tmp=out+".part.mp4"
    subprocess.run(["ffmpeg","-v","error","-y"]+ins+["-filter_complex",";".join(fc),"-map","[vout]","-frames:v",str(f1-f0),"-c:v","libx264","-preset","medium","-crf","17","-pix_fmt","yuv420p","-r",str(FPS),"-g","60","-threads","3",tmp],check=True)
    os.rename(tmp,out); print("parte",i,"ok",f1-f0,"fotogramas",flush=True); return out
if __name__=="__main__":
    cmd=sys.argv[1]
    if cmd=="clips": render_clips()
    elif cmd=="parts":
        for i in range(len(PARTS)): render_part(i)
    elif cmd=="check":
        for k in range(N):
            sp=spec(k)
            if sp["kind"]=="V" and sp["o"].get("ss",0)+sp["n"]/FPS>CLIPLEN+0.05: print("CORTO",k,S[k])
        print("shots",N,"fotogramas",F1[-1],"durmin",min(F1[k]-F0[k] for k in range(N)))
