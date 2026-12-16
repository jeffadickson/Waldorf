from PIL import Image
import math,concurrent.futures,subprocess,os
def pt(lat,lon,z=15):return (lon+180)/360*2**z,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)*2**(z-1)
a,b=pt(34.180504,-118.190895)
X,Y=int(a)-3,int(b)-2
print(X,Y,(a-X)*256,(b-Y)*256)
def get(ij):
 i,j=ij
 p=f'w{i}{j}.png'
 if not os.path.isfile(p):subprocess.run(['curl','-Ls','--max-time','16',f'https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/1431/16/{2*Y+2+j}/{2*X+2+i}','-o',p])
 try: im.paste(Image.open(p),(256*i,256*j))
 except:print(p)
if __name__=='__main__':
 im=Image.new('RGB',(2048,1792))
 list(concurrent.futures.ThreadPoolExecutor(6).map(get,[(i,j) for i in range(8) for j in range(7)]))
 im.save('way.png')
