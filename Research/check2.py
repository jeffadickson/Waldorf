from early import *
im=Image.open('zoom.jpg')
im=im.crop((224,544,1824,1504)).resize((1000,600))
d=ImageDraw.Draw(im)
for name,col in [('Waldorf','cyan'),('Saint Katherine','orange'),('Norham','pink'),('Wendover','yellow')]:
 for l in lines(name):d.line([((x-825)*2.5,(y-875)*2.5) for x,y in l],col,2)
d.ellipse((492,292,508,308),outline='red',width=3)
im.save('modern.jpg',quality=93)
