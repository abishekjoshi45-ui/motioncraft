#!/usr/bin/env python3
"""Render a local animated vertical title sequence to H.264."""
import argparse,json,math,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageColor

def fit_font(text, size, max_width, font_path=None):
    size=max(4,size)
    while size>=4:
        f=ImageFont.truetype(font_path,size) if font_path else ImageFont.load_default(size=size)
        if max(f.getlength(line) for line in text.splitlines() or [''])<=max_width:return f
        size-=1
    raise ValueError('Text cannot fit: '+text[:40])

def validate(c):
    for k in ('width','height'):
        if type(c.get(k)) is not int or c[k]%2 or not 128<=c[k]<=1920:raise ValueError('Invalid '+k)
    if type(c.get('fps')) is not int or not 1<=c['fps']<=60:raise ValueError('Invalid fps')
    if not isinstance(c.get('scenes'),list) or not c['scenes']:raise ValueError('No scenes')
    total=0
    for s in c['scenes']:
        if not isinstance(s.get('duration'),(int,float)) or not .25<=s['duration']<=60:raise ValueError('Invalid scene duration')
        total+=s['duration']
        for k in ('eyebrow','title','subtitle','prompt'):
            if not isinstance(s.get(k),str) or not s[k].strip() or len(s[k])>160:raise ValueError('Invalid '+k)
        if len(s['title'].splitlines())>3:raise ValueError('Title: maximum three lines')
        for k in ('eyebrow','subtitle','prompt'):
            if '\n' in s[k]:raise ValueError(k+' must be one line')
    if total*c['fps']>3600:raise ValueError('Too many frames')
    ImageColor.getrgb(c['accent']);return c

def render_frame(c,s,t,index,font_path=None):
    w,h=c['width'],c['height'];m=int(w*.09);accent=c['accent'];im=Image.new('RGB',(w,h),'#140d17');d=ImageDraw.Draw(im)
    for y in range(0,h,max(1,h//90)):
        q=y/h;d.rectangle((0,y,w,min(h,y+h//90)),fill=(int(24+36*q),int(12+8*q),int(25+12*q)))
    for k in range(10):
        x=(k*w//7+int(t*30))%w;d.line((x,0,x,h),fill='#36252e',width=1)
    for k in range(1,12):d.line((0,k*h//12,w,k*h//12),fill='#36252e',width=1)
    e=1-(1-min(1,t/.55))**3; offset=int((1-e)*w*.10)
    f=fit_font(s['eyebrow'],int(w*.044),w-2*m,font_path);d.text((m,int(h*.13)),s['eyebrow'],font=f,fill=accent)
    title=fit_font(s['title'],int(w*.15),w-2*m,font_path);d.multiline_text((m+offset,int(h*.24)),s['title'],font=title,fill='#fff7ef',spacing=int(w*.018))
    d.rectangle((m,int(h*.53),m+int((w-2*m)*e),int(h*.538)),fill=accent)
    f=fit_font(s['subtitle'],int(w*.055),w-2*m,font_path);d.text((m,int(h*.57)),s['subtitle'],font=f,fill='#f2ccd0')
    x0,y0,x1,y1=m,int(h*.68),w-m,int(h*.80);d.rounded_rectangle((x0,y0,x1,y1),radius=int(w*.035),fill='#251c27',outline='#79505b',width=max(1,w//270))
    f=fit_font(s['prompt'],int(w*.045),x1-x0-2*int(w*.03)-8,font_path);n=min(len(s['prompt']),int(max(0,t-.2)*18));shown=s['prompt'][:n];x=x0+int(w*.03);y=y0+int(h*.045)
    d.text((x,y),shown,font=f,fill='#ffffff');cursor=x+int(f.getlength(shown))+2
    if int(t*3)%2==0:d.rectangle((cursor,y,cursor+2,y+int(w*.045)),fill=accent)
    d.rounded_rectangle((m,int(h*.875),w-m,int(h*.881)),radius=2,fill='#69414c');d.rectangle((m,int(h*.875),m+int((w-2*m)*min(1,t/s['duration'])),int(h*.881)),fill=accent)
    return im

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('manifest',type=Path);p.add_argument('output',type=Path);p.add_argument('--font');a=p.parse_args()
    if a.output.exists() or a.output.suffix.lower()!='.mp4':p.error('Choose a new .mp4 output')
    c=validate(json.loads(a.manifest.read_text()));w,h,fps=c['width'],c['height'],c['fps'];a.output.parent.mkdir(parents=True,exist_ok=True)
    proc=subprocess.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',str(a.output)],stdin=subprocess.PIPE)
    try:
        for j,s in enumerate(c['scenes']):
            for i in range(max(1,round(s['duration']*fps))):proc.stdin.write(render_frame(c,s,i/fps,j,a.font).tobytes())
        proc.stdin.close()
        if proc.wait():raise RuntimeError('FFmpeg failed')
    except BaseException:
        proc.kill();proc.wait();a.output.unlink(missing_ok=True);raise
if __name__=='__main__':main()
