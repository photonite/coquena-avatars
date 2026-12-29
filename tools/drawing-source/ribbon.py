"""Folded strips for snakes and long tails, written in the flap language of engine.py."""
import math

def ribbon(name, spine, widths, base=2, bands=(), steps=3, opts='', light=1, cap=True):
    """A flap that follows a smooth line through `spine`, folded along its middle.
    widths  half width at each spine point        base   middle tone; the lit side is lighter
    bands   (from, to, tone[, reach]) along the strip, 0..1; reach 1 covers the full width
    light   -1 when the animal is drawn with flip=True"""
    P = [spine[0], *spine, spine[-1]]; C, W = [], []
    for i in range(len(spine)-1):
        a,b,c,d = P[i:i+4]
        for k in range(steps):
            t = k/steps
            C.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in (0,1)))
            W.append(widths[i]+(widths[i+1]-widths[i])*t)
    C.append(spine[-1]); W.append(widths[-1]); m = len(C)-1
    def normal(i):
        (x0,y0),(x1,y1) = C[max(0,i-1)],C[min(m,i+1)]; l = math.dist((x0,y0),(x1,y1)) or 1
        return ((y1-y0)/l, -(x1-x0)/l)
    N = [normal(i) for i in range(m+1)]
    def at(t, side):                                   # point at t along the strip, side -1..1
        x = min(max(t,0),1)*m; i = min(int(x),m-1); f = x-i
        mid = lambda A,j: A[i][j]+(A[i+1][j]-A[i][j])*f
        w = W[i]+(W[i+1]-W[i])*f
        return f'{mid(C,0)+mid(N,0)*w*side:.1f},{mid(C,1)+mid(N,1)*w*side:.1f}'
    out = [f'@{name} {opts}'.strip()]
    for i in range(m):
        for s in (1,-1):
            nx,ny = N[i][0]+N[i+1][0], N[i][1]+N[i+1][1]
            tone = min(6,max(0, base+s*.75*(nx*.55*light+ny*.835)))
            out.append(f'{at(i/m,s)} {at((i+1)/m,s)} {at((i+1)/m,0)} {at(i/m,0)} : {tone:.1f}')
    for t0,t1,tone,*r in bands:
        r = 1.15*(r[0] if r else 1); q = (t0+t1)/2
        out.append(f'~ {at(t0,r)} {at(q,r)} {at(t1,r)} {at(t1,-r)} {at(q,-r)} {at(t0,-r)} : {tone}')
    return '\n'.join(out)+'\n'
