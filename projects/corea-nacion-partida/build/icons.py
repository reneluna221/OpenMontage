from fx import *
def _c(a,col): return col[:3]+(int(255*a),)
def book(d,cx,cy,s,col,a=1,w=5):
    c=_c(a,col);d.rounded_rectangle([cx-s*.55,cy-s*.7,cx+s*.55,cy+s*.7],radius=s*.06,outline=c,width=w);d.line([(cx-s*.35,cy-s*.7),(cx-s*.35,cy+s*.7)],fill=c,width=w)
    for k in range(4): d.line([(cx-s*.2,cy-s*.4+k*s*.24),(cx+s*.35,cy-s*.4+k*s*.24)],fill=c,width=w-1)
def container(d,cx,cy,s,col,a=1,w=5):
    c=_c(a,col);d.rectangle([cx-s*.8,cy-s*.45,cx+s*.8,cy+s*.45],outline=c,width=w)
    for k in range(-2,3): d.line([(cx+k*s*.3,cy-s*.45),(cx+k*s*.3,cy+s*.45)],fill=c,width=w-2)
def factory(d,cx,cy,s,col,a=1,w=5):
    c=_c(a,col);pts=[(cx-s*.8,cy+s*.5),(cx-s*.8,cy-s*.1),(cx-s*.4,cy-s*.35),(cx-s*.4,cy-s*.1),(cx,cy-s*.35),(cx,cy-s*.1),(cx+s*.4,cy-s*.35),(cx+s*.4,cy+s*.5)]
    d.line(pts+[pts[0]],fill=c,width=w,joint='curve');d.rectangle([cx+s*.5,cy-s*.7,cx+s*.7,cy+s*.5],outline=c,width=w)
def ship(d,cx,cy,s,col,a=1,w=5):
    c=_c(a,col);d.line([(cx-s*.9,cy),(cx+s*.9,cy),(cx+s*.65,cy+s*.4),(cx-s*.7,cy+s*.4),(cx-s*.9,cy)],fill=c,width=w,joint='curve')
    d.rectangle([cx-s*.3,cy-s*.35,cx+s*.4,cy],outline=c,width=w);d.rectangle([cx-s*.05,cy-s*.65,cx+s*.15,cy-s*.35],outline=c,width=w)
    for k in range(3): d.rectangle([cx-s*.7+k*s*.28,cy-s*.2,cx-s*.5+k*s*.28,cy],outline=c,width=w-2)
def car(d,cx,cy,s,col,a=1,w=5):
    c=_c(a,col);d.line([(cx-s*.9,cy+s*.2),(cx-s*.8,cy-s*.05),(cx-s*.4,cy-s*.1),(cx-s*.2,cy-s*.4),(cx+s*.35,cy-s*.4),(cx+s*.6,cy-s*.1),(cx+s*.9,cy),(cx+s*.9,cy+s*.2),(cx-s*.9,cy+s*.2)],fill=c,width=w,joint='curve')
    for x in (-.5,.55): d.ellipse([cx+x*s-s*.17,cy+s*.2-s*.17,cx+x*s+s*.17,cy+s*.2+s*.17],outline=c,width=w,fill=(0,0,0,0))
def chip(d,cx,cy,s,col,a=1,w=5):
    c=_c(a,col);d.rectangle([cx-s*.5,cy-s*.5,cx+s*.5,cy+s*.5],outline=c,width=w);d.rectangle([cx-s*.25,cy-s*.25,cx+s*.25,cy+s*.25],outline=c,width=w-1)
    for k in range(4):
        u=-.35+k*.233
        for sx,sy in ((u,-1),(u,1),(-1,u),(1,u)): d.line([(cx+sx*s*.5,cy+sy*s*.5),(cx+sx*s*.7*(1 if abs(sx)==1 else 1)+0,cy+sy*s*.7)],fill=c,width=w-2) if False else d.line([(cx+(sx*s*.5 if abs(sx)==1 else u*s),cy+(sy*s*.5 if abs(sy)==1 else u*s)),(cx+(sx*s*.7 if abs(sx)==1 else u*s),cy+(sy*s*.7 if abs(sy)==1 else u*s))],fill=c,width=w-2)
def ballot(d,cx,cy,s,col,a=1,w=5):
    c=_c(a,col);d.rectangle([cx-s*.6,cy-s*.1,cx+s*.6,cy+s*.6],outline=c,width=w);d.line([(cx-s*.3,cy-s*.1),(cx+s*.3,cy-s*.1)],fill=c,width=w+3)
    d.rectangle([cx-s*.3,cy-s*.6,cx+s*.3,cy-s*.1],outline=c,width=w-1);d.line([(cx-s*.15,cy-s*.3),(cx-s*.05,cy-s*.2),(cx+s*.18,cy-s*.5)],fill=c,width=w)
def lock(d,cx,cy,s,col,a=1,w=5):
    c=_c(a,col);d.rounded_rectangle([cx-s*.45,cy-s*.05,cx+s*.45,cy+s*.5],radius=s*.08,outline=c,width=w);d.arc([cx-s*.28,cy-s*.55,cx+s*.28,cy+s*.1],180,360,fill=c,width=w);d.ellipse([cx-s*.06,cy+s*.12,cx+s*.06,cy+s*.24],fill=c)
def note(d,cx,cy,s,col,a=1,w=5):
    c=_c(a,col);d.ellipse([cx-s*.4,cy+s*.15,cx,cy+s*.5],outline=c,width=w);d.line([(cx,cy+s*.33),(cx,cy-s*.5),(cx+s*.4,cy-s*.35)],fill=c,width=w,joint='curve')
def globe(d,cx,cy,s,col,a=1,w=4):
    c=_c(a,col);d.ellipse([cx-s*.55,cy-s*.55,cx+s*.55,cy+s*.55],outline=c,width=w);d.ellipse([cx-s*.25,cy-s*.55,cx+s*.25,cy+s*.55],outline=c,width=w-1);d.line([(cx-s*.55,cy),(cx+s*.55,cy)],fill=c,width=w-1)
