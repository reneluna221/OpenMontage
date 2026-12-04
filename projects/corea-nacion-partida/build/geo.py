import json,math
_T=json.load(open('/home/user/OpenMontage/projects/corea-nacion-partida/work/geo/countries-10m.json'))
_sc=_T['transform']['scale'];_tr=_T['transform']['translate']
def _arcs():
    out=[]
    for a in _T['arcs']:
        x=y=0;pts=[]
        for dx,dy in a:
            x+=dx;y+=dy;pts.append((x*_sc[0]+_tr[0],y*_sc[1]+_tr[1]))
        out.append(pts)
    return out
_A=_arcs()
def _ring(idx):
    pts=[]
    for i in idx:
        a=_A[i] if i>=0 else _A[~i][::-1]
        pts.extend(a if not pts else a[1:])
    return pts
def country(name):
    for g in _T['objects']['countries']['geometries']:
        if g['properties']['name']==name:
            polys=g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]
            return [[_ring(r) for r in p] for p in polys]
    raise KeyError(name)
def names(): return [g['properties']['name'] for g in _T['objects']['countries']['geometries']]
class Proj:
    """lon/lat -> pixels. ppd = pixels per degree of latitude."""
    def __init__(s,clon,clat,ppd,W=1920,H=1080,ss=1):
        s.clon,s.clat,s.ppd,s.W,s.H,s.ss=clon,clat,ppd,W,H,ss
        s.k=math.cos(math.radians(clat))
    def __call__(s,lon,lat):
        return ((s.W/2+(lon-s.clon)*s.ppd*s.k)*s.ss,(s.H/2-(lat-s.clat)*s.ppd)*s.ss)
