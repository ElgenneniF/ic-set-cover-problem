"""Gera a cópia de leitura a partir do documento principal em Markdown."""
from pathlib import Path
from html import escape
import re

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'docs/pesquisa/acompanhamento-pesquisa.md'
TARGET = ROOT / 'reports/pdf/acompanhamento-pesquisa.pdf'
source_text = SOURCE.read_text(encoding='utf-8')
metadata = re.search(r'Versão ([\d.]+) \| Atualização em (\d{2}/\d{2}/\d{4})', source_text)
if metadata is None:
    raise ValueError('Versão e data ausentes no documento de acompanhamento')
document_version, document_date = metadata.groups()
TARGET.parent.mkdir(parents=True, exist_ok=True)
for name, filename in [('Calibri','calibri.ttf'),('Calibri-Bold','calibrib.ttf'),('Calibri-Italic','calibrii.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(Path('C:/Windows/Fonts') / filename)))
pdfmetrics.registerFontFamily('Calibri',normal='Calibri',bold='Calibri-Bold',italic='Calibri-Italic',boldItalic='Calibri-Bold')

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyResearch',fontName='Calibri',fontSize=10.2,leading=13.5,spaceAfter=6.5,allowWidows=0,allowOrphans=0,textColor=colors.HexColor('#222222')))
styles.add(ParagraphStyle(name='TitleResearch',fontName='Calibri-Bold',fontSize=22,leading=26,spaceAfter=12,textColor=colors.black))
styles.add(ParagraphStyle(name='HResearch',fontName='Calibri-Bold',fontSize=15,leading=19,spaceBefore=15,spaceAfter=8,keepWithNext=True,textColor=colors.black))
styles.add(ParagraphStyle(name='SubResearch',fontName='Calibri-Bold',fontSize=12,leading=16,spaceBefore=10,spaceAfter=6,keepWithNext=True,textColor=colors.black))
styles.add(ParagraphStyle(name='CellResearch',fontName='Calibri',fontSize=9,leading=11.5,spaceAfter=0))
styles.add(ParagraphStyle(name='HeadCellResearch',fontName='Calibri-Bold',fontSize=9,leading=11.5,textColor=colors.black,spaceAfter=0))
styles.add(ParagraphStyle(name='MetaResearch',fontName='Calibri',fontSize=9.5,leading=13,textColor=colors.HexColor('#555555'),spaceAfter=14))

def inline(text):
    text = escape(text)
    text = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', lambda m: '<link href="'+m.group(2)+'" color="#24577A">'+m.group(1)+'</link>', text)
    text = re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',text)
    return re.sub(r'`([^`]+)`',r'\1',text)

class ResearchDoc(SimpleDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name in ['HResearch','SubResearch']:
            level = 0 if flowable.style.name == 'HResearch' else 1
            self._bookmark_count = getattr(self,'_bookmark_count',0)+1
            key = 'section'+str(self._bookmark_count)
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(flowable.getPlainText(),key,level=level,closed=False)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Calibri',8.5)
    canvas.setFillColor(colors.HexColor('#666666'))
    canvas.drawString(52,30,f'Set Cover Problem | Acompanhamento | {document_date} | v{document_version}')
    canvas.drawRightString(A4[0]-52,30,str(doc.page))
    canvas.restoreState()

def widths_for(headers, count):
    total = A4[0]-104
    if headers[0] == 'Categoria': return [total*.50,total*.125,total*.125,total*.125,total*.125]
    if headers[0] == 'Propriedade': return [total*.52,total*.16,total*.16,total*.16]
    if headers[0] == 'ID': return [total*.07,total*.12,total*.30,total*.35,total*.16]
    if headers[0] == 'Frente': return [total*.24,total*.38,total*.38]
    if headers[0] == 'Entrega': return [total*.31,total*.18,total*.51]
    if headers[0] == 'Período': return [total*.26,total*.34,total*.40]
    if headers[0] == 'Data': return [total*.15,total*.10,total*.48,total*.27]
    return [total/count]*count

lines = source_text.splitlines()
story = []
i = 0
while i < len(lines):
    line = lines[i].strip()
    if not line:
        i += 1
        continue
    if line.startswith('|'):
        rows = []
        while i < len(lines) and lines[i].strip().startswith('|'):
            parts = [p.strip() for p in lines[i].strip().strip('|').split('|')]
            if not all(re.fullmatch(r':?-+:?',p) for p in parts): rows.append(parts)
            i += 1
        cells = [[Paragraph(inline(value),styles['HeadCellResearch' if n==0 else 'CellResearch']) for value in row] for n,row in enumerate(rows)]
        table = Table(cells,colWidths=widths_for(rows[0],len(rows[0])),repeatRows=1,hAlign='LEFT')
        commands = [('BACKGROUND',(0,0),(-1,0),colors.HexColor('#DCE8F0')),('GRID',(0,0),(-1,-1),.5,colors.HexColor('#D9D9D9')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]
        for n in range(2,len(rows),2): commands.append(('BACKGROUND',(0,n),(-1,n),colors.HexColor('#F6F8FA')))
        table.setStyle(TableStyle(commands))
        story.extend([table,Spacer(1,9)])
        continue
    if line.startswith('# '): style = 'TitleResearch'; line = line[2:]
    elif line.startswith('## '): style = 'HResearch'; line = line[3:]
    elif line.startswith('### '): style = 'SubResearch'; line = line[4:]
    elif line.startswith('Versão '): style = 'MetaResearch'
    else: style = 'BodyResearch'
    story.append(Paragraph(inline(line),styles[style]))
    i += 1

doc = ResearchDoc(str(TARGET),pagesize=A4,rightMargin=52,leftMargin=52,topMargin=46,bottomMargin=49,title='Acompanhamento da pesquisa sobre Set Cover Problem',author='Felipe de Melo Elgenneni',allowSplitting=True)
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(TARGET)
