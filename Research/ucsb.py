from roads import *
url=json.load(open('wm'))['operationalLayers'][0]['url'].replace('http:','https:')+'/query'
q.update(geometry='-118.211,34.165,-118.171,34.196',outSR=4326)
fetch(('frames',url,q))
