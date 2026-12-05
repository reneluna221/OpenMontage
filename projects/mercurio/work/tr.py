import json
from faster_whisper import WhisperModel
m=WhisperModel("small",compute_type="int8")
seg,_=m.transcribe("src/narr.mp3",language="es",word_timestamps=True)
out=[]
for s in seg:
    out.append({"s":s.start,"e":s.end,"t":s.text,"w":[(w.word,round(w.start,2),round(w.end,2)) for w in s.words]})
json.dump(out,open("work/tr.json","w"),ensure_ascii=False,indent=1)
for s in out: print(f"{s['s']:6.2f}-{s['e']:6.2f} {s['t']}")
