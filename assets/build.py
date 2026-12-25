"""Draws the knowledge graph images. Edit N (nodes), E (links) or the text below, then run:

    python assets/build.py      (needs fonttools; uses Windows fonts)
"""
from pathlib import Path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).parent
F = {k: TTFont(f'C:/Windows/Fonts/{v}.ttf') for k, v in dict(serif='georgia', serifb='georgiab', serifi='georgiai', sans='segoeui',
     bold='segoeuib', mono='consola', monob='consolab').items()}
W = 760


def text(s, x, y, size, font, fill, track=0.0):
    f = F[font]; cm, gs, k = f.getBestCmap(), f.getGlyphSet(), size / f['head'].unitsPerEm
    pen = SVGPathPen(gs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
    for ch in s:
        g = cm[ord(ch)]; gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, y))); x += f['hmtx'][g][0] * k + track
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>', x


def w(s, size, font, track=0.0): return text(s, 0, 0, size, font, '', track)[1]
def mid(s, x, y, size, font, fill): return text(s, x - w(s, size, font) / 2, y, size, font, fill)[0]


def save(name, h, label, css, body):
    (HERE / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{label}">'
                          f'<style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}.move{{display:none}}}}</style>{body}</svg>\n', encoding='utf-8')


N = {  # x, y, radius, label, kind, label side
    'nitin': (380, 236, 34, 'Nitin', 'me', 'c'),
    'mind': (176, 156, 15, 'MindSearch', 'p', 't'), 'sent': (566, 140, 15, 'SentinelSQL', 'p', 't'),
    'lex': (606, 306, 15, 'LexProbe', 'p', 'b'), 'aa': (404, 372, 15, 'AgentAutopsy', 'p', 'b'),
    'dev': (176, 316, 15, 'DevDolphins', 'w', 'b'),
    'neo': (58, 112, 7, 'Neo4j', 't', 't'), 'qd': (52, 206, 7, 'Qdrant', 't', 'b'),
    'mcp': (704, 214, 7, 'MCP', 't', 'b'), 'lg': (488, 318, 7, 'LangGraph', 't', 'b'),
    'llama': (716, 352, 7, 'Llama', 't', 'b'),
    'exam': (50, 286, 7, 'Exam tool', 't', 'b'), 'tutor': (72, 384, 7, 'LLM tutor', 't', 'b'),
}
E = [('nitin', 'mind'), ('nitin', 'sent'), ('nitin', 'lex'), ('nitin', 'aa'), ('nitin', 'dev'), ('mind', 'neo'), ('mind', 'qd'), ('sent', 'mcp'),
     ('lex', 'mcp'), ('sent', 'lg'), ('aa', 'lg'), ('lex', 'llama'), ('dev', 'exam'), ('dev', 'tutor')]
HOPS = {('nitin', 'mind'): 1, ('nitin', 'sent'): 2, ('nitin', 'lex'): 3}
for theme, c in {'light': dict(fg='#1f2328', mu='#59636e', ln='#c8d1da', ac='#047857', bg='#ffffff', box='#f6f8fa', nd='#dfe5ea', wk='#b45309'),
                 'dark': dict(fg='#f0f6fc', mu='#9198a1', ln='#3d444d', ac='#34d399', bg='#0d1117', box='#151b23', nd='#2a313c', wk='#f0a04b')}.items():
    css = ('.hop{stroke-dasharray:400;stroke-dashoffset:0;animation:draw 1s ease-out both}@keyframes draw{from{stroke-dashoffset:400}}'
           '.in{animation:in .5s ease-out both}@keyframes in{from{opacity:0}}'
           '.ring{animation:ring 3.2s ease-out infinite;transform-origin:380px 236px}@keyframes ring{0%{transform:scale(1);opacity:.55}70%,100%{transform:scale(1.75);opacity:0}}')
    b = [f'<rect x="1" y="1" width="{W-2}" height="50" rx="10" fill="{c["box"]}" stroke="{c["ln"]}"/>',
         f'<circle cx="26" cy="24" r="7" fill="none" stroke="{c["mu"]}" stroke-width="2"/><path d="M31 29l6 6" stroke="{c["mu"]}" stroke-width="2" stroke-linecap="round"/>',
         text('Who builds LLM systems you can measure?', 50, 32, 19, 'sans', c['fg'])[0]]
    for a, z in E:
        (x1, y1), (x2, y2) = N[a][:2], N[z][:2]
        b.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c["ln"]}" stroke-width="1.5"/>')
    for (a, z), k in HOPS.items():
        (x1, y1), (x2, y2) = N[z][:2], N[a][:2]
        b.append(f'<path class="hop" style="animation-delay:{.3 + k * .5:.1f}s" d="M{x1} {y1}L{x2} {y2}" stroke="{c["ac"]}" stroke-width="3.5"/>')
        b.append(f'<circle class="move" r="4.5" opacity="0" fill="{c["bg"]}" stroke="{c["ac"]}" stroke-width="2.5"><set attributeName="opacity" to="1" begin="{3 + k * .5}s"/><animateMotion dur="2.6s" begin="{3 + k * .5}s" repeatCount="indefinite" path="M{x1} {y1}L{x2} {y2}"/></circle>')
    b.append(f'<circle class="ring move" cx="380" cy="236" r="34" fill="{c["ac"]}"/>')
    for key, (x, y, r, lab, kind, side) in N.items():
        col = {'me': c['ac'], 'p': c['ac'], 'w': c['wk'], 't': c['nd']}[kind]
        if key == 'aa': b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["bg"]}" stroke="{col}" stroke-width="2.5" stroke-dasharray="5 4"/>')
        else: b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{c["bg"]}" stroke-width="3"/>')
        if kind == 'me': b.append(mid(lab, x, y + 7, 20, 'bold', c['bg'])); continue
        size, font, fill = (18, 'bold', c['fg']) if kind in 'pw' else (15, 'sans', c['mu'])
        b.append(mid(lab, x, y - r - 10 if side == 't' else y + r + size + 3, size, font, fill))
        for (_, z), k in HOPS.items():
            if z == key: b.append(mid(str(k), x, y + 6, 16, 'bold', c['bg']))
    b.append(mid('in development', 404, 424, 14, 'sans', c['mu']))
    y = 448
    b.append(f'<g class="in" style="animation-delay:2.4s"><rect x="1" y="{y}" width="{W-2}" height="82" rx="10" fill="{c["box"]}" stroke="{c["ac"]}" stroke-width="1.5"/>')
    b.append(text('Nitin Dutt Majji, an AI engineer in Hyderabad.', 20, y + 33, 20, 'bold', c['fg'])[0])
    x = 20
    for k, s in ((1, '88% vs 79%'), (2, '84 of 84 attacks stopped'), (3, '0.867 vs 0.771')):
        b.append(f'<rect x="{x}" y="{y+47}" width="20" height="20" rx="5" fill="{c["ac"]}"/>'); b.append(mid(str(k), x + 10, y + 62, 14, 'bold', c['bg']))
        s, x = text(s, x + 28, y + 63, 16, 'sans', c['mu']); b.append(s); x += 26
    b.append('</g>')
    save(f'graph-{theme}.svg', 532, 'A knowledge graph of my work', css, ''.join(b))
