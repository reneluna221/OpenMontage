import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nexo_scenes as S
bad = {}
orig = S.Cv.text
def chk(self, xy, txt, font, col=S.WH, a=1.0, anchor="mm"):
    if a > .3:
        l, t, r, b = font.getbbox(txt, anchor=anchor); x, y = xy
        x0, x1, y0, y1 = x + l, x + r, y + t, y + b
        if x0 < 60 or x1 > 960 or y0 < 140 or y1 > 1540:
            bad.setdefault(txt, []).append((round(S._t, 1), int(x0), int(x1), int(y0), int(y1)))
    orig(self, xy, txt, font, col, a, anchor)
S.Cv.text = chk
S._t = 0
for i in range(0, int(S.DUR * 2)):
    S._t = i / 2
    for a, b, fn in S.SCENES:
        if a <= S._t < b: fn(S._t); break
for k, v in bad.items(): print(f"{k[:70]!r} x{len(v)} primer={v[0]} ")
print("TOTAL con problemas:", len(bad))
