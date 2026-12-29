#!/usr/bin/env python3
"""Make ASS events from user-supplied word timestamps."""
import argparse,json,math
from pathlib import Path

def stamp(t):
    n=round(t*100);h,n=divmod(n,360000);m,n=divmod(n,6000);s,c=divmod(n,100);return f'{h}:{m:02}:{s:02}.{c:02}'

def safe(s):
    # ASS control syntax must not be accepted in transcript words.
    return s.replace('\\','／').replace('{','｛').replace('}','｝').replace('\r',' ').replace('\n',' ')

def build(words,width=1080,height=1920,font='DejaVu Sans',margin=None,group=4):
    if not isinstance(words,list) or not words:raise ValueError('Expected nonempty list of words')
    if not 1<=group<=12 or not 128<=width<=7680 or not 128<=height<=7680:raise ValueError('Invalid layout')
    if not font.strip() or any(ch in font for ch in ',\n\r{}\\'):raise ValueError('Invalid font name')
    margin=round(height*.18) if margin is None else margin
    if not 0<=margin<height:raise ValueError('Invalid margin')
    last=0
    for w in words:
        if not isinstance(w,dict) or not isinstance(w.get('word'),str) or not w['word'].strip():raise ValueError('Invalid word')
        s,e=w.get('start'),w.get('end')
        if not all(isinstance(x,(float,int)) and math.isfinite(x) for x in (s,e)) or s<last-1e-8 or e<=s or round(e*100)<=round(s*100):raise ValueError('Timestamps must be ordered, non-overlapping, at least one centisecond')
        last=e
    size=round(width*.062);side=round(width*.07)
    header=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,{font},{size},&H00FFFFFF,&H0000DFFF,&H00121212,&H80000000,-1,0,0,0,100,100,0,0,1,3,1,2,{side},{side},{margin},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events=[]
    for i in range(0,len(words),group):
        batch=words[i:i+group]
        for j,w in enumerate(batch):
            txt=' '.join((r'{\c&H0000DFFF&}'+safe(v['word'])+r'{\c&H00FFFFFF&}') if k==j else safe(v['word']) for k,v in enumerate(batch))
            events.append(f"Dialogue: 0,{stamp(w['start'])},{stamp(w['end'])},Default,,0,0,0,,{txt}")
    return header+'\n'.join(events)+'\n'

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',type=Path);p.add_argument('output',type=Path);p.add_argument('--width',type=int,default=1080);p.add_argument('--height',type=int,default=1920);p.add_argument('--font',default='DejaVu Sans');p.add_argument('--margin',type=int);p.add_argument('--words-per-line',type=int,default=4);a=p.parse_args()
    s=build(json.loads(a.input.read_text()),a.width,a.height,a.font,a.margin,a.words_per_line)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with a.output.open('x',encoding='utf-8') as f:f.write(s)
if __name__=='__main__':main()
