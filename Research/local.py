from early import *
for a,b in [('20','0'),('19','24')]:
 A=np.vstack([np.load('m'+a+'_'+b+'.npz')['M'],[0,0,1]])@np.load('a'+a+'.npy')
 np.save('a'+b,A)
ns='34 8 20 0 2 30 7 31 1 19 24'.split()
out=Image.new('RGB',(1200,1080))
for i,n in enumerate(ns):
 A=np.load('a'+n+'.npy')
 im=show(n,A,(825,875),(400,270),1)
 out.paste(im,(i%3*400,i//3*270))
out.save('ctrl.jpg',quality=96)
