"""Build src/*.md into pages/*.html.

Runs every named Python block (saved to code/) and inserts its real output, draws the
flow diagrams, and collects the tagged questions into pages/bank.json.
Usage: python3 build.py
Outputs are cached in .runcache.json; delete it to run every program again.
"""
import re,sys,json,html,subprocess,hashlib,pathlib,markdown
from concurrent.futures import ThreadPoolExecutor
ROOT=pathlib.Path(__file__).parent; OUT=ROOT/'pages'; RUN=ROOT/'code'
MATH=[];BANK=[];WARN=[];HEADS={}
esc=lambda s:html.escape(s,quote=False)
cachef=ROOT/'.runcache.json';RC=json.loads(cachef.read_text()) if cachef.exists() else {}
def run(code,name):
    k=hashlib.md5(code.encode()).hexdigest()
    if k in RC:return RC[k]
    f=RUN/name;f.write_text(code)
    r=subprocess.run([sys.executable,'-W','ignore',str(f)],capture_output=True,text=True,timeout=280,cwd=RUN)
    if r.returncode:raise SystemExit(f'{name} failed:\n{r.stderr[-1500:]}')
    RC[k]=r.stdout.rstrip();return RC[k]
def flow(body,cap,page,n):
    N={};E=[];H=0
    for l in body.strip().splitlines():
        l=l.strip()
        if not l:continue
        if l[:2]=='n ':
            a,t,s,d=(l[2:].split('|')+['','',''])[:4];i,c,x,y,w,h=a.split();x,y,w,h=map(int,(x,y,w,h))
            N[i]=(c,x,y,w,h,t.strip(),[q.strip() for q in s.split(';') if q.strip()],d.strip());H=max(H,y+h)
            if len(t.strip())*7.3>w-8:WARN.append(f'{page}: title wide "{t.strip()}" {w}')
            for q in N[i][6]:
                if len(q)*5.9>w-6:WARN.append(f'{page}: sub wide "{q}" {w}')
            if 26+16*len(N[i][6])>h+2:WARN.append(f'{page}: tall "{t.strip()}"')
        else:
            k,a,b,*lab=l.split(' ',3);E.append((k,a,b,lab[0] if lab else ''))
    m=f'mk{re.sub("[^a-z]","",page)}{n}';o=[f'<svg viewBox="0 0 760 {H+12}" role="img" aria-label="{html.escape(cap)}"><defs><marker id="{m}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>']
    for k,a,b,lab in E:
        _,x1,y1,w1,h1,*_r=N[a];_,x2,y2,w2,h2,*_r=N[b]
        lo,hi=max(x1,x2),min(x1+w1,x2+w2);lv,hv=max(y1,y2),min(y1+h1,y2+h2)
        if hi-lo>16:
            X=(lo+hi)/2;p=(X,y1+h1,X,y2-2) if y2>y1 else (X,y1,X,y2+h2+2)
        elif hv-lv>12:
            Y=(lv+hv)/2;p=(x1+w1,Y,x2-2,Y) if x2>x1 else (x1,Y,x2+w2+2,Y)
        elif x2-x1-w1>18 or x1-x2-w2>18:
            p=(x1+w1,y1+h1/2,x2-2,y2+h2/2) if x2>x1 else (x1,y1+h1/2,x2+w2+2,y2+h2/2)
        else:
            p=((x1+w1/2),(y1+h1 if y2>y1 else y1),x2+w2/2,(y2-2 if y2>y1 else y2+h2+2))
        o.append(f'<path class="ln{" dash" if k=="d" else ""}" d="M{p[0]:g} {p[1]:g}L{p[2]:g} {p[3]:g}" marker-end="url(#{m})"/>')
        if lab:
            mx,my=(p[0]+p[2])/2,(p[1]+p[3])/2;vert=abs(p[0]-p[2])<30;sl=p[3]-p[1];mx+=0 if vert or abs(sl)<20 else (16 if sl>0 else -14)
            o.append(f'<text class="sm" x="{mx+(7 if vert else 0):g}" y="{my+(4 if vert else -6):g}" text-anchor="{"start" if vert else "middle"}">{esc(lab)}</text>')
    for i,(c,x,y,w,h,t,s,d) in N.items():
        tot=16+15*len(s);ty=y+(h-tot)/2+12.5
        o.append(f'<g data-t="{html.escape(t)}" data-d="{html.escape(d)}"><rect class="{c}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/><text class="h" x="{x+w/2:g}" y="{ty:g}" text-anchor="middle">{esc(t)}</text>'+''.join(f'<text class="sm" x="{x+w/2:g}" y="{ty+16+15*j:g}" text-anchor="middle">{esc(q)}</text>' for j,q in enumerate(s))+'</g>')
    return '<figure class="ix">'+''.join(o)+f'</svg><figcaption>{esc(cap)}</figcaption></figure>'
class Page:
    def __init__(s,pid):s.id=pid;s.st=[];s.nf=0
    def keep(s,h,block=False):
        s.st.append(h);t=f'ZZ{len(s.st)-1}ZZ';return f'\n\n{t}\n\n' if block else t
    def math(s,t):
        def D(m):
            MATH.append([s.id,m[1].strip(),True]);return s.keep(f'<div class="texd">{esc(m[1].strip())}</div>',True)
        def I(m):
            MATH.append([s.id,m[1],False]);return s.keep(f'<span class="tex">{esc(m[1])}</span>')
        t=re.sub(r'\$\$(.+?)\$\$',D,t,flags=re.S)
        return re.sub(r'(?<![\\$])\$(?!\s)([^$\n]+?)(?<![\\\s])\$',I,t).replace('\\$','&#36;')
    def md(s,t,inline=False):
        h=markdown.markdown(s.math(t),extensions=['tables','sane_lists','attr_list'])
        h=re.sub(r' ?\[\[(\d[\d,]*)\]\]',r'<span class="cite" data-r="\1"></span>',h)
        h=h.replace('<table>','<table class="stack">')
        return re.sub(r'^<p>(.*)</p>$',r'\1',h,flags=re.S) if inline else h
    def body(s,t):
        def fence(m):
            lang,arg,code=m[1],m[2].strip(),m[3].rstrip('\n')
            if lang=='python' and arg.startswith('norun'):
                return s.keep(f'<pre data-lang="python" data-file="{arg[5:].strip() or "python"}"><code>{esc(code)}</code></pre>',True)
            if lang=='python':
                out=run(code+'\n',arg);h=f'<pre data-lang="python" data-file="{arg}"><code>{esc(code)}</code></pre>'
                return s.keep(h+f'<pre data-lang="text" data-file="output"><code>{esc(out)}</code></pre>',True)
            return s.keep(f'<pre data-lang="{lang}" data-file="{html.escape(arg or "worked example")}"><code>{esc(code)}</code></pre>',True)
        t=re.sub(r'^```(\w+)([^\n]*)\n(.*?)^```\s*$',fence,t,flags=re.S|re.M)
        def block(m):
            k,arg,b=m[1],m[2].strip(),m[3]
            if k=='flow':s.nf+=1;return s.keep(flow(b,arg,s.id,s.nf),True)
            if k=='sim':
                i,tt,sm=(arg.split('|')+[''])[:3] if '|' in arg else (arg,'','')
                return s.keep(f'<div class="w"><header>{esc(tt.strip())}<small>{esc(sm.strip())}</small></header><div class="wb" id="{i.strip()}"></div></div>',True)
            if k=='qa':
                tag=re.match(r'\[(\w[\w &/-]*)\|(\d)\]\s*',arg);at=''
                if tag:arg=arg[tag.end():];at=f' data-topic="{html.escape(tag[1])}" data-level="{tag[2]}"'
                q=s.md(re.sub(r'^(\d+)\. ',r'\1\\. ',arg),True);a=s.md(b);bq=s.md(re.sub(r'^\d+\. ','',arg),True)
                if tag:BANK.append(dict(p=s.id,t=tag[1],l=int(tag[2]),q=s.un(bq),a=s.un(a)))
                return s.keep(f'<details class="qa"{at}><summary><span>{q}</span></summary><div>{a}</div></details>',True)
            if k=='walk':return s.keep(s.md(b).replace('<ol>','<ol class="walk">',1),True)
            if k=='say':return s.keep(f'<div class="say"><h4>{s.md(arg,True) or "Say it in the interview"}</h4>{s.md(b)}</div>',True)
            return s.keep(f'<div class="{k}">'+(f'<h4>{s.md(arg,True)}</h4>' if arg else '')+s.md(b)+'</div>',True)
        t=re.sub(r'^:::(\w+)([^\n]*)\n(.*?)^:::\s*$',block,t,flags=re.S|re.M)
        return s.un(s.md(t))
    def un(s,h):
        for _ in range(6):
            n=re.sub(r'<p>\s*(ZZ\d+ZZ)\s*</p>',lambda m:s.st[int(m[1][2:-2])] if s.st[int(m[1][2:-2])].startswith(('<pre','<fig','<div','<det','<ol')) else m[0],h)
            n=re.sub(r'ZZ(\d+)ZZ',lambda m:s.st[int(m[1])],n)
            if n==h:break
            h=n
        return h
def build(f):
    raw=f.read_text();head,b=raw.split('\n---\n',1);M=dict(l.split(': ',1) for l in head.strip().splitlines());p=Page(f.stem)
    b=p.body(b);b=re.sub(r'(<h2>References</h2>\s*)<ol>',r'\1<ol class="refs">',b)
    HEADS[f.stem]=[html.unescape(re.sub('<[^>]+>','',x)) for x in re.findall(r'<h[23]>(.*?)</h[23]>',b) if 'References' not in x]
    nr=b.split('class="refs"')[-1].count('<li>') if 'class="refs"' in b else 0
    for c in re.findall(r'data-r="([\d,]+)"',b):
        for q in c.split(','):
            if int(q)>nr:WARN.append(f'{f.stem}: cite {q} > refs {nr}')
    npy=len(re.findall(r'data-lang="python"',b));M['meta']=re.sub(r'Runnable: [^|]*',f'{npy} runnable program{"s" if npy!=1 else ""} ',M.get('meta',''))
    meta=''.join(f'<span>{esc(x.strip())}</span>' for x in M.get('meta','').split('|') if x.strip())
    h=f'<header class="ph"><div class="eb">{esc(M["eb"])}</div><h1>{esc(M["title"])}</h1>\n<p class="lead">{p.un(p.md(M["lead"],True))}</p>\n<div class="meta">{meta}</div></header>\n{b}\n'
    if re.search(r'ZZ\d+ZZ|^:::',h,re.M):WARN.append(f'{f.stem}: leftover token')
    h=re.sub(r'(?<!\n)(<(?:h2|h3|p|pre|figure|table|ul|ol|div|details|li|tr)\b)',r'\n\1',h)
    (OUT/f'{f.stem}.html').write_text(h);return len(h)
if __name__=='__main__':
    sel=sys.argv[1:];tot=0
    for f in sorted((ROOT/'src').glob('*.md')):
        n=build(f);tot+=n
        if f.stem in sel or not sel:print(f'{f.stem:18}{n:7}')
    if any(f.stem=='bank' for f in (ROOT/'src').glob('*.md')):
        ORDER=['Counting','Bayes','Expectation','Distributions','Joint','Limit theorems','Processes','Puzzles','Sampling','Estimation','Intervals','Testing','Choosing tests','Bayesian','Regression','Time series','A/B testing','A/B advanced','Causal','ML statistics','LLM statistics','Simulation','Cases','Betting games']
        assert {b['t'] for b in BANK}<=set(ORDER),{b['t'] for b in BANK}-set(ORDER)
        h=(OUT/'bank.html').read_text();head=h[:h.index('<h2>Questions</h2>')]
        for t in ORDER:
            Q=sorted((b for b in BANK if b['t']==t),key=lambda b:b['l'])
            head+=f'\n<h2>{esc(t)}</h2>\n'+'\n'.join(f'<details class="qa" data-topic="{html.escape(t)}" data-level="{b["l"]}"><summary><span>{b["q"]}</span></summary><div>{b["a"]}'+(f'<p><a href="#{b["p"]}">Open the page this comes from</a></p>' if b['p']!='bank' else '')+'</div></details>' for b in Q)
        (OUT/'bank.html').write_text(head+'\n');HEADS['bank']=ORDER
        S=set()
        for b in BANK:
            k=re.sub('<[^>]+>','',b['q'])[:80]
            if k in S:WARN.append('duplicate question '+k)
            S.add(k)
        from collections import Counter;print(Counter(b['t'] for b in BANK),Counter(b['l'] for b in BANK))
    cachef.write_text(json.dumps(RC));(OUT/'bank.json').write_text('[\n'+',\n'.join(json.dumps(b,ensure_ascii=False) for b in BANK)+'\n]')
    (OUT/'heads.json').write_text(json.dumps(HEADS,ensure_ascii=False,indent=0))
    print('total',tot,'questions',len(BANK),'formulas',len(MATH));print('\n'.join(WARN))
