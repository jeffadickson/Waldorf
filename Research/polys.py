exec(open('tracts.py').read().split('def lookup')[0])
fetch(('bounds',u,dict(q,where="SUB_NAME IN ('TR9575','TR28337','TR35046')",returnGeometry='true')))
from geom import *
for a in json.load(open('bounds'))['features']:
 print(a['attributes']['SUB_NAME'],[[pixel(i) for i in ring if 995<pixel(i)[0]<1050 and 970<pixel(i)[1]<1030][:20] for ring in a['geometry']['rings']][:3])
