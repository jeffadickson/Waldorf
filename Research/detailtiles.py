from PIL import Image
import subprocess,concurrent.futures,os
def piece(job):
 layer,z,i,j=job
 p=f'{layer}{z}_{i}_{j}'
 if not os.path.exists(p):subprocess.run(['curl','-Ls','--max-time','25',f'https://server.arcgisonline.com/ArcGIS/rest/services/World_{layer}/MapServer/tile/{z}/{j}/{i}','-o',p])
 try:return Image.open(p).convert('RGB')
 except:return None
def layer(name,z):
 s=2**(z-16);x,y=11248*256*s+725*s,26136*256*s+795*s
 w,h=600*s,400*s
 im=Image.new('RGB',(w,h))
 jobs=[(name,z,i,j) for i in range(x//256,(x+w-1)//256+1) for j in range(y//256,(y+h-1)//256+1)]
 for job,tile in zip(jobs,concurrent.futures.ThreadPoolExecutor(6).map(piece,jobs)):
  if tile is None:print('fail',job);return
  im.paste(tile,(job[2]*256-x,job[3]*256-y))
 im.save(name+'.jpg',quality=95)
layer('Street_Map',17)
layer('Imagery',18)
