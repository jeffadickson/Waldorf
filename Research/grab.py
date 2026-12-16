import json,subprocess,concurrent.futures,sys
def grab(i):
 u=json.load(open('urls'))[i].strip('"')
 print(i,u,flush=True)
 subprocess.run(['curl','-Ls','--max-time','110',u,'-o',i+'.tif'])
 subprocess.run(['file',i+'.tif'])
list(concurrent.futures.ThreadPoolExecutor(4).map(grab,sys.argv[1:]))
