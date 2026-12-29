"""Build the Canto 1 PDF and refresh both self-contained reader exports.

The canonical public JSON is the source of truth; the original draft and
legacy files outside public/ are not used for GitHub Pages.
"""
import base64
import html
import json
import pathlib
import re
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, KeepInFrame
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import fitz

root = pathlib.Path("public/bhava-to-bhaava")
data = json.loads((root / "data/canto-01.json").read_text(encoding="utf-8"))
assert [p["page"] for p in data["pages"]] == list(range(1, 71))
assert all(p["canto"] == 1 and len(p["sections"]) == len(data["headings"]) for p in data["pages"])
pdfmetrics.registerFont(TTFont("Serif","/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("SerifBold","/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"))
out = root / "pdf/canto-01.pdf"
out.parent.mkdir(exist_ok=True)
w,h = A4
c = canvas.Canvas(str(out),pagesize=A4)
c.setTitle("Bhava to Bhāva — Canto 1 — Review draft")
green = "#18382e"

def para(t,size=10.5,bold=False,color="#25332e",space=5):
    return Paragraph(t,ParagraphStyle("p",fontName="SerifBold" if bold else "Serif",fontSize=size,leading=size*1.22,textColor=HexColor(color),spaceAfter=space))

def esc(t):
    return html.escape(str(t)).replace("\n","<br/>")

def link(l):
    url = l["url"]
    assert url.startswith("https://vedabase.io/")
    label = url.split("/library/")[-1].strip("/").replace("/",".")
    return '<link href="'+html.escape(url,quote=True)+'" color="#245d87"><u>'+esc(label.upper())+'</u></link>'

def refs(p,section):
    unique = {l["url"]:l for l in p["links"] if l["section"] == section}
    return [para("Source: "+" · ".join(map(link,unique.values())),9,space=3)] if unique else []

toc = [[1,"Canto 1 — Creation",1]]
last = None
for i,p in enumerate(data["pages"],1):
    if p["chapter"] != last:
        toc.append([2,"Chapter "+str(p["chapter"]),i])
        last = p["chapter"]
    toc.append([3,f'{p["page"]:03d} — {p["title"]}',i])
    c.setFillColor(HexColor("#faf7ed")); c.rect(0,0,w,h,fill=1,stroke=0)
    c.setFillColor(HexColor(green)); c.rect(0,h-65,w,65,fill=1,stroke=0)
    c.setFillColor(HexColor("#ffffff")); c.setFont("SerifBold",15); c.drawString(38,h-30,"From Bhava to Bhāva")
    c.setFont("Serif",10); c.drawString(38,h-47,"Canto 1 — Creation")
    c.setStrokeColor(HexColor("#b48a42")); c.line(38,h-73,w-38,h-73)
    story = [para(f'{p["page"]:03d} — '+esc(p["title"]),17,True,green,6),para(f'Day {p["day"]:02d} | SB '+esc(p["ref"]),10,False,green,3)]
    story.extend(refs(p,"main"))
    for heading,body in zip(data["headings"],p["sections"]):
        story.append(para(esc(heading),11,True,green,2))
        story.append(para(esc(body),space=3))
        story.extend(refs(p,heading))
    if p.get("prayer"):
        if not p["prayer"].startswith("Personal prayer:"):
            story.append(para("Personal prayer",11,True,green,2))
        story.append(para(esc(p["prayer"]),space=3))
    # Preserve any cross-reference carrying an unexpected section label.
    sections = {"main",*data["headings"]}
    for s in sorted({l["section"] for l in p["links"]} - sections):
        story.extend(refs(p,s))
    f = KeepInFrame(w-76,h-118,story,mode="shrink")
    f.wrapOn(c,w-76,h-118); f.drawOn(c,38,h-82-f.height)
    c.setFont("Serif",8); c.setFillColor(HexColor(green)); c.drawString(38,25,"Review draft — independent verification pending")
    c.drawRightString(w-38,25,str(p["page"])); c.showPage()
c.save()
doc=fitz.open(out); doc.set_toc(toc); doc.saveIncr(); doc.close()

def norm(s):
    return "".join(s.split())

with fitz.open(out) as doc:
    assert len(doc)==70 and len(doc.get_toc())==90
    for page,p in zip(doc,data["pages"]):
        extracted=norm(page.get_text())
        assert norm(p["title"]) in extracted, (p["page"],"title")
        for heading,body in zip(data["headings"],p["sections"]):
            assert norm(heading) in extracted and norm(body) in extracted, (p["page"],heading)
        assert norm(p.get("prayer","")) in extracted, (p["page"],"prayer")
        assert {l["url"] for l in p["links"]} <= {l.get("uri") for l in page.get_links()}, (p["page"],"links")
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines",[]):
                for span in line["spans"]:
                    assert span["size"]>=7.5, (p["page"],"small text",span["size"])
                    assert 0 <= span["bbox"][0] < span["bbox"][2] <= w and 0 <= span["bbox"][1] < span["bbox"][3] <= h,(p["page"],"overflow")

embedded_json=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
embedded_pdf=base64.b64encode(out.read_bytes()).decode("ascii")
for name in ("reader.html","canto-01.html"):
    path=root/name
    content=path.read_text(encoding="utf-8")
    content,n=re.subn(r'(<script type="application/json" id="embedded">).*?(</script>)',lambda m:m[1]+embedded_json+m[2],content,count=1,flags=re.S)
    assert n==1,name
    content,n=re.subn(r'(<script id="embedded-pdf" type="application/octet-stream">).*?(</script>)',lambda m:m[1]+embedded_pdf+m[2],content,count=1,flags=re.S)
    assert n==1,name
    # Format both SB and BG reference destinations correctly in the reader.
    content=content.replace("link(refs,'Read SB '+l.url.replace(/^.*\\/sb\\//,'').replace(/\\/$/,'').replaceAll('/','.'),l.url)","link(refs,'Read '+l.url.split('/library/').pop().replace(/\\/$/,'').replaceAll('/','.').replace(/^sb\\./,'SB ').replace(/^bg\\./,'BG '),l.url)")
    if name=="reader.html":
        content=content.replace("Rasāmṛta reader · Canto 1 available","Rasāmṛta reader")
    path.write_text(content,encoding="utf-8")
    assert json.loads(re.search(r'<script type="application/json" id="embedded">(.*?)</script>',content,re.S)[1])==data
    assert base64.b64decode(re.search(r'<script id="embedded-pdf" type="application/octet-stream">(.*?)</script>',content,re.S)[1])==out.read_bytes()

print("Validated 70 Canto 1 pages, 90 bookmarks, section text, prayers, links and both embedded exports")
