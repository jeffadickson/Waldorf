import numpy as np,glob
from PIL import Image,ImageDraw
old=Image.open(glob.glob('lib*/*webp')[0]).convert('RGB')
data=np.array([[443,144,397,111],[674,218,497,158],[522,174,448,133],[562,626,388,419],[574,543,404,381],[1208,445,861,367],[1222,818,839,626],[1312,972,886,751],[965,959,672,726],[845,732,565,520],[1085,417,754,329],[399,299,341,271],[1258,269,900,240]])
def fit(data):
 x,y,u,v=data.T
 A=np.stack([x,y,np.ones_like(x)],1)
 T=np.linalg.lstsq(A,data[:,2:],rcond=None)[0]
 print(T,np.column_stack([data,(A@T-data[:,2:]).round()]))
 print([512.54,497.74,1]@np.linalg.inv(np.column_stack([T,[0,0,1]])))
 return T
def warp(T):
 return old.transform((2048,1792),Image.Transform.AFFINE,(np.linalg.inv(np.column_stack([T,[0,0,1]])).T[:2]/[2,2,1]).flatten(),Image.Resampling.BICUBIC)
if __name__=='__main__':
 T=fit(data[:-1])
 warp(T).resize((1024,896)).save('rough.jpg',quality=93)
