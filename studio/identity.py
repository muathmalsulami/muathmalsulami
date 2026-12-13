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


def layer(asset,x,y,width,height,attrs=""):
    src=b64encode((SOURCE/(asset+'.webp')).read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{width}" height="{height}" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/webp;base64,{src}" {attrs}/>'

def panorama(w,h,opacity):
    return f"""<defs>
    <clipPath id="bounds"><rect width="{w}" height="{h}" rx="16"/></clipPath>
    <linearGradient id="dusk" x2="0" y2="1"><stop stop-color="#140e2a" stop-opacity=".94"/><stop offset=".6" stop-color="#22143a" stop-opacity=".46"/><stop offset="1" stop-color="#0f0a21" stop-opacity=".24"/></linearGradient>
    <linearGradient id="fade" x2="0" y2="1"><stop offset=".52" stop-color="white"/><stop offset="1" stop-color="black"/></linearGradient>
    <linearGradient id="side"><stop stop-color="black"/><stop offset=".17" stop-color="white"/><stop offset=".84" stop-color="white"/><stop offset="1" stop-color="black"/></linearGradient>
    <linearGradient id="topfade" x2="0" y2="1"><stop stop-color="black"/><stop offset=".065" stop-color="white"/></linearGradient>
    <mask id="top" maskContentUnits="objectBoundingBox"><rect width="1" height="1" fill="url(#topfade)"/></mask>
    <mask id="soft" maskContentUnits="objectBoundingBox"><rect width="1" height="1" fill="url(#side)"/></mask>
    <mask id="base"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask></defs>
    <g clip-path="url(#bounds)"><rect width="{w}" height="{h}" fill="#120d22"/>
    {layer('makkah',0,h-w*.563,w,w*.563,f'opacity="{opacity}"')}
    <rect width="{w}" height="{h}" fill="url(#dusk)"/></g>"""

def hero(mobile,still):
    w,h=(320,345) if mobile else (960,356)
    body=panorama(w,h,.72)
    if mobile:
        body+=emblem(12,13,.4)
        labels=['Software Engineering','AI Integration','Systems Observability']
        body+=''.join(f'<text x="72" y="{24+i*22}" fill="#f4e3ef" font-family="Arial,sans-serif" font-size="18">{s}</text>' for i,s in enumerate(labels))
        body+=name(14,115,31,'arabic',PAPER)+name(13,151,40,'latin',PAPER)
        vx,vy,vw,px,py,pw=137,151,188,60,224,180
        sx,sy,ss=12,167,.42
    else:
        body+=emblem(33,23,.48)
        body+='<text x="103" y="55" fill="#f4e3ef" font-family="Arial,sans-serif" font-size="18.5">Software Engineering · AI Integration · Systems Observability</text>'
        body+=name(35,140,50,'arabic',PAPER)+name(31,217,84,'latin',PAPER)
        vx,vy,vw,px,py,pw=636,0,324,450,145,315
        sx,sy,ss=34,241,.82
    body+='<g clip-path="url(#bounds)">'
    body+='<g mask="url(#base)"><g mask="url(#top)">'+layer('vr',vx,vy,vw,vw*.896,'mask="url(#soft)"')+'</g></g>'
    route='M13 291Q51 238 142 272T307 213' if mobile else 'M315 321C430 150 582 318 723 245Q834 210 915 124'
    body+=f'<path d="{route}" fill="none" stroke="#fbc697" stroke-opacity=".42"/><path d="{route}" pathLength="100" fill="none" stroke="#ffe2ae" stroke-width="2" stroke-linecap="round" class="light" opacity="0"/>'
    body+=layer('pixel-muath',px,py,pw,pw*2/3)+'</g>'+signature(sx,sy,ss)
    if not still:
        body+='<style>@media(prefers-reduced-motion:no-preference){.light{stroke-dasharray:7 93;animation:horizon 5s ease-in-out infinite}}@keyframes horizon{0%{stroke-dashoffset:8;opacity:0}18%,63%{opacity:.98}86%,100%{stroke-dashoffset:-93;opacity:0}}</style>'
    return root(w,h,"Muath Alsulami · معاذ السلمي — Software Engineering · AI Integration · Systems Observability",body,still,opening=True)

def closing(mobile,still):
    w,h=(440,81) if mobile else (960,95)
    y=h/2
    axis=w*.56
    # A stepped fragment of the imprint links the horizon to the final pen stroke.
    d=f"M8 {y}h{axis-91}l13 -12 13 12h19l10 -10 9 10h18"
    ink=signature(axis+9,6,.58 if mobile else .79)
    inside=panorama(w,h,.83)+f'<path class="frame" pathLength="100" d="{d}" fill="none" stroke="#a988b9" stroke-width="1.2"/>{ink}'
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

