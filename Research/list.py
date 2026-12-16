import json,re,datetime,math
urls={}
for i,f in enumerate(json.load(open('frames'))['features']):
 a=f['attributes'];g=f['geometry'];d=math.hypot((g['x']+118.190896)*92,(g['y']-34.180503)*111)
 u=re.findall('href=([^>]+)',a['Scan'] or '')
 if u:urls[i]=u[0]
 print(i,datetime.datetime.fromtimestamp(a['BeginDate']/1000,datetime.timezone.utc).date() if a['BeginDate'] else '?',a['FlightID'],a['Frame'],a['Scale'],round(d,2),'Y' if u else '')
json.dump(urls,open('urls','w'))
