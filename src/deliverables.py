"""User deliverables. The render clock is central. No external media is read."""
import subprocess as sp, sys, os, tempfile, hashlib, wave
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'renders'
from audio_bed import bed
BED=bed()
HD='《追赶》制作公开版_1080P60.mp4'
SMALL='《追赶》制作公开版_35MB预览.mp4'
PASS='《追赶》战机编队修复预览.mp4'
PRINT='《追赶》最终阵容全景.png'
FF='ffmpeg'
COL=['-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
AUD=['-c:a','aac','-profile:a','aac_low','-ar','44100','-ac','2']
MP=['-tag:v','avc1','-movie_timescale','44100','-use_editlist','1','-avoid_negative_ts','disabled','-movflags','+faststart']
def check():
    with wave.open(str(BED)) as w:assert w.getframerate()==44100 and w.getnframes()==6504750 and w.getnchannels()==2

def execute(args,cwd):
    sp.run([FF,'-y','-hide_banner','-nostdin','-v','error','-xerror',*args],cwd=cwd,check=True)
def cache():
    p=Path(os.environ.get('CHASE_TEMP',ROOT/'cache'/'reels')).resolve().parent/'publish'
    p.mkdir(parents=True,exist_ok=True)
    return p
def mobile(src,dest,bitrate=1750):
    check()
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=cache()) as d:
        clip=Path(d)/'small.mp4'
        while True:
            for i in (1,2):
                print('720P30',bitrate,'kbit/s',i,'/2',flush=True)
                args=['-threads:v','6','-i',src]
                if i==2:args+=['-i',BED]
                args+=['-map','0:v:0']
                if i==2:args+=['-map','1:a:0']
                args+=['-vf','fps=30:round=up:start_time=0,scale=1280:720:flags=lanczos+accurate_rnd+full_chroma_int,setsar=1,format=yuv420p',
                       '-fps_mode:v','cfr',*COL,'-c:v','libx264','-profile:v','high','-level:v','3.1','-preset','slow','-b:v',str(bitrate)+'k',
                       '-threads:v','16','-maxrate:v','3750k','-bufsize:v','5500k','-g','60','-keyint_min','12','-refs','4','-bf','3',
                       '-x264-params','aq-mode=3:aq-strength=0.80:qcomp=0.70:rc-lookahead=75:deblock=-1,-1:chroma-qp-offset=-1:force-cfr=1',
                       '-pass',str(i),'-passlogfile','mobile']
                if i==1:args+=['-an','-f','null','-']
                else:args+=[*AUD,'-b:a','112k','-video_track_timescale','30000','-map_metadata','-1','-map_chapters','-1',
                           '-metadata','title=追赶 · 最终精修版',*MP,clip]
                execute(args,d)
            n=clip.stat().st_size
            if 0<n<35000000:break
            if bitrate<1200:raise RuntimeError(n)
            bitrate=int(bitrate*34400000/n)-15
        clip.replace(dest)
    print(dest,dest.stat().st_size)

def review(src,dest):
    """First 240 frames at normal speed. The 180 frames from 96..99 s
    follow in order, 4 video samples per image, without optical flow.
    The 16 seconds of music continue at their original tempo throughout.
    """
    check()
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=cache()) as d:
        path=Path(d)
        v=('[0:v]trim=start_frame=0:end_frame=240,setpts=PTS-STARTPTS,split=2[full][again];'
           '[again]trim=start_frame=60:end_frame=240,settb=1/60,setpts=4*(PTS-STARTPTS),'
           'tpad=stop_mode=clone:stop=6,fps=fps=60:start_time=0:round=near,trim=end_frame=720,setpts=PTS-STARTPTS[slow];'
           '[full][slow]concat=n=2:v=1:a=0,format=yuv420p[v];'
           '[1:a]atrim=start_sample=4189500:end_sample=4895100,asetpts=PTS-STARTPTS[a]')
        out=path/'compare.mp4'
        execute(['-threads:v','6','-ss','95','-i',src,'-i',BED,'-filter_complex',v,
                 '-map','[v]','-map','[a]','-map_metadata','-1','-map_chapters','-1','-metadata','title=追赶 · 战机编队修复预览',
                 '-c:v','libx264','-preset','slow','-profile:v','high','-level:v','4.2','-threads:v','10','-crf','18',
                 '-force_key_frames','4.000','-r','60','-g','120','-fps_mode:v','cfr',*COL,*AUD,'-b:a','256k','-video_track_timescale','60000',*MP,out],d)
        out.replace(dest)
    print(dest,dest.stat().st_size)
def panorama(dest):
    from produce import Forge,frame,shutter,Image
    dest.parent.mkdir(exist_ok=True,parents=True)
    dev=Forge(1920,4);n=8676
    b=frame(dev,n/60,shutter('coda',n/60,6))
    Image.frombytes('RGB',(dev.w,dev.h),b,'raw','RGB',0,-1).save(dest)
    print(dest,dest.stat().st_size)
if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'all'
    dest=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else OUT
    if mode in ('panorama','all'):panorama(dest/PRINT)
    if mode in ('flight','all'):review(dest/HD,dest/PASS)
    if mode in ('mobile','all'):mobile(dest/HD,dest/SMALL)
