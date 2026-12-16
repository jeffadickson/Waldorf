import numpy as np,base64,io,json
from PIL import Image
from pathlib import Path
base=lambda data:base64.b64encode(data).decode()
t=np.load('terrain.npz')
imgs=[]
for f in ['frame34.jpg','Imagery.jpg','Street_Map.jpg']:
 im=Image.open(f).convert('RGB');im.thumbnail((1800,1200));b=io.BytesIO();im.save(b,'JPEG',quality=91);imgs.append('data:image/jpeg;base64,'+base(b.getvalue()))
hs=[base(np.rint((t[k]-1650)*.3048*10/.988).astype('<i2').tobytes()) for k in ['early','modern']]
Path('Waldorf/Flyaround.html').write_text(Path('flight.tpl').read_text().replace('TEXTURES',json.dumps(imgs)).replace('HEIGHTS',json.dumps(hs)))
