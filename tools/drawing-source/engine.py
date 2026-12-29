"""Tiny paper-folding renderer.

An animal is a stack of FLAPS drawn back-to-front. A flap is a set of flat
FACETS that share creases. Every flap is one layer of paper, so it
  * casts a contact shadow on whatever layer lies beneath it,
  * gets a hairline highlight on the edges that face the light,
  * has each facet shaded by a soft gradient running away from the light.

DSL (one animal = one string)
  p a 10,20 b 30,40      name some points
  @flap [opts]           start a flap.  opts: sh=<px>  hinge=<pt>,<deg>  edge=0
  a b c d : 2            facet, tone 0 (light) .. 6 (deep). w0..w4 = white
                         reverse side of the paper, k = ink-dark fold
  ~ a b c : k            detail laid on the flap, clipped to it (eye, stripe)
"""
import math
import shapely
from shapely.geometry import Polygon, MultiPolygon, LineString, GeometryCollection
from shapely.ops import unary_union
from shapely import affinity
from original import BACK, COMMON, NATURAL

LIGHT = (0.55, 0.835)          # direction the light travels (from upper-left)
SHADOW = 3.2                   # default contact-shadow length

PAPERS = {  #        bg        ring      light     mid       dark
 'red':    ('#fcdcdc','#e2c5c5','#f58b8e','#e5484d','#b8322f'),
 'orange': ('#fde5cc','#e3cdb7','#fbb77a','#f39236','#c96e1e'),
 'yellow': ('#fdf2c4','#e3d8b0','#fde27a','#f6c636','#cf9c12'),
 'green':  ('#e0f2da','#c9d8c3','#a6dc9e','#6cbf63','#3f8f3a'),
 'cyan':   ('#d8f1fa','#c2d7df','#82d6f2','#3fb3e0','#1f86b3'),
 'blue':   ('#dfeafb','#c8d1e0','#a3c6f0','#6a9fe3','#3d6fbd'),
 'purple': ('#ebe4f9','#d3ccde','#c6b4ec','#9a7fdc','#6c4fb3'),
 'gray':   ('#eceef1','#d4d5d7','#c8ccd2','#8f969f','#5d646d'),
}
WHITE = ['#fffdf4', '#f6f1e4', '#e6e0d1', '#cfc7b4', '#b3aa95']
INK = '#262420'

# ---------- colour (OKLab) ----------
def _lin(c): return c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4
def _gam(c):
    c = min(1, max(0, c)); return 12.92*c if c <= .0031308 else 1.055*c**(1/2.4)-.055
def lab(h):
    r,g,b = (_lin(int(h[i:i+2],16)/255) for i in (1,3,5))
    l = (.4122214708*r+.5363325363*g+.0514459929*b)**(1/3)
    m = (.2119034982*r+.6806995451*g+.1073969566*b)**(1/3)
    s = (.0883024619*r+.2817188376*g+.6299787005*b)**(1/3)
    return (.2104542553*l+.793617785*m-.0040720468*s,
            1.9779984951*l-2.428592205*m+.4505937099*s,
            .0259040371*l+.7827717662*m-.808675766*s)
def hexa(L):
    l=(L[0]+.3963377774*L[1]+.2158037573*L[2])**3
    m=(L[0]-.1055613458*L[1]-.0638541728*L[2])**3
    s=(L[0]-.0894841775*L[1]-1.291485548*L[2])**3
    rgb=(4.0767416621*l-3.3077115913*m+.2309699292*s,
         -1.2684380046*l+2.6097574011*m-.3413193965*s,
         -.0041960863*l-.7034186147*m+1.707614701*s)
    return '#%02x%02x%02x' % tuple(round(_gam(c)*255) for c in rgb)
def mix(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
def ramp(paper):
    _,_,lt,md,dk = PAPERS[paper]
    lt,md,dk = lab(lt),lab(md),lab(dk)
    deep = (dk[0]*.70, dk[1]*.78, dk[2]*.78)
    return [lt, mix(lt,md,.55), md, mix(md,dk,.5), dk, mix(dk,deep,.5), deep]
def shade(c,d): return (min(1,max(0,c[0]+d)), c[1], c[2])

def natural(h):
    """A ramp around one natural colour. Dark colours get smaller steps, so they stay dark."""
    L,a,b = lab(h); up,down = .05+.09*L, .02+.17*L
    lt,md,dk = (min(.96,L+up),a*.8,b*.8),(L,a,b),(L-down,a*.9,b*.9)
    deep = (dk[0]*.70,dk[1]*.78,dk[2]*.78)
    return [lt, mix(lt,md,.55), md, mix(md,dk,.5), dk, mix(dk,deep,.5), deep]

def look(name, paper):
    """(background, ring, body ramp, colour of a tone on a flap) of an animal on a paper."""
    if paper != 'original':
        R = ramp(paper); return (*PAPERS[paper][:2], R, lambda part,t,detail=False: tone(t,R))
    back,body,parts = NATURAL[name]; parts = {**COMMON,**parts}; R = natural(body)
    def colour(part, t, detail=False):
        if t[0] in 'wk':
            h = parts.get(f'{part}:{t[0]}')
            if not h: return tone(t,R)
            return tone(str(1+float(t[1:] or 0)*.8) if t[0]=='w' else '3',natural(h))
        h = detail and parts.get(part+'~') or parts.get(part)
        return tone(t, natural(h) if h else R)
    return (*BACK[back], R, colour)

def tone(t, R):
    if t == 'k': return lab(INK), .035
    if t[0] == 'w':
        x = float(t[1:] or 0); i=min(int(x),3)
        return mix(lab(WHITE[i]),lab(WHITE[i+1]),x-i), .012
    x = float(t); i = min(int(x),5)
    return mix(R[i],R[i+1],x-i), .028

# ---------- parsing ----------
def parse(src):
    pts, flaps = {}, []
    def P(tok):
        if ',' in tok: x,y = tok.split(','); return (float(x),float(y))
        return pts[tok]
    for ln in src.strip().splitlines():
        ln = ln.split('#')[0].strip()
        if not ln: continue
        if ln.startswith('p '):
            t = ln.split()[1:]
            for n,c in zip(t[::2],t[1::2]): pts[n] = P(c)
        elif ln.startswith('@'):
            opts = dict(o.split('=') for o in ln.split()[1:])
            if 'hinge' in opts:
                h,d = opts['hinge'].rsplit(';',1); opts['hinge']=(P(h),float(d))
            flaps.append({'opts':opts,'facets':[],'details':[], 'name':ln.split()[0][1:]})
        else:
            det = ln.startswith('~'); body,t = ln.lstrip('~ ').rsplit(':',1)
            poly = [P(k) for k in body.split()]
            flaps[-1]['details' if det else 'facets'].append((poly,t.strip()))
    return flaps

def transform(flaps, flip=False, rot=0):
    c,s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def f(p):
        x,y = p[0]-100, p[1]-100
        x,y = x*c-y*s, x*s+y*c
        return (100-x if flip else 100+x, 100+y)
    for fl in flaps:
        fl['facets']=[([f(p) for p in poly],t) for poly,t in fl['facets']]
        fl['details']=[([f(p) for p in poly],t) for poly,t in fl['details']]
        if 'hinge' in fl['opts']:
            h,d = fl['opts']['hinge']; fl['opts']['hinge']=(f(h), -d if flip else d)
    return flaps

# ---------- drawing ----------
def n(v):
    s = ('%.1f' % v); return s[:-2] if s.endswith('.0') else s
def ring_d(r): 
    c = list(r)[:-1]
    return 'M'+'L'.join(f'{n(x)} {n(y)}' for x,y in c)+'Z'
def polys(g):
    if g.is_empty: return []
    if isinstance(g,Polygon): return [g]
    return [q for h in getattr(g,'geoms',[]) for q in polys(h)]
def path_d(g):
    return ''.join(ring_d(q.exterior.coords)+''.join(ring_d(i.coords) for i in q.interiors)
                   for q in polys(g) if q.area>.35)
def pg(poly):
    g = Polygon(poly); return g if g.is_valid else g.buffer(0)

def grad_axis(poly):
    """Axis normal to the facet's longest edge, pointing away from the light."""
    m = max(range(len(poly)), key=lambda i: math.dist(poly[i],poly[(i+1)%len(poly)]))
    a,b = poly[m],poly[(m+1)%len(poly)]
    L = math.dist(a,b) or 1; nx,ny = (b[1]-a[1])/L, -(b[0]-a[0])/L
    if nx*LIGHT[0]+ny*LIGHT[1] < 0: nx,ny = -nx,-ny
    nx,ny = nx*.7+LIGHT[0]*.3, ny*.7+LIGHT[1]*.3
    l = math.hypot(nx,ny); nx,ny = nx/l,ny/l
    pr = [p[0]*nx+p[1]*ny for p in poly]; lo,hi = min(pr),max(pr)
    cx = sum(p[0] for p in poly)/len(poly); cy = sum(p[1] for p in poly)/len(poly)
    c = cx*nx+cy*ny
    return cx+nx*(lo-c),cy+ny*(lo-c),cx+nx*(hi-c),cy+ny*(hi-c)

FIT = 89                       # radius the figure may reach inside the badge

def fit(flaps, ground, radius=FIT):
    """Centre the figure in the badge and scale it to a common size."""
    U = unary_union([pg(p) for fl in flaps for p,_ in fl['facets']])
    c = shapely.minimum_bounding_circle(U).centroid; x0,y0,x1,y1 = U.bounds
    # halfway between "largest possible" and "optically centred"
    cx = c.x*.5+(x0+x1)/2*.5; cy = c.y*.4+(y0+y1)/2*.6
    s = radius/max(math.dist((cx,cy),p) for q in polys(U) for p in q.exterior.coords)
    f = lambda p: (100+(p[0]-cx)*s, 100+(p[1]-cy)*s)
    for fl in flaps:
        for k in ('facets','details'): fl[k]=[([f(p) for p in poly],t) for poly,t in fl[k]]
        if 'hinge' in fl['opts']: h,d=fl['opts']['hinge']; fl['opts']['hinge']=(f(h),d)
    if ground: gx,gy,gr = ground; ground = (*f((gx,gy)), gr*s)
    return flaps, ground

def render(name, paper, src, ground=None, flip=False, rot=0, label=None):
    bg,ring,R,colour = look(name,paper)
    if flip and ground: ground = (200-ground[0],)+tuple(ground[1:])
    flaps, ground = fit(transform(parse(src), flip=flip, rot=rot), ground)
    defs, out, under = [], [], Polygon()
    pid = f'{name}-{paper}-'
    shcol = hexa(shade(R[6],-.10))
    def facet(part, poly, t, geom=None):
        c,k = colour(part,t,geom is not None); i = len(defs)
        x1,y1,x2,y2 = grad_axis(poly)
        defs.append(f'<linearGradient id="{pid}{i}" gradientUnits="userSpaceOnUse" x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}">'
                    f'<stop stop-color="{hexa(shade(c,k))}"/><stop offset="1" stop-color="{hexa(shade(c,-k))}"/></linearGradient>')
        d = path_d(geom) if geom is not None else ring_d(list(poly)+[poly[0]])
        if d: out.append(f'<path fill="url(#{pid}{i})" d="{d}"/>')
    for fl in flaps:
        o = fl['opts']
        S = unary_union([pg(p).buffer(.05,join_style=2) for p,_ in fl['facets']])
        sh = float(o.get('sh',SHADOW))
        if not under.is_empty and sh>0:
            # contact shadow: two crisp steps, wedge-shaped when the flap is hinged
            for k,al in ((1,.20),(.45,.22)):
                cast = affinity.translate(S, LIGHT[0]*sh*k*1.1, LIGHT[1]*sh*k*1.1)
                if 'hinge' in o:
                    h,deg = o['hinge']
                    cast = affinity.rotate(S, deg*k, origin=h)
                d = path_d(cast.difference(S.buffer(-.4)).intersection(under).simplify(.08))
                if d: out.append(f'<path fill="{shcol}" fill-opacity="{al}" d="{d}"/>')
        # underlay closes anti-aliasing seams between facets
        avg = colour(fl['name'],fl['facets'][0][1])[0]
        out.append(f'<path fill="{hexa(shade(avg,-.03))}" d="{path_d(S.simplify(.06))}"/>')
        for p,t in fl['facets']: facet(fl['name'],p,t)
        for p,t in fl['details']: facet(fl['name'],p,t,pg(p).intersection(S))
        # paper thickness: light hairline on edges facing the light
        if o.get('edge','1')!='0':
            for q in polys(S.simplify(.1)):
                c = list(q.exterior.coords); ccw = q.exterior.is_ccw
                segs=[]
                for a,b in zip(c,c[1:]):
                    L=math.dist(a,b)
                    if L<3: continue
                    nx,ny=(b[1]-a[1])/L,-(b[0]-a[0])/L
                    if not ccw: nx,ny=-nx,-ny
                    if nx*LIGHT[0]+ny*LIGHT[1] < -.25:
                        q_=.35
                        segs.append(f'M{n(a[0]-nx*q_)} {n(a[1]-ny*q_)}L{n(b[0]-nx*q_)} {n(b[1]-ny*q_)}')
                if segs: out.append(f'<path fill="none" stroke="#fff" stroke-opacity=".38" stroke-width=".7" d="{"".join(segs)}"/>')
        under = unary_union([under,S])
    b = f'<circle cx="100" cy="100" r="96.5" fill="{bg}" stroke="{ring}" stroke-width="5"/>'
    if ground:
        gx,gy,gr = ground
        b += f'<ellipse cx="{n(gx)}" cy="{n(gy)}" rx="{n(gr)}" ry="4.5" fill="{ring}"/>'
    title = label or name
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" role="img" aria-label="{title}">'
            f'<defs>{"".join(defs)}</defs>{b}{"".join(out)}</svg>\n')
