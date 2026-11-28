"""Gera o livro de colorir (cada oração = um capítulo) em duas versões (HTML pronto para PDF A4).

  python3 build.py   -> saida/<oracao>-2a4anos.html e saida/<oracao>-5anos.html
  node render.js     -> PDFs e prévias PNG
"""
import base64
import os
import re

import scenes
import scenes_ave

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "saida")

PAI_NOSSO = [
    {
        "pt": "Pai Nosso, que estais nos céus, santificado seja o vosso nome.",
        "en": "Our Father, who art in heaven, hallowed be thy name.",
        "es": "Padre nuestro, que estás en el cielo, santificado sea tu nombre.",
        "trace": ["Pai Nosso", "Our Father"],
    },
    {
        "pt": "Venha a nós o vosso reino, seja feita a vossa vontade, assim na terra como no céu.",
        "en": "Thy kingdom come, thy will be done, on earth as it is in heaven.",
        "es": "Venga a nosotros tu reino; hágase tu voluntad en la tierra como en el cielo.",
        "trace": ["Vosso Reino", "Thy Kingdom"],
    },
    {
        "pt": "O pão nosso de cada dia nos dai hoje.",
        "en": "Give us this day our daily bread.",
        "es": "Danos hoy nuestro pan de cada día.",
        "trace": ["O Pão Nosso", "Daily Bread"],
    },
    {
        "pt": "Perdoai as nossas ofensas, assim como nós perdoamos a quem nos tem ofendido.",
        "en": "And forgive us our trespasses, as we forgive those who trespass against us.",
        "es": "Perdona nuestras ofensas, como también nosotros perdonamos a los que nos ofenden.",
        "trace": ["Perdoai", "Forgive us"],
    },
    {
        "pt": "E não nos deixeis cair em tentação, mas livrai-nos do mal. Amém.",
        "en": "And lead us not into temptation, but deliver us from evil. Amen.",
        "es": "No nos dejes caer en la tentación, y líbranos del mal. Amén.",
        "trace": ["Amém", "Amen"],
    },
]

AVE_MARIA = [
    {
        "pt": "Ave Maria, cheia de graça, o Senhor é convosco.",
        "en": "Hail Mary, full of grace, the Lord is with thee.",
        "es": "Dios te salve, María, llena eres de gracia, el Señor es contigo.",
        "trace": ["Ave Maria", "Hail Mary"],
    },
    {
        "pt": "Bendita sois vós entre as mulheres,",
        "en": "Blessed art thou among women,",
        "es": "Bendita tú eres entre todas las mujeres,",
        "trace": ["Bendita", "Blessed"],
    },
    {
        "pt": "e bendito é o fruto do vosso ventre, Jesus.",
        "en": "and blessed is the fruit of thy womb, Jesus.",
        "es": "y bendito es el fruto de tu vientre, Jesús.",
        "trace": ["Menino Jesus", "Baby Jesus"],
    },
    {
        "pt": "Santa Maria, Mãe de Deus, rogai por nós, pecadores,",
        "en": "Holy Mary, Mother of God, pray for us sinners,",
        "es": "Santa María, Madre de Dios, ruega por nosotros, pecadores,",
        "trace": ["Mãe de Deus", "Holy Mary"],
    },
    {
        "pt": "agora e na hora de nossa morte. Amém.",
        "en": "now and at the hour of our death. Amen.",
        "es": "ahora y en la hora de nuestra muerte. Amén.",
        "trace": ["Amém", "Amen"],
    },
]

CHAPTERS = [
    {"slug": "pai-nosso", "name": "Pai Nosso", "header": "Pai Nosso · Our Father · Padre Nuestro",
     "pages": PAI_NOSSO, "scenes": scenes.SCENES},
    {"slug": "ave-maria", "name": "Ave Maria", "header": "Ave Maria · Hail Mary · Ave María",
     "pages": AVE_MARIA, "scenes": scenes_ave.SCENES},
]

# ---------------- fonte de traço único (letras pontilhadas) ----------------

def load_stroke_font():
    svg = open(os.path.join(HERE, "fonts", "EMSReadability.svg"), encoding="utf-8").read()
    glyphs = {}
    for m in re.finditer(r"<glyph\s+([^>]*)/>", svg):
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
        u = attrs.get("unicode")
        if u is None:
            continue
        u = re.sub(r"&#x([0-9a-fA-F]+);", lambda mm: chr(int(mm.group(1), 16)), u)
        u = u.replace("&amp;", "&").replace("&apos;", "'").replace("&quot;", '"')
        glyphs[u] = (float(attrs.get("horiz-adv-x", 378)), attrs.get("d", ""))
    return glyphs


GLYPHS = load_stroke_font()
CAP, BASE, XH = 649.0, 16.0, 485.0  # medidas da fonte EMS Readability


def stroke_text(text, x0, baseline, cap_mm):
    """Retorna (paths, pontos_iniciais, largura) já em mm."""
    k = cap_mm / (CAP - BASE)
    d_out, starts = [], []
    x = x0
    for ch in text:
        adv, d = GLYPHS.get(ch, GLYPHS[" "])
        toks = re.findall(r"[MLC]|-?[\d.]+", d)
        cmd, nums, seg = None, [], ""
        i = 0
        while i < len(toks):
            t = toks[i]
            if t in "MLC":
                cmd = t
                seg += f" {t}"
                i += 1
                continue
            px = x + float(toks[i]) * k
            py = baseline - (float(toks[i + 1]) - BASE) * k
            if cmd == "M":
                starts.append((px, py))
            seg += f" {px:.2f},{py:.2f}"
            i += 2
        if seg:
            d_out.append(seg)
        x += adv * k
    return " ".join(d_out), starts, x - x0


def trace_line(text, width_mm=186, height_mm=28.5, cap_mm=18.5):
    _, _, w = stroke_text(text, 0, 0, cap_mm)
    if w > width_mm - 14:
        cap_mm *= (width_mm - 14) / w
    _, _, w = stroke_text(text, 0, 0, cap_mm)
    base = height_mm - 5
    top = base - cap_mm
    mid = base - cap_mm * (XH - BASE) / (CAP - BASE)
    x0 = 8
    d, starts, _ = stroke_text(text, x0, base, cap_mm)
    svg = [f'<svg class="trace" viewBox="0 0 {width_mm} {height_mm}" style="width:{width_mm}mm;height:{height_mm}mm">']
    svg.append(f'<line class="guide" x1="2" x2="{width_mm-2}" y1="{top:.2f}" y2="{top:.2f}"/>')
    svg.append(f'<line class="guide mid" x1="2" x2="{width_mm-2}" y1="{mid:.2f}" y2="{mid:.2f}"/>')
    svg.append(f'<line class="guide base" x1="2" x2="{width_mm-2}" y1="{base:.2f}" y2="{base:.2f}"/>')
    svg.append(f'<path class="dots" d="{d}"/>')
    for (sx, sy) in starts:
        svg.append(f'<circle class="start" cx="{sx:.2f}" cy="{sy:.2f}" r="0.95"/>')
    svg.append("</svg>")
    return "".join(svg)


# ---------------- página ----------------

def font_face(name, file, weight):
    data = base64.b64encode(open(os.path.join(HERE, "fonts", file), "rb").read()).decode()
    return (f"@font-face{{font-family:'{name}';font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2');}}")


ART_CSS = """
.ln{fill:#fff;stroke:#1d1d1d;stroke-width:6;stroke-linejoin:round;stroke-linecap:round}
.nf{fill:none;stroke:#1d1d1d;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}
.thin{stroke-width:4}
.ink{fill:#1d1d1d}
.shine{fill:#fff}
.bubble{font-family:'Fredoka';font-weight:600;fill:#fff;stroke:#1d1d1d;stroke-width:6;stroke-linejoin:round;letter-spacing:4px}
.dotted .ln,.dotted .nf,.dotted .bubble{stroke:#4a4a4a;stroke-width:6.5;stroke-dasharray:0.1 12.5}
.dotted .thin{stroke-width:5;stroke-dasharray:0.1 9}
"""

PAGE_CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;color:#1d1d1d}
.page{width:210mm;height:297mm;padding:11mm 12mm 10mm;page-break-after:always;break-after:page;
  display:flex;flex-direction:column;overflow:hidden;position:relative}
.page:last-child{page-break-after:auto;break-after:auto}
.head{display:flex;align-items:center;justify-content:space-between;font-family:'Fredoka';font-weight:600;
  font-size:13pt;letter-spacing:.3pt;padding-bottom:3mm}
.head .t{display:flex;align-items:center;gap:2.5mm}
.head .t svg{width:7mm;height:7mm}
.head .n{width:11mm;height:11mm;border:0.7mm solid #1d1d1d;border-radius:50%;display:flex;align-items:center;
  justify-content:center;font-size:15pt}
.art{border:0.9mm solid #1d1d1d;border-radius:7mm;overflow:hidden;display:flex;justify-content:center}
.art svg{display:block}
.text{flex:1;display:flex;flex-direction:column;justify-content:center;gap:3.2mm;padding:2mm 2mm 0}
.line{display:flex;align-items:flex-start;gap:3mm}
.tag{flex:none;font-family:'Fredoka';font-weight:600;font-size:10pt;border:0.5mm solid #1d1d1d;border-radius:3mm;
  padding:0.6mm 1.8mm;margin-top:2.2mm;min-width:11mm;text-align:center}
.pt{font-family:'Andika';font-weight:700;font-size:27pt;line-height:1.2}
.en,.es{font-family:'Andika';font-weight:400;font-size:19pt;line-height:1.25}
.foot{font-family:'Fredoka';font-weight:600;font-size:9.5pt;text-align:center;color:#555;padding-top:2mm}
/* versão 5+ */
.v5 .pt{font-size:14.5pt}
.v5 .en,.v5 .es{font-size:12pt}
.v5 .tag{font-size:8pt;margin-top:.6mm}
.v5 .text{gap:2mm;flex:none;padding-top:1mm}
.traceblock{display:flex;flex-direction:column;align-items:center;gap:0;margin-top:3mm}
.tlabel{align-self:flex-start;font-family:'Fredoka';font-weight:600;font-size:10pt;margin:0 0 0.5mm 2mm}
.trace .guide{stroke:#9cc3e6;stroke-width:.35}
.trace .guide.mid{stroke-dasharray:1.6 1.4;stroke:#f2a7b8}
.trace .guide.base{stroke:#6fa8dc;stroke-width:.5}
.trace .dots{fill:none;stroke:#7a7a7a;stroke-width:.9;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:0.01 2.1}
.trace .start{fill:#2e9b4f}
"""

CROSS = ('<svg viewBox="0 0 40 40"><path d="M16 3h8v11h11v8H24v15h-8V22H5v-8h11z" fill="#fff" stroke="#1d1d1d" '
         'stroke-width="3" stroke-linejoin="round"/></svg>')


def page_html(ch, i, p, version):
    scene = ch["scenes"][i]()
    dotted = version == "5"
    art_w = 186 if not dotted else 186
    art_h = art_w * 0.8
    vb_h = 800
    svg = (f'<svg viewBox="0 0 1000 {vb_h}" preserveAspectRatio="xMidYMid meet" '
           f'style="width:{art_w}mm;height:{art_h:.1f}mm" class="{"dotted" if dotted else ""}">{scene}</svg>')
    head = (f'<div class="head"><div class="t">{CROSS}<span>{ch["header"]}</span></div>'
            f'<div class="n">{i+1}</div></div>')
    text = ('<div class="text">'
            f'<div class="line"><span class="tag">PT</span><div class="pt">{p["pt"]}</div></div>'
            f'<div class="line"><span class="tag">EN</span><div class="en">{p["en"]}</div></div>'
            f'<div class="line"><span class="tag">ES</span><div class="es">{p["es"]}</div></div>'
            '</div>')
    if not dotted:
        foot = '<div class="foot">Pinte com amor! · Color with love! · ¡Colorea con amor!</div>'
        body = head + f'<div class="art">{svg}</div>' + text + foot
    else:
        tr = ('<div class="traceblock">'
              '<div class="tlabel">Cubra as letrinhas · Trace the letters · Repasa las letras</div>'
              + trace_line(p["trace"][0]) + trace_line(p["trace"][1]) +
              '</div>')
        foot = '<div class="foot">● Comece no pontinho verde · Start at the green dot · Empieza en el punto verde</div>'
        body = head + f'<div class="art">{svg}</div>' + tr + text + foot
    return f'<section class="page {"v5" if dotted else "v2"}">{body}</section>'


def build(ch, version):
    fonts = (font_face("Fredoka", "fredoka-latin-600-normal.woff2", 600)
             + font_face("Andika", "andika-latin-400-normal.woff2", 400)
             + font_face("Andika", "andika-latin-700-normal.woff2", 700))
    title = (f"{ch['name']} – Livro de Colorir (2 a 4 anos)" if version == "2"
             else f"{ch['name']} – Cobrir e Colorir (5+ anos)")
    pages = "".join(page_html(ch, i, p, version) for i, p in enumerate(ch["pages"]))
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{fonts}{PAGE_CSS}{ART_CSS}</style></head><body>{pages}</body></html>')


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for ch in CHAPTERS:
        for v, suffix in (("2", "2a4anos"), ("5", "5anos")):
            name = f"{ch['slug']}-{suffix}"
            with open(os.path.join(OUT, name + ".html"), "w", encoding="utf-8") as f:
                f.write(build(ch, v))
            print("ok", name)
