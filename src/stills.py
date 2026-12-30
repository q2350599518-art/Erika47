"""Uncompressed stills from the frame clock."""
from produce import *
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('times',nargs='+',type=float)
    p.add_argument('--w',type=int,default=1920)
    p.add_argument('--samples',type=int,default=6)
    a=p.parse_args()
    d=Forge(a.w,4)
    output=BASE/'renders'/'frames'
    output.mkdir(exist_ok=True,parents=True)
    prev=None
    for s in a.times:
        n=max(0,min(FRAMES-1,round(s*FPS)))
        key=chapter(n/FPS)
        if prev and prev!=key:reset_models(d)
        prev=key
        b=frame(d,n/FPS,shutter(key,n/FPS,a.samples),key)
        f=output/(f'{n:04d}_{key}_{d.w}.png')
        Image.frombytes('RGB',(d.w,d.h),b,'raw','RGB',0,-1).save(f)
        print(f.name)

