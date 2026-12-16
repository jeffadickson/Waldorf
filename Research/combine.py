import fitz,glob,os
exec(open('build.py').read().split("out=open('viewer')")[0])
doc=fitz.open();toc=[];targets=[]
ink=(.06,.18,.21);green=(0,.38,.36);white=(1,1,1);gold=(1,.78,.26)
def new(t,sec,level=1):
 global p
 p=doc.new_page(width=612,height=792)
 toc.append([level,t,len(doc)])
 text(36,35,sec.upper(),9,'hebo',green)
 text(36,76,t,26,'tiro')
 p.draw_line((36,747),(576,747),color=green,width=.6)
 text(36,766,'807 WALDORF ROAD     /     LA CAÑADA FLINTRIDGE',9,'hebo',green)
 text(540,766,str(len(doc)).zfill(2),10,'hebo',green)
def text(x,y,s,sz=11,font='helv',col=ink):p.insert_text((x,y),s,fontsize=sz,fontname=font,color=col)
def para(y,t,h=80,sz=11):
 assert p.insert_textbox((36,y,576,y+h),t,fontsize=sz,fontname='helv',lineheight=1.34,color=ink)>=0,t
def url(x,y,s,u):
 text(x,y,s,10,'hebo',green);p.insert_link(dict(kind=fitz.LINK_URI,uri=u,**{'from':fitz.Rect(x,y-12,x+fitz.get_text_length(s,'hebo',10),y+3)}))
def jump(y,s,k):
 text(36,y,s,12,'hebo',green);text(534,y,str(k).zfill(2),12,'hebo',ink);targets.append((len(doc)-1,(33,y-16,575,y+5),k))
def img(f,r):
 if isinstance(f,str):p.insert_image(r,filename=f)
 else:p.insert_image(r,stream=f)
def add(f,title,level=1,first=1,last=None,angle=0):
 d=fitz.open(f,filetype='pdf')
 toc.append([level,title,len(doc)+1]);doc.insert_pdf(d,from_page=first-1,to_page=(last-1 if last else -1))
 if angle:doc[-1].set_rotation((doc[-1].rotation+angle)%360)
new('807 Waldorf Road','A hillside history    /    La Cañada Flintridge    /    1914 to 2026')
img('frame34.jpg',(36,94,576,454))
text(36,471,'1928     /     Flintridge from above     /     UC Santa Barbara Library, C-300 K-249',10,'hebo',green)
para(491,'The faint track, the hotel and the changing shape of the ridge. Select a section below or use the PDF bookmarks. The appendix preserves the original county map sheets at their scanned size.',50)
for j,(t,n) in enumerate([('The crossing, the ridge and the wider clearing',2),('The riding academy and the bridle map',6),('Your photograph and the 15 aligned views',8),('Eleven full photographic frames',24),('UCSB flight index and research notes',35),('County map directory and complete map sets',38),('Go directly to the original Lot 35 survey',56)]):jump(561+j*26,t,n)
add('body.pdf','Findings',1)
for k,s in enumerate(['The faint track','Lot 35','Hillside grading','The western clearing']):toc.append([2,s,2+k])
new('The hotel and its riding academy','Flintridge Hotel    /    1927 to 1931')
para(99,'Frank P. Flint opened the hilltop hotel in 1927. The Biltmore group later acquired it. The Dominican Sisters purchased the resort and opened Flintridge Sacred Heart Academy in 1931.')
d=fitz.open('bk6',filetype='pdf')
for i in [37,38]:
 q=d[i];r=q.rect
 pix=q.get_pixmap(matrix=fitz.Matrix(2,2),clip=fitz.Rect(r.width*.035,r.height*.045,r.width*.952,r.height*.945))
 img(pix.tobytes('jpg',jpg_quality=91),(36+(i-37)*274,149,302+(i-37)*274,496))
url(36,521,'California Arts & Architecture, August 1929, pp. 36-37   /   Patio photographs and main floor plan','https://www.usmodernist.org/AA/CAA-1929-08.pdf#page=38')
text(36,566,'What the historical account establishes',14,'hebo',green)
para(583,'A 2014 local history describes the hotel opening with a riding academy and miles of bridle trails. That supports horseback riding as a hotel activity. I found no record establishing where the horses were stabled, whether the hotel owned them or whether guests rode the track at 807.')
url(36,669,'Glendale News-Press   /   Verdugo Views, April 2014','https://www.latimes.com/socal/glendale-news-press/tn-gnp-me-verdugo-views-how-former-hotel-became-flintridge-sacred-heart-20140409-story.html')
url(36,692,'City of La Cañada Flintridge   /   Academy specific plan, section 2.2','https://lcf.ca.gov/wp-content/uploads/2025/04/FlintridgerSacredHeartAcademy-SpecificPlan.pdf#page=14')
add('lcf.ca.gov.pdf','Promotional bridle map | Trails Master Plan, Appendix 2',2,48,48,90)
new('The photograph that started the search','Original image    /    Frame C-300 K-249')
im=Image.open(glob.glob('library-read*/*.webp')[0]);buf=io.BytesIO();im.convert('RGB').save(buf,format='PNG')
img(buf.getvalue(),(36,105,576,526))
para(550,'Your original upload, shown in its original orientation. The black cross near the middle is a photographic reference mark. The estimated site of 807 is about 24 pixels left and 98 pixels below it in the 1,536 × 1,196 image. This is an approximate locator.')
para(634,'The next 15 pages share a north-up view approximately 1.19 km across. Gold shows the current parcel and turquoise shows the modern Waldorf centerline. The older views are locally adjusted. Flip between pages at the same zoom to compare.')
url(36,722,'UCSB Library   /   Original high-resolution scan',urls['34'])
notes=['Follow the fine line just below St. Katherine Drive. The separate strip below it becomes much wider in later photographs.','The narrow track remains visible above a broad pale band. The band continues west well beyond the modern road end.','The ground below the lot is bright and more extensive than in 1928. Vegetation makes the finer line harder to follow.','The ridge is still mostly open to the south. Compare the width of the cleared strip with the 1938 view.','Look for new houses along St. Katherine Drive and a long cleared corridor below the bend.','New grading is visible to the east. Much of the lower hillside still has its earlier irregular surface.','Broad expanses of exposed soil and curving graded benches now occupy the southern hillside.','Compare the new street pattern and pads with sheet 6 of Tract 28337.','Houses now follow the curved streets on the terraces. The ridge above them remains partly open.','The contrast between the subdivision and the wooded slopes is still clear.','Compare the developed western end of Waldorf with the path visible in the early photographs.','This is the September 2015 Esri release. The release date is not a verified local flight date.','The USGS catalog identifies the surrounding NAIP tiles as May 5 and 11, 2022.','Esri World Imagery retrieved in December 2026. The local acquisition date was unavailable.','Use the county street line to locate the end of Waldorf. The Esri base labels can differ from county street naming.']
for i,(yr,source,u,raw) in enumerate(data):
 if i==0:toc.append([1,'Aligned comparisons',len(doc)+1])
 new(yr if i!=13 else 'Esri aerial view','Aligned views    /    %02d of 15    /    North up'%(i+1),2)
 img(base64.b64decode(raw.split(',')[1]),(36,102,576,462))
 for paths,col in [([parcel],gold),(road,(.18,.96,.9))]:
  for line in paths:
   pts=[(36+(x-725)*.9,102+(y-795)*.9) for x,y in line]
   for color,width in [(ink,2.3),(col,1.15)]:p.draw_polyline(pts,color=color,width=width)
 text(36,488,'807 parcel in gold    /    Waldorf Road in turquoise    /    Approximate historical alignment',10,'hebo',green)
 para(518,notes[i],64,12)
 url(36,610,source,u)
 para(627,('UC Santa Barbara Library, aerial photography collection. Select the flight reference above for the archive TIFF. An unmarked full-frame view follows in the next section.' if i<11 else 'USDA National Agriculture Imagery Program via USGS The National Map.' if i==12 else 'Esri and contributors, including Maxar, Earthstar Geographics and the GIS User Community.'),60,10)
 if i<11:jump(713,'View the complete frame',24+i)
 else:jump(713,'Return to the 1928 comparison',9)
for i,n in enumerate(ids):
 if not i:toc.append([1,'Full frames in archive orientation',len(doc)+1])
 yr,s,u,_=data[i]
 new(yr+'   /   '+s,'UCSB Library    /    Unmarked full frame    /    Scan orientation',2)
 img('full%d.jpg'%n,(36,101,576,641))
 url(36,669,'Open full-resolution TIFF',u);text(202,669,'Reduced for PDF viewing. North varies by flight.',10)
 jump(713,'See the aligned neighborhood view',9+i)
assert len(doc)==34
for j in range(2):
 new('Nearby flights   /   '+str(j+1)+' of 2','UCSB FrameFinder    /    Additional scan links',1 if j==0 else 2)
 para(99,'The search returned 36 frame centers near Waldorf. Select a frame to download its TIFF. Only the eleven marked views were checked and aligned. A nearby center does not guarantee coverage of 807.',60)
 for row,k in enumerate(sorted(range(36),key=lambda k:frames[k]['attributes']['BeginDate'])[18*j:18*j+18]):
  a=frames[k]['attributes'];y=180+row*29
  import datetime
  text(36,y,str(datetime.datetime.fromtimestamp(a['BeginDate']/1000,datetime.timezone.utc).year))
  url(98,y,a['FlightID'].replace('_','-')+'  /  '+a['Frame'],urls[str(k)])
  text(313,y,'1 : '+format(a['Scale'],','),10)
  if k in ids:text(430,y,'Aligned on p. '+str(9+ids.index(k)),10,'hebo',green)
 url(36,722,'UC Santa Barbara Library   /   FrameFinder','https://mil.library.ucsb.edu/ap_indexes/FrameFinder/')
new('Reading the evidence','Research notes    /    December 2026')
for i,(head,desc) in enumerate([('The property','The assessor identifies parcel 5822-022-031 at 807 Waldorf Road. Its reference point is 34.180503° N, 118.190897° W. The current parcel spans portions of two historical land descriptions. A parcel point need not coincide with a house or its front door.'),('The photographs','The historic scans were matched using shared image features, then corrected locally with surviving bends and junctions. The views share control points and may share errors. Road grading, slope and perspective limit precision. The full frames are reduced and shown in scan orientation.'),('The clearing','I estimated the length by following the visible curve west from the modern county road endpoint toward the St. Katherine hairpin on the registered 1938 view. The roughly 1,100 feet is a horizontal map estimate. It does not give the width of a road or the depth of grading.'),('What remains open','The promotional riding map is schematic. A bridle path, access track or other cut could leave a similar trace. No document reviewed identifies the exact use of the line at 807. A dated engineering plan or detailed trail map could resolve that. No title search was performed.')]):
 y=115+138*i;text(36,y,head,14,'hebo',green);para(y+15,desc,106)
url(36,678,'City Trails Master Plan, introduction and Appendix 2','https://lcf.ca.gov/wp-content/uploads/2020/01/Trail_Master_Plan_LCF_3-2006.pdf#page=48')
url(36,702,'LA County Public Works   /   Land Records','https://pw.lacounty.gov/sur/landrecords/')
new('Recorded maps','Los Angeles County    /    Select a map set to open it')
para(100,'Complete county PDFs follow in book order, including related Flintridge sheets and neighboring tracts for context. The map book and starting page identify each source. A neighboring tract need not include the parcel.')
files=sorted(f for f in glob.glob('TR*.pdf') if os.path.getsize(f)>4000)
names=['Flintridge, 1914','Sicomoro Canon Tract','Flintridge','Flintridge','Flintridge, sheet 16','Tract 9575','Tract 14279','Tract 12739','Tract 14269','Tract 20695','Tract 28337','Tract 25314','Tract 35046','Tract 41477']
assert len(files)==len(names)
num=39
for j,(f,name) in enumerate(zip(files,names)):
 b,r=f[2:-4].split('-');y=182+34*j
 jump(y,name,num)
 url(282,y,'MB '+str(int(b))+' / '+str(int(r))+'     Original PDF','https://pw.lacounty.gov/sur/nas/landrecords/tract/MB'+b+'/'+f)
 num+=len(fitz.open(f))
jump(685,'1914 Lot 35, Block 16   /   Book 26, page 30',56)
para(704,'Zoom in on original sheets. Some surveyors placed north to the left or diagonally.',30,9)
toc.append([1,'Complete county records',39])
for f,name in zip(files,names):
 add(f,name+' | '+f[:-4],2)
 if f==files[0]:toc.append([3,'Block 16, Lot 35',56])
 if f==files[5]:toc.append([3,'Lot 24 and Waldorf Road',len(doc)-5])
 if f==files[10]:toc.append([3,'Waldorf and Wendover',len(doc)])
for i,r,t in targets:doc[i].insert_link(dict(kind=fitz.LINK_GOTO,**{'from':fitz.Rect(r)},page=t-1,to=fitz.Point(0,0)))
doc.set_toc(toc);doc.set_metadata({'title':'807 Waldorf Road | A hillside history','subject':'Flintridge surveys, bridle paths and aerial photography'})
doc.save('Waldorf-Atlas.pdf',garbage=4,deflate=True)
print(len(doc))
