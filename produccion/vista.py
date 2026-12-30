"""python3 vista.py <video-key> : one picture per scene in a single sheet (vistas/<key>.jpg). Look at it before rendering."""
import os, sys, glob, subprocess
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); k = sys.argv[1]; d = H+'/vistas/'+k
subprocess.run([sys.executable, H+'/code/render.py', '--stills', k, d], check=True)
fs = sorted(glob.glob(d+'/*.png')); im = Image.new('RGB', (5*366, ((len(fs)+4)//5)*646), 'magenta')
for i, f in enumerate(fs):
    im.paste(Image.open(f).convert('RGB').resize((360, 640)), ((i % 5)*366, (i//5)*646))
im.save(H+'/vistas/'+k+'.jpg', quality=88)
