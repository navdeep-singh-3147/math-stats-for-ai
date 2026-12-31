"""Build src/*.md into pages/*.html.

Runs every named Python block (saved to code/) and inserts its real output, draws the
flow diagrams, and collects the tagged questions into pages/bank.json.
Usage: python3 build.py
Outputs are cached in .runcache.json; delete it to run every program again.
"""
import re,sys,json,html,subprocess,hashlib,pathlib,markdown
from flow import flow
import notation as NT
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
class Page:
    def __init__(s,pid):s.id=pid;s.st=[];s.nf=0;s.sy=[];s.notes={}
    def keep(s,h,block=False):
        s.st.append(h);t=f'ZZ{len(s.st)-1}ZZ';return f'\n\n{t}\n\n' if block else t
    def math(s,t):
        T=lambda x:re.sub(r'\$([^$]+)\$',lambda m:f'<span class="tex">{esc(m[1])}</span>',esc(x))
        def D(m):
            x=m[1].strip();MATH.append([s.id,x,True]);h=f'<div class="texd">{esc(x)}</div>'
            if x in s.notes:
                w,e=s.notes[x];y=NT.table(s.id,x);s.sy+=y
                h+=f'<div class="rd"><p><b>In words</b> {T(w)}</p>'+(('<ul>'+''.join(f'<li><span class="tex">{esc(a)}</span> {T(b)}</li>' for a,b in y)+'</ul>') if y else '')+(f'<p><b>{"Example" if re.search(chr(92)+"d",e) else "Note"}</b> {T(e)}</p>' if e else '')+'</div>'
            return s.keep(h,True)
        def I(m):
            x=m[1];MATH.append([s.id,x,False]);y=NT.table(s.id,x);a='';s.sy+=y
            if y or re.search(r'[A-Za-z]',re.sub(r'\\[a-z]+','',x)):
                a=f' data-s="{html.escape(NT.speak(s.id,x))}"'+(f' data-y="{html.escape(chr(10).join(k+chr(9)+v for k,v in y))}"' if y else '')
            return s.keep(f'<span class="tex"{a}>{esc(x)}</span>')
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
            if k=='flow':s.nf+=1;return s.keep(flow(b,arg,s.id,s.nf,WARN),True)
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
def panel(p):
    if p.id in('bank','mock','formula-sheet','glossary','intro','answer-method','scenarios','study-plan','drill','notation','trading-guide'):return ''
    from collections import Counter
    c=Counter(k for k,_ in p.sy);d=dict(p.sy);ks=sorted(d,key=lambda k:-c[k])
    if len(ks)<2:return ''
    T=lambda x:re.sub(r'\$([^$]+)\$',lambda m:f'<span class="tex">{esc(m[1])}</span>',esc(x))
    return f'<details class="syp"><summary>Symbols on this page<small>Click any formula in the text to see it in words</small></summary><ul>'+''.join(f'<li><span class="tex">{esc(k)}</span><span>{T(d[k])}</span></li>' for k in ks)+'</ul></details>\n'
def build(f):
    raw=f.read_text();head,b=raw.split('\n---\n',1);M=dict(l.split(': ',1) for l in head.strip().splitlines());p=Page(f.stem)
    dd=[x.strip() for x in re.findall(r'\$\$(.+?)\$\$',re.sub(r'^```.*?^```','',b,flags=re.S|re.M),flags=re.S)]
    if len(dd)!=len(NT.N.get(f.stem,[])):WARN.append(f'{f.stem}: {len(dd)} formulas, {len(NT.N.get(f.stem,[]))} notes')
    p.notes=dict(zip(dd,NT.N.get(f.stem,[])))
    b=p.body(b);b=re.sub(r'(<h2>References</h2>\s*)<ol>',r'\1<ol class="refs">',b)
    HEADS[f.stem]=[html.unescape(re.sub('<[^>]+>','',x)) for x in re.findall(r'<h[23]>(.*?)</h[23]>',b) if 'References' not in x]
    nr=b.split('class="refs"')[-1].count('<li>') if 'class="refs"' in b else 0
    for c in re.findall(r'data-r="([\d,]+)"',b):
        for q in c.split(','):
            if int(q)>nr:WARN.append(f'{f.stem}: cite {q} > refs {nr}')
    npy=len(re.findall(r'data-lang="python"',b));M['meta']=re.sub(r'Runnable: [^|]*',f'{npy} runnable program{"s" if npy!=1 else ""} ',M.get('meta',''))
    meta=''.join(f'<span>{esc(x.strip())}</span>' for x in M.get('meta','').split('|') if x.strip())
    h=f'<header class="ph"><div class="eb">{esc(M["eb"])}</div><h1>{esc(M["title"])}</h1>\n<p class="lead">{p.un(p.md(M["lead"],True))}</p>\n<div class="meta">{meta}</div></header>\n{panel(p)}{b}\n'
    if re.search(r'ZZ\d+ZZ|^:::',h,re.M):WARN.append(f'{f.stem}: leftover token')
    h=re.sub(r'(?<!\n)(<(?:h2|h3|p|pre|figure|table|ul|ol|div|details|li|tr)\b)',r'\n\1',h)
    (OUT/f'{f.stem}.html').write_text(h);return len(h)
if __name__=='__main__':
    sel=sys.argv[1:];tot=0
    for f in sorted((ROOT/'src').glob('*.md')):
        n=build(f);tot+=n
        if f.stem in sel or not sel:print(f'{f.stem:18}{n:7}')
    if any(f.stem=='bank' for f in (ROOT/'src').glob('*.md')):
        ORDER=['Math basics','Counting','Bayes','Expectation','Distributions','Joint','Limit theorems','Processes','Puzzles','Sampling','Estimation','Intervals','Testing','Choosing tests','ANOVA and design','Bayesian','Multivariate','Regression','Count models','Time series','A/B testing','A/B advanced','Bandits','Causal','ML statistics','LLM statistics','Simulation','Cases','Betting games','Mental maths','Market making','Game theory','Options','Linear algebra','Stochastic calculus','Alpha research','Quant coding','Hard problems']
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
