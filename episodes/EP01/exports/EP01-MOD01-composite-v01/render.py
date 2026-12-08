from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import subprocess,json,wave
ROOT=Path(__file__).resolve().parent; SRC=ROOT.parent/'EP01-MOD01-AB-v01'; AS=ROOT/'assets';AS.mkdir(exist_ok=True)
FONT='/System/Library/Fonts/STHeiti Light.ttc'
def font(n):return ImageFont.truetype(FONT,n)
def text(d,xy,t,n=24,fill='#26313a'):d.text(xy,t,font=font(n),fill=fill)
def ui(kind):
 im=Image.new('RGB',(440,920),'#f3f4f3');d=ImageDraw.Draw(im)
 text(d,(28,20),'08:00',23);text(d,(330,20),'▰',23)
 text(d,(26,78),'‹',38);text(d,(90,85),'新生群成员' if kind=='group' else '详细资料',28)
 d.line((0,138,440,138),fill='#dedfdf',width=2)
 if kind=='group':
  text(d,(28,165),'同专业新生群',25)
  for j in range(5):
   yy=230+j*115;d.rounded_rectangle((25,yy,88,yy+64),12,fill=['#d9e1df','#e2dccf','#bdcfc8','#d6dbe4','#e4d5d7'][j]);
   if j==2:text(d,(110,yy+13),'LILC',30)
   else:
    d.rounded_rectangle((110,yy+17,270,yy+28),5,fill='#cdd1d0');d.rounded_rectangle((110,yy+40,225,yy+48),4,fill='#e0e2e1')
   d.line((110,yy+88,414,yy+88),fill='#e0e2e0',width=1)
 else:
  d.rounded_rectangle((30,178,112,260),18,fill='#bdcfc8');text(d,(140,180),'LILC',38);text(d,(140,235),'地区  江苏常州',24)
  d.line((24,300,416,300),fill='#dedfdf',width=2)
  text(d,(32,330),'来源',24);text(d,(120,330),'同专业新生群',24)
  if kind=='sent':
   d.rounded_rectangle((32,640,408,726),12,fill='#e0e9e3');text(d,(112,665),'申请已发送',27, '#397657')
  else:
   d.rounded_rectangle((32,640,408,726),12,fill='#3b9b6a');text(d,(130,665),'添加到通讯录',26,'white')
 d.rounded_rectangle((160,889,280,896),3,fill='#707875')
 im.save(AS/f'UI-{kind}.png');return im
uis={k:ui(k) for k in ['group','profile','sent']}
W,H=1280,720
enc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','1280x720','-framerate','24','-i','-','-an','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',str(ROOT/'picture-only.mp4')],stdin=subprocess.PIPE)
tracks=[]
for label in ['A','B']:
 dec=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-i',str(SRC/label/f'{label}-6s.mp4'),'-frames:v','144','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
 for i in range(144):
  buf=dec.stdout.read(W*H*3);a=np.frombuffer(buf,np.uint8).reshape(H,W,3).copy();im=Image.fromarray(a)
  if label=='A' and i>=72:
   layer=Image.new('RGBA',(W,H));d=ImageDraw.Draw(layer);d.rounded_rectangle((42,40,394,140),16,fill=(20,27,30,180));text(d,(63,51),'2024年9月30日',29,'#ffffff');text(d,(63,91),'08:00  ·  开学第一天',24,'#e8eeeb');im=Image.alpha_composite(im.convert('RGBA'),layer).convert('RGB')
  if label=='B':
   z=a.astype(float);gray=z.mean(2);neutral=(z.max(2)-z.min(2)<10)&(gray>20)&(gray<62)
   # Track dark, near-neutral screen boundaries, ignoring warm fingers and trousers.
   edges=[]
   for y in range(100,180):
    l=r=640
    while l>480 and neutral[y,l-1]:l-=1
    while r<810 and neutral[y,r+1]:r+=1
    if r-l>160:edges.append((l,r))
   assert edges,(i,'no screen')
   left=int(np.median([e[0] for e in edges]))+6;right=int(np.median([e[1] for e in edges]))-5
   col=left+30;top=bottom=150
   while top>25 and neutral[top-1,col]:top-=1
   while bottom<570 and neutral[bottom+1,col]:bottom+=1
   top+=6;bottom-=6
   tracks.append({'frame':i,'bbox':[left,top,right,bottom]})
   kind='group' if i<63 else ('profile' if i<113 else 'sent')
   overlay=uis[kind].resize((right-left,bottom-top),Image.Resampling.LANCZOS)
   mask=Image.new('L',(W,H));md=ImageDraw.Draw(mask);md.rounded_rectangle((left,top,right-1,bottom-1),22,fill=255)
   # Retain original earpiece and front-facing camera.
   md.rectangle((left,top,right,top+22),fill=0)
   skin=(z[:,:,0]>80)&(z[:,:,0]>z[:,:,1]*1.12)&(z[:,:,1]>z[:,:,2]*1.04)
   occ=Image.fromarray((skin*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.65))
   ma=np.array(mask).astype(float)*(1-np.array(occ).astype(float)/255)
   plate=Image.new('RGB',(W,H));plate.paste(overlay,(left,top));im=Image.composite(plate,im,Image.fromarray(ma.astype('uint8')))
  enc.stdin.write(im.tobytes())
  if (label=='A' and i in [84,132]) or (label=='B' and i in [24,80,130]): im.save(AS/f'check-{label}-{i}.jpg')
 dec.stdout.close();dec.wait()
enc.stdin.close();assert enc.wait()==0
(ROOT/'screen-tracking.json').write_text(json.dumps(tracks,indent=2))
# Original synthesized effects, no external media or paid synthesis.
sr=48000;n=12*sr;rng=np.random.default_rng(27);noise=rng.normal(0,1,n)
def lowpass(x,hz):
 f=np.fft.rfft(x);freq=np.fft.rfftfreq(len(x),1/sr);f*=1/(1+(freq/hz)**6);return np.fft.irfft(f,n=len(x))
audio=lowpass(noise,450)*.009

def tone(start,duration,freq,amp):
 ix=int(start*sr);tt=np.arange(int(duration*sr))/sr;env=np.sin(np.pi*np.minimum(tt/.015,1)/2)**2*np.minimum((duration-tt)/.08,1);v=(np.sin(2*np.pi*freq*tt)+.18*np.sin(2*np.pi*freq*2*tt))*env*amp;audio[ix:ix+len(v)]+=v
for st in [0.15,.65,1.15,1.65]:
 tone(st,.17,784,.055);tone(st+.20,.16,988,.045)
for st,dur,amp in [(1.9,1.0,.025),(2.8,1.1,.028),(3.8,.7,.018)]:
 k=int(st*sr);nn=int(dur*sr);audio[k:k+nn]+=lowpass(rng.normal(0,1,nn),2200)*np.sin(np.linspace(0,np.pi,nn))**2*amp
for st in [8.62,10.72]:tone(st,.045,1000,.025)
tone(10.82,.10,1046,.025);tone(10.94,.16,1318,.022)
audio*=2.5
audio[:2400]*=np.linspace(0,1,2400);audio[-4800:]*=np.linspace(1,0,4800)
with wave.open(str(AS/'sound-mix.wav'),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes((np.clip(audio,-.95,.95)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(ROOT/'picture-only.mp4'),'-i',str(AS/'sound-mix.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-t','12','-movflags','+faststart',str(ROOT/'EP01-MOD01-12s-合成预览-v01.mp4')],check=True)
print('Rendered 12 seconds; no video generation calls.')
