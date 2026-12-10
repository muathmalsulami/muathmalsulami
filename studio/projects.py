"""Render the three evidence plates from self-contained sources. Run with Python 3."""
from base64 import b64encode
from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "studio/case-sources"
MARKS = ROOT / "studio/skill-marks"
OUT = ROOT / "assets/flagship"
PEACH, LAVENDER, MINT = "#ffc597", "#c4a2f3", "#a5e3c8"
PAPER, INK, MUTED = "#fcf6f4", "#2b2037", "#d4c8df"
DARK, PANEL = "#100c20", "#201931"

def text(x, y, label, size=18, color=PAPER, font="sans", align="start"):
    fonts = {"sans":"Arial, sans-serif","serif":"Georgia, serif","mono":"Consolas, monospace"}
    return f'<text x="{x}" y="{y}" text-anchor="{align}" fill="{color}" font-family="{fonts[font]}" font-size="{size}">{escape(label)}</text>'

def rect(x,y,w,h,fill,r=0,stroke='none'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'

def path(d,color,width=2,extra=''):
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="none" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def at(x,y,inside):
    return f'<g transform="translate({x} {y})">{inside}</g>'

def reveal(content,delay,style='lift'):
    return f'<g class="{style}" style="--delay:{delay}s">{content}</g>'

def draw(d,color,delay,thickness=2.4):
    return path(d,color,thickness,f'pathLength="1" class="draw" style="--delay:{delay}s"')

def packet(d, color, delay, duration=.7, pattern=".06 1"):
    # One short lit segment traverses the real connection, then clears it.
    return path(d,color,5,f'opacity="0" pathLength="1" stroke-dasharray="{pattern}" class="packet" style="--delay:{delay}s;--duration:{duration}s"')

def arrow(x,y,color,left=False):
    return at(x,y,path('M5 -4 0 0 5 4' if left else 'M-5 -4 0 0 -5 4',color,2.2))

def logo(name,x,y,size):
    raw=(MARKS/(name+'.svg')).read_text(encoding='utf8').strip()
    return re.sub(r'<svg\b',f'<svg x="{x}" y="{y}" width="{size}" height="{size}"',raw,count=1)

def plate(w,h,bg,body,title,desc,animated):
    css='' if not animated else """<style>@media(prefers-reduced-motion:no-preference){
    .lift{animation:rise .72s cubic-bezier(.2,.75,.24,1) var(--delay) both}
    .packet{animation:transit var(--duration) cubic-bezier(.3,.03,.6,.98) var(--delay) both}
    .receipt{transform-box:fill-box;transform-origin:center;animation:receipt .48s ease-out var(--delay) both}
    .rtl,.ltr{transform-box:fill-box}
    .rtl{animation:readRTL 1.45s cubic-bezier(.2,.75,.24,1) var(--delay) both}
    .ltr{animation:readLTR 1.45s cubic-bezier(.2,.75,.24,1) var(--delay) both}

    .draw{stroke-dasharray:1;animation:ink .85s cubic-bezier(.35,.09,.24,1) var(--delay) both}
    }@keyframes receipt{0%{opacity:0;transform:scale(.65)}28%{opacity:.8}100%{opacity:0;transform:scale(1.6)}}@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
    @keyframes transit{0%{opacity:0;stroke-dashoffset:.08}12%{opacity:1}86%{opacity:1}100%{opacity:0;stroke-dashoffset:-1}}
    @keyframes readRTL{from{clip-path:inset(0 0 0 97%)}to{clip-path:inset(0 0 0 0)}}
    @keyframes readLTR{from{clip-path:inset(0 97% 0 0)}to{clip-path:inset(0 0 0 0)}}
    @keyframes ink{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}</style>"""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{title}</title><desc id="desc">{desc}</desc>{css}{rect(0,0,w,h,bg,16)}{body}</svg>\n')

def interface(x,y):
    w,h=186,94
    shell=rect(0,0,w,h,"#251e36",10,"#8a7599")+path(f'M0 21H{w}',"#66576f",1)
    shell+=rect(10,9,28,3,PEACH,1.5)+rect(11,32,w*.41,4,"#a79aae",2)
    shell+=rect(11,41,w*.24,3,"#6e607f",1.5)
    shell+=reveal(rect(11,h-29,w-22,23,"#294137",5)+text(19,h-12,"Prediction received",15,MINT),3.2)
    return at(x,y,reveal(shell,.12))

def model(x,y,r):
    rings=''.join(f'<ellipse cx="0" cy="{dy}" rx="{r}" ry="{r*.34}" fill="#30253e" stroke="{c}" stroke-width="1.4"/>' for dy,c in [(14,'#70577f'),(7,'#8f70a6'),(0,LAVENDER)])
    rings+=path(f'M{-r*.48} 0l{r*.31} {-r*.10} {r*.25} {r*.16} {r*.34} {-r*.13}',PEACH,2)
    return at(x,y,reveal(rings,1.18))

def mobile_numoo():
    w,h=260,258
    body=text(14,27,"Numoo · prediction flow",20,PAPER,"serif")
    # Each node uses the same visual vocabulary as its desktop counterpart.
    screen=rect(-9,-7,18,14,PANEL,3,PEACH)+path("M-8 -2H8",PEACH,1.3)
    api=path("M-9 0 0-7 9 0 0 7Z",PEACH,1.6)
    layers="".join(f'<ellipse cy="{dy}" rx="8" ry="3" fill="{PANEL}" stroke="{LAVENDER}" stroke-width="1.3"/>' for dy in (4,0,-4))
    nodes=[(62,"App interface",PEACH,screen,.1),(122,"Flask REST API",PEACH,api,.6),
           (182,"Team model",LAVENDER,layers,1.1)]
    for y,label,color,icon,delay in nodes:
        node=rect(48,y-17,186,31,PANEL,7,"#736281")
        node+=at(67,y-1,icon)+text(85,y+4,label,15,color)
        body+=reveal(node,delay)
    for y,delay in [(79,.3),(139,.85)]:
        body+=draw(f"M138 {y}v23",PEACH,delay)+reveal(at(138,y+23,path("M-4 -5 0 0 4 -5",PEACH)),delay+.35)
    body+=draw("M48 181H32q-8 0 -8 -8v-43q0 -8 8 -8h16",MINT,1.7)
    body+=reveal(arrow(46,122,MINT),2.15)
    body+=draw("M48 118H25q-8 0 -8 -8V70q0 -8 8 -8h21",MINT,2.25)
    body+=reveal(arrow(46,62,MINT),2.68)
    body+=text(16,221,"↓ Request",15,PEACH)
    body+=reveal(rect(101,204,145,25,"#294137",6)+text(174,221,"Prediction received",15,MINT,"sans","middle"),3.18)
    body+=text(16,247,"My interface and API · schematic",14,MUTED)
    for d,color,t in [("M138 79v23",PEACH,.35),("M138 139v23",PEACH,1.0),("M48 181H32q-8 0 -8 -8v-43q0 -8 8 -8h16",MINT,1.80),("M48 118H25q-8 0 -8 -8V70q0 -8 8 -8h21",MINT,2.52)]:
        body+=packet(d,color,t)
    body+=draw("M214 60l3 3 6-7",MINT,3.23,2)
    return w,h,DARK,body,"Numoo integration","The request moves from the interface through Flask to the team model. The prediction returns through Flask to the interface."

def numoo(m):
    if m:
        return mobile_numoo()
    w,h=900,228
    caption='How a prediction reaches the app'
    body=text(34,34,caption,22,PAPER,'serif')
    body+=text(w-34,34,'CONCEPTUAL API FLOW',15,PEACH,'mono','end')
    a,b,c=45,431,743
    y=95
    iw=186
    body+=interface(a,y-31)
    body+=model(c,y+9,59)
    gap=45
    body+=at(b,y+8,reveal(path(f'M{-gap} 0 0 {-gap*.65} {gap} 0 0 {gap*.65}Z',PEACH,2)+text(0,5,'API',15,PEACH,'mono','middle'),.60))
    body+=draw(f'M{a+iw} {y+8}H{b-gap}',PEACH,.48)+reveal(arrow(b-gap-2,y+8,PEACH),.92)
    body+=draw(f'M{b+gap} {y+8}H{c-59}',PEACH,.98)+reveal(arrow(c-61,y+8,PEACH),1.42)
    by=178
    body+=text(a+iw/2,61,'My interface',16,PAPER,'sans','middle')+text(b,61,'My Flask API',16,PAPER,'sans','middle')+text(c,61,'Team model',16,PAPER,'sans','middle')
    body+=draw(f'M{c} {y+40}V{by-12}q0 12 -12 12H{b+36}',MINT,1.80)
    body+=reveal(arrow(b+36,by,MINT,True),2.18)
    body+=reveal(at(b,by,rect(-30,-13,60,26,PANEL,6,MINT)+text(0,5,'Flask',15,MINT,'sans','middle')),2.12)
    body+=draw(f'M{b-31} {by}H{a+iw/2+12}q-12 0 -12 -12V{y+64}',MINT,2.35)
    body+=reveal(at(a+iw/2,y+64,path('M-4 5 0 0 4 5',MINT)),2.82)
    body+=reveal(text(w/2,h-19,'Prediction response',16,MINT,'sans','middle'),2.65)
    for d,color,t in [(f"M{a+iw} {y+8}H{b-gap}",PEACH,.38),(f"M{b+gap} {y+8}H{c-59}",PEACH,1.02),(f"M{c} {y+40}V{by-12}q0 12 -12 12H{b+36}",MINT,1.80),(f"M{b-31} {by}H{a+iw/2+12}q-12 0 -12 -12V{y+64}",MINT,2.54)]:
        body+=packet(d,color,t)
    body+=draw(f"M{a+iw-29} {y+42}l4 4 8-9",MINT,3.35,2)
    return w,h,DARK,body,'Numoo • Request and response','Conceptual flow. The interface asks Flask for a prediction. Flask calls the team model and returns the prediction to the interface.'

def exchange(x,y,width,actor,target,request,response,tint,delay,icon,kind):
    # Arrowheads identify the caller and responder even when motion is disabled.
    ink="#30253b"
    left,right=12,width-12
    # The return paths distinguish an individual sample, a series and log records.
    shapes={"sample":".016 .026 .016 .026 .016 1","series":".04 .018 .028 .018 .014 1","logs":".09 .02 .045 1"}
    content=logo(icon,left,0,20)
    content+=text(left+25,16,actor,15,ink)+text(right,16,target,15,ink,"sans","end")
    for baseline,label,start,end,colour,t in [
        (47,request,left,right,tint,delay),
        (78,response,right,left,ink,delay+.38),
    ]:
        content+=text(width/2,baseline-7,label,14,colour,"sans","middle")
        content+=draw(f"M{start} {baseline}H{end}",colour,t,1.7)
        content+=reveal(arrow(end,baseline,colour,end<start),t+.28)
    content+=packet(f"M{left} 47H{right}",tint,delay+.15,.62)
    content+=packet(f"M{right} 78H{left}",ink,delay+.85,.78,shapes[kind])
    # The caller receives the returning sample, series or log entry.
    content+=f'<circle class="receipt" style="--delay:{delay+1.56}s" cx="{left}" cy="78" r="4" fill="none" stroke="{tint}" opacity="0"/>'
    return at(x,y,content)

def ncm(m):
    w,h=(260,363) if m else (900,190)
    primary="#30253b"
    body=rect(0,0,w,47 if m else 52,"#342a3a",12)
    body+=text(14 if m else 28,28 if m else 35,"Reading metrics and logs",20 if m else 26,"#fcf6f4","serif")
    if not m:
        body+=text(874,35,"CO-OP LAB · CONCEPTUAL",14,"#e0ccdb","mono","end")
    lanes=[
        ("Prometheus","Node Exporter","Scrape request","Host metrics","#38695e",.10,"prometheus","sample"),
        ("Grafana","Prometheus","PromQL query","Metric series","#38695e",1.18,"grafana","series"),
        ("Grafana","Loki","Log query","Matching log entries","#694784",2.25,"grafana","logs"),
    ]
    for i,lane in enumerate(lanes):
        x,y,width=(5,52+i*97,250) if m else (18+i*293,68,278)
        body+=exchange(x,y,width,*lane)
        if i<2:
            body+=path(f"M17 {y+89}h226" if m else f"M{x+285} 62v98","#c8c0c6",1)
    if m:
        body+=text(15,349,"Conceptual co-op lab diagram",14,"#58505e")
    return w,h,"#f3eee8",body,"Monitoring queries and responses","Prometheus scrapes Node Exporter for host metrics. Grafana queries Prometheus for metric series and Loki for log entries. These are conceptual data exchanges."

def capture(name,x,y,w,h):
    raster=b64encode((SOURCES/(name+'.webp')).read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/webp;base64,{raster}"/>'

def portfolio(m):
    w,h=(260,372) if m else (900,257)
    body=text(14 if m else 24,27 if m else 33,"One project, two languages",18 if m else 25,PAPER,"serif")
    # A paired spread for the home views, then a readable detail of the actual result.
    for i,(lang,label) in enumerate([("ar","RTL"),("en","LTR")]):
        x,y=(14+47*i,40+98*i) if m else (23+267*i,56)
        width,height=(175,94) if m else (254,146)
        body+=reveal(capture(lang,x,y,width,height),.12+i*.38,"rtl" if i==0 else "ltr")
        label_x=(201 if i==0 else 14) if m else x
        body+=text(label_x,y+height/2+5 if m else y+height+18,label,14,PEACH,"mono")
    x,y=(14,240) if m else (574,50)
    body+=text(x,y+17,"Finding Numoo",17 if m else 21,MINT,"serif")
    width,height=(232,108) if m else (297,140)
    body+=reveal(capture("search",x,y+24,width,height),1.05,"rtl")
    return w,h,DARK,body,"The bilingual portfolio","Published Arabic and English home views and a magnified detail of the actual Numoo search result."

def exchanges(m):
    # Small score for replay. One rail per service pair instead of another full card.
    w,h=(260,316) if m else (900,166)
    body=""
    lanes=[
        ("Numoo","Interface → Flask → model","Prediction",PEACH),
        ("Scrape","Prometheus → Node Exporter","Host metrics",MINT),
        ("PromQL","Grafana → Prometheus","Metric series",MINT),
        ("Log query","Grafana → Loki","Log entries",LAVENDER),
    ]
    for i,(title,route,result,color) in enumerate(lanes):
        x,y=(13,8+i*76) if m else (24+(i%2)*445,7+(i//2)*78)
        span=230 if m else 395
        row=text(0,16,title,15,color)+text(span,16,result,14,PAPER,"sans","end")
        row+=text(0,41,route,15,MUTED)
        for dy,start,end,delay in [(52,2,span,i*.85),(62,span,2,i*.85+.8)]:
            d=f"M{start} {dy}H{end}"
            row+=path(d,"#796c80",1)+arrow(end,dy,color,end<start)+packet(d,color,delay,.65)
        body+=at(x,y,row)
    return w,h,DARK,body,"Exchange study","Requests travel right and responses return left. Conceptual flows."

if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    for name,compose in [('numoo',numoo),('ncm',ncm),('portfolio',portfolio),('exchanges',exchanges)]:
        for mobile in (False,True):
            args=compose(mobile)
            for animated in (False,True):
                filename=name+('-mobile' if mobile else '')+('' if animated else '-still')+'.svg'
                svg=plate(*args,animated)
                if name in {"exchanges", "numoo", "ncm"} and animated:
                    cycle="""<style>@media(prefers-reduced-motion:no-preference){
                    .packet{animation:exchange 5s ease-in-out var(--delay) infinite}
                    }@keyframes exchange{0%{opacity:0;stroke-dashoffset:.08}
                    2%,8%{opacity:1}11%,100%{opacity:0;stroke-dashoffset:-1}}</style>"""
                    svg=svg.removesuffix("</svg>\n")+cycle+"</svg>\n"
                if name == "portfolio" and animated:
                    cycle="""<style>@media(prefers-reduced-motion:no-preference){
                    .rtl,.ltr{animation:focus-image 9s ease-in-out var(--delay) infinite}
                    }@keyframes focus-image{0%,100%{opacity:.78}25%,78%{opacity:1}}</style>"""
                    svg=svg.removesuffix("</svg>\n")+cycle+"</svg>\n"
                (OUT/filename).write_text(svg,encoding="utf8",newline="\n")
