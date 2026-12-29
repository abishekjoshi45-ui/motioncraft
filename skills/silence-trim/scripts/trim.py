#!/usr/bin/env python3
"""RMS silence trimming of PCM16 WAV with explicit sample mapping."""
import argparse,json,math,sys,wave
from array import array
from pathlib import Path

def plan(samples,rate,channels,threshold_db=-40,min_silence=.45,keep_edge=.12,window=.02):
    if rate<=0 or channels<=0 or not math.isfinite(threshold_db) or not -120<=threshold_db<=0 or not math.isfinite(min_silence) or not math.isfinite(keep_edge) or min_silence<=0 or keep_edge<0 or not 0<window<=min_silence or len(samples)%channels:raise ValueError('Invalid trim settings')
    n=len(samples)//channels;hop=max(1,round(rate*window));minimum=round(rate*min_silence);edge=round(rate*keep_edge);threshold=32768*10**(threshold_db/20);quiet=[];start=None
    for a in range(0,n,hop):
        b=min(n,a+hop);seg=samples[a*channels:b*channels];rms=math.sqrt(sum(v*v for v in seg)/len(seg));is_quiet=rms<=threshold
        if is_quiet and start is None:start=a
        if not is_quiet and start is not None:quiet.append((start,a));start=None
    if start is not None:quiet.append((start,n))
    if not n:return []
    if quiet==[(0,n)]:return [(0,n)]
    removed=[]
    for a,b in quiet:
        if b-a>=minimum and b-a>2*edge:removed.append((a+edge,b-edge))
    kept=[];cursor=0
    for a,b in removed:
        if a>cursor:kept.append((cursor,a))
        cursor=b
    if cursor<n:kept.append((cursor,n))
    return kept

def mapping(kept,rate):
    out=[];dst=0
    for a,b in kept:
        out.append({'source_start_sample':a,'source_end_sample':b,'output_start_sample':dst,'output_end_sample':dst+b-a});dst+=b-a
    return {'sample_rate':rate,'output_samples':dst,'retained':out}

def map_sample(sample,data):
    for r in data['retained']:
        if r['source_start_sample']<=sample<r['source_end_sample']:return r['output_start_sample']+sample-r['source_start_sample']
    return None

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',type=Path);p.add_argument('output',type=Path);p.add_argument('map',type=Path);p.add_argument('--threshold-db',type=float,default=-40);p.add_argument('--min-silence',type=float,default=.45);p.add_argument('--keep-edge',type=float,default=.12);a=p.parse_args()
    if len({x.resolve() for x in (a.input,a.output,a.map)})!=3 or a.output.exists() or a.map.exists():p.error('Choose distinct new output paths')
    with wave.open(str(a.input),'rb') as w:
        if w.getsampwidth()!=2 or w.getcomptype()!='NONE':p.error('Use PCM16 WAV')
        rate,channels=w.getframerate(),w.getnchannels();raw=w.readframes(w.getnframes())
    samples=array('h');samples.frombytes(raw)
    if sys.byteorder!='little':samples.byteswap()
    kept=plan(samples,rate,channels,a.threshold_db,a.min_silence,a.keep_edge);data=mapping(kept,rate)
    for path in (a.output,a.map):path.parent.mkdir(parents=True,exist_ok=True)
    with a.output.open('xb') as f:
        with wave.open(f,'wb') as w:
            w.setparams((channels,2,rate,0,'NONE','not compressed'));w.writeframes(b''.join(raw[x*channels*2:y*channels*2] for x,y in kept))
    with a.map.open('x') as f:json.dump(data,f,indent=2)
    print(f'Kept {data["output_samples"]/rate:.3f} seconds')
if __name__=='__main__':main()
