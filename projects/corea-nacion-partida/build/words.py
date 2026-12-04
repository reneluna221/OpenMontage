import json,re,unicodedata
R='/home/user/OpenMontage/projects/corea-nacion-partida/transcripts/'
def _n(s): return re.sub(r'[^a-z0-9ñ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()) 
_W={}
def words(ch):
    if ch not in _W:
        d=json.load(open(R+f'bloque{ch}.json'));_W[ch]=[(_n(p),w['s'],w['e']) for s in d for w in s['words'] for p in re.split(r'-',w['w']) if _n(p)]
    return _W[ch]
def wt(ch,phrase,k=0,end=False):
    toks=[_n(x) for x in re.split(r'[\s\-]+',phrase) if _n(x)];ws=words(ch);hits=[]
    for i in range(len(ws)-len(toks)+1):
        if all(ws[i+j][0]==toks[j] for j in range(len(toks))): hits.append(i)
    if len(hits)<=k: raise KeyError(f'{ch}:{phrase}')
    i=hits[k]
    return ws[i+len(toks)-1][2] if end else ws[i][1]
