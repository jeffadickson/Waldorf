from gis import *
fetch(('parcels','https://www.arcgis.com/sharing/rest/search',dict(q='orgid:RmCCgQtiZLDCtblq AND title:parcels AND type:"Feature Service"',f='json',num=100)))
for a in json.load(open('parcels'))['results'][:10]:print(a['title'],a['url'])
