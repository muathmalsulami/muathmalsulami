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

def arrow(x,y,color,left=False):
    return at(x,y,path('M5 -4 0 0 5 4' if left else 'M-5 -4 0 0 -5 4',color,2.2))

def logo(name,x,y,size):
    raw=(MARKS/(name+'.svg')).read_text(encoding='utf8').strip()
    return re.sub(r'<svg\b',f'<svg x="{x}" y="{y}" width="{size}" height="{size}"',raw,count=1)

def plate(w,h,bg,body,title,desc,animated):
    css='' if not animated else """<style>@media(prefers-reduced-motion:no-preference){
    .lift{animation:rise .72s cubic-bezier(.2,.75,.24,1) var(--delay) both}
    .swipe{animation:sheet .95s cubic-bezier(.2,.75,.24,1) var(--delay) both}
    .settle{animation:settle .95s cubic-bezier(.2,.75,.24,1) var(--delay) both}
    .draw{stroke-dasharray:1;animation:ink .85s cubic-bezier(.35,.09,.24,1) var(--delay) both}
    }@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
    @keyframes sheet{from{opacity:.1;transform:translateX(18px)}to{opacity:1;transform:translateX(0)}}
    @keyframes settle{from{opacity:.12;transform:translateX(-18px)}to{opacity:1;transform:translateX(0)}}
    @keyframes ink{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}</style>"""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{title}</title><desc id="desc">{desc}</desc>{css}{rect(0,0,w,h,bg,16)}{body}</svg>\n')

def interface(x,y,mobile):
    w,h=(124,78) if mobile else (186,94)
    shell=rect(0,0,w,h,"#251e36",10,"#8a7599")+path(f'M0 21H{w}',"#66576f",1)
    shell+=rect(10,9,28,3,PEACH,1.5)+rect(11,32,w*.41,4,"#a79aae",2)
    shell+=rect(11,41,w*.24,3,"#6e607f",1.5)
    shell+=reveal(rect(11,h-21,w-22,12,"#373044",3)+path(f'M18 {h-15}h{w*.46}',MINT,2.1),2.8)
    return at(x,y,reveal(shell,.12))

def model(x,y,r):
    rings=''.join(f'<ellipse cx="0" cy="{dy}" rx="{r}" ry="{r*.34}" fill="#30253e" stroke="{c}" stroke-width="1.4"/>' for dy,c in [(14,'#70577f'),(7,'#8f70a6'),(0,LAVENDER)])
    rings+=path(f'M{-r*.48} 0l{r*.31} {-r*.10} {r*.25} {r*.16} {r*.34} {-r*.13}',PEACH,2)
    return at(x,y,reveal(rings,1.18))

def numoo(m):
    w,h=(390,258) if m else (900,228)
    caption='How a prediction reaches the app'
    body=text(20 if m else 34,34,caption,22,PAPER,'serif')
    if not m:
        body+=text(w-34,34,'REST',15,PEACH,'mono','end')
    a,b,c=(20,199,322) if m else (45,431,743)
    y=101 if m else 95
    iw=124 if m else 186
    body+=interface(a,y-31,m)
    body+=model(c,y+9,33 if m else 59)
    gap=31 if m else 45
    body+=at(b,y+8,reveal(path(f'M{-gap} 0 0 {-gap*.65} {gap} 0 0 {gap*.65}Z',PEACH,2)+text(0,5,'API',15,PEACH,'mono','middle'),.60))
    body+=draw(f'M{a+iw} {y+8}H{b-gap}',PEACH,.48)+reveal(arrow(b-gap-2,y+8,PEACH),.92)
    body+=draw(f'M{b+gap} {y+8}H{c-(33 if m else 59)}',PEACH,.98)+reveal(arrow(c-(35 if m else 61),y+8,PEACH),1.42)
    by=194 if m else 178
    body+=text(a+iw/2,61,'Application',16,PAPER,'sans','middle')+text(b,61,'Flask',16,PAPER,'sans','middle')+text(c,61,'Team model',16,PAPER,'sans','middle')
    body+=draw(f'M{c} {y+40}V{by-12}q0 12 -12 12H{b+36}',MINT,1.80)
    body+=reveal(arrow(b+36,by,MINT,True),2.18)
    body+=reveal(at(b,by,rect(-30,-13,60,26,PANEL,6,MINT)+text(0,5,'Flask',15,MINT,'sans','middle')),2.12)
    body+=draw(f'M{b-31} {by}H{a+iw/2+12}q-12 0 -12 -12V{y+(48 if m else 64)}',MINT,2.35)
    body+=reveal(at(a+iw/2,y+(48 if m else 64),path('M-4 5 0 0 4 5',MINT)),2.82)
    body+=reveal(text(w/2,h-19,'Prediction response',16,MINT,'sans','middle'),2.65)
    return w,h,DARK,body,'Numoo • Request and response','Conceptual flow. The interface asks Flask for a prediction. Flask calls the team model and returns the prediction to the interface.'

def metric_trace(x,y):
    return at(x,y,draw('M0 12h12l6 -7 7 9 8 -15 7 19 8 -8h8','#486c68',.35,2))

def ncm(m):
    w,h=(390,264) if m else (900,236)
    bg='#eeebe4'; primary='#30253b'; violet='#644889'; teal='#346a65'
    body=text(20 if m else 34,34,'Two signals, one dashboard',22,primary,'serif')
    if not m:
        body+=text(w-34,34,'CO-OP LAB DIAGRAM',13,'#675c6a','mono','end')
    if m:
        body+=text(20,69,'Host metrics',16,primary)+text(20,132,'Service logs',16,primary)
        body+=draw('M20 83h16l6 -5 8 8 10 -13 6 10h30',teal,.2)+draw('M20 148h76',violet,.68)
        body+=reveal(text(105,89,'Node Exporter',16,teal),.55)
        body+=reveal(logo('loki',107,137,20)+text(135,155,'Loki',18,primary),.87)
        body+=draw('M215 85h32',teal,.75)+reveal(arrow(247,85,teal),1.2)
        body+=reveal(logo('prometheus',256,70,24)+text(287,89,'Prometheus',15,primary),1)
        # Both sources enter one junction; the final arrow touches the Grafana capsule.
        body+=draw('M319 101v62q0 10 -10 10h-94',teal,1.48)
        body+=draw('M172 149h33q10 0 10 10v14',violet,1.3)
        body+=reveal('<circle cx="215" cy="173" r="3.5" fill="#493d56"/>',1.85)
        body+=draw('M215 173v15',primary,1.79)
        body+=reveal(at(215,188,path('M-4 -5 0 0 4 -5',primary)),2.10)
        body+=reveal(rect(146,189,138,39,'#fffbf8',8,'#b7aab7')+logo('grafana',158,195,26)+text(195,215,'Grafana',21,primary,'serif'),1.92)
        body+=text(20,248,'Co-op lab diagram · synthetic signals',15,'#554958')
    else:
        body+=text(35,89,'Host metrics',21,primary)+metric_trace(34,96)
        body+=text(35,162,'Service logs',21,primary)+path('M36 175h28m6 0h13m5 0h21',violet,2)
        for route,col,t in [('M167 83h66',teal,.32),('M379 83h72',teal,.96),('M167 155h284',violet,.70)]:
            body+=draw(route,col,t)
        body+=reveal(text(246,90,'Node Exporter',20,primary),.50)
        body+=reveal(logo('prometheus',466,64,34)+text(513,89,'Prometheus',21,primary),1.12)
        body+=reveal(logo('loki',466,137,31)+text(513,162,'Loki',21,primary),.82)
        body+=draw('M644 83h22q14 0 14 14v8q0 13 13 13h25',teal,1.43)
        body+=draw('M567 155h99q14 0 14 -14v-9q0 -14 13 -14h25',violet,1.35)
        body+=reveal(arrow(716,118,teal)+logo('grafana',733,98,37)+text(780,125,'Grafana',23,primary,'serif'),1.94)
        body+=text(35,212,'PromQL for metrics',16,teal)+text(246,212,'Loki for logs',16,violet)
    return w,h,bg,body,'Monitoring and logging paths','Conceptual co-op stack. Host metrics go through Node Exporter and Prometheus to Grafana. Service logs reach Grafana through Loki.'

def capture(name,x,y,w,h):
    raster=b64encode((SOURCES/(name+'.webp')).read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/webp;base64,{raster}"/>'

def portfolio(m):
    w,h=(390,286) if m else (900,302)
    body=text(19 if m else 32,34,'Arabic and English layouts' if m else 'One layout, two reading directions',22,PAPER,'serif')
    if m:
        # Interleave rectangular prints rather than shrinking two desktop hero screens to half-width.
        body+=reveal(capture('ar',18,49,206,120)+text(249,85,'العربية',23,PEACH)+text(249,112,'←  RTL',16,MUTED,'mono'),.14,'swipe')
        body+=reveal(capture('en',166,155,205,119)+text(20,202,'English',22,PAPER,'serif')+text(20,230,'LTR  →',16,MUTED,'mono'),.65,'settle')
    else:
        body+=reveal(capture('ar',31,51,393,211),.14,'swipe')
        body+=reveal(capture('en',476,51,393,211),.55,'settle')
        body+=text(33,283,'العربية',20,PEACH)+text(424,283,'←  RTL',15,MUTED,'mono','end')
        body+=text(476,283,'English',21,PAPER,'serif')+text(866,283,'LTR  →',15,MUTED,'mono','end')
        body+=draw('M449 72v178', '#72627d',.25,1)
    return w,h,DARK,body,'The published bilingual portfolio','Captured views of Muath’s published portfolio hero in Arabic dark mode and English light mode.'

if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    for name,compose in [('numoo',numoo),('ncm',ncm),('portfolio',portfolio)]:
        for mobile in (False,True):
            args=compose(mobile)
            for animated in (False,True):
                filename=name+('-mobile' if mobile else '')+('' if animated else '-still')+'.svg'
                (OUT/filename).write_text(plate(*args,animated),encoding='utf8')
