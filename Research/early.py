from match import *
from geom import *
from PIL import Image,ImageDraw
def tr(A,x):return (np.c_[x,np.ones(len(x))]@A.T)[:,:2]
def assemble():
 A=np.eye(3)
 for a,b in zip('old 34 8 20 2 30 7 31 1 19'.split(),'34 8 20 2 30 7 31 1 19 us'.split()):
  if not os.path.exists('m'+a+'_'+b+'.npz'):break
  m=np.load('m'+a+'_'+b+'.npz')
  M=np.vstack((m['M'],[0,0,1]))
  A=M@A
  print(b,tr(A,[[1025,995]]))
  np.save('a'+b,A)
def show(n,A,off=(825,875),sz=(400,240),factor=1):
 im=read(n)
 B=A@np.array([[1/factor,0,off[0]],[0,1/factor,off[1]],[0,0,1.]])
 dst=cv.warpPerspective(im,B,(int(sz[0]*factor),int(sz[1]*factor)),flags=cv.INTER_LINEAR|cv.WARP_INVERSE_MAP)
 dst=cv.createCLAHE(2,(8,8)).apply(dst)
 im=Image.fromarray(dst).convert('RGB')
 d=ImageDraw.Draw(im)
 d.text((10,10),n,fill='white',stroke_width=2,stroke_fill='black')
 for name,col in [('Waldorf','cyan'),('Saint Katherine','orange')]:
  for l in lines(name):d.line([((x-off[0])*factor,(y-off[1])*factor) for x,y in l],col,1)
 return im
if __name__=='__main__':
 assemble()
 out=Image.new('RGB',(1200,960))
 for j,n in enumerate('34 8 20 2 30 7 31 1 19 us'.split()):
  if os.path.exists('a'+n+'.npy'):out.paste(show(n,np.load('a'+n+'.npy')),((j%3)*400,j//3*240))
 out.save('align.jpg',quality=94)
