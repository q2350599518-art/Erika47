"""Decode each stream to the end and count every video and stereo sample."""
import json,sys,subprocess as sp,shutil,hashlib
from pathlib import Path
def verify(p):
    conf=json.loads((Path(__file__).resolve().parents[1]/'timeline.json').read_text('utf-8-sig'))
    frames=conf['frames'];rate=conf['fps'];sr=conf['sample_rate']
    mobile='35MB' in p.name
    flight='战机编队修复' in p.name
    if mobile:
        frames,rate=frames//2,rate//2
        assert 0<p.stat().st_size<35000000,'Mobile file exceeds 35 MB'
    if flight:frames=16*rate
    s=sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(p),'-map','0:v:0','-fps_mode','passthrough',
        '-progress','pipe:1','-nostats','-f','null','-'],text=True)
    n=int([x.split('=')[1] for x in s.splitlines() if x.startswith('frame=')][-1])
    assert n==frames,(n,frames)
    a=sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(p),'-vn','-f','s16le','-ac','2','-ar',str(sr),'-'])
    assert 0<=len(a)//4-(frames*sr)//rate<1024,'Incorrect sample count'
    if shutil.which('ffprobe'):
        data=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))
        v,au=data['streams']
        assert v['codec_name']=='h264' and au['codec_name']=='aac' and au.get('profile')=='LC'
        assert float(v['start_time'])==float(au['start_time'])==0
        assert abs(float(v['duration'])-frames/rate)<.0001
        if mobile or flight or '1080P60' in p.name:
            assert (v['width'],v['height'])==((1280,720) if mobile else (1920,1080))
        assert v['avg_frame_rate']==f'{rate}/1' and v['pix_fmt']=='yuv420p' and v['color_space']=='bt709'
        assert int(au['sample_rate'])==sr and int(au['channels'])==2
        assert abs(float(au['duration'])-frames/rate)<.0001
        pts=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_entries','packet=pts','-of','csv=p=0',str(p)])
        assert v['time_base']==f'1/{rate*1000}' and sorted(map(int,pts.splitlines()))==list(range(0,1000*frames,1000))
    print(f'解码检查通过  {n} 帧  {n/rate:.4f} 秒  每声道 {len(a)//4} 个采样点  {p.name}')
    if sys.version_info>=(3,11):
        with p.open('rb') as stream:print('SHA256',hashlib.file_digest(stream,'sha256').hexdigest())
if __name__=='__main__':
    for src in sys.argv[1:]:verify(Path(src))



