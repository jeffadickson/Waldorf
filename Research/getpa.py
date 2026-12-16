from roads import *
u=json.load(open('parcels'))['results'][0]['url']
fetch(('pd',u,dict(f='json')))
print(json.load(open('pd')).get('layers',[])[:2])
