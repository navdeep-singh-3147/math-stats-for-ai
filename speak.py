"""Turn a TeX formula into plain spoken words, and list the symbols inside it."""
import re
GREEK='alpha beta gamma delta epsilon varepsilon theta kappa lambda mu pi rho sigma tau phi chi eta omega Sigma Phi Delta Lambda Gamma ell nu zeta psi'.split()
GN={'varepsilon':'epsilon','ell':'the log-likelihood','Sigma':'Sigma','Phi':'Phi','Delta':'Delta'}
REL={'=':'equals','<':'is less than','>':'is more than','le':'is at most','leq':'is at most','ge':'is at least','geq':'is at least','ne':'is not','neq':'is not','approx':'is about','sim':'follows','propto':'is proportional to','to':'goes to','longrightarrow':'goes to','rightarrow':'goes to','Rightarrow':', so','Longleftrightarrow':', which is the same as','iff':', which is the same as','in':'is in','mid':'given','|':'given','cup':'or','cap':'and','times':'times','cdot':'times','pm':'plus or minus','+':'plus','-':'minus',',':',',';':',',':':':','perp':'is independent of','ll':'is much less than','gg':'is much more than','div':'divided by','/':'divided by','equiv':'is the same as'}
FN={'mathrm','text','operatorname','mathbf','textbf'}
SKIP={'left','right','big','Big','bigl','bigr','!',',',';',' ','quad','qquad','displaystyle','limits','\\','underline'}
FUNC={'P':'the probability of','E':'the average of','F':'F of','f':'f of','g':'g of','h':'h of','S':'S of','I':'I of','G':'G of','M':'M of','ell':'the log-likelihood of','Phi':'Phi of','L':'the likelihood of','Var':'the variance of','Cov':'the covariance of','SE':'the standard error of','sd':'the standard deviation of','SD':'the standard deviation of','N':'normal','Poisson':'Poisson','Beta':'Beta','Binomial':'Binomial','Gamma':'Gamma','logit':'the log-odds of','V':'V of','H':'the entropy of','q':'q of','K':'K of','u':'u of','R':'R of'}
PAGEF={'H':'ml-stats','q':'monte-carlo','R':'','K':'','u':'','S':'time-series','G':'','L':'estimation','M':'limit-theorems'}
W=[]
def par(x):return f'({x})' if re.search(r' (plus|minus|times|divided|equals|over|is|given)\b',' '+x) and not(x[0]=='(' and x[-1]==')' and '(' not in x[1:]) else x
ALL=dict(FUNC)
def toks(t):
    def hold(m):W.append(m[2].replace(r'\%','%').replace('$','').strip());return f' «{len(W)-1}» '
    t=re.sub(r'\\(text|textbf|mathrm)\{([^{}]*)\}',lambda m:m[0] if m[1]=='mathrm' else hold(m),t)
    t=re.sub(r'\b(AIC|BIC|SE|MSE|TPR|FPR|ATT|ATE|ICC|MAP|CI|LR|RR|OR|df|FP|FN|TP|TN|DEFF)\b(?!\})',lambda m:r'\mathrm{SE}' if m[0]=='SE' else hold(('',0,m[0])),t)
    t=re.sub(r'\{([-=+,<>])\}',r'\1',t)
    if 'dW' in t:t=re.sub(r'(?<![A-Za-z\\])d([SWtf])\b',lambda m:hold(('',0,'the change in '+m[1])),t)
    if '\\int' in t:t=re.sub(r'(?:\\,)?\s*(?<![A-Za-z\\])d(\\?[a-z]+)(?![a-z])','',t)
    t=re.sub(r'Y\(([01])\)',lambda m:hold(('',0,'the outcome '+('if treated' if m[1]=='1' else 'if not treated'))),t)
    t=re.sub(r'(?<![A-Za-z\\])p(?=\([^()]*\\(?:mid|theta))',r'\\mathrm{P}',t)
    t=re.sub(r'\\(min|max)\s*(?=[<>]|\\[gl]e)',lambda m:hold(('',0,'the smallest' if m[1]=='min' else 'the largest')),t)
    t=t.replace(r'\lceil',r'\ceilx ').replace(r'\rceil',r'\ceily ')
    t=re.sub(r'\|([^|]+)\|',r' \\absl \1 \\absr ',t) if t.count('|')%2==0 else t
    t=t.replace(r'\lvert',r'\absl ').replace(r'\rvert',r'\absr ')
    t=re.sub(r'\\\\(\[[^\]]*\])?',r' ; ',t);t=t.replace(r'\%','%').replace(r'\$','$').replace('{,}',',').replace(r'\{','{ ').replace(r'\}','}')
    return re.findall(r'«\d+»|\\[A-Za-z]+|\\.|\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d*\.\d+|\d+(?:\.\d+)?|[A-Za-z]|\S',t)
class R:
    def __init__(s,t,neg=()):s.k=toks(t);s.i=0;s.neg=set(neg)
    def peek(s):return s.k[s.i] if s.i<len(s.k) else None
    def nx(s):s.i+=1;return s.k[s.i-1]
    def grp(s):
        if s.peek()=='{':
            s.nx();r=s.seq('}');s.i+=1;return r
        if s.peek() is None:return ''
        k=s.peek()
        if re.fullmatch(r'\d[\d.,]+',k):s.k[s.i:s.i+1]=[k[0],k[1:]]
        if k[0].isdigit():return s.nx()
        n=s.i;q=s.nx();s.i=n
        if q.isalpha():s.nx();return q
        a=s.atom();return a[0] if a else ''
    def raw(s):
        if s.peek()!='{':return s.nx()
        s.nx();d=1;o=[]
        while d and s.peek() is not None:
            c=s.nx();d+=(c=='{')-(c=='}')
            if d:o.append(c)
        return ' '.join(o)
    def rawtext(s):
        r=s.raw();r=re.sub(r'(?<=[A-Za-z\d]) (?=[A-Za-z\d])','',r);return r
    def scripts(s,base,kind,c):
        while s.peek() in('^','_',"'",'!'):
            o=s.nx()
            if o=="'":
                n=1
                while s.peek()=="'":s.nx();n+=1
                if kind!='fn':base+=' prime';continue
                base=('the slope of ' if n==1 else 'the curvature of ')+base;kind='fn'
            elif o=='!':
                if kind=='op':s.i-=1;break
                base+=' factorial'
            elif o=='_':
                j=s.i;w=s.rawtext()
                if re.fullmatch(r'[A-Za-z]{2,}',w):g=w;base+=' '+w;continue
                s.i=j;g=s.grp();g=g.strip('() ');g=par(g);base+=(' '+g if re.fullmatch(r'[\d.]+|[A-Z ]+|[a-z]{3,}.*',g) else ' sub '+g)
            else:
                g=s.grp()
                if g=='2':base+=' squared'
                elif g=='3':base+=' cubed'
                elif g in('*','star'):base+=' star'
                elif g=='top':base+=' transposed'
                elif g=='c':base='not '+base
                elif g=='minus 1' and c in('F','Phi'):base='the inverse of '+base
                elif g=='minus 1' and (c=='Sigma' or 'transposed' in base or c in('A','X')):base+=' inverse'
                else:base+=' to the power '+(g if re.fullmatch(r'minus [\w.]+',g) else par(g))
        return base,kind
    def atom(s):
        """returns (words, kind) kind in num,var,op,fn,paren"""
        t=s.nx()
        if t[0]=='«':
            w=W[int(t[1:-1])];return s.scripts(w,'fn' if s.peek()=='(' and w in FUNC else 'word',w)
        if t.startswith('\\'):
            c=t[1:]
            if c in SKIP:return None
            if c=='ceilx':g=s.seq(('\\ceily',));s.i+=1;return (par(g)+' rounded up','paren')
            if c=='absl':
                g=s.seq(('\\absr',));s.i+=1;return s.scripts('the size of '+par(g),'paren','abs')
            if c in('frac','tfrac','dfrac'):
                a,b=s.grp(),s.grp();r={('1','2'):'one half',('1','3'):'one third'}.get((a,b))
                if not r:r=f'{a} over {b}' if par(a)==a and par(b)==b and len((a+b).split())<6 else f'{par(a)} divided by {par(b)}'
                return s.scripts(r,'paren','frac')
            if c in('binom','tbinom','dbinom'):a,b=s.grp(),s.grp();return s.scripts(f'({a} choose {b})','paren','binom')
            if c=='sqrt':
                if s.peek()=='[':
                    while s.nx()!=']':pass
                g=s.grp();return s.scripts('the square root of '+par(g),'paren','sqrt')
            if c in('bar','overline'):
                x=s.raw();g=R(x).seq();return s.scripts(('not '+g) if x in s.neg else g+' bar','var','bar')
            if c in('hat','widehat'):g=s.grp();return s.scripts(g+' hat','fnhat' if g in('f','S') else 'var','hat')
            if c in('tilde',):return s.scripts(s.grp()+' tilde','var','tilde')
            if c in('underbrace','overbrace'):
                g=s.grp();lab=''
                if s.peek() in('_','^'):s.nx();lab=s.grp()
                return (f'[{lab}: {g}]','paren')
            if c in FN:
                r=s.rawtext();
                if r in FUNC:return s.scripts(r,'fn',r)
                return s.scripts(r.strip(),'word',r)
            if c in('sum','prod','int'):
                lo=hi=''
                while s.peek() in('_','^'):
                    if s.nx()=='_':lo=s.grp()
                    else:hi=s.grp()
                n={'sum':'the sum','prod':'the product','int':'the area'}[c]
                if hi and ' equals ' in lo:v,a=lo.split(' equals ',1);r=f'{n}, for {v} from {a} to {hi}, of'
                elif hi:r=f'{n} from {lo} to {hi} of'
                elif lo:r=f'{n} over {lo} of'
                else:r=n+(' under' if c=='int' else ' of')
                return (r,'pre')
            if c in('ln','log','exp','arcsin','cos','max','min','arg','lim','Pr'):
                w={'arcsin':'the angle whose sine is','cos':'the cosine of','ln':'the natural log of','log':'the log of','exp':'e to the power','max':'the largest of','min':'the smallest of','arg':'the value that gives','lim':'the limit of','Pr':'the probability of'}[c]
                if s.peek()=='_':s.nx();g=s.grp();w=w+' base '+g if c=='log' else re.sub(' of$','',w)+f', over ({g}), of'
                if s.peek()=='^':s.nx();w+=' ('+s.grp()+' power)'
                return (w,'pre')
            if c in REL:return (REL[c],'op')
            if c in GREEK:return s.scripts(GN.get(c,c),'fn' if c in('ell','Phi') else 'var',c)
            if c in('infty',):return ('infinity','num')
            if c in('dots','cdots','ldots'):return ('…','op')
            if c=='partial':return ('d','var')
            if c=='top':return ('top','var')
            if c=='begin':s.raw();return ('one of these:','op')
            if c=='end':s.raw();return None
            if c in('sqrt',):return None
            if c=='%':return ('%','suf')
            return (c,'var')
        if t in '([':
            g=s.seq(')]');s.i+=1;return s.scripts(f'({g})','paren','paren')
        if t=='{':g=s.seq('}');s.i+=1;return s.scripts(g,'paren','grp')
        if t=='&':return (', when','op')
        if t in REL:return (REL[t],'op')
        if re.match(r'[\d.]',t):return s.scripts(t,'num','num')
        if t=='%':return ('%','suf')
        if t in(')',']','}'):return None
        if t.isalpha():return s.scripts(t,'fn' if t in FUNC else 'var',t)
        return s.scripts(t,'suf',t)
    def seq(s,end=''):
        o=[];prev=None
        while s.peek() is not None and not(end and s.peek() in end):
            a=s.atom()
            if not a or not a[0]:continue
            w,k=a
            if k=='fn':
                bare=w
                if s.peek() in('(','[') or(s.peek() in('\\big','\\left','\\bigl','\\!')):
                    while s.peek() and s.peek().startswith('\\'):s.nx()
                    b=re.match(r'[A-Za-z-]+',w)[0];pre=w if w.startswith('the ') else FUNC.get(w)
                    if s.peek() in('(','[') :
                        s.nx();g=s.seq(')]');s.i+=1
                        if w in('N','Beta','Poisson','Binomial'):
                            p=[x.strip() for x in g.split(' , ')]
                            w=f'a normal with mean {p[0]} and variance {p[1]}' if w=='N' and len(p)==2 else f'{w} with {" and ".join(p)}'
                        elif w=='Cov':w='the covariance of '+' and '.join(x.strip() for x in g.split(' , '))
                        elif re.match('E (sub )?[A-Zx]',w):w='the average, over '+w.split()[-1]+', of '+g
                        elif pre:
                            if w=='P':g=re.sub(r'\b([A-Z]) times (?=[A-Z]\b)',r'\1 and ',g)
                            simple=len(g.split())<9 or w in('P','E');w=(pre+' of' if pre is w and not pre.endswith('of') else pre)+(' '+g if simple else f' ({g})')
                        else:w=f'{w} of {g}'
                        # wrap when more follows, to keep the scope clear
                        nx=s.peek();rel=re.search(r' (equals|is|follows)\b',w)
                        w,_=s.scripts('('+w+')' if nx=='^' or (nx is not None and nx not in(')',']','}') and len(w.split())>4 and (rel or nx not in('=','\\approx','\\le','\\ge','<','>'))) else w,'paren','paren');k='paren'
                    else:k='var'
                else:k='var'
            if k=='fnhat':
                if s.peek()=='(':s.nx();g=s.seq(')');s.i+=1;w=f'{w} at {g}'
                k='var'
            if k=='suf':
                if o and w=='%':o[-1]+='%';continue
                o.append(w);prev='suf';continue
            if o and prev in('num','var','paren') and k in('num','var','paren','pre'):
                o.append('times')
            elif o and prev=='op' and w=='minus' and o[-1] in('equals','plus','times','is about','goes to'):pass
            o.append(w);prev=k
        return ' '.join(o)
def say(t,neg=(),page=''):
    for a in PAGEF:
        if PAGEF[a]==page:FUNC.update({a:ALL[a]})
        else:FUNC.pop(a,None)
    W.clear();r=R(t,neg).seq();r=re.sub(r'\s+([,;:])',r'\1',r);r=re.sub(r'\s+',' ',r).strip()
    r=re.sub(r'\bof \(([^()]+)\)$',lambda m:'of '+(m[1] if len(m[1].split())<3 else f'({m[1]})'),r)
    r=r.replace('((','(').replace('))',')') if r.count('((')==1 and r.startswith('((') and r.endswith('))') else r
    return r
def syms(t):
    t=re.sub(r'\\(text|mathrm|operatorname)\{([^{}]*)\}',lambda m:' @'+m[2].strip()+'@ ' if m[2].strip() in('Var','Cov','SE') else ' ',t)
    t=re.sub(r'\\(left|right|big|Big|quad|qquad|begin\{cases\}|end\{cases\})',' ',t)
    out=[]
    for m in re.finditer(r'@(Var|Cov|SE)@|\\(?:hat|bar|tilde)\s*(?:\{[^{}]*\}|\\?[A-Za-z]+)|\\[A-Za-z]+|\d!|[A-Za-z]!|[A-Za-z]',t):
        x=m[0].replace('{','').replace('}','').replace(' ','')
        x=re.sub(r'^\\(hat|bar|tilde)(?=[A-Za-z])',r'\\\1 ',x)
        if x not in out:out.append(x)
    return out
