import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
for n in sys.argv[1:]:
    audio = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{n}.mp3","-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout, dtype=np.float32)
    segs, info = m.transcribe(audio, language="es", word_timestamps=True, vad_filter=False, beam_size=5)
    out = []
    for s in segs:
        out.append({"start": s.start, "end": s.end, "text": s.text.strip(), "words": [{"w": w.word, "s": w.start, "e": w.end} for w in s.words]})
    json.dump({"file": n, "duration": info.duration, "segments": out}, open(f"../work/tr_{n}.json", "w"), ensure_ascii=False)
    print("done", n, len(out), flush=True)
