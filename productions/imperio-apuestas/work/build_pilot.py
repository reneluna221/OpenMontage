import json, subprocess, sys, os, numpy as np, wave
from PIL import Image, ImageDraw, ImageFont
P="/home/user/OpenMontage/projects/imperio-apuestas"; W=f"{P}/work"; O=f"{P}/pilot"
inv=json.load(open(f"{W}/assets.json")); V={v["id"]:v["path"] for v in inv["videos"]}; I={i["id"]:i["path"] for i in inv["images"]}
FPS=30; DUR=20.30
# (tipo, fuente, inicio_fuente, t0, t1)
SEG=[("v","v02",0.20,0.00,2.40),("v","v10",3.40,2.40,5.30),("v","v02",3.35,5.30,6.70),("v","v02",4.75,6.70,7.50),("v","v10",6.40,7.50,8.42),
     ("v","v12",0.00,8.42,13.04),("i","i01",0,13.04,15.72),("i","i03",0,15.72,17.84),("v","v04",0.00,17.84,20.30)]
GR="eq=contrast=1.05:saturation=0.96:brightness=-0.01"
inputs=[]; fc=[]; labs=[]
for k,(t,src,ss,a,b) in enumerate(SEG):
    d=round(b-a,3)
    if t=="v":
        inputs+=["-ss",str(ss),"-t",str(d),"-i",V[src]]
        fc.append(f"[{k}:v]scale=1920:1080:flags=lanczos,{GR},fps={FPS},format=yuv420p,setsar=1,setpts=PTS-STARTPTS[s{k}]")
    else:
        inputs+=["-i",I[src]]
        n=int(d*FPS); zf=0.09 if src=="i01" else 0.0
        if src=="i01":   # empuje lento sobre el estadio
            fc.append(f"[{k}:v]scale=3840:2160:flags=lanczos,zoompan=z='1+{zf}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps={FPS},{GR},format=yuv420p,setsar=1[s{k}]")
        else:            # paneo lateral lento sobre los aficionados (zoom constante 1.12)
            fc.append(f"[{k}:v]scale=3840:2160:flags=lanczos,zoompan=z='1.12':x='(iw-iw/zoom)*on/{n}':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps={FPS},{GR},format=yuv420p,setsar=1[s{k}]")
    labs.append(f"[s{k}]")
fc.append("".join(labs)+f"concat=n={len(SEG)}:v=1:a=0[base]")
# --- rótulo editorial: «50 %» sobre el plano de la moneda (2.9–5.2 s) con filete rojo ---
f=ImageFont.truetype(os.path.expanduser("~/.fonts/ManropeNexo.ttf"),300); fs=ImageFont.truetype(os.path.expanduser("~/.fonts/Inter-Regular.otf"),38)
im=Image.new("RGBA",(1920,1080),(0,0,0,0)); d=ImageDraw.Draw(im)
fb=ImageFont.truetype(os.path.expanduser("~/.fonts/ManropeNexo.ttf"),150)
d.text((110,330),"50",font=f,fill=(244,238,226,240)); d.text((470,395),"%",font=fb,fill=(244,238,226,240))
d.rectangle([120,676,430,680],fill=(200,32,40,255))
d.text((120,702),"UNA MONEDA.",font=fs,fill=(244,238,226,225)); d.text((120,748),"DOS RESULTADOS.",font=fs,fill=(244,238,226,225))
im.save(f"{O}/ov50.png")
nin=len(SEG)
inputs+=["-loop","1","-framerate",str(FPS),"-t",str(DUR),"-i",f"{O}/ov50.png"]
fc.append(f"[{nin}:v]format=rgba,fade=t=in:st=3.0:d=0.45:alpha=1,fade=t=out:st=4.85:d=0.35:alpha=1[ov]")
fc.append(f"[base][ov]overlay=0:0:enable='between(t,2.95,5.30)':format=auto,format=yuv420p[vout]")
cmd=["ffmpeg","-v","error","-y"]+inputs+["-filter_complex",";".join(fc),"-map","[vout]","-t",str(DUR),"-r",str(FPS),"-c:v","libx264","-preset","medium","-crf","16","-pix_fmt","yuv420p",f"{O}/pilot_video.mp4"]
subprocess.run(cmd,check=True); print("video ok")
