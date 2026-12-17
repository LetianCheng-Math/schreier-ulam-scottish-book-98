"""Build the paper with pdfLaTeX, add navigation with ReportLab and check the result."""
from io import BytesIO
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter
import os
import subprocess
import fitz
os.chdir(Path(__file__).resolve().parent)
tmp=Path("tmp/pdfs")
tmp.mkdir(parents=True,exist_ok=True)
out=Path('output/pdf')
for _ in range(2):
    cmd=['pdflatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','-output-directory='+tmp.as_posix(),'paper.tex']
    proc=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if proc.returncode:
        print(proc.stdout.decode('utf-8','replace')[-1600:])
        raise RuntimeError('pdfLaTeX failed')
log=(tmp/'paper.log').read_text(encoding="utf8",errors="replace")
assert 'Overfull' not in log
out.mkdir(parents=True,exist_ok=True)
def emit(fn,title,nav):
    doc=PdfReader(tmp/(fn+'.pdf'))
    assert len(doc.pages)==len(nav)
    writer=PdfWriter()
    hues=['#006B68','#193849','#607787','#BCD5D3']
    for i,page in enumerate(doc.pages):
        w,h=float(page.mediabox.width),float(page.mediabox.height)
        buf=BytesIO()
        c=canvas.Canvas(buf,pagesize=(w,h))
        c.setStrokeColor(HexColor(hues[3]))
        c.setLineWidth(.5)
        c.line(65,h-49,w-65,h-49)
        c.line(65,48,w-65,48)
        c.setFillColor(HexColor(hues[0]))
        c.setFont('Helvetica-Bold',8)
        c.drawString(65,h-40,'ANALYSIS   /   COMPOSITION OF MAPS')
        c.setFillColor(HexColor(hues[2]))
        c.setFont('Helvetica',8.5)
        c.drawRightString(w-65,h-40,nav[i])
        c.drawString(65,32,'Research draft     /     17 December 2026')
        c.setFont('Helvetica-Bold',8.5)
        c.setFillColor(HexColor(hues[1]))
        c.drawRightString(w-65,32,f'{i+1:02}    /    {len(nav):02}')
        c.setFillColor(HexColor(hues[0]))
        c.rect(65,47.2,(w-130)*(i+1)/len(nav),1.5,fill=1,stroke=0)
        if i==1:
            # First-coordinate projections near the accumulation point.
            start,stop=0.425,0.588
            loc=lambda t:65+(w-130)*(t-start)/(stop-start)
            y=93
            c.setFont('Helvetica-Bold',8.5)
            c.setFillColor(HexColor(hues[1]))
            c.drawString(65,156,'First coordinates near the small balls')
            c.setFont('Helvetica',8)
            c.setFillColor(HexColor(hues[2]))
            c.drawRightString(w-65,156,'Enlarged balls shown for the first four indices')
            c.setFillColor(HexColor('#E6F3F1'))
            c.rect(loc(.43),y,loc(.48)-loc(.43),22,fill=1,stroke=0)
            c.setFillColor(HexColor(hues[0]))
            for j in range(1,5):
                a=loc(7/16+33*4**(-j)/256)
                b=loc(7/16+35*4**(-j)/256)
                c.rect(a,y+3,max(b-a,.35),16,fill=1,stroke=0)
            for a,b,label in [(31/64,33/64,'Recover output'),(35/64,37/64,'Start at K')]:
                c.setFillColor(HexColor('#E0E9EF'))
                c.rect(loc(a),y,loc(b)-loc(a),22,fill=1,stroke=0)
                c.setFillColor(HexColor(hues[1]))
                c.drawCentredString(loc((a+b)/2),y+8.5,label)
            c.setStrokeColor(HexColor('#597987'))
            c.line(65,y,w-65,y)
            c.setFont('Helvetica',8)
            c.setFillColor(HexColor(hues[1]))
            c.drawCentredString(loc(.455),y+29,'Disjoint regions for the targets')
            for val,label in [(7/16,'7/16'),(.48,'0.48'),(.5,'1/2'),(9/16,'9/16')]:
                x=loc(val)
                c.line(x,y-3,x,y)
                c.drawCentredString(x,y-14,label)
        c.showPage()
        c.save()
        buf.seek(0)
        page.merge_page(PdfReader(buf).pages[0])
        writer.add_page(page)
        writer.add_outline_item(nav[i],i)

    writer.add_metadata({'/Title':title,'/Author':'Letian Cheng','/Subject':'Schreier and Ulam on smooth generators, research draft'})
    target=out/(fn+'.pdf')
    with target.open('wb') as f: writer.write(f)
    reader=PdfReader(str(target))
    assert len(reader.pages)==len(nav)
    assert 'Sources' in reader.pages[-1].extract_text() or 'sources' in reader.pages[-1].extract_text()
    print(target.name,target.stat().st_size,'bytes',len(reader.pages),'pages')
emit('paper', 'Two smooth generators on a closed ball', [
    'Main results', 'The two generators', 'Exact words and density',
    'Derivative bounds', 'Normal contact orders', 'Consequences and other settings',
    'Historical scope and sources'
])
with fitz.open(out/'paper.pdf') as doc:
    links={a['uri'] for p in doc for a in p.get_links() if 'uri' in a}
    assert len(links)==7 and all(x.startswith('https://') for x in links),links
    assert len(doc.get_toc())==7
    for i,page in enumerate(doc):
        lines=[item for item in page.get_text("blocks") if item[1]>47 and item[3]<page.rect.height-42]
        assert lines
        assert min(a[0] for a in lines)>57 and max(a[2] for a in lines)<page.rect.width-57
        bottom=max(a[3] for a in lines)
        print('page',i+1,'bottom',round(bottom))
        assert bottom < page.rect.height-51
print('Seven sections and seven source links checked.')
