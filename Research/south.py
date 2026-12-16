from roads import *
u='https://dpw.gis.lacounty.gov/dpw/rest/services/landrecords/MapServer/2/query'
def lookup(j):
 n,g=j;fetch((n,u,dict(q,geometry=g,geometryType='esriGeometryPoint' if g.count(',')==1 else 'esriGeometryEnvelope',returnGeometry='false')))
 for f in json.load(open(n)).get('features',[]):print(n,f['attributes'])
list(concurrent.futures.ThreadPoolExecutor(3).map(lookup,[('pts'+str(j),'-118.190896,'+str(y)) for j,y in enumerate([34.1801,34.1797,34.179,34.1783])]))
