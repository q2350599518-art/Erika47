"""Direct source conform. One uninterrupted, user-supplied music excerpt.
No narration, additional sounds, beat overlays, resampling or loops.
Run only to reconform from the original 44.1 kHz video, not the old film.
"""
from pathlib import Path
import json,hashlib,subprocess as sp,sys,wave,os
import numpy as np
root=Path(__file__).resolve().parents[1]
sr=44100;fps=60
count=8850
out_point=8305647
n=count*(sr//fps)
first=out_point-n
def build(source):
    with source.open('rb') as f:sourcehash=hashlib.file_digest(f,'sha256').hexdigest()
    if sourcehash.lower()!='a0cc1a2f564eccbcac1e029d332c46ec22db36e5cdadfaf5da765fff08a8480b':raise ValueError('Original source mismatch. To use a different licensed track run launcher.py audio FILE')
    raw=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(source),'-vn','-map','0:a:0','-f','f32le','-']),'<f4').reshape(-1,2)
    x=raw[first:out_point].astype('float64')
    assert x.shape==(n,2)
    print('source peak',np.max(abs(x)), 'first,max first,end',x[0],np.max(abs(x[:440])),np.max(abs(x[-440:])),x[-1])
    # one constant trim for AAC headroom and a 66 ms soft opening
    gain_db=-4.3
    original=x.copy()
    gain=10**(gain_db/20)
    x*=gain
    head=2940
    x[:head]*=(.5-.5*np.cos(np.linspace(0,np.pi,head)))[:,None]
    tail=735
    x[-tail:]*=(.5+.5*np.cos(np.linspace(0,np.pi,tail)))[:,None]
    assert np.max(abs(x))<.985
    def pack24(x):return np.round(x*(1<<23)).astype('<i4').view('u1').reshape(-1,4)[:,:3].copy().tobytes()
    bed=root/'local/score.wav'
    bed.parent.mkdir(exist_ok=True)
    if bed.exists():raise FileExistsError('local/score.wav already exists')
    with wave.open(str(bed),'wb') as f:
        f.setnchannels(2);f.setframerate(sr);f.setsampwidth(3);f.writeframes(pack24(x))
    with wave.open(str(bed),'rb') as f:raw=f.readframes(f.getnframes())
    assert len(raw)==n*6
    assert raw[head*6:-tail*6]==pack24(original[head:-tail]*gain)
    meta={'source':'private local media','sha256_source':sourcehash,'sample_rate':sr,'in_sample':first,'out_sample_exclusive':out_point,'in_s':first/sr,'out_s':out_point/sr,'stereo_frames':n,'program_frames':count,'constant_gain_db':gain_db,'head_ramp':head,'tail_ramp':tail,'bed_sha256':hashlib.sha256(bed.read_bytes()).hexdigest(),'peak_dbfs':round(20*np.log10(np.max(abs(x))),4),'additional_tracks':[]}
    print(meta)
    (root/'local/conform.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),'utf-8')
    # Transients are time markers used only by the renderer.
    mono=original.mean(axis=1)[::2]
    rate=sr//2;w=2048;step=110
    wins=np.lib.stride_tricks.sliding_window_view(np.pad(mono,w//2),w)[::step]
    freqs=np.fft.rfftfreq(w,1/rate)
    vals=np.vstack([abs(np.fft.rfft(a*np.hanning(w),axis=-1)).astype('f4') for a in np.array_split(wins,65)])
    def norm(v):return v/max(1e-6,np.quantile(v,.985))
    def band(a,b):return norm(np.linalg.norm(vals[:,(freqs>=a)&(freqs<b)],axis=1))
    def flux(v):return norm(np.maximum(0,np.diff(np.log1p(v*2),axis=0,prepend=v[:1])).sum(1))
    hit=flux(vals)+.45*flux(vals[:,:14])
    sec=np.arange(len(vals))*step/rate
    bass=band(25,130)
    beats=np.stack([np.interp(np.arange(count)/60,sec,x) for x in (bass,band(140,2000),band(2000,10000),hit)],axis=1).astype('f4')
    np.save(root/'local/beat.npy',beats)
    events=[[round(float(sec[i]),4),round(float(hit[i]),3),round(float(bass[i]),3)] for i in range(1,len(hit)) if hit[i]>.33 and hit[i]==max(hit[max(0,i-17):i+18])]
    (root/'local/onsets.json').write_text(json.dumps({'columns':['second','spectral_flux','bass'],'events':events},ensure_ascii=False),'utf8')
    print('accent positions',' '.join(str(a[0]) for a in events if a[1]>1.22)[:950])
if __name__=='__main__':build(Path(sys.argv[1]))
