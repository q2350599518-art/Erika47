"""Native 60 Hz rendering. Only signed and successfully encoded reels are reusable.
Use --only for selected sections, or no section selector for the complete master.
"""
from run import *
import hashlib,os,ast,shutil,re,wave
cache=Path(os.environ.get("CHASE_TEMP",str(work/"reels")))
from functools import lru_cache
SRC=BASE/'src'
def framesets():return [(c,c['start'],c['end']) for c in CLOCK]
def shutter(key,t,n):
    if n==1:return 1
    ex=CONFIG['exposure']
    if any(a<=t<b for a,b in ex['slow']):return max(2,n-2)
    if any(a<=t<b for a,b in ex['extra']):return n+2
    return n
@lru_cache(None)
def sources(stem):
    target=SRC/(stem.replace('.','/')+'.py')
    if not target.is_file():return set()
    pkg=stem.split('.')[:-1];mods=set()
    for obj in ast.walk(ast.parse(target.read_text('utf-8-sig'))):
        if isinstance(obj,ast.Import):mods.update(k.name for k in obj.names)
        elif isinstance(obj,ast.ImportFrom):
            prefix='.'.join(pkg[:len(pkg)+1-obj.level]) if obj.level else ''
            prefix=(prefix+'.') if prefix else ''
            if obj.module:
                mods.add(prefix+obj.module)
                mods.update(prefix+obj.module+'.'+k.name for k in obj.names if k.name!='*')
            else:mods.update(prefix+k.name for k in obj.names)
    return {m for m in mods if (SRC/(m.replace('.','/')+'.py')).is_file()}
@lru_cache(None)
def filesig(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def dependency(shot):
    name=shot['module'];deps=set();todo={'produce','run','forge','letterpress','pigment',name}
    patterns=['data/palette.json','assets/beat.npy','assets/fonts/*.ttf','assets/logos/*.png','assets/*.png']
    if name in ('motor','compute','fieldroom'):patterns+=['data/arena.json','data/aa.json','data/rank_motion.json','data/teams.json']
    if name in ('barrier','calibre','ironage'):patterns+=['data/control.json','data/chips.json']
    if name in ('ironage','powerline','relight'):patterns+=['data/iron.json','data/power.json']
    if name in ('skyward','hands','powerline'):patterns+=['data/skyward.json']
    if name in ('coda','relight'):patterns+=['assets/pressings.npz','assets/emblems/*']
    while todo:
        x=todo.pop()
        if x in deps:continue
        deps.add(x);linked=sources(x)-deps
        todo.update(linked)
    paths={SRC/(m.replace('.','/')+'.py') for m in deps}
    for pat in patterns+shot.get('assets',[]):
        paths.update(f for f in BASE.glob(pat) if f.is_file())
    return {p.relative_to(BASE).as_posix():filesig(p) for p in sorted(paths)}
def signature(shot,w,samples,msaa,preset,crf):
    a=shot['start']/FPS;b=shot['end']/FPS
    ex={k:([x for x in v if x[1]>=a and x[0]<=b] if isinstance(v,list) else v) for k,v in CONFIG['exposure'].items()}
    cuts=[t for t in CONFIG['cuts'] if a-.1<t<b+.1]
    m=[dependency(shot),shot,w,samples,msaa,preset,crf,ex,cuts,FPS ]
    return hashlib.sha256(json.dumps(m,sort_keys=True).encode()).hexdigest()[:16]
def stagefile(shot,w,samples,msaa,preset,crf):
    sign=signature(shot,w,samples,msaa,preset,crf)
    return cache/f"{shot['id']}_{w}_{sign}.mp4"
def encoder(tmp,w,h,preset,crf):
    return sp.Popen([ff,'-y','-nostdin','-loglevel','error','-f','rawvideo','-video_size',f'{w}x{h}',
        '-framerate',str(FPS),'-pixel_format','rgb24','-i','pipe:0','-an',
        '-vf','vflip,scale=out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int+full_chroma_inp,format=yuv420p',
        '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv',
        '-c:v','libx264','-profile:v','high','-level:v','5.2' if w>1920 else '4.2','-g','120',
        '-keyint_min','15','-bf','3','-preset',preset,'-crf',str(crf),'-threads','12','-video_track_timescale','60000',str(tmp)],stdin=sp.PIPE)
def reset_models(d):
    # Baked props belong to one stage. A short edit must equal the same part of a long render.
    for vao,n,buf in d.objs.values():vao.release();buf.release()
    d.objs.clear();d.models.clear()
    for tex in d.images.values():tex.release()
    d.images.clear()
def assemble(pieces,dest,w,track):
    if not track.is_file():raise FileNotFoundError(track)
    print('Audio:', 'silent' if track.parent.name=='sound' else 'private local track')
    fil=cache/f'concat_{w}.txt'
    fil.write_text(''.join("file '"+f.name+"'\nduration %.12f\n"%((b-a)/FPS) for f,a,b in pieces),encoding='utf8')
    sr=CONFIG['sample_rate'];step=sr//FPS
    spans=[]
    for f,a,b in pieces:
        if spans and spans[-1][1]==a:spans[-1][1]=b
        else:spans.append([a,b])
    audio=[]
    if len(spans)==1:
        a,b=spans[0]
        audio=['-map','0:v:0','-map','1:a:0','-af',f'atrim=start_sample={a*step}:end_sample={b*step},asetpts=PTS-STARTPTS']
    else:
        split='[1:a]asplit=%d'%len(spans)+''.join(f'[t{i}]' for i in range(len(spans)))
        edits=[f'[t{i}]atrim=start_sample={a*step}:end_sample={b*step},asetpts=PTS-STARTPTS[p{i}]' for i,(a,b) in enumerate(spans)]
        out=''.join(f'[p{i}]' for i in range(len(spans)))+f'concat=n={len(spans)}:v=0:a=1[s]'
        audio=['-filter_complex',';'.join([split,*edits,out]),'-map','0:v:0','-map','[s]']
    dest.parent.mkdir(parents=True,exist_ok=True);tmp=dest.with_suffix('.assembling.mp4')
    sp.run([ff,'-y','-v','error','-f','concat','-safe','0','-i',str(fil),'-i',str(track),*audio,
        '-c:v','copy','-c:a','aac','-b:a','320k','-ar',str(sr),'-ac','2','-metadata','title=追赶 · 制作公开版',
        '-metadata:s:a:0','language=zxx','-video_track_timescale','60000','-movie_timescale',str(sr),
        '-use_editlist','1','-avoid_negative_ts','disabled','-movflags','+faststart',str(tmp)],check=True)
    tmp.replace(dest)
def projection(w,samples,msaa,preset,crf,only=None,redo=False,dest=None,skip=False):
    cache.mkdir(exist_ok=True,parents=True)
    d=None;prev=None;pieces=[];t0=time.monotonic()
    for shot,start,end in framesets():
        key=shot['module'];name=shot['id']
        if only and key not in only and name not in only:continue
        file=stagefile(shot,w,samples,msaa,preset,crf)
        pieces.append((file,start,end))
        if not redo and file.exists() and file.stat().st_size>1200:
            print('reuse',file.name);continue
        if d is None:
            d=Forge(w,msaa)
            print('GPU',d.ctx.info['GL_RENDERER'],d.w,d.h,'MSAA',msaa,'shutter',samples,flush=True)
        if prev!=key and prev:reset_models(d)
        prev=key;t1=time.monotonic()
        print('RENDER',file.name,start,end,shot['title'],flush=True)
        tmp=file.with_suffix('.partial.mp4')
        writer=encoder(tmp,w,d.h,preset,crf)
        try:
            for n in range(start,end):
                t=n/FPS
                data=frame(d,t,shutter(key,t,samples),key)
                writer.stdin.write(data)
                if (n-start)%90==89:print('   ',n+1,'/',end,round(time.monotonic()-t0,2),'s',flush=True)
        finally:
            writer.stdin.close();ec=writer.wait()
        if ec:raise RuntimeError(ec)
        tmp.replace(file)
        print('done',name,round(time.monotonic()-t1,2),'sec',round(file.stat().st_size/1e6,2),'MB',flush=True)
    if not pieces:raise ValueError('No matching shots')
    if skip:return pieces
    tag={1920:'1080P60',3840:'4K60'}.get(w,f'{w}px60')
    if dest is None:dest=BASE/('《追赶》制作公开版_'+tag+'.mp4') if not only else cache/('_'.join(only)+'_'+tag+'.mp4')
    assemble(pieces,Path(dest),w,musicpath())
    print('OUTPUT',dest,'elapsed',round(time.monotonic()-t0,2),'seconds',flush=True)
    return pieces
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--w',type=int,choices=[640,768,960,1280,1920,3840],default=1920)
    ap.add_argument('--samples',type=int,default=None)
    ap.add_argument('--msaa',type=int,default=4)
    ap.add_argument('--preset',default=None)
    ap.add_argument('--crf',type=float,default=None)
    ap.add_argument('--only',nargs='+')
    ap.add_argument('--redo',action='store_true')
    ap.add_argument('--dest',type=Path)
    ap.add_argument('--skip-mux',action='store_true')
    opt=ap.parse_args();draft=opt.w<1920
    projection(opt.w,opt.samples or (1 if draft else 6),opt.msaa,opt.preset or ('veryfast' if draft else 'medium'),
       opt.crf if opt.crf is not None else (16 if draft else (14 if opt.w==1920 else 15)),opt.only,opt.redo,opt.dest,opt.skip_mux)
