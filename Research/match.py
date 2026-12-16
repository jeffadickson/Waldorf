import cv2 as cv,numpy as np,sys,os
cv.setNumThreads(3)
def read(n):
 return cv.imread({'old':'then.png','zoom':'zoom.jpg','us':'us.jpg','now':'sat.png'}.get(n,n+'.tif'),0)
def features(n):
 p='feat'+n+'.npz'
 if not os.path.exists(p):
  im=read(n);s=min(1,2700/max(im.shape))
  im=cv.resize(im,None,fx=s,fy=s,interpolation=cv.INTER_AREA)
  im=cv.createCLAHE(2,(15,15)).apply(im)
  k,d=cv.SIFT_create(18000,contrastThreshold=.027).detectAndCompute(im,None)
  np.savez(p,x=np.float32([a.pt for a in k])/s,d=np.sqrt(d/(d.sum(1,keepdims=True)+1e-8)))
 z=np.load(p);return z['x'],z['d']
def match(a,b):
 x,u=features(a);y,v=features(b)
 m=cv.FlannBasedMatcher(dict(algorithm=1,trees=5),dict(checks=60)).knnMatch(u,v,k=2)
 pairs=[(i.queryIdx,i.trainIdx) for i,j in m if i.distance<.83*j.distance]
 X,Y=map(np.array,zip(*[(x[i],y[j]) for i,j in pairs]))
 M,k=cv.estimateAffinePartial2D(X,Y,ransacReprojThreshold=48,maxIters=10000)
 S=k.ravel()>0;np.savez('m'+a+'_'+b,X=X[S],Y=Y[S],M=M)
 print(a,b,len(X),S.sum(),M[0].round(2),flush=True)
if __name__=='__main__':
 for pair in sys.argv[1:]:match(*pair.split('-'))
