"""Break down the dated tables into independent, deterministic rail commands."""
from pathlib import Path
import random,json
from letterpress import arena
HISTORY=arena['snapshots']
path=Path(__file__).resolve().parents[1]/'data/rank_motion.json'
cue=[2.512,3.790,4.748,5.658,6.501,7.312,8.027,8.751,9.295,9.875,10.776,11.315,11.806,12.228,12.668,13.083,13.508,13.907,14.294,14.674,15.047,15.428]
duration=[.555,.675,.674,.595,.561,.489,.472,.372,.389,.412,.377,.349,.302,.301,.287,.282,.26,.258,.263,.252,.245]
assert len(HISTORY)+1==len(cue) and len(cue)==len(duration)+1
out=[]
for i,page in enumerate(HISTORY):
    old=HISTORY[i-1]['rows'] if i else []
    new=page['rows']
    n=len(new)
    rng=random.Random(5203+i)
    # Same model tracks stay on the same carriage; upgrade assigned only after all exact matches.
    pairs={}
    for idx,r in enumerate(new):
        for j,s in enumerate(old):
            if r['model_id'].casefold()==s['model_id'].casefold() and j not in pairs.values():
                pairs[idx]=j
                break
    if i:
        for idx,r in enumerate(new):
            if idx in pairs:continue
            candidates=[j for j,s in enumerate(old) if j not in pairs.values() and r['brand']==s['brand']]
            if candidates and (i==1 or idx>0 or i>=13):
                pairs[idx]=min(candidates,key=lambda j:abs(idx-j))
    if i==1:pairs={j:j for j in range(4)}
    entries=[j for j in range(n) if j not in pairs]
    exits=[j for j in range(len(old)) if j not in pairs.values()]
    shots=[]
    for j in exits:
        shots.append(dict(src=j,dst=None,mode="off",delay=round((len(old)-j-1)%4*.026,3),plane=-1.0))
    delay=0
    for k,row in enumerate(new):
        j=pairs.get(k)
        if k:
            delay+=rng.uniform(.022,.042)
            if delay>min(.159,.34*duration[i]):delay=rng.uniform(.001,.018)
        mode='on' if j is None else 'hold' if j==k else 'chase' if j>k else 'yield'
        if mode=='on':
            delay=entries.index(k)%4*.026
            plane=1.34-entries.index(k)*.09
            if entries.index(k)>2:plane=.757
        elif mode=='chase':
            plane=.617+.14*(j-k)
        elif mode=='yield':
            plane=-.155
        else:
            plane=0.
        if i in (2,3,4,5) and k==0:plane=1.392
        if i==2 and k==2:plane=1.719
        if i in (2,3) and mode=='yield':delay=.031*(k-2 if i==2 else k)
        if i==2 and k==4:delay=.117
        shots.append(dict(src=j,dst=k,mode=mode,delay=round(delay,3),plane=round(plane,3)))
    print(page['date'],' '.join(f'{s["src"]}->{s["dst"]}' for s in shots))
    out.append(dict(start=cue[i],seconds=duration[i],date=page['date'],commands=shots))
# Retain the existing bytes when only the representation of a number or a
# newline differs. Render signatures should change only after a real edit.
content=dict(history=out,aa=cue[-1])
try:
    saved=json.loads(path.read_bytes())
except (FileNotFoundError,ValueError):
    saved=None
if saved != content:
    path.write_bytes((json.dumps(content,ensure_ascii=False,indent=2)+'\n').encode('utf8'))
else:
    print('Unchanged: 21 historical steps and AA handoff.')

