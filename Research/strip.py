exec(open('overlay.py').read().split('for n in')[0])
for n in [8,20,2,7,1]:
 im=Image.open('frame%d.jpg'%n).convert('RGB').crop((45,390,1185,750))
 d=ImageDraw.Draw(im)
 for l in [par]+lines('Waldorf')+lines('Saint Katherine')+lines('Figueroa')+[ [pixel(pt) for pt in ring] for f in json.load(open('bounds'))['features'] if f['attributes']['SUB_NAME']=='TR28337' for ring in f['geometry']['rings']]:
  d.line([((x-725)*3-45,(y-795)*3-390) for x,y in l],'gold' if l==par else 'turquoise' if l in lines('Waldorf') else '#ef7698',2)
 im.resize((855,270)).save('samp%d.jpg'%n,quality=95)
