from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/Kian_Shafiei_CV.pdf'
FONTS=ROOT/'assets/fonts'
pdfmetrics.registerFont(TTFont('Plex',str(FONTS/'IBMPlexSans-Regular.ttf')))
pdfmetrics.registerFont(TTFont('Plex-Semi',str(FONTS/'IBMPlexSans-SemiBold.ttf')))
NAVY=HexColor('#25366F'); INK=HexColor('#20242C'); MUTED=HexColor('#596170'); LINE=HexColor('#D5D8DF')
W,H=A4; M=38; X=M; RIGHT=W-M; WIDTH=W-2*M
c=canvas.Canvas(str(OUT),pagesize=A4,pageCompression=1)
c.setTitle('Kian Shafiei | Computational Design and BIM Automation CV')
c.setAuthor('Kian Shafiei')
y=H-35

def text(x,y,s,size=9,font='Plex',color=INK):
    c.setFillColor(color);c.setFont(font,size);c.drawString(x,y,s)

def rule(y):
    c.setStrokeColor(LINE);c.setLineWidth(.6);c.line(M,y,RIGHT,y)

def para(s,x,y,width=WIDTH,size=9.2,leading=12.7,color=INK,font='Plex'):
    style=ParagraphStyle('x',fontName=font,fontSize=size,leading=leading,textColor=color,alignment=TA_LEFT)
    p=Paragraph(s,style);_,height=p.wrap(width,1000);p.drawOn(c,x,y-height);return y-height

def heading(s,y):
    c.setStrokeColor(NAVY);c.setLineWidth(1.4);c.line(M,y,RIGHT,y)
    text(M,y-15,s.upper(),8.5,'Plex-Semi',NAVY)
    return y-29

def entry(role,dates,body,y):
    text(M,y,role,10,'Plex-Semi')
    c.setFont('Plex',8.6);c.setFillColor(MUTED);c.drawRightString(RIGHT,y,dates)
    y=para(body,M+11,y-8,WIDTH-11,9.3,13.4)
    return y-13

text(M,y,'KIAN SHAFIEI',23,'Plex-Semi',NAVY);y-=22
text(M,y,'COMPUTATIONAL DESIGN  /  BIM AUTOMATION  /  APPLIED AI',8.4,'Plex-Semi',NAVY);y-=17
text(M,y,'Maidstone, Kent  |  +44 7933 767267  |  kian.shafiei1380@gmail.com',8.5);y-=13
text(M,y,'kianshafiei.github.io  |  linkedin.com/in/kianshafiei  |  github.com/kianshafiei',8.5);y-=17
rule(y);y-=13
y=para('Architecture graduate with an MSc in Applied AI for Engineering. I build Revit and Grasshopper workflows that turn design rules into checks, options and construction information.',M,y,WIDTH,10,14.5)
y-=17

y=heading('Selected work',y)
y=entry('Revit design agent  |  C#, Revit API, Python','2026',
        'Built an add-in to check doors, stairs and guarding against Approved Documents, marking each element pass, fail or review. An LLM cites the clause; tested code performs the measurements. 27 automated tests in CI.',y)
y=entry('Curved office façade  |  Grasshopper, Dynamo, neural network','2026',
        'Trained on 4,000 simulated designs to predict daylight and solar gain (R² 0.997 on unseen designs); used predictions to tune louvres and fins by bay. Handed over Grasshopper and Revit/Dynamo workflows.',y)
y=entry('Villa 001  |  Revit, construction drawings','2020-24',
        'Designed a 188 m² house, specified prefabricated windows and stairs, and checked early site work with engineers and subcontractors. Construction progress and drawings are on the portfolio site.',y)
y=entry('CROFT  |  MSc research, Python, LLM retrieval','2026',
        'Built a tool that turns design briefs into 3D precedent searches via the Sketchfab API, with the designer accepting or rejecting each result. Tested it through the Tantallon library concept.',y)

y=heading('Experience',y-2)
y=entry('Freelance AI Developer & Computational Designer','Mar 2026-present',
        'Kian Shafiei Studio - Revit add-in, curved façade workflow and parametric reference models.',y)
y=entry('Machine Learning Intern  |  Aiolearn, remote','Mar 2025-Mar 2026',
        'Built and evaluated Python ML models; contributed to team work on an LLM and a GAN.',y)
y=entry('Site Management Work Shadowing  |  Galliford Try','Sep 2025-Sep 2026',
        'Observed inspections, health and safety practice and trade coordination on London sites (part-time, ad hoc).',y)
y=entry('Architectural Technician Intern  |  Laari Studio','Jan 2024-Jan 2025',
        'Produced plans, sections, elevations and details for residential and commercial work.',y)
y=entry('Design & Site Supervision  |  Tarh and Takmil','Jan 2020-Jan 2024',
        'Produced Revit construction drawings and coordinated drawing changes with site teams, alongside the degree.',y)

y=heading('Education & tools',y-2)
y=para('<b>MSc Applied AI for Engineering, Distinction</b> - University of Greenwich, 2025-26<br/><b>B.E. Architecture, Distinction</b> - Art University of Isfahan, 2020-24',M,y,WIDTH,8.8,12.3)
y-=10
y=para('<b>Tools:</b> Revit, Revit API, Dynamo, Rhino, Grasshopper, Python, C#, PyTorch, scikit-learn, AutoCAD, Git.<br/><b>Also:</b> Autodesk-certified Revit instructor; full UK driving licence; English and Persian.',M,y,WIDTH,8.8,12.3)
if y<37: raise RuntimeError(f'CV content overflows: {y}')
c.setStrokeColor(LINE);c.line(M,30,RIGHT,30)
text(M,20,'Portfolio: kianshafiei.github.io',7.8,'Plex-Semi',NAVY)
c.linkURL('https://kianshafiei.github.io',(M,15,220,34),relative=0)
c.save()
print(OUT,'bottom',y)
