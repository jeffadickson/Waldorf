from gis import *
def get(k):
 b,p=k;f='TR%04d-%03d'%(b,p)
 u='https://pw.lacounty.gov/sur/nas/landrecords/tract/MB%04d/%s.pdf'%(b,f)
 subprocess.run(['curl','-sL','--max-time','45',u,'-o',f+'.pdf'])
list(concurrent.futures.ThreadPoolExecutor(5).map(get,[(26,i) for i in range(24,34)]+[(137,51),(725,51),(642,95),(930,64),(30,37)]))
