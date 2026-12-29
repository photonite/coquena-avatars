"""Rebuild every avatar:  pip install shapely && python3 build.py

  ../svg/<animal>.svg                   default paper (40 files)
  ../svg/papers/<animal>-<paper>.svg    every animal in every paper (320 files)
  ../svg-small/...                      same names, simplified for about 16-48 px
  ../svg-face/...                       same names, faces (front-on where it reads)
  ../preview.html, ../preview-small.html, ../preview-face.html
"""
from pathlib import Path
from engine import render, PAPERS
from small import render_small
from faces import render_face
import animals_a, animals_b, animals_c, animals_d

ANIMALS = {**animals_a.A, **animals_b.A, **animals_c.A, **animals_d.A}
LABELS = {'yaguarete':'Yaguareté','gato-montes':'Gato montés','zorro-gris':'Zorro gris','aguara-guazu':'Aguará guazú',
 'vicuna':'Vicuña','pudu':'Pudú','coati':'Coatí','caraya':'Carayá','pinguino':'Pingüino','lobo-marino':'Lobo marino',
 'pecari':'Pecarí','oso-hormiguero':'Oso hormiguero','condor':'Cóndor','nandu':'Ñandú','tucan':'Tucán','yacare':'Yacaré',
 'ballena-franca':'Ballena franca','maca-tobiano':'Macá tobiano','elefante-marino':'Elefante marino',
 'ciervo-de-los-pantanos':'Ciervo de los pantanos'}

def avatar(name, paper=None, draw=render):
    default, opts, src = ANIMALS[name]
    return draw(name, paper or default, src, label=LABELS.get(name, name.capitalize()), **opts)

if __name__ == '__main__':
    out = Path(__file__).resolve().parent.parent
    for d, draw in (('svg',render),('svg-small',render_small),('svg-face',render_face)):
        (out/d/'papers').mkdir(parents=True, exist_ok=True)
        for k in ANIMALS:
            (out/f'{d}/{k}.svg').write_text(avatar(k, draw=draw))
            for p in PAPERS: (out/f'{d}/papers/{k}-{p}.svg').write_text(avatar(k, p, draw))
    P = list(PAPERS); img = lambda f: f'<img src="svg/{f}.svg" alt="">'
    big = ''.join(f'<figure>{img(k)}<figcaption>{k}</figcaption></figure>' for k in ANIMALS)
    small = ''.join(img(f'papers/{k}-{P[(i+1)%8]}') for i,k in enumerate(ANIMALS))
    papers = ''.join(img(f'papers/{k}-{p}') for k in ('zorro-gris','tucan') for p in P)
    (out/'preview.html').write_text(f'''<!doctype html><meta charset="utf-8"><title>Origami avatars</title>
<style>body{{margin:0;background:#fffdf4;font:14px Helvetica,Arial,sans-serif;color:#262420}}
.g{{display:grid;grid-template-columns:repeat(8,1fr);gap:18px 12px;padding:24px}}
figure{{margin:0;text-align:center}}figure img{{width:100%;display:block}}figcaption{{margin-top:6px}}
.r{{display:flex;flex-wrap:wrap;gap:10px;padding:14px 24px}}.r img{{width:28px;height:28px}}.p img{{width:74px;height:74px}}
.y{{background:#fdf0a0}}.k{{background:#1f1d1a}}</style>
<div class="g">{big}</div><div class="r y">{small}</div><div class="r k">{small}</div><div class="r p k">{papers}</div>
''')
    pic = lambda f, d: f'<img src="{d}/{f}.svg" alt="">'
    big = ''.join(f'<figure>{pic(k,"svg-small")}<figcaption>{k}</figcaption></figure>' for k in ANIMALS)
    row = lambda z, d, bg: (f'<div class="r {bg}" style="--z:{z}px"><b>{z}px<br>{"small" if "-" in d else "full"}</b><div>'
                            + ''.join(pic(f'papers/{k}-{P[(i+1)%8]}',d) for i,k in enumerate(ANIMALS)) + '</div></div>')
    rows = ''.join(row(z,d,'y') for z in (20,28,40) for d in ('svg-small','svg')) + row(28,'svg-small','k')
    (out/'preview-small.html').write_text(f'''<!doctype html><meta charset="utf-8"><title>Origami avatars, small sizes</title>
<style>body{{margin:0;background:#fffdf4;font:14px Helvetica,Arial,sans-serif;color:#262420}}
.g{{display:grid;grid-template-columns:repeat(8,1fr);gap:18px 12px;padding:24px}}
figure{{margin:0;text-align:center}}figure img{{width:100%;display:block}}figcaption{{margin-top:6px}}
.r{{display:flex;gap:16px;padding:10px 24px;align-items:center}}.r b{{width:44px;font-size:12px;line-height:1.3}}
.r div{{display:flex;flex-wrap:wrap;gap:6px}}.r img{{width:var(--z);height:var(--z)}}
.y{{background:#fdf0a0}}.k{{background:#1f1d1a;color:#fffdf4}}</style>
<div class="g">{big}</div>{rows}
''')

    big = ''.join(f'<figure>{pic(k,"svg-face")}<figcaption>{k}</figcaption></figure>' for k in ANIMALS)
    tag = {'svg-face':'face','svg-small':'small'}
    row = lambda z, d, bg: (f'<div class="r {bg}" style="--z:{z}px"><b>{z}px<br>{tag[d]}</b><div>'
                            + ''.join(pic(k,d) for k in ANIMALS) + '</div></div>')
    rows = ''.join(row(z,d,'y') for z in (20,28,40) for d in ('svg-face','svg-small')) + row(28,'svg-face','k')
    small = (out/'preview-small.html').read_text()
    (out/'preview-face.html').write_text(small[:small.index('<div class="g">')].replace('small sizes','faces')
                                         + f'<div class="g">{big}</div>{rows}\n')
