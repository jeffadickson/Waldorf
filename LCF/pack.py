import numpy as np,json,base64,struct,io
from PIL import Image
from pathlib import Path
read=lambda f:Path(f).read_text()
m=np.load('model.npz')
old=m['old']*.3048;new=m['dem']*.3048
h,w=old.shape
y,x=np.mgrid[:h,:w]
def glb(tex="Research/1928wide.jpg",out="LCF-1928.glb"):
 p=np.stack([(x-174.5)*19.75,old,(y-212)*19.75],-1).astype('<f4').reshape(-1,3)
 uv=np.stack([(x+.5)/w,(y+.5)/h],-1).astype('<f4').reshape(-1,2)
 gz,gx=np.gradient(old,19.75);norm=np.stack([-gx,np.ones_like(old),-gz],-1).reshape(-1,3)
 norm=(norm/np.linalg.norm(norm,axis=1,keepdims=True)).astype('<f4')
 i=(y*w+x)[:-1,:-1];ix=np.stack([i,i+w,i+1,i+w,i+w+1,i+1],-1).astype('<u4').ravel()
 assert ix.max()==w*h-1
 obj=dict(asset=dict(version='2.0',generator='LCF historical relief'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(mesh=0,name='La Canada Flintridge | 1928 photograph on estimated historical relief')],meshes=[dict(primitives=[dict(attributes=dict(POSITION=0,NORMAL=1,TEXCOORD_0=2),indices=3,material=0)])],materials=[dict(pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=1),doubleSided=True)],textures=[dict(source=0)],images=[dict(bufferView=4,mimeType='image/jpeg')],bufferViews=[],accessors=[])
 buf=b''
 for k,z in enumerate([p,norm,uv,ix,Path(tex).read_bytes()]):
  raw=z.tobytes() if k<4 else z
  obj['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=len(raw)));buf+=raw+b'\0'*(-len(raw)%4)
  if k<4:obj['bufferViews'][-1]['target']=34962 if k<3 else 34963;obj['accessors'].append(dict(bufferView=k,componentType=5125 if k==3 else 5126,count=len(z),type=['VEC3','VEC3','VEC2','SCALAR'][k]))
 obj['accessors'][0].update(min=p.min(0).tolist(),max=p.max(0).tolist())
 obj['buffers']=[dict(byteLength=len(buf))]
 if 'Modern' in out:obj['nodes'][0]['name']='La Canada Flintridge | Modern USGS 3DEP contours'
 if 'Survey' in out:obj['nodes'][0]['name']='La Canada Flintridge | Pasadena 1953 survey on estimated early relief'
 j=json.dumps(obj).encode();j+=b' '*(-len(j)%4)
 Path(out).write_bytes(struct.pack('<4sIII4s',b'glTF',2,28+len(j)+len(buf),len(j),b'JSON')+j+struct.pack('<I4s',len(buf),b'BIN\0')+buf)
def b64(b):return base64.b64encode(b).decode()
def jpg(im,size=3200):
 im.thumbnail((size,size));b=io.BytesIO();im.save(b,'JPEG',quality=87,optimize=True);return 'data:image/jpeg;base64,'+b64(b.getvalue())
def html():
 s=read('LCF-Timeline.html')
 imgs=json.JSONDecoder().raw_decode(s.split('raw=')[1])[0]
 imgs[0]=jpg(Image.open('Research/1928wide.jpg'))
 imgs.append(jpg(Image.open('s1953.tif')))
 imgs.append(jpg(Image.open('s1966.tif'),2400))
 z=np.zeros((h,w,3),'uint8');z[:]=[51,76,88];z[m['confidence']>.25]=[85,135,150];z[m['fragments']>0]=[237,182,83];z[m['stereo']>0]=[46,195,144]
 imgs.append(jpg(Image.fromarray(z).resize((1400,1700),0)))
 early=Image.open('s1928.tif').convert('RGB');early.paste((0,0,0),(0,0,1645,4250));early.paste((0,0,0),(0,0,3500,1670));imgs.append(jpg(early,3100))
 contour=json.JSONDecoder().raw_decode(s.split('for(let q of ')[1])[0]
 tpl=read('terrain-ui').replace('THREESRC',read('three.js')).replace('IMAGESET',json.dumps(imgs)).replace('BORDERDATA',json.dumps(contour)).replace('MESHDATA',json.dumps([b64(np.rint(z*10).astype('<i2').tobytes()) for z in (old,new)]))
 Path('LCF-Historic-3D.html').write_text(tpl)
if __name__=='__main__':glb();html()
