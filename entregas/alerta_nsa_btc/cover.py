import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import nexo_scenes as S
arr = np.clip(S.s6(58.2), 0, 255).astype(np.uint8)
im = Image.fromarray(arr); d = ImageDraw.Draw(im, "RGBA")
# limpia la franja superior del escenario (cabecera) para colocar el título de portada
top = Image.fromarray(np.clip(S.Cv(58.2, .8).finish(), 0, 255).astype(np.uint8)).crop((0, 0, S.W, 330)); im.paste(top, (0, 0))
d = ImageDraw.Draw(im, "RGBA")
d.text((S.CX, 150), "ARCHIVO NEXO", font=S.INT(34, "Bold"), fill=(64, 214, 255, 255), anchor="mm")
d.text((S.CX, 235), "ALERTA GLOBAL 001", font=S.MAN(70), fill=(236, 244, 255, 255), anchor="mm")
d.rectangle([S.CX - 160, 292, S.CX + 160, 296], fill=(247, 147, 26, 255))
d.text((S.CX, 1420), "NSA · IA · BITCOIN", font=S.MAN(92), fill=(236, 244, 255, 255), anchor="mm")
d.text((S.CX, 1500), "Toda historia tiene algo oculto.", font=S.INT(36, "SemiBold"), fill=(64, 214, 255, 255), anchor="mm")
im.save("entrega/ARCHIVO_NEXO_ALERTA_NSA_BITCOIN_PORTADA.png")
print(im.size)
