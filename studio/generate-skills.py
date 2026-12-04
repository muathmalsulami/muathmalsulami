"""Generate the capability folio and career timeline from the local portfolio marks."""
from html import escape
from pathlib import Path
import re

STUDIO = Path(__file__).resolve().parent
OUT = STUDIO.parent / "assets/flagship"
ATLAS = [
    ("AI integration", "Numoo · academic capstone", "Serve a prediction through an application API.", [
        ("python", "Python"), ("flask", "Flask")], "#ffc597"),
    ("Systems & observability", "NCM · practical co-op", "Query host metrics and inspect service logs.", [
        ("docker", "Docker"), ("prometheus", "Prometheus"), ("grafana", "Grafana"), ("loki", "Loki")], "#ccb0f6"),
    ("Software engineering", "Portfolio · published site", "Build and test bilingual navigation.", [
        ("html", "HTML"), ("css", "CSS"), ("javascript", "JavaScript")], "#ffc597"),
    ("Development workflow", "Portfolio · reviewed changes", "Trace a change from commit to deployment.", [
        ("git", "Git"), ("github", "GitHub")], "#ccb0f6"),
]
def text(x, y, label, size, color, *, serif=False, weight=400, mono=False):
    family = "Georgia,serif" if serif else ("ui-monospace,Consolas,monospace" if mono else "Arial,sans-serif")
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" font-weight="{weight}">{escape(label)}</text>'

def motion(still):
    if still:
        return ""
    return """<style>@media(prefers-reduced-motion:no-preference){
      .trace{stroke-dasharray:1;animation:trace 1.25s cubic-bezier(.2,.75,.24,1) var(--t,0s) both}
      .arrive{animation:arrive .64s cubic-bezier(.2,.75,.24,1) var(--t,0s) both}
      .packet{animation:transfer 3.6s cubic-bezier(.45,0,.25,1) both}
      .piece{animation:assemble 1.25s var(--t,0s) cubic-bezier(.2,.75,.24,1) both}
      .signal{stroke-dasharray:12 100;animation:sweep 2.6s .42s ease-in-out both}
      .imprint{transform-box:fill-box;transform-origin:center;animation:imprint .95s var(--t,0s) ease-out both}
      
      }@keyframes trace{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
      @keyframes arrive{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
      @keyframes transfer{0%,8%{transform:translateX(0)}40%,65%{transform:translateX(57px)}92%,100%{transform:translateX(0)}}
      @keyframes assemble{from{transform:translateY(-7px);opacity:.2}to{transform:translateY(0);opacity:1}}
      @keyframes sweep{0%{stroke-dashoffset:12;opacity:0}25%{opacity:1}100%{stroke-dashoffset:-100;opacity:0}}
      @keyframes imprint{from{transform:scale(1.15);opacity:0}to{transform:scale(1);opacity:1}}</style>"""

def line(d, color, time, width=1.6):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" pathLength="1" class="trace" style="--t:{time}s"/>'

def logo(name,x,y,size):
    source=(STUDIO/"skill-marks"/f"{name}.svg").read_text()
    view=re.search(r'viewBox="([^"]+)"',source)[1]
    body=source[source.index(">",source.index("<svg"))+1:source.rindex("</svg>")]
    body=re.sub(r"<title>.*?</title>", "",body,flags=re.S)
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{view}">{body}</svg>'

def motif(index, accent):
    ink = "#dfcfe8"
    if index == 0:
        return f'<path d="M4 13H64" stroke="{accent}"/><g fill="{ink}"><circle cx="4" cy="13" r="3"/><path d="m62 7 7 6-7 6-7-6Z"/></g><rect class="packet" x="2" y="9" width="7" height="7" rx="2" fill="{accent}"/>'
    if index == 1:
        d = "M0 16h14l4-7 6 16 7-22 7 13h29"
        return f'<path d="{d}" fill="none" stroke="#a894b3"/><path class="signal" d="{d}" fill="none" pathLength="100" stroke="#b4efda" stroke-width="3"/>'
    if index == 2:
        return "".join(f'<path class="piece" style="--t:{i*.28}s" d="m{x} {y} 14-6 14 6-14 6Z" fill="{color}"/>' for i,(x,y,color) in enumerate([(2,18,"#785c8c"),(14,12,"#b895dd"),(26,6,"#f0c5a8")]))
    return (line("M3 18H64",ink,0) + line("M11 18C24 18 18 4 32 4H39C49 4 43 18 58 18",accent,.55,2)
            + '<g fill="#e3c9ef"><circle cx="11" cy="18" r="3"/><circle cx="35" cy="4" r="3"/><circle class="imprint" style="--t:1.5s" cx="58" cy="18" r="4"/></g>')

def capabilities(mobile,still):
    width = 254 if mobile else 940
    rows = [0,2,1,3]
    unit = 122 if mobile else 153
    height = unit * (4 if mobile else 2) + 16 + (30 if mobile else 0)
    body=[f'<rect width="{width}" height="{height}" rx="15" fill="#191224"/>']
    for pos,index in enumerate(rows):
        title,proof,detail,marks,accent=ATLAS[index]
        x,y=(10,10+unit*pos+(30 if pos == 3 else 0)) if mobile else (22+(pos%2)*465,15+(pos//2)*unit)
        group=[text(0,15,proof,13 if mobile else 15,accent),text(0,46,title,23 if mobile else 29,"#fcf6f4",serif=True)]
        group.append(f'<g transform="translate({171 if mobile else 345} 1) scale({.83 if mobile else 1})">{motif(index,accent)}</g>')
        if not mobile:
            group.append(text(0,72,detail,16,"#d9cddd"))
        paired = mobile and index == 1
        step=73 if mobile else 80
        for j,(key,label) in enumerate(marks):
            cx=step*j+24
            yy=54 if mobile else 81
            if paired:
                cx = 15 + (j % 2) * 118
                yy = 54 + (j // 2) * 37
                group.append(text(cx+18, yy+18, label, 14, "#f1e6f5"))
            group.append(f'<rect x="{cx-13}" y="{yy}" width="27" height="27" rx="6" fill="#faf5ef"/>')
            group.append(logo(key,cx-10,yy+3,21))
            if not paired:
                group.append(f'<text x="{cx}" y="{yy+43}" text-anchor="middle" font-family="Arial,sans-serif" font-size="{14}" fill="#f1e6f5">{escape(label)}</text>')
        group.append(f'<path d="M0 {unit-5+(30 if paired else 0)}h{234 if mobile else 418}" stroke="#53415c"/>')
        body.append(f'<g transform="translate({x} {y})">{"".join(group)}</g>')
    return document(width,height,"Engineering capabilities",body,still)

def journey(mobile,still):
    width,height=(254,361) if mobile else (940,225)
    paper,ink,plum="#f8efe3","#312338","#754767"
    body=[f'<rect width="{width}" height="{height}" rx="14" fill="{paper}"/>']
    entries=[
        ("APR–JUL 2025","Systems in practice","IT co-op · NCM, Jeddah"),
        ("JUN 2026","Artificial Intelligence","Umm Al-Qura · Second Class Honors"),
        ("OCT 2026","Professional classification","Saudi Council of Engineers · Specialist"),
        ("OCT–NOV 2026","Further training","SAMAI · AI fundamentals","Pathy · Git and GitHub")]
    if mobile:
        body.append(line("M8 27V282", "#a48b83", .1, 1.5))
    else:
        body.append(line("M481 24V15H929V107H15V126", "#a48b83", .75, 1.2))
        body.append(line("M15 24V7H481V24", "#a48b83", .1, 1.2))
        body.append(line("M15 126V113H481V126", "#a48b83", 1.4, 1.2))
    for i,(date,title,*lines) in enumerate(entries):
        x,y=(15,16+i*85) if mobile else (22+(i%2)*466,14+(i//2)*102)
        body.append(f'<circle cx="{x-7}" cy="{y+10}" r="3" fill="{plum}"/>')
        limit=224 if mobile else 424
        body.append(f'<g transform="translate({x} {y})">')
        body.extend([text(0,12,date,12 if mobile else 14,plum,weight=700,mono=True),
                     text(0,39,title,20 if mobile else 25,ink,serif=True)])
        for j,caption in enumerate(lines):
            body.append(text(0,60+j*18,caption,12.5 if mobile else 15,ink))
        seal=f'<g transform="translate({limit-9} 6)"><g class="imprint" style="--t:{i*.45}s"><path d="m-6 0 6-6 6 6-6 6Z" fill="none" stroke="{plum}"/><circle r="2" fill="{plum}"/></g></g>'
        body.append(seal + line(f"M0 72H{limit}", "#bcb0a1",.2+i*.45,1) if len(lines)==1 else seal)
        body.append("</g>")
    return document(width,height,"Education and practice",body,still)

def document(w,h,title,body,still):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{title}</title>{motion(still)}{"".join(body)}</svg>\n'

if __name__=="__main__":
    OUT.mkdir(parents=True,exist_ok=True)
    for name,draw in [("capabilities",capabilities),("journey",journey)]:
        for mobile in (False,True):
            for still in (False,True):
                suffix=("-mobile" if mobile else "")+("-still" if still else "")
                (OUT/f"{name}{suffix}.svg").write_text(draw(mobile,still),encoding="utf-8",newline="\n")


