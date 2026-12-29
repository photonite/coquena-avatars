"""Face cut: just the face, front-on wherever the animal reads from the front.

render_face() draws the head large in the flat style of small.py.

FRONT   symmetrical faces, drawn as a left half and mirrored about x=100.
        "a b c : 1 | 3"  left facet in tone 1, its mirror image in tone 3
        "a b c : 2"      a facet on the centre line, not mirrored
        a' is the mirror image of point a
HEADS   heads reused from the full drawings: already front-on, or clearer in profile
The rest (WHOLE) are not recognisable from the face and keep their body.
"""
from engine import parse, transform
from small import paint, render_small, HEADSET

WHOLE = ('armadillo','pichiciego','ballena-franca','orca','hornero','dorado','oso-hormiguero','zorrino')

FRONT = {
'puma': '''
@ears
58,66 48,32 72,26 94,48 : 1.8 | 3.6
~ 62,54 57,38 70,34 80,45 : 5 | 6
@head
p t 100,40 b 66,48 l 46,84 ck 52,118 j 74,136 n 86,92
t b l n : 0.5 | 2.2
t n 100,104 n' : 1.3
l ck j 72,110 n : 1.5 | 3.2
n 72,110 74,134 86,122 100,104 : 4.8 | 5.8
100,104 86,122 74,134 84,156 100,162 : w0 | w1.8
~ 86,100 114,100 100,117 : k
~ 60,84 81,92 79,100 63,95 : k | k
''',
'zorro-gris': '''
@ears
50,92 40,20 94,60 : 1.8 | 3.6
~ 57,76 51,42 80,62 : w0.6 | w2.4
@head
p t 100,58 a 74,56 b 48,86 c 26,122 d 60,142 n 80,106
t a b n : 0.4 | 2.2
t n 94,164 106,164 n' : 1.3
b c d 94,164 n : w0 | w1.8
~ 88,154 112,154 106,172 94,172 : k
~ 60,92 82,102 77,110 62,102 : k | k
''',
'aguara-guazu': '''
@tuft
76,64 86,26 95,42 100,18 105,42 114,26 124,64 : k
@ears
58,88 36,12 88,58 : 1.8 | 3.6
~ 62,72 48,34 77,60 : w0.6 | w2.4
@throat
62,118 100,150 100,194 76,168 : w0.4 | w2
@head
p t 100,56 a 76,58 b 56,90 c 62,122 d 84,150 n 84,108
t a b n : 0.4 | 2.2
t n 100,132 n' : 1.3
b c d n : 1.7 | 3.4
@muzzle
100,122 84,130 88,166 100,180 : 5.4 | 6
~ 90,160 110,160 105,176 95,176 : k
@eyes
62,94 82,103 77,111 64,104 : k | k
''',
'guanaco': '''
@neck
78,112 62,190 100,198 : 0.8 | 2.4
82,130 78,194 100,198 : w0.4 | w2
@ears
74,66 58,18 74,10 94,50 : 1.6 | 3.2
~ 77,54 67,24 74,20 86,46 : w1 | w2.6
@head
p t 100,42 a 78,50 b 68,84 c 78,122 d 82,146 n 88,96
t a b n : 3 | 4.4
t n 100,122 n' : 3.7
b c 100,122 n : 4 | 5.2
c d 100,162 100,122 : 5 | 5.8
~ 88,130 97,138 90,142 : k | k
~ 71,80 87,87 85,96 73,92 : k | k
''',
'vicuna': '''
@neck
80,110 72,160 100,170 : 2 | 3.6
@bib
80,122 58,152 74,164 72,182 88,180 100,198 100,130 : w0 | w1.8
@ears
74,66 54,20 72,12 94,50 : 1.6 | 3.2
~ 77,55 63,26 72,22 86,46 : w0.8 | w2.4
@head
p t 100,42 a 78,50 b 66,84 c 80,122 n 87,96
t a b n : 0.3 | 1.8
t n 100,110 n' : 1
b c 100,110 n : 1.6 | 3
100,108 82,118 86,138 100,146 : w0 | w1.8
~ 90,116 110,116 100,128 : k
~ 68,80 87,87 85,99 71,94 : k | k
''',
'llama': '''
@neck
74,108 52,142 60,156 50,186 72,184 82,196 100,186 : 1.2 | 2.8
@ears
78,64 56,50 46,14 62,18 78,36 90,52 : 1.6 | 3.4
~ 77,56 62,46 54,22 62,26 74,40 : w1 | w2.6
@head
p t 100,46 a 74,56 b 64,90 c 76,126 n 86,98
t a b n : 0.3 | 1.8
t n 100,114 n' : 1
b c 100,114 n : 1.6 | 3
100,110 78,120 82,144 100,154 : w0 | w1.8
~ 89,120 111,120 100,133 : k
~ 67,86 86,92 84,102 69,98 : k | k
@tuft
66,62 72,36 84,42 100,20 100,74 84,62 76,74 : w0 | w1.8
''',
'huemul': '''
@antlers
86,62 95,62 91,36 80,40 : 3.6 | 5
80,40 88,37 58,12 : 4.2 | 5.4
84,39 91,36 98,4 : 4.8 | 6
@ears
80,66 48,46 24,58 44,78 78,84 : 1.6 | 3.2
~ 74,69 49,54 36,60 48,72 74,78 : w0.6 | w2.4
@head
p t 100,54 a 80,60 b 68,90 c 82,128 n 88,100
t a b n : 0.4 | 2
t n 100,130 n' : 4.6
b c 100,130 n : 1.5 | 3.2
100,126 82,128 85,148 100,162 : w0 | w1.8
~ 87,129 113,129 100,145 : k
~ 70,86 88,95 85,104 72,98 : k | k
''',
'pudu': '''
@ears
78,72 46,60 28,36 50,24 74,38 90,56 : 1.6 | 3.2
~ 74,64 50,54 40,38 52,33 70,44 : w0.6 | w2.4
@horns
86,60 87,26 98,58 : 5 | 6
@head
p t 100,52 a 78,58 b 60,90 c 74,126 n 84,102
t a b n : 0.4 | 2
t n 100,124 n' : 1.2
b c 100,124 n : 1.6 | 3.2
100,120 76,124 84,146 100,154 : w0 | w1.8
~ 84,119 116,119 108,134 92,134 : k
~ 62,86 84,92 82,106 66,101 : k | k
''',
'vizcacha': '''
@ears
74,76 56,18 70,6 86,18 96,64 : 1.6 | 3.2
~ 77,68 65,24 71,17 79,25 88,62 : w0.8 | w2.4
@head
p t 100,58 a 72,68 b 52,98 c 56,130 d 78,152 e 100,156 n 90,106
t a b n : 0.4 | 2
t n 100,116 n' : 1.2
b 50,108 n : w0 | w1.6
50,108 51,118 n : k | k
51,118 53,127 n : w0 | w1.6
53,127 57,137 n : k | k
57,137 d e 100,116 n : 1.6 | 3.2
~ 91,136 100,132 100,151 92,149 : w0 | w1.8
~ 88,107 112,107 100,122 : k
~ 64,82 80,85 82,95 68,95 : k | k
''',
'mara': '''
@ears
76,74 48,14 64,4 86,22 97,62 : 1.6 | 3.2
~ 78,65 57,19 64,13 79,28 89,60 : w0.8 | w2.4
@head
p t 100,58 a 78,66 b 62,96 c 70,132 d 84,156 e 100,162 n 86,106
t a b n : 0.4 | 2
t n 100,134 n' : 1.2
b c n : 1.8 | 3.4
n c d e 100,134 : w0 | w1.8
~ 87,130 113,130 108,142 100,148 92,142 : k
~ 64,92 84,97 82,108 67,104 : k | k
''',
'chinchilla': '''
@ears
78,84 46,88 22,66 20,38 42,16 70,20 88,50 : 1.6 | 3.4
~ 74,75 49,78 32,61 31,42 46,27 66,30 79,53 : w0.8 | w2.4
@head
p t 100,58 a 74,64 b 50,96 c 54,132 d 76,154 e 100,160 n 86,104
t a b n : 0.3 | 1.8
t n 100,124 n' : 1
b c 84,122 n : 1.6 | 3
c d e 100,124 n 84,122 : w0 | w1.8
~ 91,121 109,121 100,132 : k
~ 60,98 74,88 86,101 73,113 : k | k
''',
'coati': '''
@ears
72,66 48,54 48,32 66,26 88,50 : 2 | 3.6
~ 70,58 56,50 57,39 66,35 79,49 : w0.8 | w2.4
@jaw
58,98 92,166 100,130 : w0.2 | w2
@head
p t 100,48 a 74,54 b 50,90 c 78,114 n 86,86
t a b 72,80 n : 0.5 | 2.2
b c 90,108 n 72,80 : w0 | w1.6
t n 90,108 100,112 : 1.2 | 2.6
~ 66,86 82,91 79,102 68,97 : k | k
@snout
100,76 88,98 91,168 100,176 : 3.4 | 5
~ 88,160 112,160 106,178 94,178 : k
''',
'lobo-marino': '''
@mane
60,92 34,142 48,190 100,198 100,110 : 3 | 4.6
60,92 48,190 82,150 : 2.2 | 3.8
@ears
66,78 46,92 64,104 : 4.8 | 5.8
@head
p t 100,34 a 74,42 b 58,76 c 66,112 d 86,132 n 86,90
t a b n : 0.3 | 1.8
t n 100,104 n' : 1
b c d 100,120 n : 1.6 | 3.2
~ 64,76 82,80 81,91 67,88 : k | k
@muzzle
100,96 82,102 70,122 82,142 100,136 : 0 | 1.4
100,136 86,140 100,152 : 5 | 5.8
~ 87,98 113,98 107,110 100,114 93,110 : k
@whiskers
80,116 42,112 80,120 : 5.6 | 6
80,124 44,132 82,128 : 5.6 | 6
''',
'pecari': '''
@bristle
70,66 66,30 80,42 86,18 94,36 100,12 100,70 : 5.2 | 6
@collar
52,100 40,130 60,162 100,176 100,100 : w0 | w1.8
@ears
72,72 40,40 86,50 : 1.8 | 3.4
~ 68,62 51,47 76,54 : 5 | 6
@head
p t 100,48 a 76,54 b 50,92 c 56,130 d 76,152 n 82,98
t a b n : 0.4 | 2
t n 100,120 n' : 1.2
b c d 100,152 100,120 n : 1.8 | 3.4
~ 57,90 80,99 77,108 60,100 : k | k
@tusk
78,156 60,126 84,140 : w0 | w1.4
@snout
100,112 78,118 68,138 78,160 100,166 : 0.2 | 1.6
100,112 78,118 68,138 82,126 100,122 : 3.4 | 4.6
~ 80,133 93,133 92,150 82,149 : k | k
''',
'cardenal': '''
@body
62,96 36,146 52,186 100,198 : 3.8 | 5
@chest
70,96 54,146 66,184 100,198 : w0 | w1.8
@crest
100,0 74,62 100,60 : 0.6 | 2.4
@head
p a 76,56 b 58,86 c 68,116 d 100,156 n 84,86
100,48 a b n : 1 | 2.8
100,48 n n' : 1.8
b c d 100,100 n : 1.8 | 3.6
~ 64,80 82,86 80,96 67,93 : k | k
@beak
100,80 84,90 100,100 : w0 | w1.2
84,90 100,100 100,120 : w2.4 | w3.2
''',
'condor': '''
@ruff
70,104 36,120 46,136 32,152 56,158 56,178 78,174 88,192 100,182 : w0 | w1.8
@head
p t 100,48 a 80,54 b 64,82 c 74,116 d 100,134 n 86,84
t a b n : 0.4 | 2
t n n' : 1.2
b c d n : 1.7 | 3.4
~ 68,78 84,84 82,93 70,89 : k | k
@crest
100,14 86,22 82,50 90,68 100,74 : 4.2 | 5.4
@beak
100,82 86,90 90,114 100,136 : w0.2 | w2
~ 91,112 109,112 100,138 : k
''',
'nandu': '''
@neck
100,96 86,96 82,150 60,196 100,198 : 1 | 2.8
@tufts
78,50 66,34 82,38 82,18 94,32 100,14 100,56 : 3.8 | 5
@head
p t 100,38 a 78,44 b 58,68 c 72,98 n 86,72
t a b n : 0.4 | 2
t n n' : 1.2
b c 100,106 n : 1.7 | 3.4
@eyes
60,62 80,60 84,77 68,84 : w0 | w1.4
67,66 79,65 80,76 71,78 : k | k
@beak
100,70 87,84 80,106 88,122 100,126 : 3.6 | 5
~ 90,88 97,90 94,99 : k | k
~ 80,106 100,111 100,115 82,110 : 6
''',
}

# keep: flaps taken from the full drawing   back/front: folds added around them
HEADS = {
'carpincho':  dict(keep={'farear','head','ear'}),
'tapir':      dict(keep={'farear','head','ear'}),
'yaguarete':  dict(keep={'ears','head'}),
'gato-montes':dict(keep={'ears','head'}),
'caraya':     dict(keep={'ears','head','face','muzzle'}),
'lechuza':    dict(keep={'head','face','beak'}),
'escuerzo':   dict(keep={'jaw','mouth','horns','head','eyes'}),
'ciervo-de-los-pantanos': dict(keep={'antlers','ears','head'}),
'tucan':      dict(keep={'head','lower','bill','bib'}),
'pinguino':   dict(keep={'head'}, back='''
@body
86,58 100,70 74,124 56,124 64,90 : 2.6
100,70 118,58 138,92 144,124 124,124 : 5
@belly
100,70 80,86 74,124 100,128 : w0
100,70 120,86 126,124 100,128 : w2
~ 80,84 100,100 120,84 123,96 100,114 77,96 : k
'''),
'yacare':     dict(keep={'lower','teethL','mouth','teethU','upper'}),
'flamenco':   dict(keep={'neck','head','bill'}),
'tero':       dict(keep={'neck','chest','head','bill'}, back='''
@crest
74,32 82,38 116,18 : 5.6
80,36 84,42 112,32 : 6
'''),
'maca-tobiano': dict(keep={'crest','head','bill'}, back='''
@neck
60,66 76,64 80,122 58,112 66,90 : w0
76,64 90,62 98,98 80,122 : 5.6
'''),
'elefante-marino': dict(keep={'jaw','mouth','tooth','head','trunk'}, back='''
@neck
76,60 108,44 134,82 122,126 84,140 60,112 : 2
108,44 134,82 122,126 96,92 : 3.4
'''),
}

def mirror(src):
    """Expand a half-drawn face into the normal flap language."""
    pts, out = {}, []
    P = lambda k: tuple(map(float,k.split(','))) if ',' in k else pts[k]
    for ln in src.strip().splitlines():
        if ln.startswith('p '):
            t = ln.split()[1:]
            for a,c in zip(t[::2],t[1::2]):
                x,y = P(c); pts[a] = (x,y); pts[a+"'"] = (200-x,y)
        elif ln.startswith('@') or not ln.strip(): out.append(ln)
        else:
            det = '~ ' if ln.startswith('~') else ''
            body,t = ln.lstrip('~ ').rsplit(':',1); q = [P(k) for k in body.split()]; t = t.split('|')
            f = lambda q,t: det+' '.join(f'{x},{y}' for x,y in q)+' : '+t.strip()
            out.append(f(q,t[0]))
            if len(t)>1: out.append(f([(200-x,y) for x,y in q],t[1]))
    return '\n'.join(out)

def render_face(key, paper, src, ground=None, flip=False, rot=0, label=None):
    if key in FRONT: return paint(parse(mirror(FRONT[key])), paper, dict(exact=1), label or key, 86)
    if key in WHOLE: return render_small(key,paper,src,ground,flip,rot,label)
    fc = HEADS[key]; flaps = parse(fc.get('back','')) + [f for f in parse(src) if f['name'] in fc['keep']]
    return paint(transform(flaps,flip=flip,rot=rot), paper, fc, label or key, 86)
