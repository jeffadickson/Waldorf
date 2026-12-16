from gis import *
def get(k):
 b,p=k;f='TR%04d-%03d'%(b,p)
 u='https://pw.lacounty.gov/sur/nas/landrecords/tract/MB%04d/%s.pdf'%(b,f)
 subprocess.run(['curl','-sL','--max-time','45',u,'-o',f+'.pdf'])
list(concurrent.futures.ThreadPoolExecutor(5).map(get,[(52,33),(52,60),(35,47)]))
