from PIL import Image,ImageDraw,ImageFont
import base64,io
ink='#102831';gold='#ffb137';aqua='#16c8cc'
ims=[Image.open(p+'.png').convert('RGB') for p in ['then','hi','sat']]
def font(s,b=True):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',s)
out=Image.new('RGB',(1640,812),ink)
d=ImageDraw.Draw(out)
def txt(x,y,s,size,col='white',b=True):d.text((x,y),s,col,font(size,b))
txt(28,20,'807 Waldorf Road',42)
txt(30,82,'LA CAÑADA FLINTRIDGE    /    NORTH UP    /    SAME SCALE',19,'#a8cfce')
txt(1240,36,'○  Approximate location',24,gold)
txt(1240,73,'━  Present-day Waldorf Rd',22,aqua)
path=[(248,494),(286,479),(311,474),(328,476),(343,486),(351,497),(366,511),(379,513),(391,505),(403,481),(411,459),(420,449),(433,445),(450,449),(479,458),(499,469),(514,480),(526,484)]
for i in range(2):
 x=24+i*804
 out.paste(ims[i].crop((680,710,1468,1270)),(x,174))
 txt(x,132,['Historic aerial   /   C300 K249','Modern street map'][i],25)
 line=[(x+u-120,174+v-150) for u,v in path]
 d.line(line,ink,7,joint='curve');d.line(line,aqua,4,joint='curve')
 cx=x+345;cy=459
 for r,color,w in [(15,ink,7),(13,gold,4)]:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=color,width=w)
 d.line([(cx+10,cy-10),(cx+48,cy-60),(cx+67,cy-60)],ink,6)
 d.line([(cx+10,cy-10),(cx+48,cy-60),(cx+67,cy-60)],gold,3)
 d.rounded_rectangle((cx+65,cy-82,cx+139,cy-38),6,ink)
 txt(cx+77,cy-75,'807',24,gold)
 d.rectangle((x+14,668,x+148,720),fill=ink)
 d.line((x+30,707,x+131,707),'white',4);txt(x+50,674,'200 m',17)
txt(25,758,'The circle marks the LA County Assessor’s parcel point. Nearby road checks differed by roughly 6–18 m.',19,'#c2dbdb',False)
txt(25,785,'Photo supplied by user   •   Street map © Esri and contributors   •   Parcel 5822-022-031',16,'#a0bdbd',False)
out.save('Waldorf.jpg',quality=95,subsampling=0)
def enc(im):
 f=io.BytesIO();im.save(f,'JPEG',quality=92);return 'data:image/jpeg;base64,'+base64.b64encode(f.getvalue()).decode()
html=open('base').read()
for tag,im in zip(['OLD','MAP','SAT'],ims):html=html.replace('@'+tag,enc(im))
open('Waldorf.html','w').write(html.replace('@line',' '.join(f'{x+560},{y+560}' for x,y in path)))
