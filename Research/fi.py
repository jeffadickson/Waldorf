from roads import *
u='https://dpw.gis.lacounty.gov/dpw/rest/services/landrecords/MapServer/2/query'
fetch(('flin',u,dict(where="UPPER(SUB_NAME) LIKE '%FLINTRIDGE%'",outFields='SUB_NAME,REFERENCE,RCRD_DATE',returnGeometry='false',f='json')))
print(open('flin').read()[-1200:])
