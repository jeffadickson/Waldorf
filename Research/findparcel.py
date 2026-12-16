from roads import *
def find(t):
 a=json.load(open('parcels'))['results'][t]
 u=a['url']
 fetch(('d'+str(t),u,dict(f='json')))
 for l in json.load(open('d'+str(t))).get('layers',[])[:2]:
  print(t,a['title'],l.get('geometryType'),u,l['id'],flush=True)
  if l.get('geometryType')=='esriGeometryPolygon':
   fetch(('pr'+str(t),u+'/'+str(l['id'])+'/query',dict(q,geometry='-118.190896,34.180503',geometryType='esriGeometryPoint')))
   print(t,open('pr'+str(t)).read()[-200:])
ts=[i for i,a in enumerate(json.load(open('parcels'))['results']) if a['title'] in ['Parcels July 2026','Assessor Parcel Data Roll 2026','2022 Roll Assessor Parcels Feature Layer','Parcels in the 5th Supervisorial District']]
list(concurrent.futures.ThreadPoolExecutor(4).map(find,ts))
