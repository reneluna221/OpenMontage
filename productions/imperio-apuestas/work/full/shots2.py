# V2: lista de planos = V1 con tramos monótonos sustituidos por secuencias animadas narrativas
import shots as old
def rm(S,a,b): return [s for s in S if not (a-1e-6<=s[0]<b-1e-6)]
S=list(old.S)
NEW=[  # (inicio, fin, escena)
(74.50,82.30,"teaser"),(117.90,140.80,"era"),(199.00,215.00,"noncomp"),(221.10,245.60,"parallel"),(266.10,272.90,"momio"),
(346.70,376.50,"reality"),(415.70,430.50,"upset"),(530.60,559.20,"attention"),(634.00,651.30,"dopa"),(651.30,676.60,"live"),
(676.60,710.40,"ilusion"),(714.70,753.50,"chase2"),(760.80,797.10,"access"),(797.10,831.50,"bonus"),(831.50,855.40,"ukrules"),
(860.80,917.40,"demo"),(917.40,951.20,"culture"),(978.10,991.20,"twodata"),(999.00,1015.10,"clientrisk"),(1015.10,1039.20,"ukintro"),
(1083.80,1109.90,"ukcaveat"),(1141.50,1159.00,"techflow"),(1201.80,1224.30,"blackbox"),(1228.50,1268.60,"mxreg"),(1268.60,1298.10,"notalways"),(616.30,626.20,"anticip"),(1338.30,1349.20,"recap3"),(1349.20,1357.80,"miles")]
for a,b,sc in NEW: S=rm(S,a,b)
S=rm(S,1074.5,1083.8)   # ya cubierto por uk_board
S=rm(S,434.3,437.4); S=rm(S,505.4,522.7); S=rm(S,1136.8+0.01,1141.5)
S=[s for s in S if not (s[0]==1144.00 or s[0]==1147.40 or s[0]==1150.20 or s[0]==1154.40)]
S=rm(S,1144.0,1159.0) if False else S
for a,b,sc in NEW: S.append((a,"A",sc,{}))
# sustituciones de escenas V1 por versiones V2
rep={"coin_story":"coin2","overround":"overround2","risk_book":"risk2","ratio100":"funnel2","ukgc":"uk_board","data_uses":"datauses2"}
S=[(t,k,rep.get(src,src) if k=="A" else src,o) for (t,k,src,o) in S if not (k=="A" and src in ("costs3","enc_bars","loss_chase"))]
S.sort(key=lambda s:s[0])
# la animación ratio100 (funnel2) cubre hasta 522.7 (v01) ; brazil se prolonga hasta noncomp
S=[(t,k,src,dict(o)) for (t,k,src,o) in S]
newsrc={sc for _,_,sc in NEW}|{"uk_board","coin2","overround2","risk2","funnel2","datauses2"}
for i,s in enumerate(S):
    if s[1]=="A" and s[2] in newsrc and s[0] not in (530.60,760.80,1015.10) and s[0]!=1224.30: s[3]["D"]=1
    if i>0 and S[i-1][1]=="A" and S[i-1][2] in newsrc and not s[3].get("D") and s[0] not in (530.60,760.80,1015.10,1224.30,278.40): 
        if s[1]!="A": s[3]["D"]=1
END=old.END; PARTS=old.PARTS
_dead=[(74.5,),(123.8,),(552.6,554.4,557.0),(783.5,),(801.4,802.7),(823.6,),(831.5,),(917.4,),(1020.9,),(1074.5,),(1079.3,),(1083.8,),(1091.1,),(1105.5,),(1232.1,),(1252.0,),(1256.3,),(1259.8,),(1271.7,)]
dead={x for d in _dead for x in d}
OV=[o for o in old.OV if o[0] not in dead and not (abs(o[0]-123.8)<.01)]
S=[(t,k,src,({**o,"ss":0.4} if (t==430.5 and src=="v02") else ({kk:vv for kk,vv in o.items() if kk!="D"} if (t in (522.7,626.2,991.2) and k=="V") else o))) for (t,k,src,o) in S]
S=[(t,k,src,({kk:vv for kk,vv in o.items() if kk!="D"} if t in (634.0,999.0) else o)) for (t,k,src,o) in S]
S=[(t,k,src,({**o,"ss":0.2} if (t==82.3 and src=="v03") else o)) for (t,k,src,o) in S]
