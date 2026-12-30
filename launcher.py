"""Portable, resumable driver. Renders are isolated from the released movies."""
from pathlib import Path
import os,sys,shutil,json,subprocess as sp
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
LOCAL=ROOT/'cache'
OUT=ROOT/'renders'
TOOL=LOCAL/'bin'
DEPS=LOCAL/'lib'
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
search=[str(DEPS),str(ROOT/'src')]
bins=[str(TOOL)]
if env.get('PYTHONPATH'):search.append(env['PYTHONPATH'])
env['PYTHONPATH']=os.pathsep.join(search)
env['PATH']=os.pathsep.join([*bins,env.get('PATH','')])
env['CHASE_TEMP']=str(LOCAL/'reels')
def launch(*args):
    sp.run([sys.executable,'-u','-B',*map(str,args)],cwd=ROOT,env=env,check=True)
def module(name,*args):launch(ROOT/'src'/(name+'.py'),*args)
def available(code):
    return sp.run([sys.executable,'-c',code],cwd=ROOT,env=env,stdout=sp.DEVNULL,stderr=sp.DEVNULL).returncode==0
def setup(mode):
    OUT.mkdir(exist_ok=True)
    if not available('from PIL import Image,ImageFont; import numpy,moderngl,glcontext'):
        raise SystemExit('Missing renderer dependencies. Run python -m pip install -r requirements.txt')
    if mode in ('hd','all','preview','render','check','inspect','flight','mobile','audio','source') and not shutil.which('ffmpeg',path=env['PATH']):
        raise SystemExit('Install FFmpeg with libx264 and put ffmpeg on PATH. See README.md.')
    if mode in ('marks','typeplates') and not available('import resvg_py, fontTools, shapely; assert hasattr(shapely,"constrained_delaunay_triangles")'):
        raise SystemExit('Run python -m pip install -r requirements-tools.txt')
def mov(mode):
    return OUT / {
        'hd':'《追赶》制作公开版_1080P60.mp4',
        'preview':'《追赶》制作公开版_内部预演.mp4',
        'mobile':'《追赶》制作公开版_35MB预览.mp4',
        'flight':'《追赶》战机编队修复预览.mp4',
    }[mode]
def encode(mode,extra):
    w={'hd':1920,'preview':1280}[mode]
    out=OUT/f'节选_{w}x{w*9//16}.mp4' if '--only' in extra else mov(mode)
    module('produce','--w',w,'--samples',2 if w<1920 else 6,'--dest',out,*extra)
    if not {'--only','--dest','--skip-mux'}.intersection(extra):module('verify',out)
def main():
    extra=sys.argv[1:]
    mode=extra.pop(0).lower() if extra else 'hd'
    if mode=='doctor':
        module('doctor')
        return
    if mode=='integrity':
        import hashlib
        names=(ROOT/'SHA256SUMS.txt').read_text('utf-8-sig').splitlines()
        changed=[]
        for row in names:
            value,rel=row.split('  ',1)
            item=(ROOT/rel).resolve()
            if not item.is_relative_to(ROOT) or not item.is_file():
                changed.append(rel)
                continue
            with item.open('rb') as f:
                if hashlib.file_digest(f,'sha256').hexdigest()!=value:changed.append(rel)
        print(len(names),'files checked,',len(changed),'changed or missing')
        if changed:
            print(*changed,sep='\n')
            raise SystemExit(1)
        return
    if mode in ('-h','--help','help'):
        print('Rerender.cmd [all | hd | mobile | flight | panorama | preview | frames | marks | cast | check | inspect | shots | ranks | audit | integrity | source | audio | typeplates | demo | test | doctor]')
        print('Rerender.cmd hd --only 09')
        print('Rerender.cmd frames 122.10 123.22 126.23 128.25 --w 1920')
        print('Rerender.cmd render --w 1920 --only 05 06 --dest renders/cut.mp4')
        return
    if mode=='shots':
        c=json.loads((ROOT/'timeline.json').read_text('utf-8-sig'))
        for x in c['shots']:
            print(x['id'],f"{x['start']:4d}..{x['end']-1:4d}",'%8.3fs'%(x['start']/c['fps']),x['module']+'.'+x['fn'],x['title'])
        return
    setup(mode)
    if mode=='demo':
        module('stills','122.1','128.25','144.6','--w','1920','--samples','2',*extra)
    elif mode=='audio':module('audio_bed',*extra)
    elif mode=='test':launch(ROOT/'tests/smoke.py',*extra)
    elif mode=='typeplates':launch(ROOT/'tools/typeplates.py')
    elif mode=='all':
        if extra:raise SystemExit('Use hd, preview or render for extra options.')
        encode('hd',[])
    elif mode in ('hd','preview'):encode(mode,extra)
    elif mode in ('flight','mobile','panorama'):
        if mode!='panorama' and not mov('hd').exists():encode('hd',[])
        module('deliverables',mode,OUT)
        if mode!='panorama':module('verify',mov(mode))
    elif mode=='check':
        found=[Path(k) for k in extra] or [mov(k) for k in ('hd','mobile','flight','preview') if mov(k).is_file()]
        if not found:raise SystemExit('No renders in the project folder.')
        module('verify',*found)
    elif mode=='inspect':
        try:module('film_check',*(extra or [mov('hd')]))
        except sp.CalledProcessError as e:
            if e.returncode!=2:raise
            print('请查看上方报告列出的帧区间。')
            raise SystemExit(2)
    elif mode=='frames':module('stills',*(extra or ['144.60']))
    elif mode=='ranks':module('moves')
    elif mode=='audit':
        if (ROOT/'data/aa_source/initialModels.json').is_file() and (ROOT/'data/aa_source/table.html.txt').is_file():
            launch(ROOT/'data/aa_source/extract.py')
        module('audit')
        module('sky_verify')
    elif mode=='cast':module('ink')
    elif mode=='source':
        if not extra:raise SystemExit('Select your authorized source or use audio FILE')
        module('programme',*extra)
    elif mode=='marks':
        if not (ROOT/'assets/brand/svg/huawei.svg').exists():raise SystemExit('No authorized SVG set. Use typeplates for the public edition.')
        launch(ROOT/'assets/brand/render_marks.py')
        module('lab/cut_dies')
        module('lab/mech_forge')
        module('lab/twin_dies')
        module('cast_iron')
        launch(ROOT/'data/aa_source/marks.py')
        for item in (ROOT/'data/aa_source/marks').glob('aa_*.png'):
            shutil.copyfile(item, ROOT/'assets/logos'/item.name)
    elif mode=='render':module('produce',*extra)
    else:raise SystemExit('Unknown mode. Use Rerender.cmd help')
if __name__=='__main__':main()
