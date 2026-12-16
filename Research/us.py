import subprocess, math,urllib.parse
u='https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPImagery/ImageServer/'
D=20037508.342789244
x=11248*D/32768-D;y=D-26136*D/32768
box=f'{x},{y-7*D/32768},{x+8*D/32768},{y}'
def get(p,q,name):
 subprocess.run(['curl','-Ls','--max-time','35',u+p+'?'+urllib.parse.urlencode(q),'-o',name])
get('query',dict(geometry=box,geometryType='esriGeometryEnvelope',inSR=3857,spatialRel='esriSpatialRelIntersects',outFields='*',returnGeometry='false',f='json'),'naipinfo')
get('exportImage',dict(bbox=box,bboxSR=3857,imageSR=3857,size='2048,1792',format='jpg',f='image'),'us.jpg')
