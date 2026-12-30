"""Rebuild every avatar:  pip install shapely && python3 build.py

  ../svg/<animal>.svg                   default paper (107 files)
  ../svg/colors/<animal>.json           its colour values in every paper and in its natural colours, in the order the SVG uses them
  ../svg-small/...                      same names, simplified for about 16-48 px
  ../svg-face/...                       same names, faces (front-on where it reads)
  ../preview.html, ../preview-small.html, ../preview-face.html
"""
import re
from pathlib import Path
from urllib.parse import quote
from engine import render, PAPERS
from small import render_small
from faces import render_face
import animals_a, animals_b, animals_c, animals_d, animals_e, animals_f, animals_g, animals_h, animals_i

ANIMALS = {**animals_a.A, **animals_b.A, **animals_c.A, **animals_d.A, **animals_e.A, **animals_f.A, **animals_g.A, **animals_h.A, **animals_i.A}
LABELS = {'yaguarete':'Yaguareté','gato-montes':'Gato montés','zorro-gris':'Zorro gris','aguara-guazu':'Aguará guazú',
 'vicuna':'Vicuña','pudu':'Pudú','coati':'Coatí','caraya':'Carayá','pinguino':'Pingüino','lobo-marino':'Lobo marino',
 'pecari':'Pecarí','oso-hormiguero':'Oso hormiguero','condor':'Cóndor','nandu':'Ñandú','tucan':'Tucán','yacare':'Yacaré',
 'ballena-franca':'Ballena franca','maca-tobiano':'Macá tobiano','elefante-marino':'Elefante marino',
 'ciervo-de-los-pantanos':'Ciervo de los pantanos','loro-barranquero':'Loro barranquero',
 'lobito-de-rio':'Lobito de río','tonina-overa':'Tonina overa',
 'chaja':'Chajá','lagarto-overo':'Lagarto overo','gaviota-cocinera':'Gaviota cocinera','nacurutu':'Ñacurutú',
 'tatu-carreta':'Tatú carreta','venado-de-las-pampas':'Venado de las pampas','surubi':'Surubí',
 'boa-curiyu':'Boa curiyú','aguila-harpia':'Águila harpía','gato-andino':'Gato andino','foca-de-weddell':'Foca de Weddell',
 'espatula-rosada':'Espátula rosada','huron-menor':'Hurón menor','yarara-grande':'Yarará grande','oso-melero':'Oso melero',
 'chinchillon':'Chinchillón','carpintero-gigante':'Carpintero gigante','pacu':'Pacú','surucua-comun':'Surucuá común',
 'bailarin-azul':'Bailarín azul','aguara-pope':'Aguará popé','yaguarundi':'Yaguarundí',
 'martin-pescador-grande':'Martín pescador grande','ostrero-austral':'Ostrero austral','rana-mono-chaquena':'Rana mono chaqueña',
 'pecho-colorado':'Pecho colorado','falsa-coral':'Falsa coral','nutria-gigante':'Nutria gigante',
 'delfin-franciscana':'Delfín franciscana','oso-de-anteojos':'Oso de anteojos',
 'escalandrun':'Escalandrún',
 'caraya-rojo':'Carayá rojo',
 'falso-vampiro-orejon':'Falso vampiro orejón',
 'tuco-tuco':'Tuco-tuco',
 'ocelote':'Ocelote',
 'guacamayo-rojo':'Guacamayo rojo',
 'guacamayo-verde':'Guacamayo verde',
 'loro-vinoso':'Loro vinoso',
 'cardenal-amarillo':'Cardenal amarillo',
 'pajaro-campana':'Pájaro campana',
 'tortuga-laud':'Tortuga laúd',
 'tortuga-verde':'Tortuga verde',
 'iguana-de-cobre':'Iguana de cobre',
 'geco-marcado':'Geco marcado',
 'rana-de-fitz-roy':'Rana de Fitz Roy',
 'zorro-vinagre':'Zorro vinagre',
 'cuica-de-agua':'Cuica de agua',
 'mirikina':'Mirikiná',
 'cai-negro':'Mono caí negro',
 'yetapa-de-collar':'Yetapá de collar',
 'pinguino-penacho-amarillo':'Pingüino penacho amarillo'}

def avatar(name, paper=None, draw=render):
    default, opts, src = ANIMALS[name]
    return draw(name, paper or default, src, label=LABELS.get(name, name.capitalize()), **opts)

def colors(name, draw):
    """The drawing's colour values in every paper, as JSON. The shapes must not depend on the paper."""
    svgs = {p: avatar(name, p, draw).replace(f'{name}-{p}-', '') for p in (*PAPERS,'original')}
    assert len({re.sub('#[0-9a-f]{6}', '', s) for s in svgs.values()}) == 1, f'{name}: shapes differ between papers'
    return '{\n' + ',\n'.join(f'"{p}": "{" ".join(re.findall("#[0-9a-f]{6}", s))}"' for p, s in svgs.items()) + '\n}\n'

if __name__ == '__main__':
    out = Path(__file__).resolve().parent.parent
    for d, draw in (('svg',render),('svg-small',render_small),('svg-face',render_face)):
        (out/d/'colors').mkdir(parents=True, exist_ok=True)
        for k in ANIMALS:
            (out/f'{d}/{k}.svg').write_text(avatar(k, draw=draw))
            (out/f'{d}/colors/{k}.json').write_text(colors(k, draw))
    P = list(PAPERS); img = lambda f: f'<img src="svg/{f}.svg" alt="">'
    big = ''.join(f'<figure>{img(k)}<figcaption>{k}</figcaption></figure>' for k in ANIMALS)
    paint = lambda k, p, draw=render: f'<img src="data:image/svg+xml,{quote(avatar(k, p, draw))}" alt="">'
    small = ''.join(paint(k, P[(i+1)%8]) for i,k in enumerate(ANIMALS))
    papers = ''.join(paint(k, p) for k in ('zorro-gris','tucan') for p in P)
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
                            + ''.join(paint(k, P[(i+1)%8], render_small if '-' in d else render) for i,k in enumerate(ANIMALS)) + '</div></div>')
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
