import cv2,numpy as np,subprocess as sp,glob,sys,re
from PIL import Image,ImageDraw,ImageFont
from segs import *
C=[ # chunks: (word,start) ..., end
([('GELSENE',54.2),('LAN',54.74),('BURAYA',54.93)],55.4),
([('YAVRUM',58.5),('GEL',59.08)],59.75),([('BABANA',59.86),('GEL',60.38)],60.65),
([('BİZ',60.74),('NEYLE',60.93),('UĞRAŞIYORUZ',61.22)],61.58),([('ADAM',61.58),('NEYLE',61.87),('UĞRAŞIYOR',62.25)],63.1),
([('EŞEK',63.7),('*BİİP',64.24),('YA!',64.79)],65.0),
([('#',65.05)],67.1),([('#',78.3)],80.55),
([('NE',82.52),('YAPACAK',82.75)],83.05),([('EŞEĞE',83.05),('ACABA?',83.42)],84.3),
([('#',88.45)],89.45),
([('GEL',100.2),('OĞLUM',101.0),('GEL',101.35)],102.1),([('GEL',102.3),('BABANA',102.75),('GEL',103.17)],104.05),
([('SEN',108.2),('EŞEK',109.3),('*BİİP',109.69)],110.12),([('BİLİYOR',110.12),('MUSUN?',110.3)],110.9),
([('ALTINA',120.35)],121.0),([('BİR ŞEY',121.0),('KOYACAKSIN',121.88)],122.4),([('BİLİYOR',122.4),('MUSUN?',122.64)],123.1),
([('GÖZLERİN',124.1),('YANINA DA',124.69)],125.13),([('AYNA',125.13),('KOYACAKSIN Kİ',125.4)],126.2),
([('*BİİP',126.24),('YA!',127.17)],127.9),([('SEN',128.88),('KOY',129.3)],129.9)]
T0=np.concatenate([[0],np.cumsum(N)])/30
def m(t):
  for (a,b,*_),o in zip(S,T0):
    if a-.01<=t<=b+.01:return o+t-a
  raise ValueError(t)
CC=[([(w,m(t)) for w,t in ws],m(e)) for ws,e in C]
F=lambda s:ImageFont.truetype('fonts/P.ttf',s)
EM=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
def emoji(sz):
  i=Image.new('RGBA',(136,128));ImageDraw.Draw(i).text((0,0),'😂',font=EM,embedded_color=True);i=i.crop(i.getbbox());return i.resize((sz,sz),3)
def cap(words,act):
  L=Image.new('RGBA',(1080,300));d=ImageDraw.Draw(L)
  if words==['#']:
    f=F(100);d.text((70,150),'HAHAHA',font=f,fill='#FFE100',stroke_width=12,stroke_fill='black',anchor='lm')
    e=emoji(130);x=int(d.textlength('HAHAHA',f))+100;L.alpha_composite(e,(x,85));L.alpha_composite(e,(x+140,85));
    b=L.getbbox();q=L.crop(b);L=Image.new('RGBA',(1080,300));L.alpha_composite(q,((1080-q.width)//2,(300-q.height)//2));return L
  s=104;tx=[w.lstrip('*') for w in words]
  while True:
    f=F(s);sp_=s*.28;W=[d.textlength(t,f) for t in tx];tot=sum(W)+sp_*(len(W)-1)
    if tot<=960:break
    s-=4
  x=(1080-tot)/2
  for k,(w,t,ww) in enumerate(zip(words,tx,W)):
    if k<=act or w[0]!='*':
      if w[0]=='*':
        d.rounded_rectangle((x-14,150-s*.62,x+ww+14,150+s*.62),22,fill='#E8112D',outline='black',width=6);d.text((x,150),t,font=f,fill='white',anchor='lm')
      else:d.text((x,150),t,font=f,fill='#FFE100' if k==act else 'white',stroke_width=12,stroke_fill='black',anchor='lm')
    x+=ww+sp_
  return L
def title():
  L=Image.new('RGBA',(1080,300));d=ImageDraw.Draw(L);f=F(66);t='EVE EŞEK GETİRDİ';w=d.textlength(t,f);tw=w+100;x=(1080-tw)/2
  d.rounded_rectangle((x-34,95,x+tw+34,205),30,fill='white',outline='black',width=6);d.text((x,152),t,font=f,fill='#111',anchor='lm');L.alpha_composite(emoji(80),(int(x+w+18),110));return L
def put(im,L,cy,sc):
  if sc!=1:
    w,h=int(1080*sc),int(300*sc);r=L.resize((w,h),2);Q=Image.new('RGBA',(1080,300));Q.paste(r,((1080-w)//2,(300-h)//2));L=Q
  a=np.asarray(L).astype(np.float32);y=cy-150;al=a[:,:,3:]/255
  im[y:y+300]=(im[y:y+300]*(1-al)+a[:,:,2::-1]*al).astype(np.uint8)
cache={};TI=title()
ZO={3:(1,1.14),4:(1.1,1.16),8:(1,1.16),10:(1,1.1),11:(1,1.12)}
def overlay(im,seg,k,g):
  t=g/30;im=im.copy()
  z0,z1=ZO.get(seg,(1,1));z=z0+(z1-z0)*k/max(1,N[seg]-1)
  if z>1:
    w,h=1080/z,740/z;x=(1080-w)*.55;y=(740-h)*.4
    M=np.float32([[z,0,-x*z],[0,z,-y*z]]);im[:740]=cv2.warpAffine(im[:740],M,(1080,740),flags=cv2.INTER_CUBIC)
  im[734:746]=(0,225,255)
  if t<3.2:put(im,TI,740,min(1,.8+t*1.5))
  for ws,e in CC:
    if ws[0][1]<=t<e:
      act=max(i for i,(w,s) in enumerate(ws) if s<=t);key=(ws[0][1],act)
      if key not in cache:cache[key]=cap([w for w,_ in ws],act)
      put(im,cache[key],900,min(1,.82+(t-ws[0][1])*2.2));break
  return im
def frames(only=None):
  g=0
  for i,n in enumerate(N):
    k=0
    for f in sorted(glob.glob(f'seg/{i:02d}_*.mp4')):
      p=sp.Popen(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE)
      while len(d:=p.stdout.read(1080*1920*3))==1080*1920*3:
        yield i,k,g,np.frombuffer(d,np.uint8).reshape(1920,1080,3);k+=1;g+=1
    assert k==n,(i,k,n)
if __name__=='__main__':
  q=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','mix.wav','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','17','-maxrate','16M','-bufsize','32M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]],stdin=sp.PIPE)
  for i,k,g,f in frames():q.stdin.write(overlay(f,i,k,g).tobytes())
  q.stdin.close();q.wait()
