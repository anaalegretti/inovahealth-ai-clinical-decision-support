"""Desenhos fofos em SVG (traço preto, fundo branco) para o livro de colorir.

Todas as figuras têm a origem no chão (centro dos pés), salvo indicação.
Classes:
  ln   -> contorno colorível (fundo branco, traço preto)
  nf   -> só traço, sem preenchimento (dobras, sorrisos)
  thin -> traço mais fino
  ink  -> preenchimento preto (olhinhos)
"""
import math


def g(content, x=0, y=0, s=1.0, flip=False, rot=0):
    sx = -s if flip else s
    r = f" rotate({rot})" if rot else ""
    return f'<g transform="translate({x:.1f},{y:.1f}){r} scale({sx:.3f},{s:.3f})">{content}</g>'


def mirror(content):
    return f'<g transform="scale(-1,1)">{content}</g>'


# ---------- pequenos elementos ----------

def eyes_open(dx, y, rx=7.5, ry=10):
    out = ""
    for x in (-dx, dx):
        out += f'<ellipse class="ink" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/>'
        out += f'<circle class="shine" cx="{x + rx*0.35:.1f}" cy="{y - ry*0.4:.1f}" r="{rx*0.38:.1f}"/>'
    return out


def eyes_closed(dx, y, w=10):
    out = ""
    for x in (-dx, dx):
        out += f'<path class="nf" d="M {x-w},{y-2} Q {x},{y+9} {x+w},{y-2}"/>'
    return out


def cheeks(dx, y, r=8):
    return "".join(f'<circle class="ln thin" cx="{x}" cy="{y}" r="{r}"/>' for x in (-dx, dx))


def smile(y, w=12, d=11):
    return f'<path class="nf" d="M {-w},{y} Q 0,{y+d} {w},{y}"/>'


def scallop(cx, cy, rx, ry, n=12, bulge=1.25, start=0.0, cls="ln"):
    """Elipse com bordinha ondulada (lã de ovelha, nuvem, copa de árvore)."""
    pts = []
    for i in range(n):
        a = start + 2 * math.pi * i / n
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    d = f"M {pts[0][0]:.1f},{pts[0][1]:.1f} "
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        chord = math.hypot(x2 - x1, y2 - y1)
        r = chord / 2 * bulge
        d += f"A {r:.1f} {r:.1f} 0 0 1 {x2:.1f},{y2:.1f} "
    return f'<path class="{cls}" d="{d}Z"/>'


def star(cx, cy, r, rot=-90, inner=0.48):
    pts = []
    for i in range(10):
        a = math.radians(rot + i * 36)
        rr = r if i % 2 == 0 else r * inner
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return f'<polygon class="ln" points="{" ".join(pts)}"/>'


def heart(cx, cy, s=1.0, rot=0):
    d = "M 0,30 C -42,2 -42,-30 -20,-30 C -8,-30 0,-21 0,-12 C 0,-21 8,-30 20,-30 C 42,-30 42,2 0,30 Z"
    return g(f'<path class="ln" d="{d}"/>', cx, cy, s, rot=rot)


def cloud(cx, cy, s=1.0):
    d = ("M -80,20 A 25 25 0 0 1 -60,-15 A 35 35 0 0 1 0,-40 "
         "A 32 32 0 0 1 55,-15 A 23 23 0 0 1 80,20 Q 0,30 -80,20 Z")
    return g(f'<path class="ln" d="{d}"/>', cx, cy, s)


def sun(cx, cy, s=1.0, face=True):
    out = ""
    for i in range(12):
        a = i * 30
        out += f'<rect class="ln" x="-9" y="-98" width="18" height="34" rx="9" transform="rotate({a})"/>'
    out += '<circle class="ln" cx="0" cy="0" r="56"/>'
    if face:
        out += eyes_closed(18, -6, 9) + cheeks(30, 12, 7) + smile(14, 10, 10)
    return g(out, cx, cy, s)


def moon(cx, cy, s=1.0):
    out = '<path class="ln" d="M 20,-60 A 62 62 0 1 0 20,60 A 48 48 0 1 1 20,-60 Z"/>'
    out += '<path class="nf" d="M -40,-8 Q -33,0 -26,-8"/>'
    out += '<circle class="ln thin" cx="-28" cy="12" r="6"/>'
    return g(out, cx, cy, s)


def flower(x, ground, s=1.0, h=60, petals=5):
    out = f'<path class="nf" d="M 0,0 Q 4,{-h/2} 0,{-h}"/>'
    out += f'<path class="ln" d="M 1,{-h*0.35} C 18,{-h*0.55} 30,{-h*0.4} 30,{-h*0.3} C 20,{-h*0.25} 8,{-h*0.25} 1,{-h*0.35} Z"/>'
    for i in range(petals):
        a = math.radians(-90 + i * 360 / petals)
        out += f'<circle class="ln" cx="{15*math.cos(a):.1f}" cy="{-h + 15*math.sin(a):.1f}" r="12"/>'
    out += f'<circle class="ln" cx="0" cy="{-h}" r="9"/>'
    return g(out, x, ground, s)


def tulip(x, ground, s=1.0, h=70):
    out = f'<path class="nf" d="M 0,0 Q -3,{-h/2} 0,{-h+10}"/>'
    out += f'<path class="ln" d="M -2,{-h*0.3} C -20,{-h*0.5} -32,{-h*0.4} -30,{-h*0.25} C -20,{-h*0.22} -8,{-h*0.22} -2,{-h*0.3} Z"/>'
    out += (f'<path class="ln" d="M -18,{-h} L -18,{-h+18} Q -18,{-h+34} 0,{-h+34} '
            f'Q 18,{-h+34} 18,{-h+18} L 18,{-h} L 9,{-h+10} L 0,{-h-4} L -9,{-h+10} Z"/>')
    return g(out, x, ground, s)


def grass(x, ground, s=1.0):
    return g('<path class="nf" d="M -12,0 Q -14,-14 -20,-22 M 0,0 Q 0,-18 2,-28 M 12,0 Q 14,-12 22,-20"/>', x, ground, s)


def tree(x, ground, s=1.0):
    out = '<path class="ln" d="M -18,0 C -14,-50 -14,-90 -12,-130 L 12,-130 C 14,-90 14,-50 18,0 Z"/>'
    out += '<path class="nf" d="M 0,-110 Q 14,-125 26,-128"/>'
    out += scallop(0, -185, 82, 70, n=11, bulge=1.3, start=0.3)
    out += '<circle class="ln thin" cx="-30" cy="-180" r="9"/><circle class="ln thin" cx="28" cy="-205" r="9"/><circle class="ln thin" cx="12" cy="-160" r="9"/>'
    return g(out, x, ground, s)


def rainbow(cx, cy, R, band=34, n=3):
    out = ""
    for i in range(n):
        ro = R - i * band
        ri = ro - band
        out += (f'<path class="ln" d="M {cx-ro},{cy} A {ro} {ro} 0 0 1 {cx+ro},{cy} '
                f'L {cx+ri},{cy} A {ri} {ri} 0 0 0 {cx-ri},{cy} Z"/>')
    return out


def wheat(x, ground, s=1.0, h=150, lean=10):
    out = f'<path class="nf" d="M 0,0 Q {lean/2},{-h/2} {lean},{-h}"/>'
    for i in range(5):
        t = 0.55 + i * 0.1
        px, py = lean * t, -h * t
        out += f'<ellipse class="ln" cx="{px-11:.1f}" cy="{py:.1f}" rx="12" ry="6" transform="rotate(-35 {px-11:.1f} {py:.1f})"/>'
        out += f'<ellipse class="ln" cx="{px+11:.1f}" cy="{py-4:.1f}" rx="12" ry="6" transform="rotate(35 {px+11:.1f} {py-4:.1f})"/>'
    out += f'<ellipse class="ln" cx="{lean+2}" cy="{-h-10}" rx="6" ry="12"/>'
    return g(out, x, ground, s)


def hill_ground(width=1000, top=640, bottom=800):
    return (f'<path class="ln" d="M -10,{top+20} C 200,{top-30} 330,{top-10} 500,{top+5} '
            f'C 680,{top+20} 800,{top-35} {width+10},{top} L {width+10},{bottom+10} L -10,{bottom+10} Z"/>')


def cloud_bank(top=650, bottom=810, width=1000):
    d = f"M -10,{bottom} L -10,{top+20} "
    x = -10
    import itertools
    for i, w in zip(itertools.count(), [110, 150, 120, 160, 130, 150, 140, 120]):
        nx = min(x + w, width + 10)
        dy = -18 if i % 2 else 12
        d += f"A {w/2+6:.0f} {w/2+6:.0f} 0 0 1 {nx},{top+20+dy*0.3:.0f} "
        x = nx
        if x >= width + 10:
            break
    d += f"L {width+10},{bottom} Z"
    return f'<path class="ln" d="{d}"/>'


# ---------- personagens ----------

def jesus(pose="open", held=""):
    """Jesus fofinho (~500 de altura). pose: open | hold."""
    p = []
    p.append('<circle class="ln" cx="0" cy="-405" r="100"/>')  # auréola
    # raiozinhos da auréola
    for a in range(-150, -20, 26):
        r1, r2 = 108, 128
        ar = math.radians(a)
        p.append(f'<path class="nf" d="M {r1*math.cos(ar):.1f},{-405 + r1*math.sin(ar):.1f} L {r2*math.cos(ar):.1f},{-405 + r2*math.sin(ar):.1f}"/>')
    # cabelo de trás
    p.append('<path class="ln" d="M -74,-400 C -84,-505 84,-505 74,-400 C 80,-360 90,-328 72,-300 '
             'C 56,-288 40,-298 36,-318 L -36,-318 C -40,-298 -56,-288 -72,-300 C -90,-328 -80,-360 -74,-400 Z"/>')
    # pezinhos (sandálias)
    p.append('<ellipse class="ln" cx="-40" cy="-6" rx="30" ry="13"/><ellipse class="ln" cx="40" cy="-6" rx="30" ry="13"/>')
    # túnica
    p.append('<path class="ln" d="M -46,-322 C -72,-240 -96,-110 -108,-10 Q 0,6 108,-10 C 96,-110 72,-240 46,-322 Z"/>')
    p.append('<path class="nf" d="M -40,-150 Q -46,-80 -54,-14 M 36,-120 Q 42,-70 48,-12"/>')
    # faixa (manto)
    p.append('<path class="ln" d="M -40,-318 L -20,-322 C 10,-262 50,-205 92,-168 L 97,-132 C 45,-170 0,-230 -46,-300 Z"/>')
    if pose == "open":
        sleeve = ('<circle class="ln" cx="-160" cy="-198" r="21"/>'
                  '<path class="ln" d="M -44,-312 C -95,-292 -138,-262 -170,-222 '
                  'C -160,-204 -146,-194 -128,-190 C -110,-212 -90,-228 -64,-236 Z"/>')
        p.append(sleeve + mirror(sleeve))
        p.append(held)
    else:  # hold: braços para a frente segurando algo
        sleeve = ('<path class="ln" d="M -44,-312 C -86,-282 -92,-226 -66,-196 '
                  'L -30,-204 C -44,-232 -46,-268 -32,-300 Z"/>')
        p.append(sleeve + mirror(sleeve))
        p.append(held)
        p.append('<circle class="ln" cx="-44" cy="-206" r="20"/><circle class="ln" cx="44" cy="-206" r="20"/>')
    # rosto
    p.append('<ellipse class="ln" cx="0" cy="-398" rx="58" ry="62"/>')
    p.append(eyes_open(22, -404) + cheeks(37, -386, 8) + smile(-376, 11, 10))
    # barbinha
    p.append('<path class="ln" d="M -57,-386 C -58,-296 58,-296 57,-386 '
             'C 48,-358 28,-345 0,-345 C -28,-345 -48,-358 -57,-386 Z"/>')
    # franja
    p.append('<path class="ln" d="M -74,-400 C -84,-505 84,-505 74,-400 C 54,-438 16,-446 3,-428 '
             'L -3,-428 C -16,-446 -54,-438 -74,-400 Z"/>')
    return "".join(p)


def child(kind="girl", pose="pray", eyes="closed"):
    """Criança (~300 de altura). kind: girl|boy; pose: pray|open|hands|wave."""
    p = []
    if kind == "girl":  # maria-chiquinha atrás
        pt = scallop(-80, -272, 24, 26, n=7, bulge=1.3) + '<path class="ln thin" d="M -64,-286 L -50,-270 L -66,-262 Z"/>'
        p.append(pt + mirror(pt))
    # sapatinhos e perninhas
    p.append('<rect class="ln" x="-30" y="-52" width="18" height="46" rx="7"/><rect class="ln" x="12" y="-52" width="18" height="46" rx="7"/>')
    p.append('<ellipse class="ln" cx="-24" cy="-6" rx="21" ry="11"/><ellipse class="ln" cx="24" cy="-6" rx="21" ry="11"/>')
    # braços atrás do corpo (pose hands/wave/open precisam vir antes do corpo)
    if pose == "open":
        sl = ('<circle class="ln" cx="-92" cy="-120" r="15"/>'
              '<path class="ln" d="M -28,-166 C -58,-160 -80,-150 -96,-132 L -80,-116 C -66,-130 -52,-138 -36,-140 Z"/>')
        p.append(sl + mirror(sl))
    elif pose == "hands":
        sl = ('<circle class="ln" cx="-68" cy="-86" r="15"/>'
              '<path class="ln" d="M -28,-166 C -50,-150 -64,-122 -74,-96 L -58,-88 C -50,-108 -44,-124 -34,-136 Z"/>')
        p.append(sl + mirror(sl))
    elif pose == "wave":
        sl = ('<circle class="ln" cx="-68" cy="-86" r="15"/>'
              '<path class="ln" d="M -28,-166 C -50,-150 -64,-122 -74,-96 L -58,-88 C -50,-108 -44,-124 -34,-136 Z"/>')
        up = ('<circle class="ln" cx="-82" cy="-232" r="15"/>'
              '<path class="ln" d="M -28,-166 C -52,-172 -70,-196 -84,-220 L -70,-232 C -58,-212 -46,-196 -34,-186 Z"/>')
        p.append(up + mirror(sl))
    # roupinha
    if kind == "girl":
        p.append('<path class="ln" d="M -32,-172 C -50,-120 -66,-84 -76,-42 Q 0,-28 76,-42 C 66,-84 50,-120 32,-172 Z"/>')
        p.append('<path class="nf" d="M -70,-56 Q 0,-44 70,-56"/>')
        p.append('<path class="ln thin" d="M -14,-168 L 0,-152 L 14,-168 Z"/>')
    else:
        p.append('<path class="ln" d="M -34,-172 C -42,-122 -48,-92 -52,-46 Q 0,-38 52,-46 C 48,-92 42,-122 34,-172 Z"/>')
        p.append('<path class="ln thin" d="M -45,-98 Q 0,-90 45,-98 L 46,-84 Q 0,-76 -46,-84 Z"/>')
    if pose == "pray":
        sl = '<path class="ln" d="M -30,-168 C -54,-140 -48,-110 -12,-110 L -10,-126 C -28,-128 -32,-144 -22,-160 Z"/>'
        p.append(sl + mirror(sl))
        p.append('<path class="ln" d="M 0,-152 C -14,-142 -15,-120 -13,-106 L 13,-106 C 15,-120 14,-142 0,-152 Z"/>')
        p.append('<path class="nf thin" d="M 0,-147 L 0,-108"/>')
    # cabeça
    p.append('<circle class="ln" cx="0" cy="-226" r="62"/>')
    if eyes == "closed":
        p.append(eyes_closed(23, -224, 10))
    else:
        p.append(eyes_open(23, -224, 7, 9.5))
    p.append(cheeks(38, -204, 8) + smile(-202, 11, 11))
    # cabelo da frente
    if kind == "girl":
        p.append('<path class="ln" d="M -66,-222 C -78,-322 78,-322 66,-222 C 48,-262 14,-268 2,-250 '
                 'C -12,-268 -48,-262 -66,-222 Z"/>')
        p.append('<path class="ln thin" d="M 34,-282 L 50,-296 L 56,-276 Z M 34,-282 L 18,-294 L 16,-274 Z"/>')  # lacinho
        p.append('<circle class="ln thin" cx="34" cy="-283" r="6"/>')
    else:
        p.append('<path class="ln" d="M -66,-222 C -78,-322 78,-322 66,-222 C 52,-250 30,-258 14,-248 '
                 'C 6,-262 -14,-266 -26,-252 C -40,-256 -56,-246 -66,-222 Z"/>')
        p.append('<path class="nf" d="M -2,-296 C -8,-318 16,-326 18,-310"/>')
    return "".join(p)


def lamb(face_right=True):
    p = []
    for x in (-46, -22, 22, 46):
        p.append(f'<rect class="ln" x="{x-8}" y="-46" width="16" height="44" rx="7"/>')
    p.append(scallop(-72, -84, 15, 15, n=6, bulge=1.3))  # rabinho
    p.append(scallop(0, -78, 72, 46, n=14, bulge=1.25))
    p.append('<ellipse class="ln" cx="40" cy="-110" rx="17" ry="8" transform="rotate(-25 40 -110)"/>')
    p.append('<ellipse class="ln" cx="96" cy="-112" rx="17" ry="8" transform="rotate(25 96 -112)"/>')
    p.append('<ellipse class="ln" cx="68" cy="-104" rx="31" ry="27"/>')
    p.append(scallop(68, -128, 20, 9, n=6, bulge=1.3))
    p.append(g(eyes_closed(11, -102, 6) + cheeks(20, -90, 5) + smile(-90, 6, 6), 68, 0))
    out = "".join(p)
    return out if face_right else mirror(out)


def bunny():
    p = []
    p.append('<ellipse class="ln" cx="-16" cy="-140" rx="12" ry="36" transform="rotate(-10 -16 -140)"/>')
    p.append('<ellipse class="ln thin" cx="-16" cy="-140" rx="5" ry="24" transform="rotate(-10 -16 -140)"/>')
    p.append('<ellipse class="ln" cx="16" cy="-140" rx="12" ry="36" transform="rotate(10 16 -140)"/>')
    p.append('<ellipse class="ln thin" cx="16" cy="-140" rx="5" ry="24" transform="rotate(10 16 -140)"/>')
    p.append(scallop(-38, -36, 13, 13, n=6, bulge=1.3))
    p.append('<ellipse class="ln" cx="0" cy="-42" rx="38" ry="40"/>')
    p.append('<ellipse class="ln thin" cx="0" cy="-36" rx="20" ry="24"/>')
    p.append('<ellipse class="ln" cx="-20" cy="-4" rx="18" ry="9"/><ellipse class="ln" cx="20" cy="-4" rx="18" ry="9"/>')
    p.append('<circle class="ln" cx="0" cy="-104" r="34"/>')
    p.append(eyes_open(12, -108, 5, 7) + cheeks(20, -94, 5))
    p.append('<path class="ln thin" d="M -4,-98 L 4,-98 L 0,-93 Z"/>')
    p.append('<path class="nf thin" d="M 0,-93 Q -5,-86 -9,-89 M 0,-93 Q 5,-86 9,-89"/>')
    return "".join(p)


def dove(branch=True):
    """Pombinha, origem no centro do corpo, voando para a direita."""
    p = []
    p.append('<path class="ln" d="M -40,0 L -92,-16 L -86,6 L -96,24 L -38,16 Z"/>')
    p.append('<ellipse class="ln" cx="0" cy="4" rx="56" ry="28"/>')
    p.append('<circle class="ln" cx="50" cy="-18" r="23"/>')
    p.append('<path class="ln" d="M 70,-24 L 90,-16 L 70,-10 Z"/>')
    if branch:
        p.append('<path class="nf" d="M 82,-14 Q 98,4 108,18"/>')
        p.append('<ellipse class="ln thin" cx="100" cy="-2" rx="10" ry="5" transform="rotate(-30 100 -2)"/>')
        p.append('<ellipse class="ln thin" cx="104" cy="16" rx="10" ry="5" transform="rotate(30 104 16)"/>')
    p.append('<circle class="ink" cx="54" cy="-22" r="4.5"/>')
    p.append('<path class="ln" d="M -34,-2 C -58,-46 -36,-82 6,-70 C 26,-64 28,-44 18,-30 C 8,-14 -8,-6 -34,-2 Z"/>')
    p.append('<path class="nf thin" d="M -26,-14 Q -30,-40 -14,-58 M -12,-12 Q -10,-36 2,-50"/>')
    return "".join(p)


def bread(cx, cy, s=1.0, rot=0):
    out = '<ellipse class="ln" cx="0" cy="0" rx="46" ry="26"/>'
    out += '<path class="nf" d="M -24,-12 Q -18,0 -26,12 M 0,-16 Q 6,0 -2,16 M 24,-12 Q 30,0 22,12"/>'
    return g(out, cx, cy, s, rot=rot)


def basket_with_bread():
    """Cestinho com pães (origem no centro da borda)."""
    out = bread(-34, -20, 0.8, -15) + bread(30, -24, 0.8, 12) + bread(0, -34, 0.85)
    out += '<path class="ln" d="M -84,0 L 84,0 L 64,72 Q 0,84 -64,72 Z"/>'
    out += '<path class="nf thin" d="M -72,24 Q 0,32 72,24 M -66,48 Q 0,58 66,48 M -30,2 L -26,78 M 30,2 L 26,78"/>'
    out += '<rect class="ln" x="-90" y="-10" width="180" height="20" rx="10"/>'
    return out


def fish(cx, cy, s=1.0, flip=False):
    out = '<path class="ln" d="M -50,0 C -20,-34 30,-30 50,0 C 30,30 -20,34 -50,0 Z"/>'
    out += '<path class="ln" d="M 46,0 L 76,-24 L 70,0 L 76,24 Z"/>'
    out += '<circle class="ink" cx="-26" cy="-4" r="5"/><path class="nf thin" d="M 0,-20 Q 10,0 0,20"/>'
    return g(out, cx, cy, s, flip=flip)


def bubble_text(text, x, y, size, cls="bubble"):
    return (f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" text-anchor="middle">{text}</text>')


# ---------- Ave Maria ----------

def mary(pose="open", held="", crown=False):
    """Nossa Senhora fofinha com véu (~500 de altura). pose: open | hold | pray."""
    p = []
    p.append('<circle class="ln" cx="0" cy="-410" r="116"/>')
    if crown:
        for i in range(7):
            a = math.radians(-160 + i * (140 / 6))
            p.append(star(132 * math.cos(a), -410 + 132 * math.sin(a), 15, rot=-90 + (-160 + i * 140 / 6) + 90))
    # manto (véu longo atrás)
    p.append('<path class="ln" d="M -84,-400 C -96,-515 96,-515 84,-400 C 98,-300 122,-150 128,-12 '
             'Q 0,4 -128,-12 C -122,-150 -98,-300 -84,-400 Z"/>')
    p.append('<ellipse class="ln" cx="-36" cy="-6" rx="26" ry="12"/><ellipse class="ln" cx="36" cy="-6" rx="26" ry="12"/>')
    # vestido
    p.append('<path class="ln" d="M -42,-324 C -62,-240 -82,-110 -90,-12 Q 0,4 90,-12 C 82,-110 62,-240 42,-324 Z"/>')
    p.append('<path class="ln thin" d="M -62,-180 Q 0,-170 62,-180 L 64,-162 Q 0,-152 -64,-162 Z"/>')  # faixa
    p.append('<path class="nf" d="M -40,-140 Q -48,-80 -56,-16 M 40,-140 Q 48,-80 56,-16"/>')
    if pose == "open":
        sl = ('<circle class="ln" cx="-156" cy="-200" r="20"/>'
              '<path class="ln" d="M -40,-314 C -92,-292 -134,-262 -166,-224 '
              'C -156,-206 -142,-196 -124,-192 C -106,-214 -86,-230 -60,-238 Z"/>')
        p.append(sl + mirror(sl))
        p.append(held)
    elif pose == "hold":
        sl = ('<path class="ln" d="M -40,-314 C -84,-284 -90,-226 -64,-196 '
              'L -28,-204 C -42,-232 -44,-268 -30,-302 Z"/>')
        p.append(sl + mirror(sl))
        p.append(held)
        p.append('<circle class="ln" cx="-42" cy="-206" r="19"/><circle class="ln" cx="42" cy="-206" r="19"/>')
    else:  # pray
        sl = '<path class="ln" d="M -40,-314 C -74,-270 -64,-218 -14,-214 L -12,-236 C -36,-240 -42,-266 -30,-302 Z"/>'
        p.append(sl + mirror(sl))
        p.append('<path class="ln" d="M 0,-262 C -18,-250 -19,-222 -16,-204 L 16,-204 C 19,-222 18,-250 0,-262 Z"/>')
        p.append('<path class="nf thin" d="M 0,-256 L 0,-206"/>')
    # rosto
    p.append('<ellipse class="ln" cx="0" cy="-398" rx="58" ry="62"/>')
    if pose == "pray":
        p.append(eyes_closed(22, -398, 10))
    else:
        p.append(eyes_open(22, -402))
    p.append(cheeks(37, -378, 8) + smile(-366, 11, 10))
    # franjinha
    p.append('<path class="ln" d="M -54,-420 C -40,-470 40,-470 54,-420 C 34,-436 12,-438 0,-424 C -12,-438 -34,-436 -54,-420 Z"/>')
    # borda do véu em volta do rosto
    p.append('<path class="ln" d="M -86,-318 C -96,-430 -84,-508 0,-508 C 84,-508 96,-430 86,-318 '
             'L 64,-322 C 70,-420 58,-472 0,-472 C -58,-472 -70,-420 -64,-322 Z"/>')
    return "".join(p)


def angel(kind="girl", pose="wave", eyes="open"):
    """Anjinho: criança com asas e auréola."""
    wing = ('<path class="ln" d="M -24,-150 C -50,-214 -130,-250 -160,-206 C -176,-180 -160,-150 -140,-146 '
            'C -150,-128 -134,-108 -112,-114 C -112,-96 -88,-88 -72,-100 C -56,-104 -36,-120 -24,-132 Z"/>'
            '<path class="nf thin" d="M -48,-160 Q -96,-196 -136,-184 M -50,-138 Q -90,-152 -118,-140"/>')
    halo = '<ellipse class="ln" cx="0" cy="-322" rx="38" ry="10"/>'
    return wing + mirror(wing) + child(kind, pose, eyes) + halo


def baby_jesus():
    """Menino Jesus enroladinho (origem no centro)."""
    p = []
    p.append('<circle class="ln" cx="-58" cy="-6" r="44"/>')  # auréola
    p.append('<path class="ln" d="M -40,-36 C 10,-44 70,-40 86,-8 C 96,14 70,36 30,36 L -40,36 Z"/>')
    p.append('<path class="nf thin" d="M 0,-36 Q 20,0 0,36 M 40,-34 Q 58,0 40,34"/>')
    p.append('<circle class="ln" cx="-56" cy="-2" r="34"/>')
    p.append(g(eyes_closed(12, -2, 7) + cheeks(20, 12, 6) + smile(12, 6, 6), -56, 0))
    p.append('<path class="nf thin" d="M -62,-34 C -66,-46 -50,-50 -50,-40"/>')
    return "".join(p)


def manger(with_baby=True):
    """Manjedoura (origem no chão)."""
    p = []
    p.append('<path class="ln" d="M -110,0 L -70,-90 L -56,-90 L -94,0 Z"/>' + mirror('<path class="ln" d="M -110,0 L -70,-90 L -56,-90 L -94,0 Z"/>'))
    p.append('<path class="ln" d="M -120,-130 L 120,-130 L 92,-70 L -92,-70 Z"/>')
    p.append('<path class="nf thin" d="M -100,-110 L 100,-110 M -96,-90 L 96,-90"/>')
    # palha
    p.append('<path class="ln" d="M -126,-128 L -110,-150 L -96,-134 L -78,-154 L -60,-136 L -40,-152 '
             'L 40,-152 L 60,-136 L 78,-154 L 96,-134 L 110,-150 L 126,-128 Z"/>')
    if with_baby:
        p.append(g(baby_jesus(), 0, -168, 1.0))
    return "".join(p)


def big_star(cx, cy, s=1.0):
    out = ""
    for a in range(0, 360, 45):
        ar = math.radians(a + 22.5)
        out += f'<path class="nf" d="M {58*math.cos(ar):.1f},{58*math.sin(ar):.1f} L {86*math.cos(ar):.1f},{86*math.sin(ar):.1f}"/>'
    out += star(0, 0, 52)
    return g(out, cx, cy, s)


def lily(x, ground, s=1.0, h=150):
    out = f'<path class="nf" d="M 0,0 L 0,{-h}"/>'
    for (yy, side) in ((0.35, -1), (0.55, 1)):
        out += (f'<path class="ln" d="M 0,{-h*yy} C {side*20},{-h*yy-20} {side*36},{-h*yy-14} {side*40},{-h*yy-4} '
                f'C {side*28},{-h*yy+4} {side*12},{-h*yy+4} 0,{-h*yy} Z"/>')
    for (bx, by, rot) in ((0, -h, 0), (-28, -h * 0.78, -35), (28, -h * 0.72, 35)):
        bell = ('<path class="ln" d="M 0,0 C -10,-14 -22,-30 -26,-44 L -12,-36 L 0,-52 L 12,-36 L 26,-44 C 22,-30 10,-14 0,0 Z"/>')
        out += g(bell, bx, by, 0.85, rot=rot)
    return g(out, x, ground, s)


def butterfly(cx, cy, s=1.0, rot=0):
    out = ('<ellipse class="ln" cx="-18" cy="-12" rx="18" ry="15"/><ellipse class="ln" cx="18" cy="-12" rx="18" ry="15"/>'
           '<ellipse class="ln" cx="-14" cy="12" rx="12" ry="11"/><ellipse class="ln" cx="14" cy="12" rx="12" ry="11"/>'
           '<ellipse class="ln" cx="0" cy="0" rx="5" ry="22"/>'
           '<path class="nf thin" d="M -2,-20 Q -8,-34 -14,-36 M 2,-20 Q 8,-34 14,-36"/>')
    return g(out, cx, cy, s, rot=rot)
