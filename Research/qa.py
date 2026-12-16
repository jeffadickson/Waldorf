import fitz
from PIL import Image
doc=fitz.open('Waldorf-Atlas.pdf')
print(len(doc),len(doc.get_toc()))
links=[l for p in doc for l in p.get_links()]
print(len(links),[l['page']+1 for l in doc[0].get_links()]);assert all(0<=l['page']<len(doc) for l in links if 'page' in l)
a=[1,6,8,9,22,23,24,35,37,38,56,98]
out=Image.new('RGB',(1000,990),'#ddd')
for j,p in enumerate(doc):
 r=p.rect;s=min(245/r.width,325/r.height) if j+1 in a else 86/max(r.width,r.height)
 pix=p.get_pixmap(matrix=fitz.Matrix(s,s))
 if j+1 in a:
  i=a.index(j+1);out.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(i%4*250,i//4*330))
out.save('verify.jpg',quality=90)
