import cv2, numpy as np, render as R
R.P["BHCY"] = 560; R.NOTEXT = True
cv = R.sc_I(45.9)
R.NOTEXT = False
yy, xx = np.mgrid[0:R.H, 0:R.W].astype(np.float32); r = np.hypot((xx - R.W / 2) / (R.W / 2), (yy - 560) / (R.H / 2))
cv *= (1 - .5 * np.clip(r - .3, 0, 1) ** 1.5)[..., None]
g = np.linspace(0, 1, 760, dtype=np.float32)[:, None, None]; cv[-760:] *= (1 - .6 * g)   # velo inferior para el texto
R.put(cv, R.tl(["N6946-BH1"], 50, R.GOLD, "m", 12), 540, 735, 1.0)
R.put(cv, R.tl(["UNA ESTRELLA", "DESAPARECIÓ"], 128, R.CREAM, "m", 0, 1.04), 540, 835, 1.0)
ov = np.zeros_like(cv); cv2.rectangle(ov, (455, 1388), (625, 1394), tuple(float(c) for c in R.RED), -1); cv += ov
R.put(cv, R.tl(["ARCHIVO NEXO"], 38, R.GOLD, "m", 10), 540, 1380, 1.0)
R.put(cv, R.tl(["RECREACIÓN"], 22, R.CREAM, "i", 8), 540, 1470, .7)
out = np.clip(cv, 0, 255).astype(np.uint8)
cv2.imwrite("../out/PORTADA_1080x1920.png", cv2.cvtColor(out, cv2.COLOR_RGB2BGR))
cv2.imwrite("/tmp/thumb_small.png", cv2.resize(cv2.cvtColor(out, cv2.COLOR_RGB2BGR), (270, 480), interpolation=cv2.INTER_AREA))
