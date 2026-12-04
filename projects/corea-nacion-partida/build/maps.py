"""Mapas históricos animados (Natural Earth vía world-atlas, dominio público)."""
from fx import *
from geo import Proj
import geo
_C={}
def ctry(n):
    if n not in _C: _C[n]=geo.country(n)
    return _C[n]
def _dec(ring,ppd):
    k=max(1,int(1.6/ max(ppd,1)*8)) if ppd<40 else 1
    return ring[::k] if len(ring)>60 else ring
def draw_land(img,pr,names_fill,ss=2,outline=None,ow=2,bbox=(14,9),dec=None,names_all=False):
    d=ImageDraw.Draw(img)
    for n,fill in names_fill:
        for poly in ctry(n):
            for ri,ring in enumerate(poly):
                if bbox and not any(pr.clon-bbox[0]<=p[0]<=pr.clon+bbox[0] and pr.clat-bbox[1]<=p[1]<=pr.clat+bbox[1] for p in ring[::25]): continue
                rr=list(ring[::dec] if dec else _dec(ring,pr.ppd))
                if len(rr)<3: continue
                lons=[p[0] for p in rr];wrap=max(abs(a-b) for a,b in zip(lons,lons[1:]))>180
                variants=[rr] if not wrap else [[((x+360 if x<0 else x),y) for x,y in rr],[((x-360 if x>0 else x),y) for x,y in rr]]
                for vv in variants:
                    pts=[pr(*p) for p in vv]
                    d.polygon(pts,fill=fill if ri==0 else None,outline=outline)
                    if outline and ow>1: d.line(pts+[pts[0]],fill=outline,width=ow*ss)
def graticule(img,pr,step=1,col=(255,255,255,26),ss=2):
    d=ImageDraw.Draw(img);W2,H2=img.size
    for lon in range(100,160,step):
        a=pr(lon,pr.clat-20);b=pr(lon,pr.clat+20);d.line([a,b],fill=col,width=ss)
    for lat in range(20,60,step):
        a=pr(pr.clon-30,lat);b=pr(pr.clon+30,lat);d.line([a,b],fill=col,width=ss)
def parallel(pr,lat=38.0,lo=123.5,hi=132.5): return [pr(lo,lat),pr(hi,lat)]
# Línea de demarcación militar 1953 (esquemática, a partir de la frontera Natural Earth N/S Corea):
def mdl_points():
    """extrae la frontera común N/S de Natural Earth ordenada oeste→este (aprox. LDM)"""
    s={(round(p[0],4),round(p[1],4)) for poly in ctry('South Korea') for p in poly[0]}
    pts=[p for poly in ctry('North Korea') for p in poly[0] if (round(p[0],4),round(p[1],4)) in s]
    pts=sorted(set(pts),key=lambda p:p[0]);return pts

# ================= utilidades cartográficas avanzadas =================
from shapely.geometry import Polygon,MultiPolygon,box,Point,LineString
from shapely.ops import unary_union
_pen=None
def peninsula():
    global _pen
    if _pen is None:
        ps=[Polygon(p[0],p[1:]).buffer(0) for n in ('North Korea','South Korea') for p in ctry(n)]
        _pen=unary_union(ps).buffer(0.004).buffer(-0.004)
    return _pen
def country_geom(n): return unary_union([Polygon(p[0],p[1:]).buffer(0) for p in ctry(n)])
def zone(north=True,lat=38.0):
    b=box(120,lat,135,45) if north else box(120,30,135,lat)
    return peninsula().intersection(b)
def fill_geom(img,pr,g,fill,outline=None,ow=1,ss=2):
    d=ImageDraw.Draw(img)
    gs=list(g.geoms) if hasattr(g,'geoms') else [g]
    for p in gs:
        if p.is_empty or p.geom_type!='Polygon': continue
        pts=[pr(*c) for c in p.exterior.coords]
        d.polygon(pts,fill=fill)
        if outline: d.line(pts,fill=outline,width=ow*ss)
def pill(img,xy,s,ss=2,size=24,bg=(20,16,12,215),fg=(244,234,208,255),anchor='l',pad=14,kind='h',alpha=1.0,border=None):
    if alpha<=0: return
    f=font(kind,int(size*ss));w=f.getlength(s)+2*pad*ss;h=(size+pad*1.1)*ss
    x,y=xy
    if anchor=='m': x-=w/2
    elif anchor=='r': x-=w
    lay=Image.new('RGBA',img.size,(0,0,0,0));d=ImageDraw.Draw(lay)
    d.rounded_rectangle([x,y-h/2,x+w,y+h/2],radius=h/2.6,fill=bg[:3]+(int(bg[3]*alpha),),outline=(border+(int(200*alpha),)) if border else None,width=2*ss)
    d.text((x+pad*ss,y),s,font=f,fill=fg[:3]+(int(fg[3]*alpha),),anchor='lm')
    img.alpha_composite(lay)
def arrow(img,pr,pts,p,color,width=7,ss=2,head=26,glow_r=14,alpha=1.0):
    """flecha curva/poligonal que avanza hasta p∈[0,1], con punta"""
    if p<=0: return
    px=[pr(*q) for q in pts];part=polyline_part(px,p)
    lay=Image.new('RGBA',img.size,(0,0,0,0));d=ImageDraw.Draw(lay)
    col=color[:3]+(int(255*alpha),)
    d.line(part,fill=col,width=int(width*ss),joint='curve')
    if len(part)>=2:
        (x0,y0),(x1,y1)=part[-2],part[-1];a=math.atan2(y1-y0,x1-x0);h=head*ss
        d.polygon([(x1+math.cos(a)*h*0.6,y1+math.sin(a)*h*0.6),
                   (x1+math.cos(a+2.5)*h,y1+math.sin(a+2.5)*h),(x1+math.cos(a-2.5)*h,y1+math.sin(a-2.5)*h)],fill=col)
    glow(img,lay,glow_r*ss,1.2)
def dot(img,xy,r,color,ss=2,pulse=0.0,glow_r=16):
    lay=Image.new('RGBA',img.size,(0,0,0,0));d=ImageDraw.Draw(lay);rr=(r+pulse)*ss
    d.ellipse([xy[0]-rr,xy[1]-rr,xy[0]+rr,xy[1]+rr],fill=color);glow(img,lay,glow_r*ss,1.2)
def post(img,i,grain=1.6,vig=0.38,warm=0.0):
    arr=np.asarray(img).astype(np.float32)
    yy,xx=np.mgrid[0:H,0:W];v=1-vig*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)**1.2
    arr*=v[...,None];arr+=np.random.default_rng(i).normal(0,grain,arr.shape[:2])[...,None]
    if warm: arr[...,0]*=1+warm;arr[...,2]*=1-warm
    return Image.fromarray(np.clip(arr,0,255).astype(np.uint8))
PARCH=dict(ocean=(13,24,34,255),land=(205,187,146,255),nei=(168,152,116,255),ink=(43,33,19,255),grat=(255,255,255,26))
def base_map(pr,theme=PARCH,ss=2,names=None,grat_step=1,fill_pen=True):
    img=new(theme['ocean'],ss);graticule(img,pr,step=grat_step,col=theme['grat'],ss=ss)
    ns=[('China',theme['nei']),('Mongolia',theme['nei']),('Russia',theme['nei']),('Japan',theme['nei'])]
    if fill_pen: ns+=[('North Korea',theme['land']),('South Korea',theme['land'])]
    draw_land(img,pr,ns,ss=ss,outline=theme['ink'],ow=1);return img
