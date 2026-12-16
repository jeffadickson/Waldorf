from roads import *
u='https://dpw.gis.lacounty.gov/dpw/rest/services/landrecords/MapServer/2/query'
def lookup(j):
 n,g=j;fetch((n,u,dict(q,geometry=g,geometryType='esriGeometryPoint' if g.count(',')==1 else 'esriGeometryEnvelope',returnGeometry='false')))
 for f in json.load(open(n)).get('features',[]):print(n,f['attributes'])
list(concurrent.futures.ThreadPoolExecutor(3).map(lookup,[('tr807','-118.190896,34.180503'),('trsouth','-118.193,34.177,-118.188,34.181'),('trwest','-118.1925,34.1807')]))
