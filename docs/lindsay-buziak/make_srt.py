import json,re
P="/home/user/OpenMontage/projects/lindsay-buziak/"
DUR=[255.007313,257.802438,280.685688,359.627750]; GAP=1.5
OFF=[0]; 
for d in DUR[:-1]: OFF.append(OFF[-1]+d+GAP)
FIX=[(r"Lindsey Busek|Lindsey Busiak|Lindsay Busek|Lindsay Busiak|Lindsey Buziak","Lindsay Buziak"),(r"Lindsey","Lindsay"),(r"Busek|Busiak","Buziak"),
(r"del INSI|de INSI","de Lindsay"),(r"INSI","Lindsay"),(r"Jason Silo","Jason Zailo"),(r"Sanech","Saanich"),(r"The Sosa Place","De Sousa Place"),
(r"forences","forenses"),(r"082682","08-2682"),(r"canadiences","canadienses"),(r"también estaba a asistir","también estaba asistir"),
(r"Million\s*\n?dollar","«Million dollar»")]
def fix(t):
    for a,b in FIX: t=re.sub(a,b,t)
    return t
cues=[]
for bi in range(4):
    segs=json.load(open(P+f"transcripts/bloque{bi+1}.json"))
    # use words for fine cues
    words=[w for s in segs for w in s["words"]]
    cur=[];start=None
    def flush():
        global cur,start
        if cur:
            txt=fix("".join(w["w"] for w in cur).strip()); cues.append([OFF[bi]+cur[0]["s"],OFF[bi]+cur[-1]["e"],txt]); cur=[]
    for w in words:
        cur.append(w)
        t="".join(x["w"] for x in cur).strip()
        endp=re.search(r"[.?!:;]$",w["w"].strip())
        if (len(t)>=70 and re.search(r"[,.?!;:]$",w["w"].strip())) or len(t)>=96 or (endp and len(t)>=28):
            flush()
    flush()
def tc(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}".replace(",1000",",999")
out=[]
for i,(a,b,t) in enumerate(cues,1):
    b=max(b,a+0.8)
    if len(t)>44:
        mid=len(t)//2; k=t.rfind(" ",0,mid+8)
        t=t[:k]+"\n"+t[k+1:]
    out.append(f"{i}\n{tc(a)} --> {tc(b)}\n{t}\n")
open(P+"delivery/ARCHIVO_NEXO_LINDSAY_BUZIAK.srt","w").write("\n".join(out))
json.dump({"offsets":OFF,"durations":DUR,"gap":GAP,"total":OFF[-1]+DUR[-1]},open(P+"work/timeline.json","w"))
print(len(cues),"cues; offsets",[round(o,2) for o in OFF],"total",round(OFF[-1]+DUR[-1],1))
