from roads import *
u=json.load(open('parcels'))['results'][0]['url']
q.update(geometry='-118.190896,34.180503',geometryType='esriGeometryPoint')
fetch(('a807',u+'/5/query',q))
print(open('a807').read()[-600:])
