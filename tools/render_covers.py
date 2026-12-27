"""Generate Lurævim series covers and revise first-page appearance only.
Usage: python render_covers.py cover_catalog.json originals revised
Requires ReportLab, PyMuPDF and the open Space Grotesk, Inter, DM Mono fonts.
Set COVER_FONT_ROOT to the directory containing the font family directories.
"""
from pathlib import Path
import sys, os, json, io, hashlib
import fitz
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor

fonts=Path(os.environ.get("COVER_FONT_ROOT", "/usr/share/fonts/truetype/artifacts"))
for name, filename in [
 ("Title","space-grotesk/SpaceGrotesk_700Bold.ttf"),
 ("Body","inter/Inter_400Regular.ttf"),
 ("BodyBold","inter/Inter_700Bold.ttf"),
 ("Mono","dm-mono/DMMono_400Regular.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name,str(fonts/filename)))
W,H=A4
NAVY="#081323"; CYAN="#57F4FF"; WHITE="#FFFFFF"; MUTED="#C7D8EC"; LINE="#23425C"; PANEL="#102439"
M=42; MAX=W-2*M
def wrap(s,font,size,width):
    lines=[]; line=""
    for word in s.split():
        trial=(line+" "+word).strip()
        if pdfmetrics.stringWidth(trial,font,size)>width and line:
            lines.append(line);line=word
        else:line=trial
    if line:lines.append(line)
    assert all(pdfmetrics.stringWidth(x,font,size)<=width for x in lines),s
    return lines
def text(c,s,x,y,font,size,color):
    c.setFillColor(HexColor(color));c.setFont(font,size);c.drawString(x,y,s)
def multi(c,s,x,y,font,size,leading,color,width=MAX):
    for line in wrap(s,font,size,width):
        text(c,line,x,y,font,size,color);y-=leading
    return y
def cover(meta,lang):
    buf=io.BytesIO()
    c=canvas.Canvas(buf,pagesize=A4,invariant=1)
    c.setTitle(" ".join(meta["title"]));c.setAuthor("Jakob & Dharma")
    c.setFillColor(HexColor(NAVY));c.rect(0,0,W,H,fill=1,stroke=0)
    # A quiet technical grid: the same pattern and exact palette as the existing series.
    c.setStrokeColor(HexColor("#0C2134"));c.setLineWidth(.3)
    for x in range(32,int(W),32):c.line(x,0,x,H)
    for y in range(32,int(H),32):c.line(0,y,W,y)
    # Magazine-style masthead and shared three-circle mark.
    text(c,"DHARMA PUBLICATIONS",M,786,"Mono",12,CYAN)
    c.setFont("Mono",10);c.setFillColor(HexColor(MUTED));c.drawRightString(W-M,786,"LURÆVIM / "+lang.upper())
    c.setStrokeColor(HexColor(LINE));c.setLineWidth(.7);c.line(M,768,W-M,768)
    text(c,meta["category"],M,728,"Mono",10,CYAN)
    # Keep one typographic scale and a fixed title block, wrapping only by title.
    y=670
    for line in meta["title"]:
        assert pdfmetrics.stringWidth(line,"Title",43)<=MAX,line
        text(c,line,M,y,"Title",43,WHITE);y-=52
    c.setStrokeColor(HexColor(CYAN));c.setLineWidth(2);c.line(M,504,M+116,504)
    y=468
    y=multi(c,meta["subtitle"],M,y,"BodyBold",18,25,WHITE)-9
    if meta.get("description"):
        y=multi(c,meta["description"],M,y,"Body",13,19,MUTED)
    assert y>305,meta
    # Trinity mark: a cyan, white and dark dot, with orbital outlines.
    # An identical vector mark appears on the 14 title pages.
    c.setStrokeColor(HexColor(LINE));c.setLineWidth(.6)
    for r in (36,54,72):c.circle(W-M-72,271,r,fill=0,stroke=1)
    c.line(W-M-144,271,W-M,271);c.line(W-M-72,199,W-M-72,343)
    for i,fill in enumerate((CYAN,WHITE,NAVY)):
        c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(CYAN if i==0 else MUTED));c.setLineWidth(.7)
        c.circle(W-M-90+i*18,271,5.5,stroke=1,fill=1)
    # Context panel: same place for counts or topics, preserving cover facts.
    c.setFillColor(HexColor(PANEL));c.setStrokeColor(HexColor(LINE))
    c.roundRect(M,171,MAX,56,4,fill=1,stroke=1)
    text(c,"OBSAH A TÉMY" if lang=="sk" else "CONTENT & THEMES",M+13,208,"Mono",9,CYAN)
    multi(c,meta["detail"],M+13,187,"Body",11,14,WHITE,MAX-26)
    text(c,"JAKOB & DHARMA",M,128,"Title",17,WHITE)
    multi(c,meta["edition"],M,105,"Body",11,14,MUTED)
    if meta.get("note"):
        multi(c,meta["note"],M,85,"Body",9,13,MUTED)
    c.setStrokeColor(HexColor(LINE));c.setLineWidth(.7);c.line(M,56,W-M,56)
    c.setFont("Mono",9);c.setFillColor(HexColor(CYAN))
    c.drawString(M,36,"VIZUÁLNA REVÍZIA / 27. 12. 2026" if lang=="sk" else "COVER REVISION / 27 DEC 2026")
    c.drawRightString(W-M,36,lang.upper())
    c.showPage();c.save();return buf.getvalue()

def revision(meta,id,lang,source,dest):
    old=fitz.open(source)
    design=fitz.open(stream=cover(meta,lang),filetype="pdf")
    if id=="loyalty-without-obedience":
        # The old title page also contains the complete contents list.
        # Keep it as a contents/title leaf behind the new unnumbered cover.
        page=old.new_page(pno=0,width=W,height=H)
    else:
        # Keep page identity and preserve all page-linked destinations.
        page=old[0]
        stream=old.get_new_xref();old.update_object(stream,"<<>>")
        old.update_stream(stream,b"");page.set_contents(stream)
    page.show_pdf_page(page.rect,design,0)
    old.save(dest,garbage=4,deflate=True)
    old.close();design.close()

def main():
    conf,source,destination=(Path(x) for x in sys.argv[1:4])
    catalog=json.loads(conf.read_text())
    destination.mkdir(parents=True,exist_ok=True)
    for id,langs in catalog.items():
        for lang,meta in langs.items():
            name=f"{id}-{lang}.pdf"
            revision(meta,id,lang,source/name,destination/name)
            print(name)
if __name__=="__main__":main()
