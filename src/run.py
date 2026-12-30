from forge import *
from importlib import import_module
import argparse,subprocess as sp
import os,json
work=Path(os.environ['CHASE_TEMP']).resolve().parent if os.environ.get('CHASE_TEMP') else BASE/'cache'
work.mkdir(exist_ok=True,parents=True)
ff='ffmpeg'
from clocks import local
from bisect import bisect_right
from functools import lru_cache
CONFIG=json.loads((BASE/'timeline.json').read_text('utf-8-sig'))
FPS=CONFIG['fps']; FRAMES=CONFIG['frames']; CLOCK=CONFIG['shots']
timeline=[(q['start'],q['module']) for q in CLOCK]
starts=[q[0] for q in timeline]
assert starts[0]==0 and all(a['end']==b['start'] for a,b in zip(CLOCK,CLOCK[1:])) and CLOCK[-1]['end']==FRAMES
def chapter(t):return timeline[max(0,bisect_right(starts,round(t*FPS))-1)][1]
from audio_bed import bed as musicpath
boundaries=sorted(set(round(c,8) for c in CONFIG['cuts']))
@lru_cache(None)
def stage(key,fn):return getattr(import_module(key),fn)
def frame(d,t,samp=1,module=None):
    # Evaluate the scene in continuous seconds. Never blend across edits.
    k=max(1,int(samp)); key=module or chapter(t)
    shot=CLOCK[max(0,bisect_right(starts,round(t*FPS))-1)]
    scene=stage(key,shot['fn'])
    j=bisect_right(boundaries,t+1.e-7)
    beg=boundaries[j-1]+.00000002 if j else 0.
    end=boundaries[j]-.00000002 if j<len(boundaries) else FRAMES/FPS
    dt=CONFIG['exposure']['degrees']/(360*FPS*k)
    for i in range(k):
        tt=min(end,max(beg,t+(i+.5-k*.5)*dt)) if k>1 else t
        d.begin(tt)
        raw=local(shot,tt,FPS)
        snap=round(raw*FPS)/FPS
        d.t=snap if abs(snap-raw)<1.e-9 else raw
        scene(d,d.t)
        d.render();d.accum(i,k)
    return d.read(k,round(t*FPS),CONFIG['exposure']['grain'])
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--module');ap.add_argument('--still',type=float,nargs='+');ap.add_argument('--w',type=int,default=960);ap.add_argument('--tag',default='render');ap.add_argument('--start',type=float,default=0);ap.add_argument('--end',type=float,default=FRAMES/FPS)
    ap.add_argument('--samples',type=int,default=1);ap.add_argument('--msaa',type=int,default=4);ap.add_argument('--crf',type=float,default=17)
    opt=ap.parse_args();d=Forge(opt.w,opt.msaa)
    t0=time.time()
    if opt.still:
        for t in opt.still:
            a=frame(d,t,opt.samples,opt.module)
            file=work/(opt.tag+'_%06d.png'%round(t*1000))
            Image.frombytes('RGB',(d.w,d.h),a,'raw','RGB',0,-1).save(file)
            print(file.name,round(time.time()-t0,2))
        return
    path=work/(opt.tag+'.mp4')
    writer=sp.Popen([ff,'-y','-v','error','-f','rawvideo','-s',f'{d.w}x{d.h}','-r','60','-pix_fmt','rgb24','-i','-','-ss',str(opt.start),'-i',str(musicpath()),'-t',str(opt.end-opt.start),'-vf','vflip,scale=out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-preset','veryfast','-crf',str(opt.crf),'-threads','8','-c:a','aac','-b:a','256k',str(path)],stdin=sp.PIPE)
    try:
        for n in range(round(opt.start*60),round(opt.end*60)):
            writer.stdin.write(frame(d,n/60,opt.samples,opt.module))
            if n%60==0:print(n,round(time.time()-t0,2))
    finally:
        writer.stdin.close()
        if writer.wait():raise RuntimeError('Encode error')
if __name__=='__main__':main()
