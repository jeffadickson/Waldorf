from gis import *
r=json.load(open('search2'))['results'][0]['url']
q=dict(geometry='-118.196,34.178,-118.186,34.183',geometryType='esriGeometryEnvelope',inSR=4326,spatialRel='esriSpatialRelIntersects',outSR=3857,outFields='*',f='json')
if __name__=='__main__':
 fetch(('roads',r+'/0/query',q))
 print(open('roads').read()[:230])
