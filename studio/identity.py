"""Build the hero and sign-off using the approved portrait, name contours and ink."""
from base64 import b64encode
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "identity"
TARGET = SOURCE.parent.parent / "assets" / "flagship"
PEACH, PAPER, LILAC = "#ffc597", "#fcf6f4", "#b895f1"
EASE = "cubic-bezier(.2,.75,.24,1)"
PIXEL = b64encode((SOURCE / "pixel-muath.webp").read_bytes()).decode()


def paths(name):
    svg = (SOURCE / f"{name}.svg").read_text(encoding="utf8")
    return svg.split(">", 1)[1].rsplit("</svg>", 1)[0]


def positioned(x, y, scale, artwork, attrs=""):
    return f'<g transform="translate({x} {y}) scale({scale})" {attrs}>{artwork}</g>'


def name(x, baseline, size, language, color, clipping=""):
    return positioned(x, baseline, size / 1000, paths(language+"-name"), f'fill="{color}" {clipping}')


def signature(x, y, scale):
    return positioned(x, y, scale, paths("ink"), f'color="{PEACH}"')


def emblem(x, y, scale):
    return positioned(x, y, scale, paths("ridge"), f'fill="{PAPER}"')


def styles(still, opening=False):
    rest = f'.point{{fill:{PEACH}}}'
    if still:
        return rest
    pen = f"ink 1.85s .18s {EASE} both" if opening else f"ink 1.65s .50s {EASE} both"
    tail_delay = ".77s" if opening else "1.05s"
    return rest + f"""
@media(prefers-reduced-motion:no-preference){{
.signature-stroke{{stroke-dasharray:100;animation:{pen}}}
.signature-tail{{animation-delay:{tail_delay}}}
.name-mask{{transform-box:fill-box;transform-origin:right;animation:name-in 1.15s .12s {EASE} both}}
.frame{{stroke-dasharray:100;animation:ink 1.35s {EASE} both}}
.glint{{stroke-dasharray:9 91;animation:light-pass 1.65s 2.38s {EASE} both}}
.point{{animation:seal .45s 1.70s {EASE} both}}
}}
@keyframes ink{{from{{stroke-dashoffset:100}}to{{stroke-dashoffset:0}}}}
@keyframes name-in{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
@keyframes light-pass{{0%{{opacity:0;stroke-dashoffset:8}}35%{{opacity:.76}}100%{{opacity:0;stroke-dashoffset:-85}}}}
@keyframes seal{{from{{opacity:0}}to{{opacity:1}}}}
"""


def root(w,h,title,inside,still,opening=False):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{title}</title><style>{styles(still,opening)}</style>{ink_cycle() if opening and not still else ""}{inside}</svg>
"""


def hero(mobile,still):
    if mobile:
        w,h=320,292
        sx,sy,ss=13,211,.47
        ar=name(15,133,33,"arabic",PAPER)
        en=name(14,172,44,"latin",PAPER)
        px,py,pw=151,181,165
        ex,ey,es=12,12,.41
        label = ('<text x="74" y="25" fill="#f0dce8" font-family="Arial,sans-serif" font-size="19">'
                 '<tspan>Software Engineering</tspan>'
                 '<tspan x="74" dy="23">AI Integration</tspan>'
                 '<tspan x="74" dy="23">Systems Observability</tspan></text>')
        arch="M154 292v-34a82 82 0 0 1 164 0v34"
        arc="M164 292v-34a72 72 0 0 1 144 0v34"
        guide="M15 193h108"
        mx,my,mw,mh=9,85,197,59
    else:
        w,h=960,344
        sx,sy,ss=38,246,.79
        ar=name(40,144,48,"arabic",PAPER)
        en=name(36,220,88,"latin",PAPER)
        px,py,pw=539,45,421
        ex,ey,es=35,20,.46
        label = ('<text x="107" y="54" fill="#f0dce8" font-family="Arial,sans-serif" font-size="21">'
                 'Software Engineering · AI Integration · Systems Observability</text>')
        arch="M535 344v-75a211 211 0 0 1 422 0v75"
        arc="M554 344v-75a192 192 0 0 1 384 0v75"
        guide="M39 242h458"
        mx,my,mw,mh=32,81,254,83
    ph=pw*2/3
    inside=f"""
<defs>
<radialGradient id="stage" cx=".82" cy=".69" r=".85"><stop stop-color="#473047"/><stop offset=".53" stop-color="#241830"/><stop offset="1" stop-color="#100c1d"/></radialGradient>
<linearGradient id="edge"><stop stop-color="#ffc597"/><stop offset=".65" stop-color="#b895f1"/><stop offset="1" stop-color="#6f567d"/></linearGradient>
<pattern id="grain" width="17" height="17" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".7" fill="#dcbcd9" opacity=".23"/></pattern>
<clipPath id="reveal"><rect class="name-mask" x="{mx}" y="{my}" width="{mw}" height="{mh}"/></clipPath>
</defs>
<rect width="{w}" height="{h}" rx="18" fill="url(#stage)"/>
<path d="{arch}" fill="url(#grain)" opacity=".9"/>
<g fill="none"><path d="{arch}" class="frame" pathLength="100" stroke="url(#edge)" stroke-width="1.3"/>
<path d="{arc}" stroke="#b895f1" opacity=".22"/><path d="{guide}" stroke="#a9899a" opacity=".44"/></g>
<path class="glint" d="{arch}" pathLength="100" fill="none" opacity="0" stroke="#ffe3c3" stroke-linecap="round" stroke-width="2"/>
{emblem(ex,ey,es)}
{label}
<g clip-path="url(#reveal)">{ar}</g>{en}
<g class="portrait"><image x="{px}" y="{py}" width="{pw}" height="{ph:.2f}" xlink:href="data:image/webp;base64,{PIXEL}"/></g>
{signature(sx,sy,ss)}
"""
    return root(w,h,"Muath Alsulami · معاذ السلمي — Software Engineering · AI Integration · Systems Observability",inside,still,opening=True)


def closing(mobile,still):
    w,h=(440,81) if mobile else (960,95)
    y=h/2
    axis=w*.56
    # A stepped fragment of the imprint links the horizon to the final pen stroke.
    d=f"M8 {y}h{axis-91}l13 -12 13 12h19l10 -10 9 10h18"
    ink=signature(axis+9,6,.58 if mobile else .79)
    inside=f'<rect width="{w}" height="{h}" rx="16" fill="#171129"/><path class="frame" pathLength="100" d="{d}" fill="none" stroke="#a988b9" stroke-width="1.2"/>{ink}'
    if not still:
        inside += '<style>@media(prefers-reduced-motion:no-preference){.signature-stroke{animation:none;stroke-dashoffset:0}.signature-tail{animation:underline 10s ease-in-out infinite}}@keyframes underline{0%,100%{stroke-dashoffset:100;opacity:0}5%{opacity:1}24%,76%{stroke-dashoffset:0;opacity:1}96%{stroke-dashoffset:-100;opacity:0}}</style>'
    return root(w,h,"Muath’s closing signature",inside,still)


def ink_cycle():
    return f"""
<style>
@media(prefers-reduced-motion:no-preference){{
  .signature-stroke{{stroke-dasharray:100;animation:pen 10s {EASE} infinite}}
  .signature-tail{{animation-name:tail}}
}}
@keyframes pen{{0%{{stroke-dashoffset:100;opacity:1}}5%{{stroke-dashoffset:64;opacity:1}}11%{{stroke-dashoffset:19;opacity:1}}15%,84%{{stroke-dashoffset:0;opacity:1}}87%{{stroke-dashoffset:-8;opacity:.96}}92%{{stroke-dashoffset:-66;opacity:.67}}96%{{stroke-dashoffset:-100;opacity:0}}97%,100%{{stroke-dashoffset:100;opacity:0}}}}
@keyframes tail{{0%,10%{{stroke-dashoffset:100;opacity:1}}97%,100%{{stroke-dashoffset:100;opacity:0}}19%,86%{{stroke-dashoffset:0;opacity:1}}93%{{stroke-dashoffset:-78;opacity:.60}}96%{{stroke-dashoffset:-100;opacity:0}}}}
</style>"""


def signature_replay(still):
    motion = "" if still else ink_cycle()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="320" height="114" '
            f'viewBox="0 0 320 114" role="img"><title>Muath’s handwritten signature</title>'
            f'{motion}<rect width="320" height="114" rx="16" fill="#171129"/>'
            f'{signature(14,8,.96)}</svg>\n')


def build():
    TARGET.mkdir(exist_ok=True,parents=True)
    for still in [False,True]:
        filename = "signature-replay" + ("-still" if still else "") + ".svg"
        (TARGET/filename).write_text(signature_replay(still),encoding="utf-8",newline="\n")
    for subject,render in [("hero",hero),("closing",closing)]:
        for mobile in [False,True]:
            for still in [False,True]:
                filename=subject+("-mobile" if mobile else "")+("-still" if still else "")+".svg"
                (TARGET/filename).write_text(render(mobile,still),encoding="utf-8",newline="\n")


if __name__=="__main__":
    build()

