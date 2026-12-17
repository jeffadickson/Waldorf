"""Run from LCF after restoring the original HTML. Requires GDAL tools, Pillow, SciPy and NumPy."""
import subprocess,json,io,base64
from pathlib import Path
import numpy as np
from scipy.ndimage import zoom
from PIL import Image
grid=np.array(Image.open('Recent-4m.tif'))
if not Path('Recent-100ft.gpkg').exists():subprocess.run(['gdal_contour','-q','-i','30.48','-a','meters','-f','GPKG','-nln','contours','Recent-4m.tif','Recent-100ft.gpkg'],check=True)
z=grid
gy,gx=np.gradient(z,3.95)
light=(1+.65*gx+.78*gy)/np.sqrt(1+gx*gx+gy*gy)
def dist(interval):return abs((z/.3048+interval/2)%interval-interval/2)/np.maximum(.35,np.hypot(gx,gy)*3.95/.3048)
c=np.clip(light[:,:,None]*.45+.46,.34,1)*np.array([239,230,195])
c[dist(100)<.55]=[87,91,70];c[dist(500)<1.1]=[144,61,25]
im=Image.fromarray(c.astype('uint8'))
im.save('Modern-contours.jpg',quality=92)
s=Path('LCF-Historic-3D.html').read_text()
i=s.index('photos=[')+7
pics,n=json.JSONDecoder().raw_decode(s[i:])
def data(b):return 'data:image/jpeg;base64,'+base64.b64encode(b).decode()
pics.append(data(Path('Modern-contours.jpg').read_bytes()))
def small(t):
 im=Image.open(io.BytesIO(base64.b64decode(t.split(',')[1])));im.thumbnail((900,900));b=io.BytesIO();im.save(b,format='JPEG',quality=69,optimize=True);return data(b.getvalue())
s=s[:i]+json.dumps([small(t) for t in pics])+s[i+n:]
s=s.replace('1928 partial map</option>','1928 partial map</option><option>Modern contours</option>').replace("1928 Altadena'];","1928 Altadena','Modern contours'];").replace('14,17,18][l]','14,17,18,19][l]').replace("=i===18?'Altadena","=i===19?'USGS 3DEP · 100 ft lines / 500 ft brown · Derived from the modern grid':i===18?'Altadena").replace("play(false);picture()};$('view')","play(false);if($('layer').selectedIndex===6){$('blend').value=100;surface()}picture()};$('view')").replace('The date and ground controls','Modern contours selects the modern surface. The lines always represent the modern grid even if you move the ground slider afterward. The date and ground controls')
i=s.index(',hs=[',i)+4
hs,n=json.JSONDecoder().raw_decode(s[i:])
z=np.array(Image.open('Recent-20m.tif'))
hs[1]=base64.b64encode(np.rint(z*10).astype('<i2').tobytes()).decode()
s=(s[:i]+json.dumps(hs)+s[i+n:]).replace('Modern relief · USGS 3DEP','USGS lidar · published 2025').replace('Derived from the modern grid','2025 releases').replace('Modern contours selects','The modern endpoint averages USGS B23 and partial C25 lidar tiles released in 2025 to a 20 m grid. Publication and survey dates differ. Modern contours selects')
Path('LCF-Explore.html').write_text(s)
import pack
pack.old=z
pack.glb('Modern-contours.jpg','LCF-Modern.glb')
