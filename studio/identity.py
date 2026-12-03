"""Build the hero and sign-off using the approved portrait, name contours and ink."""
from base64 import b64encode
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "identity"
TARGET = SOURCE.parent.parent / "assets" / "flagship"
PEACH, PAPER, LILAC = "#ffc597", "#fcf6f4", "#b895f1"
EASE = "cubic-bezier(.2,.75,.24,1)"
PIXEL = b64encode((SOURCE / "pixel-muath.webp").read_bytes()).decode()


def paths(name):
    svg = (SOURCE / f"{name}.svg").read_text()
    return svg.split(">", 1)[1].rsplit("</svg>", 1)[0]


def positioned(x, y, scale, artwork, attrs=""):
    return f'<g transform="translate({x} {y}) scale({scale})" {attrs}>{artwork}</g>'


def name(x, baseline, size, language, color, clipping=""):
    return positioned(x, baseline, size / 1000, paths(language+"-name"), f'fill="{color}" {clipping}')


def signature(x, y, scale):
    return positioned(x, y, scale, paths("ink"), f'color="{PEACH}"')


def emblem(x, y, scale):
    return positioned(x, y, scale, paths("ridge"), f'fill="{PAPER}"')


def styles(still, reprise=False):
    rest = f'.point{{fill:{PEACH}}}'
    if still:
        return rest
    pen = (f"reprise 4.55s .12s {EASE} both" if reprise
           else f"ink 1.65s .50s {EASE} both")
    tail_delay = ".34s" if reprise else "1.05s"
    repeat_keyframes = """
@keyframes reprise{
  0%,4%{stroke-dashoffset:100}
  31%,51%{stroke-dashoffset:0}
  68%,70%{stroke-dashoffset:100}
  98%,100%{stroke-dashoffset:0}
}
""" if reprise else ""
    return rest + repeat_keyframes + f"""
@media(prefers-reduced-motion:no-preference){{
.signature-stroke{{stroke-dasharray:100;animation:{pen}}}
.signature-tail{{animation-delay:{tail_delay}}}
.name-mask{{transform-box:fill-box;transform-origin:right;animation:name-in 1.15s .12s {EASE} both}}
.frame{{stroke-dasharray:100;animation:ink 1.35s {EASE} both}}
.portrait{{animation:enter .78s .12s {EASE} both}}
.point{{animation:seal .45s 1.70s {EASE} both}}
}}
@keyframes ink{{from{{stroke-dashoffset:100}}to{{stroke-dashoffset:0}}}}
@keyframes name-in{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
@keyframes enter{{from{{opacity:.38;transform:translateY(6px)}}to{{opacity:1;transform:translateY(0)}}}}
@keyframes seal{{from{{opacity:0}}to{{opacity:1}}}}
"""


def root(w,h,title,inside,still,reprise=False):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{title}</title><style>{styles(still,reprise)}</style>{inside}</svg>
"""


def hero(mobile,still):
    if mobile:
        w,h=440,294
        sx,sy,ss=20,190,.71
        ar=name(20,113,32,"arabic",PAPER)
        en=name(19,155,41,"latin",PAPER)
        px,py,pw=223,142,217
        ex,ey,es=15,15,.39
        label = ('<text x="74" y="32" fill="#f0dce8" font-family="Arial,sans-serif" font-size="18">'
                 '<tspan>Software Engineering · AI Integration</tspan>'
                 '<tspan x="74" dy="23">· Systems Observability</tspan></text>')
        arch="M226 294v-80a106 106 0 0 1 212 0v80"
        arc="M243 294v-81a89 89 0 0 1 178 0v81"
        guide="M19 182h164"
        mx,my,mw,mh=14,64,205,61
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
{emblem(ex,ey,es)}
{label}
<g clip-path="url(#reveal)">{ar}</g>{en}
<g class="portrait"><image x="{px}" y="{py}" width="{pw}" height="{ph:.2f}" xlink:href="data:image/webp;base64,{PIXEL}"/></g>
{signature(sx,sy,ss)}
"""
    return root(w,h,"Muath Alsulami · معاذ السلمي — Software Engineering · AI Integration · Systems Observability",inside,still,reprise=True)


def closing(mobile,still):
    w,h=(440,81) if mobile else (960,95)
    y=h/2
    axis=w*.56
    # A stepped fragment of the imprint links the horizon to the final pen stroke.
    d=f"M8 {y}h{axis-91}l13 -12 13 12h19l10 -10 9 10h18"
    ink=signature(axis+9,6,.58 if mobile else .79)
    inside=f'<rect width="{w}" height="{h}" rx="16" fill="#171129"/><path class="frame" pathLength="100" d="{d}" fill="none" stroke="#a988b9" stroke-width="1.2"/>{ink}'
    return root(w,h,"Muath’s closing signature",inside,still)


def build():
    TARGET.mkdir(exist_ok=True,parents=True)
    for subject,render in [("hero",hero),("closing",closing)]:
        for mobile in [False,True]:
            for still in [False,True]:
                filename=subject+("-mobile" if mobile else "")+("-still" if still else "")+".svg"
                (TARGET/filename).write_text(render(mobile,still),encoding="utf-8",newline="\n")


if __name__=="__main__":
    build()

