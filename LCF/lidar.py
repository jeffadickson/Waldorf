import numpy as np, json, subprocess, sys
from PIL import Image,ImageDraw
from pathlib import Path
from scipy.ndimage import zoom
# Run from LCF. Input files dem0, dem1, dem2 are ordered as in Lidar-sources.json.
bounds='-13161966.596 4051752.497 -13153606.296 4061904.290'.split()
for i in range(3):
 if not Path('ld%d.tif'%i).exists():
  subprocess.run(['gdalwarp','-q','-t_srs','EPSG:3857','-te',*bounds,'-ts','1750','2125','-r','average','-dstnodata','-9999',f'dem{i}.tif',f'ld{i}.tif'],check=True)
base=np.array(Image.open('Modern-grid.tif'))
a=[np.array(Image.open('ld%d.tif'%i)) for i in range(3)]
z=zoom(base,5,order=1);codes=np.zeros(z.shape,'uint8')
for i in [0,2,1]:
 m=a[i]>0;codes[m]=i+1;z[m]=a[i][m]
def output(x,name):
 Image.fromarray(x).save('temp.tif')
 subprocess.run(['gdal_translate','-q','-a_srs','EPSG:3857','-a_ullr',bounds[0],bounds[3],bounds[2],bounds[1],'-co','COMPRESS=DEFLATE','-co','PREDICTOR='+('3' if x.dtype.kind=='f' else '2'),'temp.tif',name+'.tif'],check=True)
output(z,'Recent-4m');output(codes,'Recent-source')
output(z.reshape(425,5,350,5).mean((1,3)),'Recent-20m')
b=Image.new('L',(1750,2125));q=json.load(open('Research/city.json'))['features'][0]['geometry']['coordinates']
while isinstance(q[0][0],list):q=q[0]
ImageDraw.Draw(b).polygon([((x-float(bounds[0]))/4.777314,(float(bounds[3])-y)/4.777314) for x,y in q],fill=1)
print('city shares',np.bincount(codes[np.asarray(b)>0])/np.asarray(b).sum())
