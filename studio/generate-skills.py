"""Generate the capability folio and career timeline from the local portfolio marks."""
from html import escape
from pathlib import Path
import re

STUDIO = Path(__file__).resolve().parent
OUT = STUDIO.parent / "assets/flagship"
ATLAS = [
    ("Model integration", "Numoo · academic capstone", "Serve a team model through a REST endpoint.", [
        ("python", "Python"), ("flask", "Flask")], "#ffc597"),
    ("Service observability", "NCM · practical co-op", "Query host metrics and inspect service logs.", [
        ("docker", "Docker"), ("prometheus", "Prometheus"), ("grafana", "Grafana"), ("loki", "Loki")], "#ccb0f6"),
    ("Bilingual interfaces", "Portfolio · published site", "Handle RTL, LTR and keyboard focus.", [
        ("html", "HTML"), ("css", "CSS"), ("javascript", "JavaScript")], "#ffc597"),
    ("Version control", "Portfolio · reviewed changes", "Trace a change from commit to deployment.", [
        ("git", "Git"), ("github", "GitHub")], "#ccb0f6"),
]
MILESTONES = [
    ("2025", "IT co-op", "National Center", "for Meteorology"),
    ("JUN 2026", "Graduation", "Umm Al-Qura University", "Second Class Honors"),
    ("OCT 2026", "Classification", "Saudi Council of Engineers", "AI specialist"),
    ("OCT–NOV 2026", "Training", "SAMAI · AI fundamentals", "Pathy · Git and GitHub"),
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
      .leaf{animation:leaf .72s cubic-bezier(.2,.75,.24,1) var(--t,0s) both}
      }@keyframes trace{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
      @keyframes arrive{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
      @keyframes leaf{from{opacity:.08;transform:translateX(-5px)}to{opacity:1;transform:translateX(0)}}</style>"""

def line(d, color, time, width=1.6):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" pathLength="1" class="trace" style="--t:{time}s"/>'

def logo(name,x,y,size):
    source=(STUDIO/"skill-marks"/f"{name}.svg").read_text()
    view=re.search(r'viewBox="([^"]+)"',source)[1]
    body=source[source.index(">",source.index("<svg"))+1:source.rindex("</svg>")]
    body=re.sub(r"<title>.*?</title>", "",body,flags=re.S)
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{view}">{body}</svg>'

def desktop_panel(index):
    name,proof,detail,marks,accent=ATLAS[index]
    w=452
    h=174
    time=.12+index*.42
    face="#201831" if index%2 else "#282036"
    # The folded corner marks a section of the folio; the color tab carries the entry motion.
    pieces=[f'<path d="M0 9Q0 0 10 0H{w-24}L{w} 24V{h-9}Q{w} {h} {w-10} {h}H10Q0 {h} 0 {h-9}Z" fill="{face}" stroke="#57475f"/>',
            f'<path d="M{w-24} 1v16q0 7 7 7h16" fill="none" stroke="#7d6580"/>',
            line("M1 29V11Q1 1 11 1H80",accent,time,2.5),
            text(18,27,proof,14,accent,weight=600),
            text(17,60,name,28,"#fcf6f4",serif=True),
            text(18,86,detail,15,"#ddd0e6")]
    # Labels follow marks on one neutral strip; its width is proportional to the actual group.
    spacing=80
    stripw=len(marks)*spacing+10
    pieces.append(f'<g class="leaf" style="--t:{time+.36:.2f}s"><rect x="18" y="101" width="{stripw}" height="59" rx="8" fill="#faf5ef"/>')
    for j,(key,label) in enumerate(marks):
        center=23+spacing*(j+.5)
        pieces.append(logo(key,center-14,106,28))
        pieces.append(f'<text x="{center}" y="151" text-anchor="middle" fill="#31263a" font-family="Arial,sans-serif" font-size="13">{escape(label)}</text>')
    pieces.append("</g>")
    return "".join(pieces)

def mobile_panel(index):
    name,proof,detail,marks,accent=ATLAS[index]
    # At a 320px GitHub viewport the available artwork can be only 254px wide.
    height = 73 + 30 * ((len(marks)+1)//2)
    page = [f'<path d="M0 8Q0 0 8 0H221L237 16V{height-8}Q237 {height} 229 {height}H8Q0 {height} 0 {height-8}Z" fill="#241b32" stroke="#58485f"/>',
            '<path d="M221 1v10q0 5 5 5h10" fill="none" stroke="#806883"/>',
            line("M1 24V9Q1 1 9 1H65",accent,index*.4,2),
            text(11,22,proof,12,accent,weight=600),text(10,48,name,22,"#fcf6f4",serif=True)]
    # The mobile layout trades the desktop synopsis for readable marks and labels.
    spacing=108
    rows=(len(marks)+1)//2
    page.append(f'<g class="leaf" style="--t:{index*.4+.36:.2f}s"><rect x="10" y="61" width="217" height="{rows*30+5}" rx="6" fill="#faf5ef"/>')
    for i,(key,label) in enumerate(marks):
        x,y=16+(i%2)*spacing,66+(i//2)*30
        page.append(logo(key,x,y,25))
        page.append(text(x+29,y+17,label,12.5,"#31263a"))
    page.append("</g>")
    return "".join(page),rows*30+79

def capabilities(mobile, still):
    if mobile:
        body=[]
        y=7
        for i in range(4):
            panel_svg,advance=mobile_panel(i)
            body.append(f'<g transform="translate(8 {y})">{panel_svg}</g>')
            y+=advance
        body.insert(0,f'<rect width="254" height="{y+1}" rx="10" fill="#130e20"/>')
        return document(254,y+1,"Engineering capabilities",body,still)
    width,height=940,376
    body=[f'<rect width="{width}" height="{height}" rx="16" fill="#130e20"/>']
    for i in range(4):
        x,y=12+(i%2)*464,10+(i//2)*182
        body.append(f'<g transform="translate({x} {y})">{desktop_panel(i)}</g>')
    return document(width,height,"Engineering capabilities",body,still)

def journey(mobile,still):
    w,h=(254,388) if mobile else (940,213)
    ink="#2d1b33"; plum="#764a8b"; quiet="#5c4c64"
    body=[f'<rect width="{w}" height="{h}" rx="15" fill="#f9f4ef"/>']
    if mobile:
        body.append(line("M20 28V317",plum,.05,2))
    else:
        body.append(line("M27 78C125 78 152 47 256 47S390 78 488 78 621 47 719 47 844 78 910 78",plum,.05,2))
    for i,(date,title,desc1,desc2) in enumerate(MILESTONES):
        x,y=(20,29+i*94) if mobile else ([27,256,488,719][i],[78,47,78,47][i])
        tx,ty=(40,y-7) if mobile else (x+2,108)
        body.append(f'<g class="arrive" style="--t:{.18+i*.40:.2f}s"><circle cx="{x}" cy="{y}" r="10" stroke="{plum}" fill="#f9f4ef"/><path d="M{x-4} {y}l4-4 4 4-4 4z" fill="{plum}"/>')
        body.append(text(tx,ty,date,13,plum,weight=700,mono=True))
        body.append(text(tx,ty+26,title,24,ink,serif=True))
        body.append(text(tx,ty+48,desc1,14 if mobile else 15,quiet))
        body.append(text(tx,ty+67,desc2,14 if mobile else 15,quiet))
        body.append("</g>")
    return document(w,h,"Professional journey",body,still)

def document(w,h,title,body,still):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{title}</title>{motion(still)}{"".join(body)}</svg>\n'

if __name__=="__main__":
    OUT.mkdir(parents=True,exist_ok=True)
    for name,draw in [("capabilities",capabilities),("journey",journey)]:
        for mobile in (False,True):
            for still in (False,True):
                suffix=("-mobile" if mobile else "")+("-still" if still else "")
                (OUT/f"{name}{suffix}.svg").write_text(draw(mobile,still),encoding="utf-8",newline="\n")


