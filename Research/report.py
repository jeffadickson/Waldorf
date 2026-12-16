from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from PIL import Image,ImageDraw
import fitz,json
from geom import *
ink='#112F35';teal='#006861'
c=Canvas('body.pdf',pagesize=(612,792))
def txt(x,y,s,size=11,font='Helvetica',col=ink):
 c.setFont(font,size);c.setFillColor(HexColor(col));c.drawString(x,792-y,s)
def par(y,s,w=530,x=40,sz=11):
 for line in simpleSplit(s,'Helvetica',sz,w):
  txt(x,y,line,sz);y+=sz*1.35
 return y
def link(x,y,s,url):
 txt(x,y,s,9,'Helvetica-Bold',teal);c.linkURL(url,(x,792-y-3,x+c.stringWidth(s,'Helvetica-Bold',9),792-y+10),relative=0)
def page(n,title):
 txt(40,39,'807 WALDORF ROAD     /     LA CAÑADA FLINTRIDGE                                    ARCHIVE     0'+str(n),10,'Helvetica-Bold',teal)
 txt(40,79,title,26,'Times-Bold')
 c.setStrokeColor(HexColor('#bad2cc'));c.line(40,43,572,43)
 txt(40,766,'WALDORF ROAD     /     HISTORICAL MAPS AND AERIALS                                         16 DEC 2026',9,'Helvetica-Bold',teal)
def image(f,x,y,w,h):c.drawImage(f,x,792-y-h,w,h)
def hd(x,y,s):txt(x,y,s,13,'Helvetica-Bold',teal)
page(1,'A track appears to cross the lot')
par(107,'The fine line enters from the west, crosses the middle of the gold outline and bends downhill toward Waldorf. Both photographs show the same turn. The route looks like a made path, but the aerials cannot tell us who used it.')
for j,n in enumerate([34,8]):
 x=40+270*j
 image('op%d.png'%n,x,159,262,168)
 hd(x,348,['1928   /   C-300 K-249','1938   /   AXJ-1938 72-45'][j])
 link(x,366,'Open the original UCSB scan (TIFF)',json.load(open('urls'))[str(n)])
par(394,'Gold shows the current parcel. Turquoise shows the county road centerlines for St. Katherine Drive above and Waldorf Road below. The fine gray line between them is in the photographs. North is up.',sz=10)
hd(40,449,'Could it have been a bridle path?')
par(470,'Yes. A local history reports that the Flintridge Hotel opened with a riding academy and miles of bridle trails. The city also reproduced a Flintridge Sales Co. map of riding routes. That small promotional map has too little detail to identify this particular bend. I found no designation of this track as a bridle path on the recorded sheets reviewed.')
link(40,538,'Hotel history  /  Glendale News-Press, April 2014','https://www.latimes.com/socal/glendale-news-press/tn-gnp-me-verdugo-views-how-former-hotel-became-flintridge-sacred-heart-20140409-story.html')
link(316,538,'City Trails Master Plan  /  Appendix 2','https://lcf.ca.gov/wp-content/uploads/2020/01/Trail_Master_Plan_LCF_3-2006.pdf#page=48')
hd(40,581,'How much confidence should we put in the crossing?')
par(602,'I aligned the scans using surviving bends and junctions, then placed the county parcel polygon over each. Both views share the same modern reference, so a common alignment error is possible. The track appears to cross the lot, but the exact route relative to the house remains uncertain. These maps cannot establish an easement.')
link(40,689,'County parcel geometry  /  5822-022-031','https://services.arcgis.com/RmCCgQtiZLDCtblq/arcgis/rest/services/SD5_Parcels_Cadastral/FeatureServer/1')
link(316,689,'County street centerlines  /  CAMS','https://services.arcgis.com/RmCCgQtiZLDCtblq/arcgis/rest/services/eGIS_Addressing_ROAD_LINES/FeatureServer/0')
c.showPage()
page(2,'The original ridge boundary')
par(107,'Los Angeles County recorded Flintridge on April 8, 1914. Map Book 26, page 30 shows Lot 35 of Block 16 as 76.24 acres. This view turns the county scan so north points up.')
Image.open('lot.png').transpose(Image.Transpose.ROTATE_270).save('rot.png')
image('rot.png',40,155,532,344)
hd(40,525,'Look along the lower edge of Lot 35')
par(548,'The surveyor describes the line as following the summit of the ridge. That describes the boundary. It does not establish that a horse trail ran along it. The original lot predates the 1928 aerial by fourteen years.')
par(611,'The assessor describes 807 as portions of Lot 35 and Lot A of the Sicomoro Canon Tract. It also uses Lot 24, Block A of Tract 9575 as a reference. Sheet 3 of that 1927 subdivision shows the adjacent lot and the early Waldorf Road alignment. The old road name extended beyond the modern street segment.')
link(40,699,'LA County Assessor  /  parcel record','https://portal.assessor.lacounty.gov/parceldetail/5822022031')
link(316,699,'1914 recorded map  /  scan page 18','https://pw.lacounty.gov/sur/nas/landrecords/tract/MB0026/TR0026-023.pdf#page=18')
c.showPage()
page(3,'The hillside south of Waldorf')
par(106,'Each frame covers the same area looking straight down, with south at the bottom. The gold outline locates 807 near the top of each view. Compare the land directly below it.')
ring=[pixel(p) for p in json.load(open('pr33'))['features'][0]['geometry']['rings'][0]]
for i,(n,yr) in enumerate([(30,1960),(7,1965),(31,1968),(1,1976)]):
 im=Image.open('frame%d.jpg'%n).crop((450,450,1350,1080)).convert('RGB')
 d=ImageDraw.Draw(im);pts=[((u-725)*3-450,(v-795)*3-450) for u,v in ring]
 d.line(pts,'black',7);d.line(pts,'#ffce51',4);im.save('south%d.jpg'%n,quality=96)
 x=40+i%2*270;y=147+i//2*223
 image('south%d.jpg'%n,x,y,262,183);link(x,y+17+183,str(yr)+'   /   UCSB original scan',json.load(open('urls'))[str(n)])
hd(40,603,'A subdivision took shape in stages')
par(624,'A 1949 plan, Tract 14269, already divided this hillside. On July 8, 1964, the county recorded Tract 28337. Its sixth sheet shows Waldorf, Wendover, Karen Lynn and San Augustine. The 1965 and 1968 flights show broad areas of bare ground and graded terraces. Houses occupy many of those sites by 1976. The photos cannot measure the depth of cut or fill.')
txt(40,721,'The appendix contains county survey sheets and the city’s historical bridle map. See PDF bookmarks.',9,'Helvetica-Bold',teal)
c.showPage()
page(4,'The clearing beyond the road')
par(108,'The broad pale strip continues roughly 1,100 feet west of the present end of Waldorf toward the St. Katherine hairpin near Figueroa. This is a rough distance along the 1938 clearing. The thin, higher track is a separate feature.')
for j,n in enumerate([8,2,1]):
 im=Image.open('frame%d.jpg'%n).crop((45,390,1185,750)).convert('RGB')
 d=ImageDraw.Draw(im)
 for paths,col in [([ring],'#ffca51'),(lines('Waldorf'),'#48eddf')]:
  for l in paths:
   points=[((u-725)*3-45,(v-795)*3-390) for u,v in l]
   d.line(points,'#0c2229',6);d.line(points,col,3)
 f='wd%d.jpg'%n;im.save(f,quality=96)
 yy=150+j*178
 image(f,40,yy,532,168)
 c.setFillColor(HexColor(ink));c.rect(48,792-yy-27,47,20,fill=1,stroke=0)
 txt(56,yy+21,str([1938,1956,1976][j]),12,'Helvetica-Bold','#ffffff')
par(698,'Gold marks 807. Turquoise follows the modern county street centerline. The 1949 and 1964 maps do not show a continuous Waldorf through to Figueroa. A strip of cleared earth alone cannot establish the intended street width or purpose.',sz=10)
c.showPage()
c.save()
doc=fitz.open('body.pdf');toc=[[1,t,i+1] for i,t in enumerate(['The track at 807','The original ridge','Hillside development','West of the road end'])]
for f,p,rot,t in [('bk2',1,0,'1914 | Flintridge title sheet'),('bk2',18,90,'1914 | Lot 35, Block 16'),('lcf.ca.gov.pdf',48,90,'City appendix | Bridle paths'),('TR0137-051.pdf',3,0,'1927 | Tract 9575, Lot 24'),('TR0356-028.pdf',2,90,'1949 | Tract 14269'),('TR0725-051.pdf',6,90,'1964 | Tract 28337, sheet 6')]:
 src=fitz.open(f,filetype='pdf');doc.insert_pdf(src,from_page=p-1,to_page=p-1);pg=doc[-1];pg.set_rotation((pg.rotation+rot)%360);toc.append([1,t,len(doc)])
doc.set_toc(toc);doc.save('Waldorf-History.pdf',garbage=4,deflate=True)
for i,p in enumerate(doc):
 p.get_pixmap(matrix=fitz.Matrix(300/p.rect.width,300/p.rect.width)).save('testpg%d.png'%i)
