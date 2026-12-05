import re,sys,json
HEAD='''<!doctype html><html lang="es"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<link rel="stylesheet" href="../bk.css"/><script src="../vendor/gsap.min.js"></script><script src="../common.js"></script>
<style>%s</style></head><body>
<div id="root" data-composition-id="%s" data-start="0" data-duration="%s" data-width="1080" data-height="1920">
%s
<div class="flk clip" id="flk" data-start="0" data-duration="%s" data-track-index="90"></div>
<div class="flk fade clip" id="fade" data-start="0" data-duration="%s" data-track-index="91" style="opacity:1"></div>
</div>
<script>
const D=%s, tl=gsap.timeline({paused:true});
%s
window.__timelines["%s"]=tl;tl.seek(0);
</script></body></html>'''
def page(cid,D,css,body,js):
    out=[];n=0
    for line in body.strip().split('\n'):
        line=line.rstrip()
        if re.match(r'^<(div|svg|img)\b',line):
            n+=1
            m=re.match(r'^<(\w+)',line)
            line=re.sub(r'^<(\w+)',r'<\1 data-start="0" data-duration="%s" data-track-index="%d"'%(D,n),line,1)
            if 'class="' in line: line=line.replace('class="','class="clip ',1)
            else: line=line.replace('data-track-index','class="clip" data-track-index',1)
        out.append(line)
    open('compositions/%s.html'%cid,'w').write(HEAD%(css,cid,D,'\n'.join(out),D,D,D,js,cid))
exec(open('scenes.py').read())
