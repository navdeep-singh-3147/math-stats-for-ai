"""Builds pages/search.json from the finished pages: pages, sections, questions, simulators and terms, with other names and the words of the text.
Entry: [kind, page, title, jump, other names, text words, definition]. Kinds: 0 page, 1 section, 2 question, 3 simulator, 4 term.
jump: h/q/w + position on the page (heading, question, simulator)."""
import re,html,json,unicodedata
GR=dict(alpha='α',beta='β',gamma='γ',delta='δ',epsilon='ε',varepsilon='ε',zeta='ζ',eta='η',theta='θ',kappa='κ',lambda_='λ',mu='μ',nu='ν',xi='ξ',pi='π',rho='ρ',sigma='σ',tau='τ',phi='φ',chi='χ',psi='ψ',omega='ω',Delta='Δ',Sigma='Σ',Phi='Φ',Lambda='Λ',Theta='Θ',Omega='Ω')
GR['lambda']=GR.pop('lambda_');SUP=str.maketrans('0123456789+-−ntxk','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻ⁿᵗˣᵏ')
def tex(t):
    """a short formula as plain text, for titles"""
    for _ in range(4):t=re.sub(r'\\[dt]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}',r'\1/\2',t)
    t=re.sub(r'\^\{?\\top\}?','ᵀ',t);t=re.sub(r'(\\sum)\s*_\{([^{}]*)\}\s*\^(\{[^{}]*\}|\w)',r'\1',t)
    t=re.sub(r'\\[dt]?frac\s*(\d)\s*(\d)',r'\1/\2',t)
    t=re.sub(r'\\(?:text|mathrm|operatorname|mathbf|boldsymbol|textbf|mathbb|mathcal)\*?\s*\{([^{}]*)\}',r'\1',t)
    t=re.sub(r'\\sqrt\s*\{([^{}]*)\}',lambda m:'√'+(m[1] if re.fullmatch(r'\w+',m[1]) else f'({m[1]})'),t);t=re.sub(r'\\sqrt\s*',' √',t)
    t=re.sub(r'\\(?:bar|hat|tilde|vec)\s*\{?(\w)\}?',r'\1',t)
    t=re.sub(r'\\([A-Za-z]+)',lambda m:GR.get(m[1]) or {'times':'×','cdot':'·','le':'≤','leq':'≤','ge':'≥','geq':'≥','ne':'≠','neq':'≠','approx':'≈','infty':'∞','sum':'Σ','to':'→','mid':'|','pm':'±','in':'∈','sim':'~','max':'max','min':'min','log':'log','ln':'ln','exp':'exp','cap':'∩','cup':'∪','top':'ᵀ','dots':'…','ldots':'…','int':'∫','circ':'°'}.get(m[1],' '),t)
    t=re.sub(r'\^\{?([0-9+\-−ntxk]+)\}?',lambda m:m[1].translate(SUP),t)
    return re.sub(r'\s+',' ',re.sub(r'\\.|[{}$]',' ',t).replace('_','')).strip()
def text(h):
    h=re.sub(r'<span class="tex[^"]*"[^>]*>(.*?)</span>',lambda m:tex(html.unescape(m[1])).replace('<','&lt;'),h,flags=re.S)
    return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ' if len(h)>400 else '',h))).strip()
STOP=set('a an and are as at be but by can do does each for from had has have he how i if in into is it its just me more most no not of on one only or out she so some than that the their them then there these they this to too up us use very was we what when where which who why will with would you your'.split())
GREEK={v:k.lower() for k,v in GR.items()}
def words(s):
    s=s.replace('χ²',' chi square ').replace('²',' square ').replace('√',' sqrt ');s=''.join(f' {GREEK[c]} ' if c in GREEK else c for c in s).lower()
    s=re.sub(r'\ba/b\b','ab',s);s=''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c))
    s=re.sub(r"(?<=[a-z])['’](?=s\b)",'',s);s=re.sub(r'\btype ii\b','type 2',s);s=re.sub(r'\btype i\b','type 1',s);o=[]
    for w in re.sub(r'[^a-z0-9]+',' ',s).split():
        if len(w)>6:w=re.sub(r'iz(e[sdr]?|ing|ations?)$',r'is\1',w)
        w={'squared':'square','neighbor':'neighbour','center':'centre'}.get(w,w)
        o.append(w[:-1] if len(w)>3 and re.search('[^s]s$',w) else w)
    return o
def build(out,mdir,warn):
    from aliases import A,TERMS
    E=[];used=set();ordr=[]
    for f in sorted(mdir.glob('*.md')):
        p=f.stem;h=(out/f'{p}.html').read_text();m=re.search(r'<h1>(.*?)</h1>',h,re.S);lead=re.search(r'<p class="lead">(.*?)</p>',h,re.S)
        al={k[1]:v for k,v in A.items() if k[0]==p}
        if p=='glossary':
            for r in re.findall(r'<td><strong>(.*?)</strong></td>\s*<td>(.*?)</td>',h,re.S):
                t=text(r[0]);l=re.findall(r'<a href="#([\w-]+)">.*?</a>',r[1]);d=text(re.sub(r'\s*<a href="#[\w-]+">.*?</a>','',r[1]))
                E.append([4,l[-1] if l else p,t,'',TERMS.pop(t,[]),'',d])
            if TERMS:warn.append(f'aliases: unknown terms {list(TERMS)}')
            body=''
        else:body=h[m.end():]
        b=re.sub(r'<details class="syp">.*?</details>|<ol class="refs">.*?</ol>|<span class="cite".*?</span>','',body,flags=re.S)
        # questions: the bank repeats those of other pages, so there only its own count
        qs=re.findall(r'<details class="qa"[^>]*><summary><span>(.*?)</span></summary>\s*<div>(.*?)</div></details>',b,re.S);nq=b.count('<details class="qa"')
        if len(qs)!=nq:warn.append(f'search {p}: {len(qs)} of {nq} questions read')
        got=set()
        for i,(q,a) in enumerate(qs):
            if p=='bank' and 'Open the page this comes from' in a:continue
            tq=text(q);ak=next((k for k in al if k[:2]=='Q:' and tq.startswith(k[2:])),None);got.add(ak)
            E.append([2,p,tq,f'q{i}',al.get(ak,[]),uniq(text(a+' '*401),q),''])
        b=re.sub(r'<details class="qa".*?</div></details>','',b,flags=re.S)
        for i,s in enumerate([] if p in('bank','drill') else re.findall(r'<div class="w[^"]*"><header>(.*?)</header>',b,re.S)):
            t=re.split('<small>',s);E.append([3,p,re.sub(r'^Simulator · ','',text(t[0])),f'w{i}',al.get(f'w{i}',[]),'',''])
        parts=re.split(r'(<h[23]>.*?</h[23]>)',b,flags=re.S)
        fig=lambda x:x+' '+' '.join(re.findall(r'data-[td]="([^"]*)"',x))
        E.append([0,p,text(m[1]),'',al.get('',[]),uniq(text(fig((lead[1] if lead else '')+' '+parts[0])+' '*401),m[1]),''])
        seen=set()
        if p=='bank':parts=[parts[0]]
        for i in range(1,len(parts),2):
            t=text(parts[i])
            if t in('References','Practice'):continue
            k=next((k for k in al if k and not re.match(r'w\d',k) and t.startswith(k) and k not in seen),None)
            if k:seen.add(k)
            E.append([1,p,t,f'h{i//2}',al.get(k,[]) if k else [],uniq(text(fig(parts[i+1])+' '*401),t),''])
        miss=[k for k in al if k and not re.match(r'w\d',k) and k not in seen and k not in got]
        if miss:warn.append(f'aliases {p}: no heading {miss}')
        for k,v in al.items():   # a name marked + must really occur in that section or page
            full=set(words(text(h+' '*401)))
            for x in v:
                if x[0]=='+' and not any(w in full for w in words(x) if w not in STOP):warn.append(f'aliases {p}: "{x}" is not in the text')
    (out/'search.json').write_text('[\n'+',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in E)+'\n]')
    from collections import Counter;print('search',dict(Counter(e[0] for e in E)),(out/'search.json').stat().st_size//1024,'KB')
def uniq(s,t):
    T=set(words(t));return ' '.join(dict.fromkeys(w for w in words(s) if w not in STOP and w not in T and len(w)>1 and not (w.isdigit() and len(w)<3)))
