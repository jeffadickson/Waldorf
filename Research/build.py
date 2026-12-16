from geom import *
from PIL import Image,ImageDraw
import io,base64
ids=[34,8,20,0,2,30,7,31,1,19,24]
yrs=[1928,1938,1944,1952,1956,1960,1965,1968,1976,1982,2008]
frames=json.load(open('frames'))['features'];urls=json.load(open('urls'))
parcel=[pixel(p) for p in json.load(open('pr33'))['features'][0]['geometry']['rings'][0]]
road=lines('Waldorf')
def encode(b):return 'data:image/jpeg;base64,'+base64.b64encode(b).decode()
data=[]
for year,n in zip(yrs,ids):
 a=frames[n]['attributes']
 data.append([str(year),a['FlightID'].replace('_','-')+' · '+a['Frame'],urls[str(n)],encode(open('frame%d.jpg'%n,'rb').read())])
for name,file,src,url in [('2015 archive','way.png','Esri Wayback · 16 Sep 2015 release','https://livingatlas.arcgis.com/wayback/'),('May 2022','zoom.jpg','USDA NAIP · USGS The National Map','https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPImagery/ImageServer'),('Latest aerial','sat.png','Esri World Imagery · capture date unknown','https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer'),('Street map','hi.png','Esri World Street Map','https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer')]:
 im=Image.open(file).convert('RGB')
 if file=='zoom.jpg':
  temp=Image.open('us.jpg').crop((725,795,1325,1195)).resize((2400,1600),Image.Resampling.LANCZOS)
  temp.paste(im.crop((0,224,2048,1824)),(176,0));im=temp
 else:im=im.crop((725,795,1325,1195))
 if file=='hi.png':im=Image.open('Street_Map.jpg')
 if file=='sat.png':im=Image.open('Imagery.jpg')
 b=io.BytesIO();im.save(b,format='JPEG',quality=96);data.append([name,src,url,encode(b.getvalue())])
out=open('viewer').read().replace('DATASOURCE',json.dumps(data)).replace('ROADSOURCE',json.dumps(road)).replace('LOTSOURCE',json.dumps(parcel))
open('Waldorf-Time-Machine.html','w').write(out)
