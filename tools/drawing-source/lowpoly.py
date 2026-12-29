"""Low-poly renderer: same drawings as the origami set, different material.

The paper flaps are fused into ONE triangle mesh. Every flap is inflated into a
rounded volume, and each triangle gets a single flat colour from the angle its
surface makes with the light. No gradients, no layers, no ids - just triangles.
"""
import math, random, zlib
import numpy as np, shapely
from scipy.spatial import Delaunay, cKDTree
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
from engine import parse, transform, fit, polys, pg, ramp, lab, hexa, mix, n, PAPERS, WHITE, INK

SUN = np.array([-.50,-.66,.56]); SUN = SUN/np.linalg.norm(SUN)   # towards the light
BULGE = .055      # how far straight paper edges swell into rounded contours
CREASE = 1.5      # tone jump that is a real colour break and must stay sharp
SNAP = 1.3        # vertices closer than this are welded

def kind(t): return 'k' if t=='k' else 'w' if t[0]=='w' else 'p'
def value(t): return 0. if t=='k' else float(t[1:] or 0) if t[0]=='w' else float(t)

def swell(facets, floor):
    """Round the outline: push the middle of each outer edge outwards."""
    S = unary_union([pg(p).buffer(.02,join_style=2) for p,_ in facets]); rim = S.boundary
    out = []
    for p,t in facets:
        q = []
        for a,b in zip(p, p[1:]+p[:1]):
            q.append(a); L = math.dist(a,b)
            if L < 9: continue
            mx,my = (a[0]+b[0])/2,(a[1]+b[1])/2
            if rim.distance(Point(mx,my)) > .1 or (floor and min(a[1],b[1])>floor-4): continue
            nx,ny = (b[1]-a[1])/L, -(b[0]-a[0])/L
            if S.contains(Point(mx+nx*.6,my+ny*.6)): nx,ny = -nx,-ny
            k = min(L*BULGE,3.2); q.append((mx+nx*k,my+ny*k))
        out.append((q,t))
    return out

def regions(flaps, floor):
    """Visible colour regions, front to back, plus the full shape of every flap."""
    shapes, regs, cover = [], [], Polygon()
    for i in range(len(flaps)-1,-1,-1):
        fl = flaps[i]; fc = swell(fl['facets'], floor)
        S = unary_union([pg(p).buffer(.05,join_style=2) for p,_ in fc])
        layers = [(pg(p),t) for p,t in fc]
        dets = [(pg(p).intersection(S),t) for p,t in fl['details']]
        dets = [(g,t) for g,t in dets if g.area>1]
        # cluster facets that belong to the same colour area
        par = list(range(len(layers)))
        def root(a):
            while par[a]!=a: a=par[a]
            return a
        for a in range(len(layers)):
            for b in range(a):
                (ga,ta),(gb,tb) = layers[a],layers[b]
                if kind(ta)==kind(tb) and abs(value(ta)-value(tb))<CREASE \
                   and ga.buffer(.1).intersection(gb.buffer(.1)).length>4: par[root(a)]=root(b)
        groups = {}
        for a,l in enumerate(layers): groups.setdefault(root(a),[]).append(l)
        todo = [([l],unary_union([l[0]]),True) for l in reversed(dets)] + \
               [(g,unary_union([x.buffer(.06,join_style=2) for x,_ in g]),False) for g in groups.values()]
        used = cover
        for members,g,det in todo:
            v = g.difference(used); used = unary_union([used,g])
            v = unary_union([q for q in polys(v) if q.area>1.2])
            if not v.is_empty: regs.append(dict(flap=i,geom=v,members=members,kind='m' if det and kind(members[0][1])=='p' and value(members[0][1])>=5 else kind(members[0][1])))
        shapes.append((i,S)); cover = unary_union([cover,S.buffer(.03)])
    return regs, dict(shapes), cover

def weld(regs):
    """Region outlines -> clean planar graph: near-coincident borders become one."""
    lines = unary_union([r['geom'].simplify(.15).boundary for r in regs])
    for _ in range(4):
        raw = [c for l in getattr(lines,'geoms',[lines]) for c in l.coords]
        pts = []
        # corners of the drawing win over incidental crossings
        for p in raw:
            if all(math.dist(p,q)>=SNAP for q in pts): pts.append(p)
        T = cKDTree(pts); edges = set()
        for l in getattr(lines,'geoms',[lines]):
            v = T.query(np.array(l.coords))[1]
            for a,b in zip(v,v[1:]):
                if a==b: continue
                A,B = np.array(pts[a]),np.array(pts[b]); L = np.linalg.norm(B-A); on = []
                for k in T.query_ball_point((A+B)/2, L/2+SNAP):
                    if k in (a,b): continue
                    u = float((np.array(pts[k])-A)@(B-A)/L**2)
                    if 0<u<1 and np.linalg.norm(A+u*(B-A)-pts[k])<SNAP*.8: on.append((u,k))
                chain = [a]+[k for _,k in sorted(on)]+[b]
                edges |= {(min(x,y),max(x,y)) for x,y in zip(chain,chain[1:])}
        noded = unary_union([LineString([pts[a],pts[b]]) for a,b in edges])
        done = len(getattr(noded,'geoms',[noded]))==len(edges); lines = noded
        if done: break
    return [tuple(p) for p in pts], {(int(a),int(b)) for a,b in edges}

def mesh(regs, shapes, rnd):
    pts, edges = weld(regs)
    size = {i:min(18,max(8.5,.37*math.sqrt(S.area))) for i,S in shapes.items()}
    tree = shapely.STRtree([r['geom'] for r in regs])
    split = set()                                   # break up long borders
    for u,v in sorted(edges):
        a,b = pts[u],pts[v]; L=math.dist(a,b); m=Point((a[0]+b[0])/2,(a[1]+b[1])/2)
        near = tree.query(m.buffer(1),predicate='intersects')
        h = min([size[regs[k]['flap']] for k in near] or [12])*1.3
        k = max(1,round(L/h)); last=u
        for q in range(1,k):
            t=(q+rnd.uniform(-.12,.12))/k; pts.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
            split.add((last,len(pts)-1)); last=len(pts)-1
        split.add((last,v))
    edges = split
    # interior points: the drawing's own form points first, then an even scatter
    inner = []
    for r in regs:
        h = size[r['flap']]; rim = r['geom'].boundary
        cand = [p for g,_ in r['members'] for q in polys(g) for p in q.exterior.coords]
        x0,y0,x1,y1 = r['geom'].bounds; y=y0; row=0
        while y<=y1:
            x = x0+(row%2)*h/2
            while x<=x1: cand.append((x+rnd.uniform(-.27,.27)*h,y+rnd.uniform(-.27,.27)*h)); x+=h
            y += h*.87; row += 1
        for c in cand:
            if not r['geom'].contains(Point(c)) or rim.distance(Point(c))<.42*h: continue
            if all(math.dist(c,q)>.72*h for q in inner): inner.append(c)
    pts += inner
    for _ in range(6):
        D = Delaunay(np.array(pts)); have=set()
        for t in D.simplices:
            for a,b in ((0,1),(1,2),(0,2)): have.add((min(t[a],t[b]),max(t[a],t[b])))
        miss = [e for e in edges if (min(e),max(e)) not in have and math.dist(pts[e[0]],pts[e[1]])>3]
        if not miss: break
        for u,v in miss:
            pts.append(((pts[u][0]+pts[v][0])/2,(pts[u][1]+pts[v][1])/2)); edges.discard((u,v))
            edges |= {(u,len(pts)-1),(len(pts)-1,v)}
    P = np.array(pts); D = Delaunay(P); tris=[]
    C = P[D.simplices].mean(axis=1)
    for t,c in zip(D.simplices,C):
        hit = [k for k in tree.query(Point(c),predicate='intersects')]
        if hit: tris.append((t,c,min(hit)))
    return P, tris

def inflate(P, S):
    """Height of a puffed-up copy of S at every point."""
    q = shapely.points(P); d = shapely.distance(q, S.boundary); d[~shapely.intersects(S.buffer(.3),q)] = 0
    R = max(shapely.maximum_inscribed_circle(max(polys(S),key=lambda g:g.area)).length, 3)
    u = np.clip(d/R,0,1); return R*.95*np.sqrt(1-(1-u)**2)

def build(name, src, ground=None, flip=False, rot=0):
    """Mesh one animal. Returns paper-independent (triangle, kind, tone) + ground."""
    rnd = random.Random(zlib.crc32(name.encode()))
    if flip and ground: ground = (200-ground[0],)+tuple(ground[1:])
    flaps, ground = fit(transform(parse(src),flip=flip,rot=rot), ground)
    regs, shapes, whole = regions(flaps, ground and ground[1])
    P, tris = mesh(regs, shapes, rnd)
    Zall = inflate(P, whole.buffer(.5)); Z = {i:inflate(P,S)+.55*Zall for i,S in shapes.items()}
    front = {i:unary_union([s for j,s in shapes.items() if j>i] or [Polygon()]) for i in shapes}
    out = []
    for t,c,k in tris:
        r = regs[k]; i = r['flap']; p = P[t]; z = Z[i][t]
        a,b = np.append(p[1]-p[0],z[1]-z[0]), np.append(p[2]-p[0],z[2]-z[0])
        nrm = np.cross(a,b); nrm = nrm if nrm[2]>0 else -nrm; l = np.linalg.norm(nrm)
        if l<1e-6: continue
        light = float(nrm@SUN/l) - SUN[2]
        # the drawing's own tones, averaged over the triangle
        w = v = 0
        for s in [c]+[c*.4+q*.6 for q in p]:
            g = min(r['members'],key=lambda m:m[0].distance(Point(s))); v += value(g[1]); w += 1
        base = v/w
        f = front[i]; occ = 0 if f.is_empty else max(0,1-f.distance(Point(c))/9)
        g = 2.7 if light>0 else 3.3
        out.append((p, r['kind'], base, -light*g + occ*.7 + rnd.uniform(-.28,.28)))
    return out, ground

def colour(kd, base, d, R):
    if kd=='k':
        return mix(lab(INK),lab('#4b4741'),min(1,max(0,.32-d*.28)))
    if kd=='m': return mix(R[5],mix(R[6],lab(INK),.35),min(1,max(0,.62+d*.22)))
    if kd=='w':
        x = min(3.1,max(0,base*.7+.3+d*.6)); W=[lab(h) for h in WHITE]; i=min(int(x),3); return mix(W[i],W[i+1],x-i)
    b = base*.70+.70
    x = b + (d if d<0 else d*min(1,max(.34,(6.3-b)/4.2)))       # keep form in dark areas
    if x<0: return mix(R[0],lab('#fffdf4'),min(.55,-x*.34))
    x=min(6,x); i=min(int(x),5); return mix(R[i],R[i+1],x-i)

def paint(name, paper, model, label=None):
    tris, ground = model; R = ramp(paper); bg,ring = PAPERS[paper][:2]
    by = {}
    for p,kd,base,d in tris:
        c = hexa(colour(kd,base,round(d*7)/7,R)); q = [(round(x,1),round(y,1)) for x,y in p]
        by.setdefault(c,[]).append('M%s %sL%s %sL%s %sZ'%tuple(n(v) for xy in q for v in xy))
    b = f'<circle cx="100" cy="100" r="96.5" fill="{bg}" stroke="{ring}" stroke-width="5"/>'
    if ground:
        x,y,r = ground; b += f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(r)}" ry="4.5" fill="{ring}"/>'
    body = ''.join(f'<path fill="{c}" stroke="{c}" d="{"".join(d)}"/>' for c,d in by.items())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" role="img" aria-label="{label or name}">'
            f'{b}<g stroke-width=".5" stroke-linejoin="round">{body}</g></svg>\n')
