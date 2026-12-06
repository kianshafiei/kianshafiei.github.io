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
    c.setFont('Plex',7);c.setFillColor(MUTED);c.drawRightString(W-34,17,f'{page:02d}  /  14')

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
    img(main,34,63,245,423,'contain')
    txt(34,51,caption,7.6,'Plex',MUTED)
    for i,(name,cap,mode) in enumerate(support[:2]):
        y=274-i*211;img(name,294,y,245,202,mode);txt(295,y-11,cap,7.5,'Plex',MUTED)
    info_panel(kicker,title,summary,proof,link)
    end()

# Cover: one built-work image and one design image, explicitly distinguished.
page+=1;c.setFillColor(NAVY);c.rect(0,0,W,H,stroke=0,fill=1)
img('villa-frame.webp',493,42,315,244,'cover')
img('villa.jpg',493,296,315,261,'contain',PAPER)
c.setFillColor(WHITE);c.setFont('Plex-Semi',37);c.drawString(42,451,'KIAN SHAFIEI')
c.setFont('Plex',15);c.drawString(43,410,'ARCHITECTURE +')
c.drawString(43,387,'COMPUTATIONAL DESIGN')
c.setStrokeColor(WHITE);c.setLineWidth(1);c.line(43,358,433,358)
ptext('Design rules, working drawings and AI tools tested against real building questions.',43,340,385,14,21,WHITE)
txt(43,102,'SELECTED WORK  /  2026',8,'Plex-Semi',WHITE)
txt(43,75,'kianshafiei.github.io',10,'Plex',WHITE)
txt(498,568,'VILLA 001  /  DESIGN VISUALISATION',7,'Plex-Semi',WHITE)
txt(498,31,'VILLA 001  /  EARLY CONSTRUCTION',7,'Plex-Semi',WHITE)
c.showPage()

begin('Contents','Selected work','A portfolio of built work, computational design and visualisation')
img('ra_render.jpg',34,155,296,330,'contain')
img('villa-corner.webp',341,320,224,165,'cover')
img('tl_render.jpg',341,155,224,155,'cover')
txt(590,473,'01 / DIGITAL TOOLS',10,'Plex-Semi',NAVY)
ptext('03  Design agent in Revit<br/>04  Daylight surrogate<br/>05  Parametric Guggenheim Bilbao',590,458,210,10,18)
txt(590,364,'02 / ARCHITECTURE',10,'Plex-Semi',NAVY)
ptext('06-07  Villa 001<br/>08  Tantallon coastal library<br/>09  Stone façade<br/>10  Bridge roof skin',590,349,210,10,18)
txt(590,238,'03 / VISUALISATION + CODE',10,'Plex-Semi',NAVY)
ptext('11  Residential façades<br/>12  Interiors and retail<br/>13  Bathrooms<br/>14  More AI projects and contact',590,223,210,10,18)
txt(34,143,'Actual construction photographs and drawings are labelled separately from design renders.',8,'Plex',MUTED)
end()

wide_project('Digital tools','Design agent in Revit','Regulations checked against the model',
 'ra_render.jpg','AI visualisation from the tested model and agent results','PROBLEM / RESPONSE',
 'Doors, stairs and guarding are checked manually against regulations. I built a C# add-in that reads the Revit model and marks each element pass, fail or review. An LLM selects the check and cites its clause; tested code performs the calculation.',
 [('Validation','27 automated tests in CI. Tested on Villa 001; a separate 42-question Approved Documents evaluation scored 90% for a cloud model and 62% for a local model.'),('Delivery','C# Revit API, Python/FastAPI, Three.js result viewer.')],
 [('ra_demo_poster.jpg','Actual run in Revit','contain'),('ra_comments.jpg','Verdict in Revit properties','contain'),('dga_ui.jpg','Clause-backed answer','contain')],link='github.com/kianshafiei/revit-agent')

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
img('villa-frame.webp',34,275,333,213,'cover');img('villa-corner.webp',376,275,333,213,'cover')
img('villa.jpg',718,120,89,368,'contain')
label(34,262,'01 / concrete frame');label(376,262,'02 / glazing and cladding');label(718,106,'design intent')
txt(34,218,'FROM MODEL TO SITE',15,'Plex-Semi',NAVY)
ptext('I designed the house in Revit, produced construction drawings and specified prefabricated windows and stairs. During early construction I checked work with engineers and subcontractors. The later photographs show progress after my involvement ended.',34,199,600,11,16)
txt(34,94,'PHOTOGRAPHS: CONSTRUCTION IN PROGRESS',8,'Plex-Semi',NAVY)
txt(34,76,'RIGHT: DESIGN VISUALISATION, NOT A COMPLETED BUILDING',8,'Plex-Semi',NAVY)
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
img('fd_1.jpg',34,71,218,418,'contain');img('fd_2.jpg',260,281,190,208,'contain')
img('fn_main.jpg',459,71,225,418,'contain');img('fn_2.jpg',693,281,114,208,'contain')
label(260,264,'Daytime composition');label(693,264,'Night entrance')
ptext('Day scheme: stepped white frames and planted balconies. Night scheme: recessed linear light tracing stepped frames and fluted panels. These are design visualisations.',260,235,190,9.5,14)
ptext('Exterior visualisation<br/>Façade design<br/>3ds Max / V-Ray',693,232,115,9.2,15)
end()

begin('Visualisation','Interior and retail','Material, joinery and lighting studies')
img('ri_main.jpg',34,276,376,212,'cover');img('ri_2.jpg',34,67,376,196,'cover')
img('rs_main.jpg',423,276,384,212,'cover');img('rs_2.jpg',423,67,188,196,'contain');img('rs_4.jpg',622,67,185,196,'contain')
label(34,53,'Living, dining and kitchen');label(423,53,'Electronics store')
txt(34,502,'Residential: ceiling coves, pendant, dark joinery and a kitchen island.',8.2,'Plex',MUTED)
txt(423,502,'Retail: display joinery, product tables and an arched feature wall.',8.2,'Plex',MUTED)
end()

begin('Visualisation','Bathrooms / three schemes','Material and lighting variations for client presentation')
img('ba_main.jpg',34,130,378,359,'cover')
img('ba_2.jpg',424,312,185,177,'cover');img('ba_3.jpg',620,312,187,177,'cover')
img('ba_4.jpg',424,130,383,171,'contain')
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

assert page==14,page
c.save()
print(OUT,OUT.stat().st_size,'bytes',page,'pages')
