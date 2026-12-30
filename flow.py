"""Draws a flow diagram as SVG. Boxes are sized to their text; the x, y in the source only give the arrangement."""
import html,re
from PIL import ImageFont
import glob
def _f(bold):
    c=[p for p in glob.glob('/usr/share/fonts/**/LiberationSans-%s.ttf'%('Bold' if bold else 'Regular'),recursive=True)]
    return ImageFont.truetype(c[0],100) if c else None
F={1:_f(1),0:_f(0)}
def tw(s,size,bold=0):                                  # width in px; Inter is a little wider than Liberation Sans
    return (F[bold].getlength(s)/100*size*1.07) if F[bold] else len(s)*size*.56
esc=lambda s:html.escape(s,quote=False)
def cluster(v,tol):
    g=[]
    for x in sorted(set(v)):
        if g and x-g[-1][-1]<=tol:g[-1].append(x)
        else:g.append([x])
    return {x:i for i,c in enumerate(g) for x in c},len(g)
def flow(body,cap,page,n,warn):
    N={};E=[]
    for l in body.strip().splitlines():
        l=l.strip()
        if l[:2]=='n ':
            a,t,s,d=(l[2:].split('|')+['','',''])[:4];i,c,x,y,w,h=a.split();x,y,w,h=map(int,(x,y,w,h))
            t=t.strip();s=[q.strip() for q in s.split(';') if q.strip()]
            N[i]=dict(c=c,t=t,s=s,d=d.strip(),cx=x+w/2,cy=y+h/2,ox=(x,x+w),oy=(y,y+h),w=max([tw(t,13,1)]+[tw(q,11.2) for q in s])+34,h=(24 if s else 32)+(16.5*len(s)+9 if s else 2))
        elif l:
            k,a,b,*lab=l.split(' ',3);E.append((k,a,b,lab[0] if lab else ''))
    V=list(N.values())
    lab_gap=max([tw(e[3],11)+30 for e in E if e[3]]+[0])
    # columns: same width inside a column, gap from the labels that cross it
    free=any(o is not v and abs(o['cy']-v['cy'])>20 and v['ox'][0]<o['cx']-25<o['cx']+25<v['ox'][1]+60 and abs(o['cx']-v['cx'])>25 and v['ox'][1]>o['ox'][0]+15 and v['ox'][0]<o['ox'][1]-15 for o in V for v in V)
    if not free:
        col,k=cluster([v['cx'] for v in V],14);W=[max(v['w'] for v in V if col[v['cx']]==i) for i in range(k)];x=1
        for i in range(k):
            g=40 if sum(W)+40*(k-1)<=706 or not E else 24
            for kk,a,b,l in E:
                if l and {col[N[a]['cx']],col[N[b]['cx']]}=={i,i+1}:g=max(g,tw(l,11)+44)
            if not E:g=16
            for v in V:
                if col[v['cx']]==i:v['X']=x+W[i]/2;v['w']=W[i]
            x+=W[i]+g
    else:
        s=max([((a['w']+b['w'])/2+(max(lab_gap,26)))/abs(a['cx']-b['cx']) for a in V for b in V if a['cx']<b['cx'] and min(a['oy'][1],b['oy'][1])>max(a['oy'][0],b['oy'][0])]+[.5])
        for v in V:v['X']=v['cx']*s
    vert=[l for k,a,b,l in E if abs(N[a]['X']-N[b]['X'])<30]
    vg=30 if vert or free else 12
    s=max([((a['h']+b['h'])/2+vg)/(b['cy']-a['cy']) for a in V for b in V if b['cy']-a['cy']>8 and abs(a['X']-b['X'])<(a['w']+b['w'])/2]+[.3])
    for v in V:v['Y']=v['cy']*s
    mx=min(v['X']-v['w']/2 for v in V)-2;my=min(v['Y']-v['h']/2 for v in V)-2
    for v in V:v['X']-=mx;v['Y']-=my
    W=max(v['X']+v['w']/2 for v in V)+2;H=max(v['Y']+v['h']/2 for v in V)+2
    m=f'mk{re.sub("[^a-z]","",page)}{n}'
    o=[f'<svg viewBox="0 0 {W:.0f} {H:.0f}" style="width:{W:.0f}px" role="img" aria-label="{html.escape(cap)}"><defs><marker id="{m}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M1 1L7 4L1 7" class="ah"/></marker></defs>'];L=[]
    for k,a,b,l in E:
        A,B=N[a],N[b];lo=max(A['X']-A['w']/2,B['X']-B['w']/2);hi=min(A['X']+A['w']/2,B['X']+B['w']/2)
        if hi-lo>10:
            dn=B['Y']>A['Y'];X=(lo+hi)/2;y1=A['Y']+(A['h']/2+2)*(1 if dn else -1);y2=B['Y']-(B['h']/2+3)*(1 if dn else -1);p=f'M{X:.1f} {y1:.1f}V{y2:.1f}';lx,ly=X,(y1+y2)/2
        else:
            r=B['X']>A['X'];x1=A['X']+(A['w']/2+2)*(1 if r else -1);x2=B['X']-(B['w']/2+3)*(1 if r else -1);mid=(x1+x2)/2;lx,ly=mid,(A['Y']+B['Y'])/2
            p=f'M{x1:.1f} {A["Y"]:.1f}'+(f'H{x2:.1f}' if abs(A['Y']-B['Y'])<1 else f'C{mid:.1f} {A["Y"]:.1f} {mid:.1f} {B["Y"]:.1f} {x2:.1f} {B["Y"]:.1f}')
        o.append(f'<path class="ed{" dash" if k=="d" else ""}" d="{p}" marker-end="url(#{m})"/>')
        vt=hi-lo>10
        if l:L.append(f'<text class="el" x="{lx+(8 if vt else 0):.1f}" y="{ly+(2 if vt else 3.5):.1f}" text-anchor="{"start" if vt else "middle"}">{esc(l)}</text>')
    o+=L
    for v in V:
        ty=v['Y']-(16.5*len(v['s']))/2+4.5
        o.append(f'<g class="nd n-{v["c"]}" data-t="{html.escape(v["t"])}" data-d="{html.escape(v["d"])}"><rect x="{v["X"]-v["w"]/2:.1f}" y="{v["Y"]-v["h"]/2:.1f}" width="{v["w"]:.1f}" height="{v["h"]:.1f}" rx="9"/><text class="nt" x="{v["X"]:.1f}" y="{ty:.1f}" text-anchor="middle">{esc(v["t"])}</text>'+''.join(f'<text class="ns" x="{v["X"]:.1f}" y="{ty+16.5*(j+1):.1f}" text-anchor="middle">{esc(q)}</text>' for j,q in enumerate(v['s']))+'</g>')
    return f'<figure class="ix flow"><div class="fs">'+''.join(o)+f'</svg></div><figcaption>{esc(cap)}</figcaption></figure>'
