"""Gera os cards estáticos do README (links, seções, sobre, projetos e stack).

Uso: python3 scripts/build_profile.py
Os arquivos saem em assets/profile/<nome>-dark.svg e <nome>-light.svg.
"""
from theme import ICONS, MONO, REDUCED, SANS, THEMES, esc, svg, text, wrap, write

# ---------------------------------------------------------------- links

LINKS = [
    ("linkedin", "LinkedIn", "linkedin"),
    ("github", "GitHub", "github"),
    ("instagram", "Instagram", "instagram"),
]


def link_card(t, label, icon, index):
    delay = index * 0.4
    body = f"""<style>{REDUCED} {{.arrow{{animation:nudge 4s ease-in-out {delay:.1f}s infinite}}}}
@keyframes nudge{{0%,70%,100%{{transform:none}}80%{{transform:translate(3px,-3px)}}}}</style>
<rect x="0.5" y="0.5" width="272" height="51" rx="10" fill="none" stroke="{t['border']}"/>
<rect x="10" y="10" width="32" height="32" rx="7" fill="{t['red_soft']}"/>
<path transform="translate(17 17) scale(0.75)" fill="{t['red_text']}" d="{ICONS[icon]}"/>
{text(54, 31, label, 15, 600, t['text'])}
<path class="arrow" d="M246 31l9-9m-7.5 0h7.5v7.5" fill="none" stroke="{t['muted']}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>"""
    return svg(273, 58, label, body)


# ---------------------------------------------------------------- títulos de seção

SECTIONS = [
    ("about", "01", "SobreMim", None, "Sobre mim"),
    ("projects", "02", "Projetos", ("total", "{4}"), "Projetos"),
    ("stack", "03", "Stack", None, "Stack"),
    ("activity", "04", "Atividade", ("periodo", '"12m"'), "Atividade no GitHub"),
    ("contact", "05", "Contato", None, "Contato"),
]
CHAR = 10.837  # largura de um caractere monoespaçado em 18px


def section(t, number, component, prop, title):
    """Tag JSX digitada e, no fim, um traço de katana sublinhando o título."""
    parts = [("<", t["red_text"], 400), (component, t["text"], 700)]
    if prop:
        parts += [(" " + prop[0], t["gold"], 400), ("=", t["faint"], 400), (prop[1], t["muted"], 400)]
    parts.append((" />", t["red_text"], 400))
    tag = "".join(p[0] for p in parts)
    spans = "".join(f'<tspan fill="{c}" font-weight="{w}">{esc(s)}</tspan>' for s, c, w in parts)
    num = f"{number} "
    start = round(len(num) * CHAR, 1)
    width = round(len(tag) * CHAR, 1)
    steps = len(tag)
    x0, x1 = start, round(start + width, 1)
    blade = f"M{x0} 33L{x0 + 12} 31.2L{x1 - 4} 31.6L{x1 + 10} 32.6L{x1 - 4} 34.2L{x0 + 12} 34.6Z"
    body = f"""<style>{REDUCED} {{.cursor{{animation:move 6.5s linear infinite,blink 1.1s steps(1) infinite}}.typed{{animation:type 6.5s linear infinite}}.blade{{animation:slash 6.5s cubic-bezier(.7,0,.2,1) infinite}}.glint{{animation:glint 6.5s ease-out infinite}}}}
@keyframes type{{0%,10%{{clip-path:inset(-20% 100% -20% 0);animation-timing-function:steps({steps})}}24%,96%{{clip-path:inset(-20% 0 -20% 0)}}100%{{clip-path:inset(-20% 100% -20% 0)}}}}
@keyframes move{{0%,10%{{transform:translateX(0);animation-timing-function:steps({steps})}}24%,96%{{transform:translateX({width}px)}}100%{{transform:translateX(0)}}}}
@keyframes blink{{65%{{opacity:0}}}}
@keyframes slash{{0%,25%{{clip-path:inset(-50% 100% -50% 0)}}30%,94%{{clip-path:inset(-50% 0 -50% 0)}}97%,100%{{clip-path:inset(-50% 0 -50% 100%)}}}}
@keyframes glint{{0%,28%{{transform:translateX(0);opacity:0}}30%{{opacity:1}}40%{{transform:translateX({width}px);opacity:0}}100%{{opacity:0}}}}</style>
<text x="0" y="21" font-family="{MONO}" font-size="18" fill="{t['faint']}" textLength="{start}" xml:space="preserve">{num}</text>
<text class="typed" x="{start}" y="21" font-family="{MONO}" font-size="18" textLength="{width}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{spans}</text>
<rect class="cursor" x="{start + 7}" y="5.2" width="9" height="19.8" rx="1" fill="{t['red']}" transform="translate({width} 0)"/>
<path class="blade" d="{blade}" fill="{t['red']}"/>
<rect class="glint" x="{x0}" y="31" width="26" height="3.6" rx="1.8" fill="#fff" opacity="0"/>"""
    return svg(456, 40, f"{title}: {tag}", body)


# ---------------------------------------------------------------- sobre mim

def icon_code(t, c):
    return f"""<style>{REDUCED} {{.l{{animation:l 3s ease-in-out infinite}}.r{{animation:r 3s ease-in-out infinite}}.s{{animation:s 3s ease-in-out infinite}}}}
@keyframes l{{0%,100%{{transform:none}}50%{{transform:translateX(-4px)}}}}@keyframes r{{0%,100%{{transform:none}}50%{{transform:translateX(4px)}}}}@keyframes s{{0%,40%,100%{{opacity:1}}50%,60%{{opacity:.25}}}}</style>
<g fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path class="l" d="M36 44 24 56l12 12"/><path class="r" d="M60 44l12 12-12 12"/><path class="s" d="M52 40l-8 32" stroke="{t['gold']}"/></g>"""


def icon_cap(t, c):
    return f"""<style>{REDUCED} {{.cap{{animation:bob 3.2s ease-in-out infinite}}.tassel{{transform-origin:74px 50px;animation:swing 3.2s ease-in-out infinite}}}}
@keyframes bob{{0%,100%{{transform:none}}50%{{transform:translateY(-3px)}}}}@keyframes swing{{0%,100%{{transform:rotate(-8deg)}}50%{{transform:rotate(10deg)}}}}</style>
<g class="cap"><path d="M48 38l28 12-28 12-28-12z" fill="{c}"/><path d="M33 56v10c0 4 7 8 15 8s15-4 15-8V56" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>
<g class="tassel"><path d="M74 50v15" stroke="{t['gold']}" stroke-width="2.5" stroke-linecap="round"/><circle cx="74" cy="68" r="3.5" fill="{t['gold']}"/></g></g>"""


def icon_spark(t, c):
    star = "M0-18C1.5-6 6-1.5 18 0 6 1.5 1.5 6 0 18-1.5 6-6 1.5-18 0-6-1.5-1.5-6 0-18Z"
    return f"""<style>{REDUCED} {{.big{{animation:pulse 2.8s ease-in-out infinite}}.tw{{animation:tw 2.8s ease-in-out infinite}}}}
@keyframes pulse{{0%,100%{{transform:translate(44px,58px) scale(1)}}50%{{transform:translate(44px,58px) scale(.82)}}}}@keyframes tw{{0%,100%{{opacity:.2}}50%{{opacity:1}}}}</style>
<path class="big" transform="translate(44 58)" d="{star}" fill="{c}"/>
<path class="tw" transform="translate(68 36) scale(.4)" d="{star}" fill="{t['gold']}"/>
<path class="tw" style="animation-delay:1.4s" transform="translate(70 76) scale(.3)" d="{star}" fill="{t['gold']}"/>"""


def icon_pin(t, c):
    return f"""<style>{REDUCED} {{.pin{{animation:hop 2.6s cubic-bezier(.3,0,.3,1) infinite}}.ring{{transform-origin:48px 80px;animation:ring 2.6s ease-out infinite}}}}
@keyframes hop{{0%,40%,100%{{transform:none}}20%{{transform:translateY(-8px)}}}}@keyframes ring{{0%,30%{{transform:scale(.3);opacity:0}}40%{{opacity:.9}}100%{{transform:scale(1.3);opacity:0}}}}</style>
<ellipse class="ring" cx="48" cy="80" rx="18" ry="5" fill="none" stroke="{t['gold']}" stroke-width="2"/>
<g class="pin"><path d="M48 80c-10-12-16-20-16-28a16 16 0 0 1 32 0c0 8-6 16-16 28z" fill="{c}"/><circle cx="48" cy="52" r="6" fill="{t['red_soft']}"/></g>"""


ABOUT = [
    ("now", "Agora", "Full-Stack Developer", "Do front-end ao back-end", icon_code, "red"),
    ("degree", "Formação", "Sistemas de Informação", "8º período · Universidade Tiradentes", icon_cap, "gold"),
    ("focus", "Foco", "Inteligência Artificial", "Prototipar e acelerar entregas", icon_spark, "red"),
    ("place", "Base", "Aracaju, Sergipe", "Brasil", icon_pin, "gold"),
]


def about_card(t, label, title, subtitle, icon, tone):
    panel = t["red_soft"] if tone == "red" else t["gold_soft"]
    accent = t["red_text"] if tone == "red" else t["gold"]
    icon_color = t["red"] if tone == "red" else t["gold"]
    body = f"""<clipPath id="card"><rect x=".5" y=".5" width="411" height="111" rx="10"/></clipPath>
<g clip-path="url(#card)"><rect width="96" height="112" fill="{panel}"/>{icon(t, icon_color)}</g>
<rect x="0.5" y="0.5" width="411" height="111" rx="10" fill="none" stroke="{t['border']}"/>
{text(116, 35, label, 14, 600, accent)}
{text(116, 63, title, 17, 600, t['text'])}
{text(116, 86, subtitle, 14, 400, t['muted'])}"""
    return svg(412, 118, f"{label}: {title}. {subtitle}", body)


# ---------------------------------------------------------------- projetos

def art_player(t, c):
    bars = ""
    for i, delay in enumerate([0, 0.3, 0.15, 0.45, 0.6]):
        bars += f'<rect class="eq" style="animation-delay:{delay}s" x="{300 + i * 12}" y="40" width="8" height="44" rx="2" fill="{c}"/>'
    return f"""<style>{REDUCED} {{.eq{{transform-box:fill-box;transform-origin:bottom;animation:eq 1.2s ease-in-out infinite alternate}}.prog{{animation:prog 8s linear infinite}}}}
@keyframes eq{{0%{{transform:scaleY(.25)}}100%{{transform:scaleY(1)}}}}@keyframes prog{{0%{{transform:scaleX(.05)}}100%{{transform:scaleX(1)}}}}</style>
<rect x="56" y="30" width="56" height="56" rx="8" fill="{c}"/><path d="M78 46v24l18-12z" fill="{t['paper']}"/>
{text(128, 52, "Tocando agora", 13, 500, t['muted'])}{text(128, 74, "Imersão React", 17, 600, t['text'])}
<rect x="56" y="102" width="300" height="5" rx="2.5" fill="{t['border']}"/><rect class="prog" style="transform-origin:56px 0" x="56" y="102" width="300" height="5" rx="2.5" fill="{c}"/>
{bars}"""


def art_browser(t, c):
    lines = ""
    widths = [150, 210, 120, 180]
    for i, w in enumerate(widths):
        lines += f'<rect class="ln" style="animation-delay:{i * 0.6}s" x="{96 + (i % 2) * 20}" y="{58 + i * 14}" width="{w}" height="7" rx="3.5" fill="{c if i % 2 == 0 else t["red_text"]}"/>'
    return f"""<style>{REDUCED} {{.ln{{transform-box:fill-box;transform-origin:left;animation:ln 6s cubic-bezier(.2,.8,.3,1) infinite}}}}
@keyframes ln{{0%{{transform:scaleX(0)}}12%,85%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}</style>
<rect x="76" y="22" width="260" height="96" rx="9" fill="{t['paper']}" fill-opacity=".08" stroke="{t['border']}"/>
<circle cx="92" cy="36" r="4" fill="{c}"/><circle cx="105" cy="36" r="4" fill="{t['gold']}"/><circle cx="118" cy="36" r="4" fill="{t['muted']}"/>
{text(88, 64, "1", 10, 400, t['faint'], family=MONO)}{text(88, 78, "2", 10, 400, t['faint'], family=MONO)}{text(88, 92, "3", 10, 400, t['faint'], family=MONO)}{text(88, 106, "4", 10, 400, t['faint'], family=MONO)}
{lines}"""


def art_server(t, c):
    return f"""<style>{REDUCED} {{.req{{animation:req 3s ease-in-out infinite}}.res{{animation:res 3s ease-in-out infinite}}.led{{animation:led 3s steps(1) infinite}}}}
@keyframes req{{0%{{transform:none;opacity:0}}5%{{opacity:1}}40%{{transform:translateX(96px);opacity:1}}45%,100%{{transform:translateX(96px);opacity:0}}}}
@keyframes res{{0%,50%{{transform:none;opacity:0}}55%{{opacity:1}}90%{{transform:translateX(-96px);opacity:1}}95%,100%{{transform:translateX(-96px);opacity:0}}}}
@keyframes led{{0%,40%{{opacity:.3}}45%,55%{{opacity:1}}60%,100%{{opacity:.3}}}}</style>
<rect x="40" y="40" width="90" height="56" rx="8" fill="none" stroke="{t['muted']}" stroke-width="2"/>{text(85, 73, "cliente", 13, 500, t['muted'], "middle")}
<rect x="282" y="30" width="90" height="34" rx="6" fill="{c}"/><rect x="282" y="70" width="90" height="34" rx="6" fill="{c}"/>
<circle class="led" cx="300" cy="47" r="4" fill="{t['gold']}"/><circle class="led" style="animation-delay:.2s" cx="300" cy="87" r="4" fill="{t['gold']}"/>
<path d="M312 47h44M312 87h44" stroke="{t['paper']}" stroke-opacity=".5" stroke-width="3" stroke-linecap="round"/>
<path d="M138 60h136M138 78h136" stroke="{t['border']}" stroke-width="2" stroke-dasharray="4 5"/>
<g class="req"><rect x="138" y="52" width="48" height="16" rx="8" fill="{t['gold']}"/>{text(162, 64, "GET", 10, 700, t['ink'], "middle", MONO)}</g>
<g class="res"><rect x="230" y="70" width="48" height="16" rx="8" fill="{t['red_text']}"/>{text(254, 82, "200", 10, 700, t['ink'], "middle", MONO)}</g>"""


def art_chart(t, c):
    heights = [30, 52, 40, 70, 58, 84]
    bars = ""
    for i, h in enumerate(heights):
        fill = c if i % 2 else t["gold"]
        bars += f'<rect class="bar" style="animation-delay:{i * 0.15:.2f}s" x="{110 + i * 34}" y="{110 - h}" width="22" height="{h}" rx="3" fill="{fill}"/>'
    return f"""<style>{REDUCED} {{.bar{{transform-box:fill-box;transform-origin:bottom;animation:grow 5s cubic-bezier(.2,.8,.3,1) infinite}}.dot{{animation:dot 5s ease-in-out infinite}}}}
@keyframes grow{{0%{{transform:scaleY(0)}}20%,85%{{transform:scaleY(1)}}100%{{transform:scaleY(0)}}}}@keyframes dot{{0%,30%{{opacity:0}}45%,85%{{opacity:1}}100%{{opacity:0}}}}</style>
<path d="M96 20v91h230" fill="none" stroke="{t['border']}" stroke-width="2"/>
{bars}
<path class="dot" d="M121 72 155 50 189 62 223 32 257 44 291 18" fill="none" stroke="{t['text']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<circle class="dot" cx="291" cy="18" r="4" fill="{t['text']}"/>"""


PROJECTS = [
    ("spotify", "Spotify — Imersão React", "Interface inspirada no Spotify, criada durante a Imersão React da Alura.", "HTML · CSS · JavaScript", art_player, "red"),
    ("imersao-dev", "Imersão Dev", "Projeto da Imersão Dev da Alura com o Google Gemini, praticando HTML, CSS e JavaScript.", "JavaScript · HTML · CSS", art_browser, "gold"),
    ("imersao-backend", "Imersão Back-end", "Projeto de back-end feito na imersão da Alura com o Google Gemini.", "JavaScript · Shell", art_server, "gold"),
    ("imersao-dados", "Imersão de Dados", "Análise de dados com Python feita na Imersão de Dados da Alura em 2025.", "Python", art_chart, "red"),
]


def project_card(t, title, description, tech, art, tone):
    panel = t["red_soft"] if tone == "red" else t["gold_soft"]
    color = t["red"] if tone == "red" else t["gold"]
    lines = wrap(description, 46)
    desc = "".join(text(24, 198 + i * 22, line, 15, 400, t["muted"]) for i, line in enumerate(lines))
    body = f"""<clipPath id="card"><rect x=".5" y=".5" width="411" height="275" rx="10"/></clipPath>
<g clip-path="url(#card)"><rect width="412" height="134" fill="{panel}"/>{art(t, color)}</g>
<rect x="0.5" y="0.5" width="411" height="275" rx="10" fill="none" stroke="{t['border']}"/>
{text(24, 170, title, 20, 600, t['text'], extra=' letter-spacing="-0.2"')}
{desc}
{text(24, 254, tech, 13, 500, t['red_text'], family=MONO)}"""
    return svg(412, 282, f"{title}. {description} {tech}", body)


# ---------------------------------------------------------------- stack

STACK = [
    ("html5", "HTML"),
    ("css", "CSS"),
    ("javascript", "JavaScript"),
    ("typescript", "TypeScript"),
    ("react", "React"),
    ("nextdotjs", "Next.js"),
    ("tailwindcss", "Tailwind"),
    ("python", "Python"),
    ("git", "Git"),
    ("github", "GitHub"),
    ("figma", "Figma"),
]


def stack_tile(t, icon, label, index):
    color = t["red_text"] if index % 2 == 0 else t["gold"]
    body = f"""<style>{REDUCED} {{.logo{{animation:lift 7s ease-in-out {index * 0.12:.2f}s infinite}}}}
@keyframes lift{{0%,14%,100%{{transform:none}}7%{{transform:translateY(-4px)}}}}</style>
<rect x="0.5" y="0.5" width="99" height="91" rx="10" fill="none" stroke="{t['border']}"/>
<g class="logo"><path transform="translate(34 18) scale(1.3333)" fill="{color}" d="{ICONS[icon]}"/></g>
{text(50, 74, label, 13, 500, t['muted'], "middle")}"""
    return svg(100, 98, label, body)


def main():
    for name, t in THEMES.items():
        for i, (slug, label, icon) in enumerate(LINKS):
            write(f"link-{slug}", name, link_card(t, label, icon, i))
        for slug, number, component, prop, title in SECTIONS:
            write(f"section-{slug}", name, section(t, number, component, prop, title))
        for slug, label, title, subtitle, icon, tone in ABOUT:
            write(f"about-{slug}", name, about_card(t, label, title, subtitle, icon, tone))
        for slug, title, description, tech, art, tone in PROJECTS:
            write(f"project-{slug}", name, project_card(t, title, description, tech, art, tone))
        for i, (icon, label) in enumerate(STACK):
            write(f"stack-{icon}", name, stack_tile(t, icon, label, i))


if __name__ == "__main__":
    main()
