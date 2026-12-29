import json, pathlib, html
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, KeepInFrame
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import fitz
root=pathlib.Path("public/bhava-to-bhaava")
data=json.loads((root/"data/canto-04.json").read_text())
pdfmetrics.registerFont(TTFont("Serif","/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("SerifBold","/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"))
out=root/"pdf/canto-04.pdf"
out.parent.mkdir(exist_ok=True)
w,h=A4
c=canvas.Canvas(str(out),pagesize=A4)
c.setTitle("Bhava to Bhava — Canto 4 — Source-checked review draft")
green="#18382e"
def para(t,size=10.5,bold=False,color="#25332e",space=5):
    return Paragraph(t,ParagraphStyle("p",fontName="SerifBold" if bold else "Serif",fontSize=size,leading=size*1.28,textColor=HexColor(color),spaceAfter=space))
def esc(t): return html.escape(str(t)).replace("\n","<br/>")
def link(l): return '<link href="'+html.escape(l["url"],quote=True)+'" color="#245d87"><u>'+esc(l["text"])+'</u></link>'
toc=[[1,"Canto 4 — The Creation of the Fourth Order",1]]
last=None
for i,p in enumerate(data["pages"],1):
    if p["chapter"]!=last:
        toc.append([2,"Chapter "+str(p["chapter"]),i]);last=p["chapter"]
    toc.append([3,f'{p["page"]:03d} — {p["title"]}',i])
    c.setFillColor(HexColor("#faf7ed"));c.rect(0,0,w,h,fill=1,stroke=0)
    c.setFillColor(HexColor(green));c.rect(0,h-65,w,65,fill=1,stroke=0)
    c.setFillColor(HexColor("#ffffff"));c.setFont("SerifBold",15);c.drawString(38,h-30,"From Bhava to Bhāva")
    c.setFont("Serif",10);c.drawString(38,h-47,"Canto 4 — The Creation of the Fourth Order")
    c.setStrokeColor(HexColor("#b48a42"));c.line(38,h-73,w-38,h-73)
    story=[para(f'{p["page"]:03d} — '+esc(p["title"]),17,True,green,8),para(f'Day {p["day"]:02d} | SB '+esc(p["ref"]),10,False,green)]
    for l in p["links"]:
        if l["section"]=="main":story.append(para(link(l),9))
    for heading,body in zip(data["headings"],p["sections"]):
        story.append(para(esc(heading),11,True,green,3))
        story.append(para(esc(body)))
        for l in p["links"]:
            if l["section"]==heading:story.append(para(link(l),9))
    if p.get("prayer"):
        story.append(para("Personal prayer",11,True,green,3))
        story.append(para(esc(p["prayer"])))
    f=KeepInFrame(w-76,h-125,story,mode="shrink")
    f.wrapOn(c,w-76,h-125);f.drawOn(c,38,h-82-f.height)
    c.setFont("Serif",8);c.setFillColor(HexColor(green));c.drawString(38,25,"Source-checked review draft — independent review pending")
    c.drawRightString(w-38,25,str(p["page"]));c.showPage()
c.save()
doc=fitz.open(out);doc.set_toc(toc);doc.saveIncr();doc.close()
with fitz.open(out) as doc:
    count=len(data["pages"])
    assert 1 <= count <= 85
    assert len(doc)==count and len(doc.get_toc())==1+len({p["chapter"] for p in data["pages"]})+count
    assert [p["page"] for p in data["pages"]]==list(range(191,191+count))
    assert all(p["canto"]==4 and len(p["sections"])==len(data["headings"]) for p in data["pages"])
    assert all(p['status']=='source-checked review draft' for p in data['pages'])
    def norm(s): return ''.join(s.split())
    for page,p in zip(doc,data['pages']):
        extracted=norm(page.get_text())
        assert norm(p['title']) in extracted, (p['page'],'title')
        for heading,body in zip(data['headings'],p['sections']):
            assert norm(heading) in extracted and norm(body) in extracted, (p['page'],heading)
        assert norm(p.get("prayer","")) in extracted,(p["page"],"prayer")
        assert all(span['size']>=7.5 for block in page.get_text('dict')['blocks'] if 'lines' in block for line in block['lines'] for span in line['spans']), (p['page'],'small text')
    for page,p in zip(doc,data["pages"]):
        assert {l["url"] for l in p["links"]} <= {l.get("uri") for l in page.get_links()}
print(f"Validated {count} Canto 4 pages, {len(toc)} bookmarks, all section text, prayers and source URL destinations")
