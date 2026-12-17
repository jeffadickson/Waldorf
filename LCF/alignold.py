import numpy as np,cv2 as c
from scipy.ndimage import gaussian_filter as gf
c.setNumThreads(4)
dem=c.imread('Research/broadDEM.tif',-1)/.3048
img=c.imread('s1953.tif')
def signals():
 b,g,r=c.split(img.astype('f'))
 ink=np.clip((r-g-23)/58,0,1)*np.clip((r-100)/45,0,1)*np.clip((g-40)/40,0,1)
 dx=c.Sobel(ink,5,1,0);dy=c.Sobel(ink,5,0,1)
 def reduce(a):return c.resize(a,(700,850),interpolation=c.INTER_AREA)
 x=gf(reduce(dx**2-dy**2),1);y=gf(reduce(2*dx*dy),1);d=.5+np.hypot(x,y)
 dy,dx=np.gradient(gf(c.resize(dem,(700,850)),1.5));dg=2+dx**2+dy**2
 return x/d,y/d,(dx**2-dy**2)/dg,2*dx*dy/dg,ink
if __name__=='__main__':
 a,b,x,y,ink=signals();c.imwrite('brown.png',np.uint8(ink*255))
 for i,j,w,h in [(40,40,620,770),(300,660,240,160),(40,50,280,270),(350,50,310,300),(70,400,540,260),(110,620,200,190)]:
  def score(A,B):return c.matchTemplate(B[j-30:j+h+30,i-30:i+w+30],A[j:j+h,i:i+w],c.TM_CCORR)/w/h
  s=score(a,x)+score(b,y);print(i,j,np.array(c.minMaxLoc(s)[3])-30,s.max(),s[30,30])
