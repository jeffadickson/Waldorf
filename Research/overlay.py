from geom import *
from PIL import Image,ImageDraw
par=[pixel(p) for p in json.load(open('pr33'))['features'][0]['geometry']['rings'][0]]
for n in [34,8]:
 im=Image.open('frame%d.jpg'%n).convert('RGB').crop((700,480,1080,723)).resize((760,486))
 d=ImageDraw.Draw(im)
 for l in [par]+lines('Waldorf')+lines('Saint Katherine'):
  d.line([((x-725)*6-1400,(y-795)*6-960) for x,y in l],'gold' if l==par else 'turquoise',2)
 im.save('op%d.png'%n)
