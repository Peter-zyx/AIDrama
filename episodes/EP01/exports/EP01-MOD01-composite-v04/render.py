from pathlib import Path
import subprocess,json,shutil
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=Path(__file__).resolve().parent;A=R/'assets';SRC=R.parent/'EP01-MOD01-AB-v01';A.mkdir(exist_ok=True)
F='/System/Library/Fonts/STHeiti Light.ttc'
def tx(d,xy,s,n=25,c='#191919'):d.text(xy,s,font=ImageFont.truetype(F,n),fill=c)
def center(d,y,s,n=28,c='#191919'):
 f=ImageFont.truetype(F,n);b=d.textbbox((0,0),s,font=f);d.text(((440-(b[2]-b[0]))/2,y),s,font=f,fill=c)
def base(title=''):
 im=Image.new('RGB',(440,920),'#ededed');d=ImageDraw.Draw(im);tx(d,(24,51),'8:00',20)
 for j in range(4):d.rectangle((335+j*8,65-j*4,340+j*8,70),fill='#111111')
 d.rounded_rectangle((380,53,414,70),4,outline='#111111',width=2);d.rectangle((383,56,407,67),fill='#111111');d.rectangle((415,58,417,65),fill='#111111')
 d.line((31,90,19,103,31,116),fill='#111111',width=3);center(d,88,title,27);d.rounded_rectangle((157,896,283,902),3,fill='#171717');return im,d
ims={}
im,d=base();# iPhone-inspired lock screen, date is only here
for y in range(920):d.line((0,y,439,y),fill=(42+int(y/55),61+int(y/60),76+int(y/65)))
center(d,130,'9月30日 星期一',31,'white');center(d,180,'08:00',108,'white');center(d,320,'2024年',25,'#d6e2e8');d.rounded_rectangle((158,896,282,902),3,fill='white');ims['lock']=im
im,d=base('群聊成员');d.rounded_rectangle((16,147,424,198),10,fill='white');center(d,158,'搜索',24,'#999999')
for j in range(15):
 row,col=divmod(j,5);x=18+col*84;y=233+row*140;co=['#b9c8cc','#d1c1bb','#bbcbb7','#d6c8ac','#c1bcd0'][j%5];d.rounded_rectangle((x,y,x+65,y+65),6,fill=co)
 if j==7:tx(d,(x+6,y+77),'LILC',21)
 else:d.rounded_rectangle((x+5,y+84,x+60,y+90),3,fill='#b9b9b9')
ims['group']=im
im,d=base();d.rectangle((0,145,440,340),fill='white');d.rounded_rectangle((28,170,116,258),8,fill='#bdcfc8');tx(d,(145,173),'LILC',35);tx(d,(145,231),'地区：江苏 常州',23,'#888888');tx(d,(145,280),'微信号：',21,'#999999');d.rounded_rectangle((237,289,370,297),3,fill='#d2d2d2')
for y,label in [(352,'设置备注和标签'),(438,'朋友资料'),(525,'来源')]:
 d.rectangle((0,y,440,y+74),fill='white');tx(d,(26,y+22),label,25)
 if label=='来源':tx(d,(130,y+23),'通过群聊添加',23,'#888888')
 else:tx(d,(405,y+19),'›',30,'#b3b3b3')
d.rectangle((0,611,440,689),fill='white');center(d,635,'添加到通讯录',27,'#576b95');ims['profile']=im
im,d=base('申请添加朋友');tx(d,(26,163),'发送添加朋友申请',22,'#777777');d.rectangle((0,207,440,301),fill='white');tx(d,(26,231),'我是Peter',26)
tx(d,(26,330),'设置备注',22,'#777777');d.rectangle((0,372,440,436),fill='white');tx(d,(26,391),'LILC',25)
tx(d,(26,463),'设置朋友权限',22,'#777777');d.rectangle((0,504,440,642),fill='white');tx(d,(26,523),'聊天、朋友圈、微信运动等',24);tx(d,(26,590),'仅聊天',24);d.line((392,537,400,545,415,527),fill='#07c160',width=3)
d.rounded_rectangle((92,709,348,777),9,fill='#07c160');center(d,728,'发送',28,'white');ims['request']=im
im=ims['profile'].copy();d=ImageDraw.Draw(im);d.rounded_rectangle((98,350,342,530),14,fill='#353535');d.line((184,404,211,432,259,382),fill='white',width=6);center(d,470,'已发送',27,'white');ims['sent']=im
for k,im in ims.items():im.save(A/f'UI-{k}.png')
# Hold one existing near-final B frame. Both phone and overlay now share fixed geometry.
data=subprocess.check_output(['ffmpeg','-hide_banner','-loglevel','error','-ss','5.958333','-i',str(SRC/'B/B-6s.mp4'),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
arr=np.frombuffer(data,np.uint8).reshape(720,1280,3).copy();plate=Image.fromarray(arr);plate.save(A/'held-B-frame.png')
# Fixed interior screen edges from this exact source frame.
z=arr.astype(float);ne=(z.max(2)-z.min(2)<10)&(z.mean(2)>20)&(z.mean(2)<62);edges=[]
for y in range(100,180):
 l=r=640
 while l>480 and ne[y,l-1]:l-=1
 while r<810 and ne[y,r+1]:r+=1
 if r-l>160:edges.append((l,r))
l=int(np.median([v[0] for v in edges]))+6;r=int(np.median([v[1] for v in edges]))-5;t=b=150
while t>25 and ne[t-1,l+30]:t-=1
while b<570 and ne[b+1,l+30]:b+=1
t+=6;b-=6
mask=Image.new('L',(1280,720));d=ImageDraw.Draw(mask);d.rounded_rectangle((l,t,r-1,b-1),22,fill=255)
# Blend outside the screen's upper earpiece; UI status lives beneath it.
d.rectangle((l,t,r,t+20),fill=0)
skin=(z[:,:,0]>80)&(z[:,:,0]>z[:,:,1]*1.12)&(z[:,:,1]>z[:,:,2]*1.04);oc=Image.fromarray((skin*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.65));mask=Image.fromarray((np.array(mask)*(1-np.array(oc)/255)).astype('uint8'))
def ease(x):return 1-(1-max(0,min(1,x)))**3
def slide(old,new,p):
 x=round(440*(1-ease(p)));im=old.copy();im.paste(new,(x,0));return im
# Extract the original right hand and cuff; reconstruct the revealed trouser area with local fabric pixels.
handmask=Image.fromarray((skin*255).astype('uint8'));region=Image.new('L',(1280,720));rd=ImageDraw.Draw(region);rd.rectangle((792,365,1279,719),fill=255)
hm=np.minimum(np.array(handmask),np.array(region));binary=hm>0;component=np.zeros_like(binary);stack=[(550,1030)];component[550,1030]=True
while stack:
 yy,xx=stack.pop()
 for ny,nx in [(yy-1,xx),(yy+1,xx),(yy,xx-1),(yy,xx+1)]:
  if 0<=ny<720 and 0<=nx<1280 and binary[ny,nx] and not component[ny,nx]:component[ny,nx]=True;stack.append((ny,nx))
handmask=Image.fromarray((component*255).astype('uint8'))
hd=ImageDraw.Draw(handmask);hd.polygon([(1200,653),(1244,659),(1279,691),(1279,719),(1090,719)],fill=255)
handmask=handmask.filter(ImageFilter.GaussianBlur(.45));hand=plate.convert('RGBA');hand.putalpha(handmask);hand.save(A/'right-hand-layer.png')
# Use matching dark trouser cloth from immediately above the hand, not generated pixels.
# Full-frame donor texture: no rectangular pasted tile boundary can enter the blend.
donor=plate.crop((860,190,1170,355)).resize((1280,720),Image.Resampling.BICUBIC)
# Preserve the original background except for an expanded irregular hand silhouette.
remove=handmask.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.MaxFilter(31))
remove=remove.filter(ImageFilter.GaussianBlur(10))
rm=np.array(remove).astype(float);xx=np.arange(1280)[None,:]
# Protect the holding hand/phone at the left of the repair region.
rm*=np.clip((xx-780)/18,0,1)
cleanmask=Image.fromarray(rm.astype('uint8'));clean=Image.composite(donor,plate,cleanmask)
clean.save(A/'clean-plate.png');cleanmask.save(A/'background-repair-mask.png')

keys=[(0,0,0),(.75,0,0),(1.35,-165,-140),(1.55,-165,-140),(1.80,-140,-108),(2.55,-160,-40),(2.75,-160,-40),(3.0,-133,-17),(3.95,-160,20),(4.15,-160,20),(4.55,-90,30),(5.2,0,0),(6,0,0)]
def hand_offset(time):
 for k in range(len(keys)-1):
  a,b=keys[k],keys[k+1]
  if a[0]<=time<=b[0]:
   q=(time-a[0])/(b[0]-a[0]);q=q*q*(3-2*q);return a[1]+q*(b[1]-a[1]),a[2]+q*(b[2]-a[2])
 return 0,0
def moving_hand(time):
 dx,dy=hand_offset(time);sy=1-dy/350;by=dy*740/350
 # Inverse affine: keep wrist at lower edge; move finger to button coordinates.
 coeff=(1,dx/(350*sy),-dx*740/350-dx*by/(350*sy),0,1/sy,-by/sy)
 return hand.transform((1280,720),Image.Transform.AFFINE,coeff,Image.Resampling.BICUBIC)
enc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','1280x720','-framerate','24','-i','-','-an','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',str(R/'picture-only.mp4')],stdin=subprocess.PIPE)
dec=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-i',str(SRC/'A/A-6s.mp4'),'-frames:v','144','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
for i in range(144):enc.stdin.write(dec.stdout.read(1280*720*3))
dec.stdout.close();dec.wait()
for i in range(144):
 time=i/24
 if time<.12: ui=Image.blend(Image.new('RGB',(440,920),'#282828'),ims['lock'],ease(time/.12))
 elif time<.82:ui=ims['lock']
 elif time<1.04:ui=Image.blend(ims['lock'],ims['group'],ease((time-.82)/.22))
 elif time<1.55:ui=ims['group']
 elif time<1.80:ui=slide(ims['group'],ims['profile'],(time-1.55)/.25)
 elif time<2.75:ui=ims['profile']
 elif time<3.0:ui=slide(ims['profile'],ims['request'],(time-2.75)/.25)
 elif time<4.15:ui=ims['request']
 elif time<4.40:ui=Image.blend(ims['request'],ims['sent'],ease((time-4.15)/.25))
 else:ui=ims['sent']
 ov=Image.new('RGB',(1280,720));ov.paste(ui.resize((r-l,b-t),Image.Resampling.LANCZOS),(l,t));im=Image.composite(ov,clean,mask).convert('RGBA');im=Image.alpha_composite(im,moving_hand(time)).convert('RGB');im=im.crop((32,18,1248,702)).resize((1280,720),Image.Resampling.LANCZOS);enc.stdin.write(im.tobytes())
 if i in [12,32,37,61,66,95,99,125,143]:im.save(A/f'check-{i}.jpg')

enc.stdin.close();assert enc.wait()==0
# Reuse designed ambience/alarm, remove old interface beeps and add a quiet send cue at the new timing.
import wave
with wave.open(str(R.parent/'EP01-MOD01-composite-v01/assets/sound-mix.wav')) as w:sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32767
# UI area originally only low room tone and tones; replace with low original room segment.
a[6*sr:]=np.tile(a[int(5.3*sr):int(5.8*sr)],12)[:6*sr]
for st,freq in [(10.35,1046),(10.46,1318)]:
 n=int(.1*sr);tt=np.arange(n)/sr;a[int(st*sr):int(st*sr)+n]+=np.sin(2*np.pi*freq*tt)*np.sin(np.pi*tt/.1)**2*.035
a[-2400:]*=np.linspace(1,0,2400)
with wave.open(str(A/'sound-mix.wav'),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(R/'picture-only.mp4'),'-i',str(A/'sound-mix.wav'),'-c:v','copy','-c:a','aac','-b:a','192k','-t','12','-movflags','+faststart',str(R/'EP01-MOD01-12s-合成预览-v04.mp4')],check=True)
(R/'fixed-screen.json').write_text(json.dumps({'bbox':[l,t,r,b],'source_B_time':5.958333,'frames':144,'screen_geometry_changes':0}))
print('done',l,t,r,b)

(R/'hand-keyframes.json').write_text(json.dumps(keys,indent=2))
