# uso: python3 dlm.py <nome> <url> : baixa, detecta cortes e faz faixa de quadros
import sys,subprocess,re
from PIL import Image
import os
S=os.environ.get('ESTUDIO_TMP','.')
n,url=sys.argv[1],sys.argv[2]
mp=f'{S}/h_{n}.mp4'
subprocess.run(['curl','-sSL','-o',mp,url],check=True)
d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp]))
r=subprocess.run(['ffmpeg','-i',mp,'-vf',"select='gt(scene,0.3)',showinfo",'-f','null','-'],capture_output=True,text=True).stderr
cuts=[float(x) for x in re.findall(r'pts_time:([\d.]+)',r)]
print('dur',d,'cortes',cuts)
ts=[t for t in [0.1+i*0.85 for i in range(int(d/0.85)+1)] if t<d-0.05]
ims=[]
for i,t in enumerate(ts):
    f=f'{S}/f3/m{n}_{i}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',mp,'-frames:v','1','-vf','scale=200:-1',f],check=True)
    ims.append(Image.open(f))
w,h=ims[0].size;cols=9;rows=(len(ims)+cols-1)//cols
o=Image.new('RGB',(w*cols,h*rows))
for i,im in enumerate(ims):o.paste(im,((i%cols)*w,(i//cols)*h))
o.save(f'{S}/f3/strip_{n}.png');print('frames',len(ims),'step 0.85')
