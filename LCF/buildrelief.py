from alignold import *
from scipy.sparse import diags,eye
from scipy.sparse.linalg import cg
from scipy.ndimage import distance_transform_edt,minimum_filter
import csv
dem=dem.astype(float)
h,w=dem.shape;N=w*h
y,x=np.mgrid[:h,:w]
a,b,_,_,ink=signals()
def small(z):return c.resize(z,(w,h),interpolation=c.INTER_AREA).astype(float)
a,b=small(a),small(b)
strength=np.hypot(a,b)
# The axis of the scan's local ink gradient gives a slope direction up to sign.
theta=.5*np.arctan2(b,a)
co,si=np.cos(theta),np.sin(theta)
gy,gx=np.gradient(gf(dem,1.12))
dot=gx*co+gy*si
conf=np.minimum(strength*1.65,1)*np.clip((abs(dot)/(np.hypot(gx,gy)+.001)-.35)*2,0,1)
guide=gf(dem,1.55)
# Stabilize offsets with heights keyed from the USGS sheet, allowing room for lettering.
weights=np.zeros_like(dem);heights=np.zeros_like(dem);controls=[]
for i,j,z in np.loadtxt('points.csv',delimiter=',',skiprows=1):
 d2=(x+.5-i/10)**2+(y+.5-j/10)**2
 v,u=np.unravel_index(np.argmin((dem-z)**2+40*d2+1e8*(d2>16)),dem.shape)
 if abs(dem[v,u]-z)>32: continue
 controls.append([int(i),int(j),int(z),u,v]);weights[v,u]=15;heights[v,u]=z
np.savetxt('Control-points.csv',controls,fmt='%d',header='label_col_2m,label_row_2m,height_ft,matched_col_20m,matched_row_20m',delimiter=',',comments='')
# Candidate contour fragments. Remove connected lettering and line crossings by height spread, footprint and local shape.
mask=np.uint8(ink>.36)
cnt,lab,stats,cent=c.connectedComponentsWithStats(mask)
valid=(stats[:,4]>22)&(stats[:,4]<3800)&(stats[:,2]+stats[:,3]>19)&(stats[:,4]<4.6*(stats[:,2]+stats[:,3]))
Y,X=np.where(valid[lab]);ids=lab[Y,X];iy=Y//10;ix=X//10
def avg(z):return np.bincount(ids,weights=z,minlength=cnt)/np.maximum(stats[:,4],1)
z=dem[iy,ix];mean=avg(z);std=np.sqrt(np.maximum(0,avg(z*z)-mean**2))
ok=(std<13)&(avg(conf[iy,ix])>.27)
# Snap only in unambiguous 25-ft mountain terrain. Other fragments constrain common height along each stroke.
mount=(cent[:,1]<1000)&(cent[:,0]>600)|(cent[:,1]>3400)&(cent[:,0]>730)&(cent[:,0]<2700)
target=np.where(mount,np.round(mean/25)*25,mean)
keep=ok[ids]
idx=iy[keep]*w+ix[keep]
count=np.bincount(idx,minlength=N).reshape(h,w)
height=np.bincount(idx,weights=target[ids[keep]],minlength=N).reshape(h,w)/np.maximum(count,1)
cw=np.minimum(count/12,1)*.45
# Blend local archival stereo estimates at the Waldorf ridge, taper at edges.
t=np.load('Research/terrain.npz')
def crop(z):return c.resize(z.astype(float),(60,40),interpolation=c.INTER_AREA)
st=np.zeros_like(dem);sw=np.zeros_like(dem)
st[350:390,180:240]=crop(t['early'])
sw[350:390,180:240]=np.clip(crop(t['support'])/2,0,1)*np.minimum(distance_transform_edt(np.pad(np.ones((40,60)),1))[1:-1,1:-1]/6,1)*3
# Penalize slope parallel to contour lines, curvature, and mismatch with observed heights. Weak modern prior.
I=eye(N,format='csr')
dx=diags([(x.ravel()[:-1]%w!=w-1)*1.],[1],shape=(N,N))-diags((x.ravel()!=w-1)*1.)
dy=diags([np.ones(N-w)],[w],shape=(N,N))-diags((y.ravel()!=h-1)*1.)
L=dx.T@dx+dy.T@dy
T=diags(-si.ravel())@dx+diags(co.ravel())@dy
S=diags((.125+weights+cw+sw).ravel())+L@L*.28+T.T@diags((conf*1.55).ravel())@T
rhs=(.125*guide+weights*heights+height*cw+st*sw).ravel()
sol,info=cg(S,rhs,x0=guide.ravel(),rtol=2e-6,maxiter=400)
assert info==0
old=sol.reshape(h,w)
print('points,fragments,area%,mono RMS,range,old at site',len(controls),ok.sum(),100*(count>0).mean(),np.std(old-dem),old.min(),old.max(),old[370,210])
np.savez_compressed('model.npz',old=old,dem=dem,confidence=conf,fragments=count,stereo=sw)
for name,arr in [('Historic',old*.3048),('Modern',dem*.3048),('StrokeSupport',count>0),('OrientationWeight',conf),('StereoWeight',sw)]:
 from PIL import Image
 Image.fromarray(arr.astype('f')).save(name+'.tif')
