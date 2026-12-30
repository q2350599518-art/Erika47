"""Independently check the links between the 2026-12-29 sources and the cut.
Run without -O. Change the documented expectations after intentional recuts.
"""
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
from datetime import date
import csv,hashlib,json,wave,math
from produce import CLOCK,CONFIG,BASE,FRAMES,FPS,dependency,musicpath,stage
import calibre as C,fieldroom as F
def data(k):return json.loads((BASE/'data'/(k+'.json')).read_text('utf-8-sig'))
def table(k):return list(csv.DictReader((BASE/'data'/(k+'.csv')).read_text('utf-8-sig').splitlines()))
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def cut():
    assert FPS==60 and FRAMES==8850 and len(CLOCK)==18
    assert CLOCK[14]['end']-CLOCK[14]['start']==516
    assert [shot['module'] for shot in CLOCK[9:13]]==['motor','fieldroom','calibre','barrier']
    for shot in CLOCK:
        assert callable(stage(shot['module'],shot['fn']))
        assert all((BASE/f).is_file() for f in dependency(shot))
        if 'retime' in shot and isinstance(shot['retime'][0],list):
            k=shot['retime']
            assert k[0][0]==0 and abs(k[-1][0]*FPS-shot['end']+shot['start'])<.001
            assert all(x[0]<y[0] and x[1]<y[1] for x,y in zip(k,k[1:]))
    print('时间轴通过    18 段  8850 帧  147.500 秒  接力 8.600 秒')
def holds():
    from clocks import local
    for n,a,b,min_frames in [(3,4.08,7.023,180),(6,.729,2.100,80),(18,14.066,18.12,240)]:
        shot=CLOCK[n-1]
        frames=[i for i in range(shot['start'],shot['end']) if a<=local(shot,i/FPS,FPS)<=b]
        assert frames==list(range(frames[0],frames[-1]+1)) and len(frames)>=min_frames
        print(f'第 {n:02} 段      第 {frames[0]} 至 {frames[-1]} 帧   {len(frames)} 帧  {len(frames)/FPS:.3f} 秒')
def rankings():
    hist=data('arena')['snapshots']
    arc=data('arena_archive')['selected_dates']
    acts=data('rank_motion')['history']
    assert len(hist)==len(acts)==21 and len(arc)==20
    for i,(page,act) in enumerate(zip(hist,acts)):
        rows=page['rows'];n=8 if i else 4
        assert page['date']==act['date']
        assert [r['rank'] for r in rows]==list(range(1,n+1))
        assert sorted(a['dst'] for a in act['commands'] if a['dst'] is not None)==list(range(n))
        if not i:continue
        raw=arc[page['date'].replace('.','-')]
        assert len(raw)>=n
        for p,q in zip(rows,raw[:n]):
            assert p['rank']==q[0] and p['model_id']==q[1] and abs(p['rating']-q[3])<1e-6,(page['date'],p,q)
            assert p['score']==round(p['rating'])
    print('历史翻牌通过   21 个截面  164 行  Arena 原表共',sum(map(len,arc.values())),'行')
    from collections import Counter
    import motor as M
    e=data('aa')
    meta=data('aa_source/source')
    screen=table('aa_source/top35')
    assert e['retrieved_utc']==meta['retrieved_utc'] and e['source']==meta['url']
    assert e['date']==meta['retrieved_utc'][:10].replace('-','.')=='2026.12.29'
    assert e['source_sha256']==meta['raw_table_sha256']
    assert e['count']==217 and e['scored']==43
    if (BASE/'data'/e['file']).is_file():
        assert sha(BASE/'data'/e['file'])==meta['raw_table_sha256']
    if (BASE/'data/aa_source/initialModels.json').is_file():
        assert sha(BASE/'data/aa_source/initialModels.json')==meta['initial_models_sha256']
    assert len(e['rows'])==len(screen)==e['visible']==35
    assert M.titles(M.FINAL)==(e['label'],e['subtitle'])==('全球大模型能力指数','Artificial Analysis · Intelligence Index')
    top=Decimal(1000)
    for j,(entry,row) in enumerate(zip(e['rows'],screen),1):
        assert all(row[k]==str(entry[k]) for k in row),(j,row,entry)
        score=Decimal(row['raw_index'])
        assert score<top and entry['slot']==entry['rank']==j
        assert int(score.quantize(Decimal(1),rounding=ROUND_HALF_UP))==entry['score']
        assert 'GPT-Ada' not in entry['model'] and entry['model']==row['source_model'].removesuffix(', Default Fallback')
        assert (BASE/'assets'/'logos'/(entry['brand']+'.png')).is_file(),entry['brand']
        top=score
    assert Counter(row['country'] for row in screen)=={'US':20,'CN':12,'FR':3}
    first=next(row for row in e['rows'] if row['country']=='CN')
    assert (first['slot'],first['model'])==(12,'Kimi K3.2 Flash Max')
    print('AA 通过       校对画面 35 行与上屏 CSV。原始响应不随公开包分发。')
def locks():
    from lab.stage import SLOTS
    import passage
    assert passage.TOPLINE=='雄关漫道真如铁，' and passage.BOTTOM=='而今迈步从头越。'
    assert (BASE/'assets/iron_type.npz').is_file() and (BASE/'assets/emblems/twin_dies.npz').is_file()
    china={'minimax','glm','doubao','hunyuan','qwen','kimi','deepseek'}
    usa={'chatgpt','claude','gemini','nova','grok','llama_icon','copilot'}
    assert set(SLOTS)==china|usa
    assert all(SLOTS[k][0]<0 for k in china) and all(SLOTS[k][0]>0 for k in usa)
    assert SLOTS['hunyuan'][-2:]==SLOTS['nova'][-2:]
    assert max(china,key=lambda k:SLOTS[k][0])=='deepseek'
    assert min(usa,key=lambda k:SLOTS[k][0])=='chatgpt'
    print('组装通过      诗句与铁字模具、14 组天际线标志与双锁时间')
def scale():
    t=data('teams');u=t['unit_B300e']
    assert u==10000
    for side,key,n in [(-1,'CN',210),(1,'US',180)]:
        arr=F.sockets(side)
        assert len(arr)==len({row[:2] for row in arr})==n==t['array'][key]['median']/u
        assert len({r[0]for r in arr})==n/15 and len({r[1]for r in arr})==15
    assert (C.CN,C.US)==(973,4500)
    assert math.isclose(C.PART,973/4500) and C.N==5 and math.isclose(C.LAST,608/973)
    assert C.LABEL=='4.63' and math.isclose(sum(C.load(8)[0])*C.PART,1)
    assert math.isclose(sum(C.load(5)[0]),4)
    print('算力通过      210 对 180  单卡 973 对 4500  第五段填充 %.4f%%'%(100*C.LAST))
    s=data('iron');v=s['annual']
    assert [r[0]for r in v]==list(range(1949,2026))
    assert s['tonnes_per_full_casting']==v[0][1]==158000
    for (_,_,us),st in zip(v,s['US_1949_to_1968_short_tons']):
        assert abs(st*s['US_short_ton_conversion']-us)<.51
    assert next(y for y,c,u in v if c>u)==1993
    assert next(y for y,c,u in v if c>100000000)==1996
    p=data('power')
    assert p['unit_per_lamp']==20 and p['variable']=='electricity_generation_twh'
    assert [r[0]for r in p['rows']]==list(range(1985,2026))
    assert next(y for y,c,u in p['rows'] if c>u)==p['first_year_ahead']==2011
    print('年表通过      粗钢 77 年  1993 年交汇  1996 年破亿  总发电量 41 年  2011 年交汇')
def audio():
    from audio_bed import valid,SILENT
    p=musicpath()
    assert valid(p)
    with wave.open(str(p),'rb') as w:
        assert w.getnframes()==FRAMES*735
        if p==SILENT:
            for _ in range(148):
                assert not w.readframes(44100).strip(b'\0')
    print('音轨通过     44.1 kHz  每声道 6504750 个采样点', '静音' if p==SILENT else '本机自备配乐')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    cut();holds();rankings();locks();scale();audio()
