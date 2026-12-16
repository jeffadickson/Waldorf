from early import *
from scipy.interpolate import RBFInterpolator
ref=[50,109,100,68,124,78,145,69,170,99,235,131,263,109,296,127,328,77,256,167,280,147]
ctrl={
34:[49,110,99,68,125,78,146,69,169,99,236,134,263,110,299,133,329,78,256,170,279,151],
8:[46,107,98,59,125,73,145,58,174,91,240,124,269,101,301,121,338,68,259,160,286,140],
20:[46,112,97,66,122,75,142,62,166,97,240,132,267,111,305,131,336,74,264,169,288,150],
0:np.array([50,158,123,88,165,104,194,91,230,133,328,185,372,149,431,185,470,96,361,243,389,209])/1.5,
2:[50,109,100,71,126,82,146,72,172,102,238,137,265,117,302,137,336,80,259,169,283,150],
30:np.array([76,183,152,119,190,137,222,126,264,174,368,232,413,195,470,227,523,142,397,282,437,245])/1.5,
7:np.array([119,176,195,105,242,122,277,105,316,153,427,205,473,165,530,202,581,120,445,250,482,222])/1.5,
31:np.array([69,187,151,126,191,142,221,129,260,174,367,230,411,190,465,220,517,139,388,271,427,239])/1.5,
1:np.array([79,211,156,148,195,166,227,151,265,194,377,245,417,213,473,248,521,160,397,290,437,262])/1.5,
19:np.array([69,211,144,147,186,166,216,150,246,192,361,246,396,218,450,254,501,166,372,290,412,260])/1.5,
24:np.array([55,158,135,94,170,103,202,89,239,133,339,183,379,149,436,187,481,91,363,235,402,204])/1.5}
def make(n):
 A=np.load('a'+str(n)+'.npy')
 src=np.array(ref).reshape(-1,2)
 dst=np.array(ctrl[n]).reshape(-1,2)
 g=RBFInterpolator(src,dst-src,smoothing=700)
 scale=3
 yy,xx=np.mgrid[-80:320:1,-100:500:1]
 a=np.c_[xx.ravel(),yy.ravel()]
 b=tr(A,a+g(a)+[825,875])
 maps=cv.resize(b.reshape(400,600,2).astype('f'),(1800,1200),interpolation=cv.INTER_LINEAR)
 im=cv.remap(read(str(n)),maps,None,cv.INTER_CUBIC)
 lo,hi=np.percentile(im,[.2,99.9]);im=np.clip((im.astype(float)-lo)*245/(hi-lo)+6,0,255).astype('uint8')
 cv.imwrite('frame%d.jpg'%n,im,[cv.IMWRITE_JPEG_QUALITY,92])
 for name,col in [('Waldorf','cyan'),('Saint Katherine','orange')]:
  pass
 im=Image.fromarray(im).resize((600,400)).convert('RGB')
 d=ImageDraw.Draw(im)
 for name,col in [('Waldorf','cyan'),('Saint Katherine','orange')]:
  for l in lines(name):d.line([(x-725,y-795) for x,y in l],col,1)
 d.ellipse((294,194,306,206),outline='red')
 return im.crop((100,100,500,300))
out=Image.new('RGB',(1200,800))
for j,n in enumerate(ctrl):
 out.paste(make(n),(j%3*400,j//3*200))
out.save('warped.jpg',quality=94)
