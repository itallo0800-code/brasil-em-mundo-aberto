import os, sys, subprocess, numpy as np
sys.argv=[sys.argv[0]]+sys.argv[1:]
clip, n, start, dur, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
S=os.environ.get('ESTUDIO_TMP','.')
sys.argv=['video.py', f'{S}/q', '/home/user/brasil-em-mundo-aberto/episodios/EP01_rio-de-janeiro/cenas', f'{S}/fonts', f'{S}/out']
import importlib.util
spec=importlib.util.spec_from_file_location('v', f'{S}/build/video.py'); v=importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
from PIL import Image
W,H,FPS=1080,1920,30
nf=int(round(dur*FPS))
import os
PLX,PLY=float(os.environ.get('PLX','0')),float(os.environ.get('PLY','0'))
src=subprocess.Popen(['ffmpeg','-v','error','-ss',str(start),'-i',clip,'-t',str(dur),'-vf',f'fps={FPS},scale={W}:{H}:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
dst=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
last=None
for i in range(nf):
    b=src.stdout.read(W*H*3)
    if len(b)<W*H*3: b=last
    last=b
    fr=Image.frombytes('RGB',(W,H),b).convert('RGBA')
    if n==8:
        st=Image.new('RGBA',(W,H),(0,0,0,0)); v.placa_acabou(st)
        fr.alpha_composite(st.transform((W,H),Image.AFFINE,(1,0,PLX,0,1,PLY)))
    fr.alpha_composite(v.ui(n,i/FPS,dur))
    dst.stdin.write(fr.convert('RGB').tobytes())
dst.stdin.close(); dst.wait(); print('ok',out)
