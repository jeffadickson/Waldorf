import subprocess
from pathlib import Path
from match import *
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter
exec(open("warp.py").read().split("def make")[0])
D=20037508.342789244
west=((11248*256+725)*D/32768/256-D)
north=D-(26136*256+795)*D/32768/256
px=D/32768/512
if not Path('current.tif').exists():
 subprocess.run(['gdalwarp','-t_srs','EPSG:3857','-te',*map(str,[west,north-800*px,west+1200*px,north]),'-ts','1200','800','-r','bilinear','-ot','Float32','z38.tif','z39.tif','current.tif'],check=True)
z=np.array(Image.open('current.tif'))/.3048
print(z[400,600],z[500,450],z.min(),z.max(),flush=True)
def compute(a,b):
 if not Path('m%d_%d.npz'%(a,b)).exists():match(str(a),str(b))
 A=np.load('a%d.npy'%a);src=np.array(ref).reshape(-1,2);dst=np.array(ctrl[a]).reshape(-1,2)
 g=RBFInterpolator(src,dst-src,smoothing=700)
 yy,xx=np.mgrid[20:780:4,30:1170:4];ij=np.c_[xx.ravel(),yy.ravel()];u=ij/2-[100,80]
 x=tr(A,u+g(u)+[825,875]).astype('f');M=np.load('m%d_%d.npz'%(a,b))['M']
 i,j=[cv.createCLAHE(2,(40,40)).apply(read(str(n))) for n in [a,b]]
 j=cv.warpAffine(j,M,(i.shape[1],i.shape[0]),flags=cv.INTER_LINEAR|cv.WARP_INVERSE_MAP)
 kw=dict(winSize=(27,27),maxLevel=3,criteria=(cv.TERM_CRITERIA_EPS|cv.TERM_CRITERIA_COUNT,35,.01))
 y,ok,err=cv.calcOpticalFlowPyrLK(i,j,x,None,**kw);back,ok2,e=cv.calcOpticalFlowPyrLK(j,i,y,None,**kw);v=y-x
 good=(ok.ravel()>0)&(ok2.ravel()>0)&(np.linalg.norm(x-back,axis=1)<1)&(np.linalg.norm(v,axis=1)<60)&(err.ravel()<25)
 x,y=ij[good].T;v=v[good];h=z[y,x];B=np.c_[np.ones(len(x)),(x-600)/500,(y-400)/500,v[:,1]/30]
 mask=((y<325)|((x>810)&(y<565))|((x<200)&(y<500)))
 k=least_squares(lambda k:B[mask]@k-h[mask],[1600,0,0,0],loss='soft_l1',f_scale=15).x
 diff=B@k-h
 print(a,len(diff),[round(np.median(-diff[(x-p)**2+(y-q)**2<400])) if sum((x-p)**2+(y-q)**2<400)>9 else None for p,q in [(600,400),(450,500),(420,590)]],flush=True)
 H=np.zeros_like(z);L=H.copy();f=(abs(diff)<150);H[y[f],x[f]]=diff[f];L[y[f],x[f]]=1
 S=gaussian_filter(L,9);return np.where(S>.008,gaussian_filter(H,9)/np.maximum(.001,S),np.nan)
G=np.stack([compute(a,b) for a,b in [(34,3),(8,13),(20,17),(2,6)]])
delta=np.nanmedian(G,axis=0);w=np.clip(np.isfinite(G).sum(axis=0)/2,0,1)
old=gaussian_filter(z+gaussian_filter(np.nan_to_num(delta)*w,6),4)
np.savez_compressed("terrain.npz",modern=z[::4,::4],early=old[::4,::4],support=np.isfinite(G[:,::4,::4]).sum(axis=0).astype('u1'))
