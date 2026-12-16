import subprocess,urllib.parse,json,concurrent.futures
def fetch(a):
 n,u,q=a
 subprocess.run(['curl','-Ls','--max-time','24',u+'?'+urllib.parse.urlencode(q),'-o',n])
 if n.startswith('search'):
  for r in json.load(open(n))['results'][:8]: print(n,r['title'],r.get('url'))
if __name__=='__main__':
 jobs=[('search'+str(i),'https://www.arcgis.com/sharing/rest/search',dict(q=q+' AND type:"Feature Service"',f='json',num=20)) for i,q in enumerate(['Los Angeles County CAMS streets','Los Angeles County parcels assessor','Los Angeles County street centerline'])]
 jobs.append(('dyn','https://public.gis.lacounty.gov/public/rest/services/LACounty_Dynamic',dict(f='json')))
 list(concurrent.futures.ThreadPoolExecutor(5).map(fetch,jobs))
