from pathlib import Path
import re, json, html
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, KeepTogether
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
root=Path(__file__).parent
maths=json.loads((root/'obrona_math.json').read_text(encoding='utf-8'))
src=(root/'opracowanie_obrona_AD.tex').read_text(encoding='utf-8-sig')
for face,f in [('Study','arial.ttf'),('Study-Bold','arialbd.ttf'),('Study-Italic','ariali.ttf'),('Study-BoldItalic','arialbi.ttf')]:
    pdfmetrics.registerFont(TTFont(face,str(Path(r'C:\Windows\Fonts')/f)))
pdfmetrics.registerFontFamily('Study',normal='Study',bold='Study-Bold',italic='Study-Italic',boldItalic='Study-BoldItalic')
blue=colors.HexColor('#17314f'); muted=colors.HexColor('#57718b')
body=ParagraphStyle('Body',fontName='Study',fontSize=11.2,leading=16,spaceAfter=9,autoLeading='max',textColor=colors.HexColor('#1e2936'))
h1=ParagraphStyle('Head',fontName='Study-Bold',fontSize=19,leading=23,spaceAfter=6,textColor=blue,keepWithNext=True)
meta=ParagraphStyle('Meta',fontName='Study-Bold',fontSize=10,leading=13,textColor=muted,spaceAfter=12,keepWithNext=True)
title=ParagraphStyle('Title',fontName='Study-Bold',fontSize=28,leading=34,alignment=TA_CENTER,textColor=blue,spaceAfter=18)
subtitle=ParagraphStyle('Sub',fontName='Study',fontSize=14,leading=18,alignment=TA_CENTER,textColor=muted,spaceAfter=10)
formula=ParagraphStyle('Formula',parent=body,alignment=TA_CENTER,fontSize=10,leading=15,spaceAfter=6)
tocstyle=ParagraphStyle('TOC',fontName='Study',fontSize=9.6,leading=12,spaceAfter=2,textColor=blue)
def prose(s):
    s=s.replace(r'\%', '%').replace(r'\&','&').replace(r'\_','_').replace(r'\quad','  ').replace(',,','„').replace("''",'”').replace('---','—').replace('--','–')
    s=re.sub(r'\\text(?:bf|it|tt)\{([^{}]*)\}',lambda m:m[1],s)
    s=s.replace(r'\{','{').replace(r'\}','}')
    return html.escape(' '.join(s.split()),quote=False)
def math_html(x,display=False):
    key=('D' if display else 'I')+x
    m=maths.get(key)
    if not m: return html.escape(x)
    if 'plain' in m: return '<font color="#17314f">'+html.escape(m['plain'])+'</font>'
    w,h=m['w'],m['h']
    cap=475 if display else 460
    if w>cap: h*=cap/w;w=cap
    file=m['file'].replace('\\','/')
    return f'<img src="{html.escape(file,quote=True)}" width="{w:.2f}" height="{h:.2f}" valign="-2"/>'
def inline(s):
    parts=re.split(r'(\$[^$\n]+\$)',s)
    result=[]
    for p in parts:
        if p.startswith('$') and p.endswith('$'): result.append(math_html(p[1:-1]))
        else:
            # don't trim surrounding spaces between math and prose
            result.append((' ' if p[:1].isspace() else '')+prose(p)+(' ' if p[-1:].isspace() else ''))
    return ''.join(result)
def paragraphize(text):
    text=re.sub(r'\\(defi|ex|oral|ask)\b',lambda m:'\n\n@@'+{'defi':'Teoria i definicje.','ex':'Przykład.','oral':'Odpowiedź ustna.','ask':'Możliwe dopytanie.'}[m[1]]+'@@ ',text)
    out=[]
    for para in re.split(r'\n\s*\n',text):
        para=para.strip()
        if not para: continue
        chunks=re.split(r'(\\\[.*?\\\])',para,flags=re.S)
        for c in chunks:
            if not c.strip(): continue
            if c.startswith(r'\['):
                m=maths['D'+c[2:-2]]
                if 'file' in m:
                    w,h=m['w'],m['h']
                    if w>475: h*=475/w; w=475
                    im=Image(m['file'],width=w,height=h,hAlign='CENTER')
                    out.extend([Spacer(1,3),im,Spacer(1,7)])
                else: out.append(Paragraph(math_html(c[2:-2],True),formula))
            else:
                x=inline(c)
                x=re.sub(r'@@(.*?)@@',r'<b>\1</b>',x)
                if x.strip():out.append(Paragraph(x,body))
    return out
class Doc(SimpleDocTemplate):
    def afterFlowable(self,f):
        if isinstance(f,Paragraph) and hasattr(f,'qkey'):
            self.canv.bookmarkPage(f.qkey);self.canv.addOutlineEntry(f.qt,f.qkey,0,False)
            self.notify('TOCEntry',(0,f.qt,self.page,f.qkey))
def footer(c,d):
    w,h=A4
    c.setStrokeColor(colors.HexColor('#d9e2ec'));c.line(49,39,w-49,39)
    c.setFont('Study',8);c.setFillColor(muted);c.drawString(49,26,'Matematyka Stosowana · Analityka Danych · 2026/2027')
    c.drawRightString(w-49,26,str(d.page))
pdf=root/'opracowanie_obrona_AD.pdf'
doc=Doc(str(pdf),pagesize=A4,leftMargin=49,rightMargin=49,topMargin=49,bottomMargin=50,title='Obrona inżynierska – Matematyka Stosowana, AD',author='Materiały do nauki')
story=[Spacer(1,105),Paragraph('Obrona inżynierska<br/>Matematyka Stosowana',title),Paragraph('Specjalność Analityka Danych (AD)',subtitle),Spacer(1,20),Paragraph('62 zagadnienia z odpowiedziami, wzorami i przykładami',subtitle),Paragraph('Łukasz Kazała · Styczeń 2027',subtitle),Spacer(1,55),Paragraph('<b>Jak korzystać ze skryptu?</b> Przeczytaj teorię, przeanalizuj przykład, a następnie odpowiedz samodzielnie na pytanie. Priorytet A oznacza zagadnienia szczególnie ważne lub często odnotowane w poprzednich terminach; B – ważne uzupełnienia; C – pozostałe. Każde pytanie z oficjalnej listy pozostaje obowiązkowe.',body),Paragraph('Część ogólna (38), AD (21) oraz teoria optymalizacji, kodowanie algebraiczne i kryptografia (3). Częstotliwości pochodzą z niepełnych zapisów obron roku 2025.',body),PageBreak(),Paragraph('Spis zagadnień',h1)]
toc=TableOfContents();toc.levelStyles=[tocstyle];story.append(toc)
parts=re.findall(r'\\q\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}(.*?)(?=\\q\{|\\clearpage\s*\\part|\\clearpage\s*\\section\*|\Z)',src,flags=re.S)
for i,(name,number,priority,content) in enumerate(parts):
    story.append(PageBreak())
    heading=Paragraph(prose(name),h1);heading.qkey='q'+str(i);heading.qt=f'{number}. {name.replace("--","–")}'
    story.append(heading);story.append(Paragraph(prose('Numer oficjalny: '+number+'   |   Priorytet: '+priority),meta)); story.extend(paragraphize(content.strip()))
story.append(PageBreak());story.append(Paragraph('Ostatnia powtórka',h1))
story.extend(paragraphize(src.split(r'\section*{Ostatnia powtórka}',1)[1].split(r'\end{document}')[0].replace(r'\addcontentsline{toc}{section}{Ostatnia powtórka}','')))
print('Questions',len(parts))
doc.multiBuild(story,onFirstPage=footer,onLaterPages=footer)
print(pdf)

