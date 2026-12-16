from PIL import Image
import glob
Image.MAX_IMAGE_PIXELS=None
for f in glob.glob('*.tif'):
 im=Image.open(f);im.thumbnail((2550,2550));im.convert('L').save('full'+f[:-4]+'.jpg',quality=88)
