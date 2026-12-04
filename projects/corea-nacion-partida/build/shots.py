import subprocess,os,hashlib,json
from fx import *
ROOT='/home/user/OpenMontage/projects/corea-nacion-partida/'
FL=ROOT+'assets/flow/'
FLOW={1:'FLOW_01_fotos_familiares.mp4',2:'FLOW_02_oficiales_mapa_1945.mp4',3:'FLOW_03_pueblo_antes_division.mp4',
      4:'FLOW_04_civiles_desplazados.mp4',5:'FLOW_05_frontera.mp4',6:'FLOW_06_anciana_recuerda.mp4'}
LETTER={6:'crop=1280:672:0:24,'}
GRADES={
 'warm':'eq=contrast=1.06:saturation=0.92:gamma=0.97,colorbalance=rs=.05:gs=.01:bs=-.06:rm=.04:bm=-.04,',
 'sepia':'eq=contrast=1.08:saturation=0.55,colorbalance=rs=.10:gs=.03:bs=-.12:rm=.06:bm=-.08,',
 'cold':'eq=contrast=1.08:saturation=0.72:gamma=0.95,colorbalance=rs=-.05:bs=.07:rm=-.03:bm=.05,',
 'none':'',
}
def sh(cmd):
    r=subprocess.run(cmd,shell=True,capture_output=True,text=True)
    if r.returncode: raise RuntimeError(r.stderr[-1500:])
def flow_shot(out,n,ss,dur,z=(1.0,1.08),px=(0.5,0.5),py=(0.5,0.5),grade='warm',speed=1.0,flip=False,fade=(0,0),grain=4,extra='',hold=False):
    """FLOW_n → 1080p con empuje/paneo suave, gradación y grano. speed<1 = cámara lenta (ralentiza 'dur' fuente)."""
    src=(FL+FLOW[n]) if isinstance(n,int) else n;nf=int(dur*30)
    zexpr=f"({z[0]}+({z[1]}-{z[0]})*n/{nf})"
    pxe=f"({px[0]}+({px[1]}-{px[0]})*n/{nf})";pye=f"({py[0]}+({py[1]}-{py[0]})*n/{nf})"
    setpts=f"setpts={1/speed}*PTS," if speed!=1.0 else ''
    vf=(f"{LETTER.get(n,'') if isinstance(n,int) else ''}{'hflip,' if flip else ''}{setpts}{'tpad=stop_mode=clone:stop_duration=8,' if hold else ''}fps=30,scale=2560:-2:flags=lanczos,"
        f"scale=w='trunc(2560*{zexpr}/2)*2':h=-2:eval=frame:flags=bicubic,"
        f"crop=1920:1080:x='(iw-1920)*{pxe}':y='(ih-1080)*{pye}',"
        f"scale=1920:1080,{GRADES[grade]}unsharp=5:5:0.5:5:5:0.0,vignette=PI/6,noise=alls={grain}:allf=t{extra}")
    if fade[0]: vf+=f",fade=t=in:st=0:d={fade[0]}"
    if fade[1]: vf+=f",fade=t=out:st={dur-fade[1]}:d={fade[1]}"
    sh(f"ffmpeg -v error -y -ss {ss} -t {dur/ (1.0 if speed==1.0 else 1.0)*speed if speed!=1.0 else dur} -i '{src}' -an -vf \"{vf}\" -frames:v {nf} -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p '{out}'")
def render_overlay(out,fn,dur):
    """fn(t,i)->RGBA. Codifica qtrle con alfa."""
    n=int(round(dur*FPS))
    import multiprocessing as mp
    import fx;fx._G['fn']=fn
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','qtrle',out],stdin=subprocess.PIPE)
    with mp.get_context('fork').Pool(4) as pool:
        for b in pool.imap(_ob,range(n),chunksize=6): p.stdin.write(b)
    p.stdin.close();p.wait()
def _ob(i):
    import fx;return fx._G['fn'](i/FPS,i).tobytes()
def overlay(base,ov,out,crf=19):
    sh(f"ffmpeg -v error -y -i '{base}' -i '{ov}' -filter_complex \"[0][1]overlay=format=auto\" -c:v libx264 -crf {crf} -preset veryfast -pix_fmt yuv420p '{out}'")
def concat_xfade(clips,durs,fades,out,crf=19):
    """clips: lista de mp4; fades[i]: duración del fundido entre i e i+1 (0 = corte)."""
    ins=' '.join(f"-i '{c}'" for c in clips)
    fc=''.join(f"[{i}:v]fps=30,settb=AVTB,setsar=1,format=yuv420p[n{i}];" for i in range(len(clips)))
    cur='[n0]';acc=durs[0]
    for i in range(1,len(clips)):
        f=fades[i-1]
        if f>0:
            fc+=f"{cur}[n{i}]xfade=transition=fade:duration={f}:offset={acc-f:.3f},fps=30,setsar=1,format=yuv420p,settb=AVTB[v{i}];";acc+=durs[i]-f
        else:
            fc+=f"{cur}[n{i}]concat=n=2:v=1:a=0,fps=30,setsar=1,format=yuv420p,settb=AVTB[v{i}];";acc+=durs[i]
        cur=f'[v{i}]'
    sh(f"ffmpeg -v error -y {ins} -filter_complex \"{fc.rstrip(';')}\" -map '{cur}' -c:v libx264 -crf {crf} -preset veryfast -pix_fmt yuv420p '{out}'")
    return acc
