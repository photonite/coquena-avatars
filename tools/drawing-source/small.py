"""Small-size cut of the origami set (made for roughly 16-48 px).

Same drawings, folded more simply: every flap keeps at most one light and one
dark plane, colours are flat, tiny details go, eyes and thin limbs get bolder,
and only the main overlaps keep a single flat fold shadow.
"""
import shapely, shapely.ops
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity
from engine import parse, transform, fit, polys, pg, path_d, look, hexa, shade, LIGHT, PAPERS

RADIUS   = 91      # fills the badge a little more than the large version
MIN_FLAP = 45      # flaps smaller than this disappear
MIN_DET  = 40      # details smaller than this disappear
MIN_HALF = 4.6     # limbs thinner than this (half width) are thickened
SHADOW   = 5.0     # length of the one flat shadow
CASTERS  = {'head','front','wing','flip'}          # only these flaps cast it
ONE_TONE = 330     # flaps smaller than this are a single plane
ISLAND   = 190     # planes smaller than this melt into their neighbour
HEAD     = 1.16    # heads are enlarged by this much, pivoting at the neck
HEADSET  = {'head','earfold','ear','ears','farear','face','muzzle','mouth','jaw','brow','bill','beak','crest','horn','horns','farhorn',
            'antler','farantler','antlers','tuft','eyes','eye','tusk','tooth','trunk','upper','lower','teethU','teethL'}

# Hand trims for busy animals.
#   drop: flaps to leave out   nodet: flaps that lose their details
#   thin: flaps kept thin   flat: single-plane flaps   head/eye: own scale   marks: replacement details
TWEAKS = {
 'lagarto-overo': dict(exact=True, head=1, eye=1, keep=('eye',), thin=('eye',)),
 'escalandrun': dict(exact=True, head=1, thin=('teeth',), keep=('teeth',)),
 'caraya-rojo': dict(exact=True, head=1.05, eye=1, keep=('eyes',)),
 'falso-vampiro-orejon': dict(exact=True, head=1.05, eye=1.1, thin=('feet',)),
 'tuco-tuco': dict(exact=True, head=1.05, eye=1.2, keep=('tooth',), thin=('claws','foot')),
 'ocelote': dict(exact=True, head=1.1, eye=1, thin=('whiskers',), drop=('whiskers',)),
 'guacamayo-rojo': dict(exact=True, head=1.14, eye=1, thin=('feet','lower'), keep=('eye',)),
 'guacamayo-verde': dict(exact=True, head=1.1, eye=1, thin=('feet','lower'), keep=('eye',)),
 'loro-vinoso': dict(exact=True, head=1.1, eye=1.2, thin=('feet','shoulder')),
 'cardenal-amarillo': dict(exact=True, head=1.12, eye=1.2, thin=('feet','bill'), keep=('eye',)),
 'pajaro-campana': dict(exact=True, head=1.12, eye=1.2, thin=('feet','bill','lower')),
 'tortuga-laud': dict(exact=True, eye=1),
 'tortuga-verde': dict(exact=True, head=1.08, eye=1, thin=('flippers',)),
 'iguana-de-cobre': dict(exact=True, head=1, eye=1, keep=('eye',), thin=('eye',)),
 'geco-marcado': dict(exact=True, head=1.12, eye=1, thin=('legs','tail'), keep=('eyes',)),
 'rana-de-fitz-roy': dict(exact=True, head=1.1, eye=1, keep=('eye',)),
 'zorro-vinagre': dict(exact=True, head=1.08, eye=1.1),
 'cuica-de-agua': dict(exact=True, head=1.06, eye=1.2, thin=('foot','whiskers')),
 'mirikina': dict(exact=True, head=1.04, eye=1, thin=('hands','stripes'), keep=('eyes',)),
 'cai-negro': dict(exact=True, head=1.06, eye=1.1),
 'yetapa-de-collar': dict(exact=True, head=1.1, eye=1.1, thin=('feet','stem'), keep=('throat','bill')),
 'pinguino-penacho-amarillo': dict(exact=True, eye=1, keep=('eyes','brow','crest')),
 'zorro-gris':  dict(exact=True, eye=1.25),
 'pacu':        dict(drop=('scales',)),
 'tatu-carreta': dict(exact=True),
 'vizcacha':    dict(exact=True),
 'tapir':       dict(exact=True, head=1.04, thin=('foot','mane','legs','belly')),
 'tucan':       dict(exact=True, head=1, eye=1, thin=('ridge','band','feet')),
 'tortuga':     dict(exact=True, thin=('claws','lid','shell'), head=1),
 'yaguarete': dict(exact=True, head=1.12, thin=('eyes',), drop=('whiskers',)),
 'puma':        dict(exact=True, head=1.12, thin=('eyes',), drop=('whiskers','jaw')),
 'gato-montes': dict(exact=True, drop=('whiskers',)),
 'aguara-guazu': dict(head=1.08),
 'carpincho':   dict(exact=True, head=1.08, eye=1),
 'aguila-harpia': dict(eye=1.1, drop=('claws',)),
 'llama':       dict(exact=True),
 'mara':        dict(exact=True),
 'yaguarundi':  dict(exact=True, drop=('whiskers',)),
 'nacurutu':    dict(exact=True, eye=1),
 'guanaco':     dict(exact=True),
 'vicuna':      dict(exact=True),
 'pecari':      dict(drop=('bristle','farear')),
 'condor':      dict(head=1.2, nodet=('tail','panel','panelR')),
 'nandu':       dict(flat=('plumes',)),
 'yacare':      dict(exact=True, head=1.1, thin=('teethU','teethL')),
 'ballena-franca': dict(nodet=('baleen',), drop=('farfin',)),
 'escuerzo':    dict(marks={'head':'~ 100,66 84,60 88,80 100,92 : 4.4\n~ 100,66 116,60 112,80 100,92 : 5.4\n'}),
 'dorado':      dict(nodet=('body',), drop=('teeth',)),
 'zorrino':     dict(flat=('tail','rear','front','farfront','farhind')),
 'tero':        dict(flat=('chest',)),
 'cardenal':    dict(nodet=('wing',)),
 'caraya':      dict(flat=('legL','legR','armL','armR','ears')),
 'lechuza':     dict(nodet=('body',)),
 'pichiciego':  dict(drop=('farclaws',), flat=('fur','plate')),
 'pinguino':    dict(drop=('feet',)),
 'maca-tobiano':dict(drop=('waterback',)),
 'pudu':        dict(drop=('farhorn',)),
 'hornero':     dict(flat=('branch',)),
 'elefante-marino': dict(drop=('fold2',)),
 'chinchilla':  dict(exact=True, drop=('whiskers',)),
 'chinchillon': dict(drop=('whiskers',)),
 'gato-andino': dict(exact=True, head=1.08, drop=('whiskers',)),
 'aguara-pope': dict(drop=('whiskers',)),
 'surubi':      dict(eye=1.15),
 'delfin-franciscana': dict(keep=('eye',)),
 'tonina-overa':dict(keep=('eye',)),
}

def kind(t): return t[0] if t[0] in 'wk' else 'p'
def value(t): return 0. if t=='k' else float(t.lstrip('w') or 0)
def name(k, v): return 'k' if k=='k' else ('w' if k=='w' else '')+f'{v:.2f}'

def melt(g, into):
    """Move the small islands of g into its neighbour plane."""
    keep = [q for q in polys(g) if q.area>=ISLAND]; gone = [q for q in polys(g) if q.area<ISLAND]
    return unary_union(keep), unary_union([into]+gone)

def planes(facets, single=False):
    """Reduce a flap to at most two tones per material: [(tone, geometry)]."""
    out = []
    for k in 'pwk':
        fs = [(value(t),pg(p)) for p,t in facets if kind(t)==k]
        if not fs: continue
        area = lambda L: sum(g.area for _,g in L)
        mean = lambda L: sum(v*g.area for v,g in L)/area(L)
        geom = lambda L: unary_union([g.buffer(.06,join_style=2) for _,g in L])
        vs = sorted({v for v,_ in fs}); gap = 1.0 if k=='p' else 1.2
        if single or k=='k' or vs[-1]-vs[0] < gap: out.append((name(k,mean(fs)),geom(fs))); continue
        cut = max(((a+b)/2 for a,b in zip(vs,vs[1:])), key=lambda c: (lambda lo,hi:
              area(lo)*area(hi)*(mean(hi)-mean(lo))**2)([f for f in fs if f[0]<c],[f for f in fs if f[0]>c]))
        lo,hi = [f for f in fs if f[0]<cut],[f for f in fs if f[0]>cut]
        A,B = melt(geom(lo),geom(hi)); B,A = melt(B,A)
        if A.is_empty or B.is_empty: out.append((name(k,mean(fs)),geom(fs))); continue
        a,b = mean(lo),mean(hi); need = 1.7 if k=='p' else 1.3        # keep the fold readable
        if b-a<need: a,b = a-(need-b+a)/2, b+(need-b+a)/2
        if a<0: a,b = 0,b-a
        top = 6 if k=='p' else 3
        if b>top: a,b = max(0,a-(b-top)),top
        out += [(name(k,a),A),(name(k,b),B)]
    return out

def exact(facets):
    """Hand-drawn faces already have the right folds: keep their tones as drawn."""
    order = list(dict.fromkeys(t for _,t in facets))
    return [(t,unary_union([pg(p).buffer(.06,join_style=2) for p,u in facets if u==t])) for t in order]

def grow(g, f):
    c = g.centroid; return affinity.scale(g,f,f,origin=c)

def enlarge(flaps, f):
    """Scale the head and everything attached to it, pivoting where it meets the neck."""
    if f==1: return
    head = next((x for x in flaps if x['name'] in ('head','upper')),None)
    if not head: return
    c = unary_union([pg(p) for p,_ in head['facets']]).centroid
    rest = unary_union([pg(p) for x in flaps if x['name'] not in HEADSET for p,_ in x['facets']])
    b = shapely.ops.nearest_points(rest.centroid,unary_union([pg(p) for p,_ in head['facets']]))[1]
    o = ((c.x+b.x)/2,(c.y+b.y)/2)
    s = lambda p: (o[0]+(p[0]-o[0])*f, o[1]+(p[1]-o[1])*f)
    for x in flaps:
        if x['name'] in HEADSET:
            for k in ('facets','details'): x[k] = [([s(p) for p in q],t) for q,t in x[k]]
            if 'hinge' in x['opts']: h,d = x['opts']['hinge']; x['opts']['hinge'] = (s(h),d)

def render_small(key, paper, src, ground=None, flip=False, rot=0, label=None):
    tw = TWEAKS.get(key,{}); flaps = parse(src)
    flaps = [f for f in flaps if f['name'] not in tw.get('drop',())]
    for f in flaps:
        if f['name'] in tw.get('nodet',()): f['details'] = []
        if f['name'] in tw.get('marks',{}): f['details'] = parse('@x\n'+tw['marks'][f['name']])[0]['details']
    enlarge(flaps, tw.get('head',HEAD))
    return paint(key, transform(flaps,flip=flip,rot=rot), paper, tw, label or key)

def paint(key, flaps, paper, tw, label, radius=RADIUS):
    """Flat-colour drawing of a flap stack, scaled to the badge."""
    bg,ring,R,colour = look(key,paper)
    flaps,_ = fit(flaps, None, radius)
    flat = lambda *a: hexa(colour(*a)[0])
    looks = [look(key,p)[3] for p in (*PAPERS,'original')]
    role = lambda *a: [hexa(c(*a)[0]) for c in looks]        # its colour in every paper
    dark = hexa(shade(R[6],-.05)); out = []; under = Polygon()
    for fl in flaps:
        S = unary_union([pg(p).buffer(.06,join_style=2) for p,_ in fl['facets']])
        if S.area < MIN_FLAP and fl['name'] not in tw.get('keep',()): continue
        half = shapely.maximum_inscribed_circle(max(polys(S),key=lambda g:g.area)).length
        b = 0 if fl['name'] in tw.get('thin',()) else max(0,(MIN_HALF-half)*.75)
        P = exact(fl['facets']) if tw.get('exact') else planes(fl['facets'], S.area<ONE_TONE or fl['name'] in tw.get('flat',()))
        if b>.2:                                    # thicken thin limbs
            B = S.buffer(b,join_style=2,mitre_limit=2.2); rim = B.difference(S)
            P = [(t,unary_union([g,rim.intersection(g.buffer(b*1.3,join_style=2))])) for t,g in P]; S = B
        S = S.simplify(1.2)
        if fl['name'] in CASTERS and not under.is_empty and float(fl['opts'].get('sh',3))>0:
            cast = affinity.translate(S,LIGHT[0]*SHADOW,LIGHT[1]*SHADOW)
            if 'hinge' in fl['opts']:
                h,d = fl['opts']['hinge']; cast = affinity.rotate(S,d*.9,origin=h)
            d = path_d(cast.difference(S).intersection(under).simplify(.4))
            if d: out.append(f'<path fill="{dark}" fill-opacity=".28" d="{d}"/>')
        # each plane tucks slightly under the next one, so no seams at any size
        for i,(t,g) in enumerate(P):
            g = g.simplify(1.2)
            if i<len(P)-1: g = g.buffer(.5,join_style=2).intersection(S)
            out.append((role(fl['name'],t),flat(fl['name'],t),path_d(g)))
        if fl['details']:
            eye = fl['name'] in ('head','eyes','face','upper'); inner = fl['name'] in ('ear','ears','farear')
            dets = [(t,pg(p)) for p,t in fl['details']]
            for j,(t,g) in enumerate(dets):
                if not tw.get('exact') and g.area < (150 if inner else 13 if eye and t=='k' else MIN_DET): continue
                if tw.get('exact'): pass
                elif eye and t=='k' and g.area<110: g = grow(g,tw.get('eye',1.4))
                elif eye and kind(t)=='w' and g.area<130 and any(q=='k' and g.contains(h.centroid) for q,h in dets): g = grow(g,1.4)
                elif g.area<90: g = grow(g,1.18)
                out.append((role(fl['name'],t,True),flat(fl['name'],t,True),path_d(g.intersection(S))))
        under = unary_union([under,S])
    body, last = '', None                           # merge neighbours that match in every paper
    for o in out:
        if isinstance(o,str): body += o; last=None; continue
        same,c,d = o
        if not d: continue
        if same==last: body = body[:-3]+d+'"/>'
        else: body += f'<path fill="{c}" d="{d}"/>'; last=same
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" role="img" aria-label="{label}">'
            f'<circle cx="100" cy="100" r="96.5" fill="{bg}" stroke="{ring}" stroke-width="5"/>{body}</svg>\n')
