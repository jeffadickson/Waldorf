from PIL import ImageFont
exec(open('build.py').read().split("out=open('viewer')")[0])
ink='#102126';gold='#ffd16b'
out=Image.new('RGB',(1220,1670),ink)
d=ImageDraw.Draw(out)
def label(x,y,s,size,b=False,color='white'):
 f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
 d.text((x,y),s,font=f,fill=color)
label(32,22,'807 Waldorf Road',48,True)
label(34,92,'The narrow track above the clearing   /   La Cañada Flintridge   /   North up',26,False,'#afcece')
for i,(year,n) in enumerate([(1928,34),(1938,8),(2022,None)]):
 y=152+i*465
 if n:im=Image.open('frame%d.jpg'%n).crop((390,408,1110,674))
 else:im=Image.open('zoom.jpg').crop((344,768,1304,768+355))
 out.paste(im.resize((1156,427),Image.Resampling.LANCZOS),(32,y))
 d.rounded_rectangle((49,y+16,180,y+72),radius=8,fill=ink)
 label(66,y+22,str(year),34,True)
 def pt(u,v):return (32+(u-855)*1156/240,y+(v-931)*1156/240)
 if n:
  for u,v in [(942,978 if i==0 else 973),(1001,991 if i==0 else 988)]:
   a,b=pt(u,v);d.polygon([(a-12,b-31),(a+12,b-31),(a,b-9)],gold,outline=ink,width=2)
 else:
  for curves,col in [([parcel],gold),(road,'#4df4e5')]:
   for l in curves:
    points=[pt(*p) for p in l if p[1]<1019 and p[0]<1095]
    if len(points)>1:d.line(points,ink,8);d.line(points,col,4)
label(32,1542,'Gold arrows mark the faint track. The 2022 aerial shows the 807 parcel in gold',24)
label(32,1576,'and Waldorf Road in turquoise. Alignment is approximate.',24)
label(32,1627,'UCSB Library  •  C-300 K-249 and AXJ-1938 72-45     /     USDA NAIP     /     Los Angeles County GIS',20,False,'#afcece')
out.save('Waldorf-Track.jpg',quality=95)
