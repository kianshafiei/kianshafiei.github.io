from pathlib import Path
from PIL import Image, ImageOps
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import landscape, A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

ROOT=Path(__file__).resolve().parents[1]
IMAGES=ROOT/'assets/img'
OUT=ROOT/'assets/Kian_Shafiei_Portfolio.pdf'
CACHE=ROOT/'scripts/.cache'; CACHE.mkdir(exist_ok=True)
FONTS=ROOT/'assets/fonts'
pdfmetrics.registerFont(TTFont('Plex',str(FONTS/'IBMPlexSans-Regular.ttf')))
pdfmetrics.registerFont(TTFont('Plex-Semi',str(FONTS/'IBMPlexSans-SemiBold.ttf')))
W,H=landscape(A4)
NAVY=HexColor('#25366F'); INK=HexColor('#20242C'); MUTED=HexColor('#596170')
PAPER=HexColor('#EEECE4'); WHITE=HexColor('#FFFFFF'); LINE=HexColor('#C9CDD5')
c=canvas.Canvas(str(OUT),pagesize=(W,H),pageCompression=1)
c.setTitle('Kian Shafiei | Architecture and Computational Design Portfolio')
c.setAuthor('Kian Shafiei')
page=0
TOTAL=15

def txt(x,y,s,size=10,font='Plex',color=INK):
    c.setFillColor(color);c.setFont(font,size);c.drawString(x,y,s)

def ptext(s,x,y,w,size=9.3,leading=13,color=INK,font='Plex'):
    style=ParagraphStyle('body',fontName=font,fontSize=size,leading=leading,textColor=color)
    par=Paragraph(s,style);_,ph=par.wrap(w,1000);par.drawOn(c,x,y-ph);return y-ph

def image_file(name):
    dest=CACHE/(Path(name).stem+'.jpg')
    if not dest.exists():
        with Image.open(IMAGES/name) as original:
            im=ImageOps.exif_transpose(original)
            if getattr(im,'is_animated',False):im.seek(0)
            im=im.convert('RGB');im.thumbnail((2400,2400),Image.Resampling.LANCZOS)
            im.save(dest,'JPEG',quality=82,optimize=True,progressive=True)
    return dest

def img(name,x,y,w,h,mode='cover',bg=WHITE):
    c.setFillColor(bg);c.rect(x,y,w,h,stroke=0,fill=1)
    path=image_file(name)
    with Image.open(path) as im: iw,ih=im.size
    scale=max(w/iw,h/ih) if mode=='cover' else min(w/iw,h/ih)
    dw,dh=iw*scale,ih*scale
    c.saveState();clip=c.beginPath();clip.rect(x,y,w,h);c.clipPath(clip,stroke=0,fill=0)
    c.drawImage(ImageReader(str(path)),x+(w-dw)/2,y+(h-dh)/2,dw,dh,mask='auto')
    c.restoreState()
    c.setStrokeColor(LINE);c.setLineWidth(.4);c.rect(x,y,w,h,stroke=1,fill=0)

def label(x,y,s):txt(x,y,s.upper(),7.5,'Plex-Semi',NAVY)

def begin(section,title,subtitle=None):
    global page
    page+=1;c.setFillColor(PAPER);c.rect(0,0,W,H,stroke=0,fill=1)
    c.setStrokeColor(NAVY);c.setLineWidth(1);c.line(34,H-35,W-34,H-35)
    txt(34,H-27,'KIAN SHAFIEI  /  ARCHITECTURE + COMPUTATIONAL DESIGN',8,'Plex-Semi',NAVY)
    txt(W-120,H-27,section.upper(),8,'Plex-Semi',NAVY)
    txt(34,H-77,title,28,'Plex-Semi',INK)
    if subtitle:txt(35,H-96,subtitle,9,'Plex',MUTED)
    c.setStrokeColor(LINE);c.line(34,31,W-34,31)
    txt(34,17,'KIAN SHAFIEI',7,'Plex-Semi',NAVY)
    c.setFont('Plex',7);c.setFillColor(MUTED);c.drawRightString(W-34,17,f'{page:02d}  /  {TOTAL}')

def end():c.showPage()

def info_panel(kicker,title,body,proof,links=None):
    x=564;w=W-x-35
    label(x,493,kicker)
    y=ptext(title,x,478,w,17,20,INK,'Plex-Semi')-12
    y=ptext(body,x,y,w,9.7,14)-18
    c.setStrokeColor(NAVY);c.line(x,y,w+x,y);y-=20
    for heading,detail in proof:
        label(x,y,heading);y=ptext(detail,x,y-9,w,9,12.5,MUTED)-13
    if links:
        y=max(y,85);txt(x,y,links,8,'Plex-Semi',NAVY)

def wide_project(section,title,subtitle,main,caption,kicker,summary,proof,thumbs,main_mode='cover',link=None):
    begin(section,title,subtitle)
    img(main,34,172,505,313,main_mode)
    txt(34,159,caption,8,'Plex',MUTED)
    for i,(name,cap,mode) in enumerate(thumbs[:3]):
        x=34+i*170;img(name,x,49,160,94,mode);txt(x,40,cap,7.4,'Plex',MUTED)
    info_panel(kicker,title,summary,proof,link)
    end()

def portrait_project(section,title,subtitle,main,caption,kicker,summary,proof,support,link=None):
    begin(section,title,subtitle)
    img(main,34,63,300,423,'cover')
    txt(34,51,caption,7.6,'Plex',MUTED)
    for i,(name,cap,mode) in enumerate(support[:2]):
        y=274-i*211;img(name,344,y,195,202,mode);txt(345,y-11,cap,7.5,'Plex',MUTED)
    info_panel(kicker,title,summary,proof,link)
    end()

# Cover: typographic, with the same architectural mark used by the website.
def cover_logo(x,y,scale=1):
    c.setStrokeColor(WHITE);c.setLineWidth(1.7*scale)
    strokes=[(1,17.5,4,16),(6,15.9,10.5,13.7),(13.7,14.3,19.7,11.3),
             (24.1,12.8,31.6,9),(37.2,11.2,46.2,6.7),(53,9.6,63.5,4.3),(71.5,8,83.5,2)]
    for x1,y1,x2,y2 in strokes:
        c.line(x+x1*scale,y+(32-y1)*scale,x+x2*scale,y+(32-y2)*scale)
        c.line(x+x1*scale,y+(32-y1)*scale,x+x1*scale,y+2*scale)
        c.line(x+x2*scale,y+(32-y2)*scale,x+x2*scale,y+2*scale)
    c.line(x,y+2*scale,x+94*scale,y+2*scale)

page+=1;c.setFillColor(NAVY);c.rect(0,0,W,H,stroke=0,fill=1)
cover_logo(50,417,1.8)
txt(250,467,'KIAN SHAFIEI',38,'Plex-Semi',WHITE)
txt(253,430,'ARCHITECTURE + COMPUTATIONAL DESIGN',15,'Plex',WHITE)
c.setStrokeColor(WHITE);c.setLineWidth(.9);c.line(50,387,W-50,387)
txt(51,352,'SELECTED WORK',18,'Plex-Semi',WHITE)
txt(51,326,'DESIGN  /  DRAWINGS  /  AI TOOLS',11,'Plex',WHITE)
c.setStrokeColor(HexColor('#7383BB'));c.line(51,100,W-51,100)
txt(51,75,'2026',9,'Plex-Semi',WHITE)
txt(51,55,'kianshafiei.github.io',10,'Plex',WHITE)
txt(557,55,'KENT  /  UNITED KINGDOM',9,'Plex',WHITE)
c.showPage()

begin('Profile','Kian Shafiei','Architecture graduate  /  MSc Applied AI for Engineering')
img('portrait.jpg',534,72,273,416,'cover')
label(34,463,'What I do')
y=ptext('I design buildings and build tools that help teams test choices earlier.',34,448,465,17,23,INK,'Plex-Semi')
label(34,y-21,'Approach')
y=ptext('01  Turn design constraints into clear rules in Revit and Grasshopper.<br/>02  Check options against drawings, simulation and site conditions.<br/>03  Keep the designer responsible for the final decision.',34,y-36,465,10.2,19)
label(34,y-21,'Experience')
y=ptext('Freelance AI Developer &amp; Computational Designer  /  2026-present<br/>Machine Learning Intern, Aiolearn  /  2025-26<br/>Architectural Technician Intern, Laari Studio  /  2024-25<br/>Design &amp; Site Supervision, Tarh and Takmil  /  2020-24',34,y-36,465,9.4,16)
label(34,y-19,'Education')
ptext('MSc Applied AI for Engineering, Distinction - University of Greenwich<br/>B.E. Architecture, Distinction - Art University of Isfahan',34,y-34,465,9.4,16)
txt(534,58,'Maidstone, Kent  /  kianshafiei.github.io',8,'Plex',MUTED)
end()

begin('Contents','Selected work','A portfolio of built work, computational design and visualisation')
img('ra_stair_access_concept.webp',34,240,531,245,'cover')
img('villa-corner.webp',34,76,260,155,'cover')
img('tl_render.jpg',304,76,261,155,'cover')
txt(590,473,'01 / DIGITAL TOOLS',10,'Plex-Semi',NAVY)
ptext('04  Design agent in Revit<br/>05  Daylight surrogate<br/>06  Parametric Guggenheim Bilbao',590,458,210,10,18)
txt(590,364,'02 / ARCHITECTURE',10,'Plex-Semi',NAVY)
ptext('07-08  Villa 001<br/>09  Tantallon coastal library<br/>10  Stone façade<br/>11  Bridge roof skin',590,349,210,10,18)
txt(590,238,'03 / VISUALISATION + CODE',10,'Plex-Semi',NAVY)
ptext('12  Residential façades<br/>13  Interiors and retail<br/>14  Bathrooms<br/>15  More AI projects and contact',590,223,210,10,18)
txt(34,59,'Construction photographs and drawings are distinguished from design renders.',8,'Plex',MUTED)
end()

wide_project('Digital tools','Design agent in Revit','Regulations checked against the model',
 'ra_stair_access_concept.webp','AI concept image: revised access from hall to exterior stair','PROBLEM / RESPONSE',
 'Doors, stairs and guarding are checked manually against regulations. I built a C# add-in that reads the Revit model and marks each element pass, fail or review. An LLM selects the check and cites its clause; tested code performs the calculation.',
 [('Validation','27 automated tests in CI. Tested on Villa 001; a separate 42-question Approved Documents evaluation scored 90% for a cloud model and 62% for a local model.'),('Delivery','C# Revit API, Python/FastAPI, Three.js result viewer.')],
 [('ra_demo_poster.jpg','Actual run in Revit','cover'),('ra_stair_access_plan.png','Conceptual access plan','cover'),('dga_ui.jpg','Clause-backed answer','cover')],link='github.com/kianshafiei/revit-agent')

portrait_project('Digital tools','Daylight surrogate','A curved office façade with bay-by-bay shading',
 'shading.jpg','Façade design visualisation','DESIGN QUESTION',
 'Each bay faces a different direction. I trained a neural network on 4,000 simulated designs to predict daylight and solar gain, then used it to tune louvres and fins in Grasshopper and Dynamo for Revit.',
 [('Performance','R² 0.997 on unseen designs; about 55 times faster than the simulator.'),('Handover','Grasshopper model and a Revit/Dynamo workflow.')],
 [('dsur_curve.jpg','Daylight map on the model','contain'),('dsur_acc.jpg','Prediction against simulation','contain')],link='github.com/kianshafiei/daylight-surrogate')

wide_project('Digital tools','Parametric Guggenheim Bilbao','Open map data to controllable geometry',
 'gugg_render.jpg','AI render (Gemini) made from my Rhino model','METHOD',
 'I rebuilt the museum from OpenStreetMap footprints. Orthogonal parts become limestone blocks; free-form parts become lofted titanium volumes controlled by belly, pinch, rise, lean and twist.',
 [('Geometry','About 15,600 panels form the skin.'),('Tools','Rhino 8, Grasshopper, Python / RhinoCommon.')],
 [('gugg_final.jpg','Parametric Rhino model','contain'),('gugg_rhino.jpg','Grasshopper definition','contain'),('gugg_blocks.jpg','Mass model','contain')],link='github.com/kianshafiei/parametric-guggenheim-bilbao')

begin('Architecture','Villa 001','A 188 m² house carried from design drawings into construction')
img('villa_design_wide.webp',34,214,505,281,'cover')
img('villa-frame.webp',550,354,257,141,'cover')
img('villa-corner.webp',550,214,257,130,'cover')
label(34,201,'Design visualisation / intended scheme')
label(550,201,'Construction progress / two site viewpoints')
txt(34,172,'FROM MODEL TO SITE',15,'Plex-Semi',NAVY)
ptext('I designed the 188 m² house in Revit, produced construction drawings and specified prefabricated windows and stairs. During early construction I checked work with engineers and subcontractors. The later photographs show progress after my involvement ended.',34,153,773,11,16)
txt(34,64,'RENDER: DESIGN INTENT  /  PHOTOGRAPHS: CONSTRUCTION IN PROGRESS',8,'Plex-Semi',NAVY)
end()

begin('Architecture','Villa 001 / drawings','Site layout, spatial plan and components')
for name,x,y,w,h,cap in [
 ('villa-site-plan.webp',34,289,260,205,'01 / site plan'),('villa_plan.jpg',304,289,250,205,'02 / floor plan'),
 ('villa_window.jpg',34,65,260,205,'03 / prefabricated window'),('villa_stair.jpg',304,65,250,205,'04 / stair')]:
    img(name,x,y,w,h,'contain');label(x,y-12,cap)
label(576,475,'Drawing set')
ptext('The site geometry, floor layout and manufactured components were developed as connected parts of the construction package.',576,460,228,12,17)
c.setStrokeColor(NAVY);c.line(576,372,807,372)
ptext('<b>Design</b><br/>Revit model of the 188 m² residence.<br/><br/><b>Documentation</b><br/>Construction drawings and specifications for windows and stairs.<br/><br/><b>On site</b><br/>Early checks with engineers and subcontractors.',576,354,228,10,15)
end()

wide_project('Architecture','Tantallon coastal library','MSc research tested through a clifftop design brief',
 'tl_render.jpg','Design visualisation of the library and café','AI IN THE DESIGN PROCESS',
 'I designed a landform library and café facing Tantallon Castle. CROFT turns a written brief into structured 3D precedent searches through the Sketchfab API, with each result accepted or rejected by the designer.',
 [('Research','Twelve logged design interactions, three rejected directions, and six rules from the Hebridean blackhouse.'),('Recognition','MSc research 85%; Archibest Vernacular AI Architecture 2026 honourable mention.')],
 [('tl_1.jpg','Concept board','contain'),('croft_models.jpg','Retrieved 3D precedents','contain'),('tl_3.jpg','Section and process board','contain')])

portrait_project('Architecture','Stone façade','Panel nesting from fixed slab sizes',
 'stone.jpg','Façade design visualisation','CONSTRAINT / RULE',
 'Every offcut of stone is paid for and wasted. I set slab size and chamfered panel profile as inputs in Grasshopper, compared aligned, rotated, staggered and mixed nesting, then carried the selected layout onto the façade.',
 [('Process','Slab constraints → panel options → façade layout.'),('Tools','Rhino and Grasshopper.')],
 [('stone_axo.jpg','Panel nesting on slab','contain'),('stone_grid.jpg','Selected façade pattern','contain')])

portrait_project('Architecture','Bridge roof skin','A level bridge route beneath a rising roof',
 'bridge.jpg','Commercial complex design visualisation','GEOMETRY / COORDINATION',
 'The bridge links two buildings and holds a café. I tested roof profiles against the level pedestrian route and space for the café in Grasshopper, then coordinated the roof layers in Revit.',
 [('Design','Curved roof skin over a supporting truss.'),('Tools','Grasshopper, Revit, parametric families.')],
 [('bridge_cafe.jpg','Café inside the bridge','contain'),('bridge_wide.jpg','Bridge from the plaza','contain')])

begin('Visualisation','Residential façades','Daylight, planting and night lighting studies')
img('fd_1.jpg',34,101,373,388,'cover')
img('fn_main.jpg',419,101,388,388,'cover')
label(34,89,'Day / stepped frames and planting')
label(419,89,'Night / recessed linear lighting')
txt(34,57,'Two residential façade studies  /  design visualisations  /  3ds Max and V-Ray',9,'Plex',MUTED)
end()

begin('Visualisation','Interior and retail','Material, joinery and lighting studies')
img('ri_main.jpg',34,276,376,212,'cover');img('ri_2.jpg',34,67,376,196,'cover')
img('rs_main.jpg',423,276,384,212,'cover');img('rs_2.jpg',423,67,188,196,'cover');img('rs_4.jpg',622,67,185,196,'cover')
label(34,53,'Living, dining and kitchen');label(423,53,'Electronics store')
txt(34,502,'Residential: ceiling coves, pendant, dark joinery and a kitchen island.',8.2,'Plex',MUTED)
txt(423,502,'Retail: display joinery, product tables and an arched feature wall.',8.2,'Plex',MUTED)
end()

begin('Visualisation','Bathrooms / three schemes','Material and lighting variations for client presentation')
img('ba_main.jpg',34,130,378,359,'cover')
img('ba_2.jpg',424,312,185,177,'cover');img('ba_3.jpg',620,312,187,177,'cover')
img('ba_4.jpg',424,130,383,171,'cover')
ptext('Dark stone and backlit panels, pale stone, and terrazzo with blue tiling. The images are illustrative design visualisations.',34,107,600,10,15)
end()

begin('Code','More AI projects','Additional tested work on GitHub')
cards=[
('Drawing to quote','OCR and LightGBM flag uncertain fields on engineering drawings for estimator review. On 180 unseen drawings, reviewing the flagged 9% raised fully correct drawings from 72% to 98%.'),
('Thermal comfort','Predicts occupant comfort from low-cost sensor data, tested on unseen buildings using ASHRAE Global Thermal Comfort Database II.'),
('Human-AI resilience','Agent-based model of how human and AI teams cope with and recover from disruptions.'),
('Student early warning','Uses OULAD learning-platform data to flag students at risk, with calibration and fairness checks.'),
('Volunteer matcher','Hybrid BM25 and MiniLM retrieval connects people to opportunities and explains its suggestions.'),
]
for i,(title,body) in enumerate(cards):
    col=i%2;row=i//2;x=34+col*390;y=367-row*132
    c.setFillColor(WHITE);c.roundRect(x,y,375,115,4,stroke=0,fill=1)
    label(x+15,y+90,f'{i+1:02d} / {title}')
    ptext(body,x+15,y+78,345,9.5,13)
txt(425,96,'EXPLORE THE CODE',8,'Plex-Semi',NAVY)
txt(425,77,'github.com/kianshafiei',12,'Plex-Semi',INK)
c.linkURL('https://github.com/kianshafiei',(425,65,800,105),relative=0)
end()

assert page==TOTAL,page
c.save()
print(OUT,OUT.stat().st_size,'bytes',page,'pages')
