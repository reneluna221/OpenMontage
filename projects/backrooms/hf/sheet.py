import sys
from PIL import Image
files=sys.argv[2:];ims=[Image.open(f).convert('RGB').resize((360,640)) for f in files]
s=Image.new('RGB',(360*len(ims),640));[s.paste(i,(360*k,0)) for k,i in enumerate(ims)];s.save(sys.argv[1],quality=85)
