"""Reproducible French report export: Markdown + actual screenshots -> a paginated PDF."""
from html import escape
from pathlib import Path
import re
from markdown_it import MarkdownIt
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Image, PageBreak, Paragraph, Preformatted, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
OUTPUT = ROOT / 'output' / 'pdf'
OUTPUT.mkdir(parents=True, exist_ok=True)
NAVY, BLUE, ORANGE = colors.HexColor('#0B2A4A'), colors.HexColor('#1E5AA8'), colors.HexColor('#FF7A00')
PALE, INK, MUTED = colors.HexColor('#F1F6FC'), colors.HexColor('#33455D'), colors.HexColor('#8191A5')

font_candidates = [
    (Path('C:/Windows/Fonts'), {'Body': 'arial.ttf', 'Body-Bold': 'arialbd.ttf', 'Body-Italic': 'ariali.ttf', 'Mono': 'consola.ttf'}),
    (Path('/usr/share/fonts/truetype/dejavu'), {'Body': 'DejaVuSans.ttf', 'Body-Bold': 'DejaVuSans-Bold.ttf', 'Body-Italic': 'DejaVuSans-Oblique.ttf', 'Mono': 'DejaVuSansMono.ttf'}),
]
for directory, files in font_candidates:
    if all((directory / file).exists() for file in files.values()):
        for name, file in files.items():
            pdfmetrics.registerFont(TTFont(name, str(directory / file)))
        break
else:
    raise SystemExit('Install Arial or DejaVu fonts to preserve French text in the PDF.')
pdfmetrics.registerFontFamily('Body', normal='Body', bold='Body-Bold', italic='Body-Italic', boldItalic='Body-Bold')

styles = getSampleStyleSheet()
styles.add(ParagraphStyle('ReportBody', fontName='Body', fontSize=9.4, leading=14.6, textColor=INK, spaceAfter=10, allowWidows=0, allowOrphans=0))
styles.add(ParagraphStyle('ReportH1', fontName='Body-Bold', fontSize=19, leading=25, textColor=NAVY, spaceBefore=4, spaceAfter=18, keepWithNext=True))
styles.add(ParagraphStyle('ReportH2', fontName='Body-Bold', fontSize=11.8, leading=16, textColor=BLUE, spaceBefore=12, spaceAfter=9, keepWithNext=True))
styles.add(ParagraphStyle('ReportH3', parent=styles['ReportH2'], fontSize=10.5, leading=14))
styles.add(ParagraphStyle('Caption', fontName='Body-Italic', fontSize=8.1, leading=11.8, textColor=MUTED, alignment=TA_CENTER, spaceAfter=14))
styles.add(ParagraphStyle('Cell', fontName='Body', fontSize=8, leading=11.5, textColor=INK))
styles.add(ParagraphStyle('HeaderCell', parent=styles['Cell'], fontName='Body-Bold', textColor=colors.white))
styles.add(ParagraphStyle('CodeBlock', fontName='Mono', fontSize=7.4, leading=10.5, textColor=NAVY, backColor=PALE, borderPadding=10, spaceBefore=7, spaceAfter=16))
styles.add(ParagraphStyle('BulletBody', parent=styles['ReportBody'], leftIndent=12, firstLineIndent=-10, spaceAfter=7))
WIDTH, HEIGHT = A4
CONTENT_WIDTH = WIDTH - 36 * mm


def inline(children):
    result = []
    for child in children or []:
        if child.type == 'text':
            result.append(escape(child.content))
        elif child.type == 'code_inline':
            result.append('<font name="Mono" size="8.3" color="#1E5AA8">' + escape(child.content) + '</font>')
        elif child.type in ['softbreak', 'hardbreak']:
            result.append(' ' if child.type == 'softbreak' else '<br/>')
        elif child.type == 'strong_open': result.append('<b>')
        elif child.type == 'strong_close': result.append('</b>')
        elif child.type == 'em_open': result.append('<i>')
        elif child.type == 'em_close': result.append('</i>')
        elif child.type == 'link_open':
            href = child.attrGet('href') or ''
            result.append('<link color="#1E5AA8" href="' + escape(href, quote=True) + '">')
        elif child.type == 'link_close': result.append('</link>')
    return ''.join(result)


def decorate(canvas, doc):
    canvas.saveState()
    if doc.page == 1:
        canvas.setFillColor(NAVY); canvas.rect(0, HEIGHT - 292, WIDTH, 292, fill=1, stroke=0)
        canvas.setFillColor(ORANGE); canvas.rect(48, HEIGHT - 315, 47, 5, fill=1, stroke=0)
        canvas.setFont('Body-Bold', 9); canvas.setFillColor(colors.HexColor('#A9C5E0'))
        canvas.drawString(48, HEIGHT - 69, 'ENSET  /  UNIVERSITÉ HASSAN II DE CASABLANCA')
        canvas.setFillColor(colors.white); canvas.setFont('Body-Bold', 31)
        for y, line in [(124, 'Examen Systèmes'), (167, 'Distribués Agentiques')]: canvas.drawString(48, HEIGHT - y, line)
        canvas.setFont('Body', 14); canvas.setFillColor(colors.HexColor('#C2D7EB'))
        canvas.drawString(48, HEIGHT - 211, 'Application bancaire - CQRS et Event Sourcing')
        canvas.setFont('Body', 10); canvas.drawString(48, HEIGHT - 239, 'Spring Boot  /  Axon Server  /  MCP  /  Gemini  /  React')
        canvas.setFillColor(MUTED); canvas.setFont('Body', 9); canvas.drawString(48, HEIGHT - 370, 'RAPPORT TECHNIQUE ET PREUVES DE VALIDATION')
        canvas.setFillColor(NAVY); canvas.setFont('Body-Bold', 27); canvas.drawString(48, HEIGHT - 413, 'Mustapha Aarab')
        canvas.setFont('Body', 13); canvas.setFillColor(BLUE); canvas.drawString(48, HEIGHT - 443, 'Master SDIA - ENSET, UH2C')
        canvas.setFillColor(PALE); canvas.roundRect(48, 148, WIDTH - 96, 142, 9, fill=1, stroke=0)
        for label, value, y in [('Enseignant', 'Pr. Mohamed YOUSSFI', 255), ('Épreuve', 'Systèmes distribués agentiques', 218), ('Date', '7 décembre 2026', 181)]:
            canvas.setFont('Body', 9); canvas.setFillColor(MUTED); canvas.drawString(66, y, label)
            canvas.setFont('Body-Bold', 10); canvas.setFillColor(NAVY); canvas.drawString(190, y, value)
        canvas.setFont('Body', 8); canvas.setFillColor(MUTED); canvas.drawString(48, 98, 'Les résultats présentés reposent sur les vérifications du dépôt et de son exécution.')
    else:
        canvas.setFillColor(NAVY); canvas.rect(0, HEIGHT - 9, WIDTH, 9, fill=1, stroke=0)
        canvas.setFillColor(ORANGE); canvas.rect(0, HEIGHT - 12, 65, 3, fill=1, stroke=0)
        canvas.setFont('Body-Bold', 7.5); canvas.setFillColor(MUTED)
        canvas.drawString(18 * mm, HEIGHT - 32, 'ATLAS BANK  /  EXAMEN SYSTÈMES DISTRIBUÉS AGENTIQUES')
        canvas.setStrokeColor(colors.HexColor('#E3EAF3')); canvas.line(18 * mm, 42, WIDTH - 18 * mm, 42)
        canvas.setFont('Body', 7.5); canvas.drawString(18 * mm, 28, 'Mustapha Aarab - Master SDIA - ENSET')
        canvas.drawRightString(WIDTH - 18 * mm, 28, str(doc.page))
    canvas.restoreState()


class ReportDoc(SimpleDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name == 'ReportH1':
            title = flowable.getPlainText()
            bookmark = 'section-' + str(self.page) + '-' + str(len(title))
            self.canv.bookmarkPage(bookmark)
            self.canv.addOutlineEntry(title, bookmark, 0, False)


source = (DOCS / 'rapport.md').read_text(encoding='utf-8')
source = source[source.index('## Présentation'):]
results = (DOCS / 'validation-results.md').read_text(encoding='utf-8')
marker = "Les résultats définitifs de cette section sont générés à partir des fichiers JUnit et des vérifications réelles dans `docs/validation-results.md`. Ils distinguent les règles métier, les appels HTTP, le navigateur et l'exécution conteneurisée. Une capture manquante ou un service indisponible doit être signalé explicitement, jamais remplacé par une preuve inventée."
source = source.replace(marker, results.replace('## Résultats de validation', '### Résultats de validation'))
tokens = MarkdownIt('commonmark', {'linkify': False}).enable('table').parse(source)
story = [Spacer(1, 1), PageBreak()]
i, sections, in_list = 0, 0, 0
while i < len(tokens):
    token = tokens[i]
    if token.type == 'heading_open':
        level = int(token.tag[1])
        if level == 2:
            if sections: story.append(PageBreak())
            sections += 1
        story.append(Paragraph(inline(tokens[i + 1].children), styles['ReportH1' if level == 2 else 'ReportH2' if level == 3 else 'ReportH3']))
        i += 3; continue
    if token.type == 'fence':
        story.append(Preformatted(token.content.rstrip(), styles['CodeBlock'], maxLineLength=94))
    elif token.type in ['bullet_list_open', 'ordered_list_open']:
        in_list += 1
    elif token.type in ['bullet_list_close', 'ordered_list_close']:
        in_list -= 1
    elif token.type == 'paragraph_open':
        content = tokens[i + 1]
        pictures = [c for c in content.children or [] if c.type == 'image']
        if pictures:
            for picture in pictures:
                path = DOCS / picture.attrGet('src')
                if not path.exists(): raise FileNotFoundError('Missing factual report screenshot: ' + str(path))
                img = Image(str(path))
                max_height = 330 if path.name != 'mobile.png' else 355
                scale = min(CONTENT_WIDTH / img.imageWidth, max_height / img.imageHeight)
                img.drawWidth, img.drawHeight = img.imageWidth * scale, img.imageHeight * scale
                img.hAlign = 'CENTER'
                story += [Spacer(1, 7), img, Spacer(1, 7), Paragraph(escape(picture.content), styles['Caption'])]
        else:
            story.append(Paragraph(('• ' if in_list else '') + inline(content.children), styles['BulletBody' if in_list else 'ReportBody']))
        i += 3; continue
    elif token.type == 'table_open':
        rows, row, cell = [], [], None
        i += 1
        while tokens[i].type != 'table_close':
            part = tokens[i]
            if part.type == 'tr_open': row = []
            elif part.type in ['th_open', 'td_open']: cell = part.type
            elif part.type == 'inline' and cell:
                row.append(Paragraph(inline(part.children), styles['HeaderCell' if cell == 'th_open' else 'Cell']))
            elif part.type == 'tr_close': rows.append(row)
            elif part.type in ['th_close', 'td_close']: cell = None
            i += 1
        table = Table(rows, colWidths=[CONTENT_WIDTH / len(rows[0])] * len(rows[0]), repeatRows=1, hAlign='LEFT')
        table.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), NAVY), ('ROWBACKGROUNDS', (0, 1), (-1, -1), [PALE, colors.white]), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 9), ('RIGHTPADDING', (0, 0), (-1, -1), 9), ('TOPPADDING', (0, 0), (-1, -1), 8), ('BOTTOMPADDING', (0, 0), (-1, -1), 8), ('LINEBELOW', (0, 0), (-1, 0), .7, BLUE), ('LINEBELOW', (0, 1), (-1, -1), .3, colors.HexColor('#E1EAF5'))]))
        story += [table, Spacer(1, 15)]
    i += 1

doc = ReportDoc(str(OUTPUT / 'rapport.pdf'), pagesize=A4, rightMargin=18 * mm, leftMargin=18 * mm, topMargin=20 * mm, bottomMargin=19 * mm, title='Examen Systèmes Distribués Agentiques - Mustapha Aarab', author='Mustapha Aarab', subject='ENSET Master SDIA - CQRS, Event Sourcing, MCP et Gemini')
doc.build(story, onFirstPage=decorate, onLaterPages=decorate)
print('PDF exported:', OUTPUT / 'rapport.pdf')
