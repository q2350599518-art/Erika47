"""Reconstruct the 35 on-screen entries and verify the public AA source table.
Offline by default. The supplied snapshot excludes code, headers and browser state.
"""
from __future__ import annotations
import argparse, csv, datetime as dt, hashlib, html, json, re, sys
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
from urllib.parse import urljoin
ROOT=Path(__file__).resolve().parent
SITE='https://artificialanalysis.ai'
URL=SITE+'/leaderboards/models'
TREND=SITE+'/trends'
SUBQ='https://subq.ai/subq-savant-1-5'
BRANDS={
    'Anthropic':'claude','OpenAI':'chatgpt','Google':'gemini','Meta':'llama_icon',
    'Kimi':'kimi','MiniMax':'minimax','InclusionAI':'aa_inclusionai',
    'DeepSeek':'deepseek','Alibaba':'qwen','Subquadratic':'aa_subquadratic',
    'Z.ai':'glm','Mistral':'mistral','StepFun':'stepfun','Amazon':'aa_amazon',
    'SpaceXAI':'grok','Tencent':'hunyuan','Baidu':'aa_baidu',
    'Thinking Machines':'aa_thinkingmachines','Xiaomi':'aa_xiaomi'
}
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def dump(data):
    return json.dumps(data,ensure_ascii=False,indent=2)+'\n'
def record(path,url):
    ts=dt.datetime.fromtimestamp(path.stat().st_mtime,dt.timezone.utc)
    return dict(url=url,retrieved_utc=ts.isoformat(timespec='seconds').replace('+00:00','Z'),
                response_sha256=digest(path))
def data_stream(body):
    # Parse Next.js text chunks as data, without running any page code.
    parts=re.findall(r'<script[^>]*>self\.__next_f\.push\((\[1,.*?\])\)</script>',body,re.S)
    return ''.join(json.loads(p)[1] for p in parts)
def unpack(raw,out):
    raw=Path(raw)
    out.mkdir(parents=True,exist_ok=True)
    board=raw/'leaderboard.html'
    source=record(board,URL)
    body=board.read_bytes().decode('utf8')
    table=re.search(r'<table\b.*?</table>',body,re.S)[0]
    assert 'Artificial Analysis Intelligence Index' in table
    assert '<script' not in table and len(re.findall(r'<table\b',body))==1
    before=body[:body.index('<table')]
    assert '>Current<' in before
    text=data_stream(body).split('"initialModels":',1)[1]
    models,end=json.JSONDecoder().raw_decode(text)
    (out/'table.html.txt').write_bytes(table.encode('utf8'))
    (out/'initialModels.json').write_bytes(text[:end].encode('utf8'))
    source.update(raw_table_sha256=digest(out/'table.html.txt'),
                  initial_models_sha256=digest(out/'initialModels.json'),
                  scope='Status: Current. Weights, Size, Price, Reasoning: All. Default, collapsed rows.',
                  metric='Artificial Analysis Intelligence Index')
    pages=[('trends',TREND)]+[(slug,SITE+'/models/'+slug) for slug in
        ('subq-savant-1-5','step-5','tencent-hy4','ernie-5-5-flash','mimo-v2-6-pro')]
    creators={}
    geo=[]
    for slug,url in pages:
        file=raw/(slug+'.html')
        data=data_stream(file.read_text(encoding='utf8'))
        meta=record(file,url)
        fields=[]
        for obj in re.findall(r'"creator":(\{[^{}]*"country":[^{}]+\})',data):
            creator=json.loads(obj)
            name=creator['name']
            if name in BRANDS and name not in creators:
                creators[name]=creator
                fields.append(creator)
            if slug!='trends':
                break
        if fields:geo.append(dict(**meta,creator_fields=fields))
    assert set(creators)==set(BRANDS)
    assert creators['Subquadratic']['country'] is None
    geo.append(dict(url=SUBQ,retrieved_utc='2026-12-29T03:27:06Z',name='Subquadratic',
                    evidence='Subquadratic is a US-based AI research company',country='us'))
    (out/'countries.json').write_bytes(dump(geo).encode('utf8'))
    source['country_fields_sha256']=digest(out/'countries.json')
    (out/'source.json').write_bytes(dump(source).encode('utf8'))
def plain(raw):
    return ' '.join(html.unescape(re.sub(r'<[^>]*>','',raw)).split())
def generate(root):
    meta=json.loads((root/'source.json').read_bytes())
    assert meta['url']==URL
    for key,f in [('raw_table_sha256','table.html.txt'),('initial_models_sha256','initialModels.json'),
                  ('country_fields_sha256','countries.json')]:
        assert meta[key]==digest(root/f),f+' checksum mismatch'
    table=(root/'table.html.txt').read_text(encoding='utf8')
    data=json.loads((root/'initialModels.json').read_bytes(),parse_float=Decimal)
    geo=json.loads((root/'countries.json').read_bytes())
    countries={}
    for page in geo:
        for m in page.get('creator_fields',[]):
            if m['country']:
                countries[m['name']]=(m['country'].upper(),page['url'])
        if page['url']==SUBQ:
            countries[page['name']]=(page['country'].upper(),page['url'])
    mapping={}
    for m in data:
        mapping.setdefault(m['release']['slug'],[]).append(m)
    allrows=[]
    slots=[]
    for n,line in enumerate(re.findall(r'<tr\b[^>]*>(.*?)</tr>',table.split('<tbody',1)[1],re.S),1):
        cells=re.findall(r'<td\b[^>]*>(.*?)</td>',line,re.S)
        org=html.unescape(re.search(r'<img [^>]*alt="([^"]+)"',cells[0])[1])
        slug=re.search(r'href="/models/([^"/?]+)"',line)[1]
        name,shown=plain(cells[0]),plain(cells[1])
        exact=[m for m in mapping[slug] if m['modelCreatorName']==org and
               (m['release']['name']+' '+(m['suffix'] or '')).strip()==name]
        assert len(exact)==1,(n,name)
        m=exact[0]
        index=m['intelligenceIndex']
        if index is not None:
            assert Decimal(shown)==Decimal(index).quantize(1,rounding=ROUND_HALF_UP),(n,name)
            assert index==max(i['intelligenceIndex'] for i in mapping[slug] if i['intelligenceIndex'] is not None)
            slots.append((n,index))
        else:assert shown=='--'
        allrows.append(dict(slot=n,org=org,model_full=name,release=m['release']['name'],suffix=m['suffix'] or '',
                            displayed_score=shown,raw_index=str(index) if index is not None else '',
                            model_url=SITE+'/models/'+slug,aa_model_id=m['id'],creator_logo=urljoin(SITE,m['modelCreatorLogo'])))
    assert len(allrows)==len(mapping)
    assert len(slots)>=35
    assert [i for i,x in slots]==list(range(1,len(slots)+1))
    assert all(prev>cur for (_,prev),(_,cur) in zip(slots,slots[1:])), 'verify raw score ties separately'
    rows=[]
    for r in allrows[:35]:
        org=r['org']
        iso,origin=countries[org]
        name=r['model_full'].removesuffix(', Default Fallback')
        rows.append(dict(rank=r['slot'],slot=r['slot'],score=int(r['displayed_score']),model=name,
                         brand=BRANDS[org],country=iso,org=org,source_country=iso,
                         model_id=r['aa_model_id'],country_source=origin,source_model=r['model_full'],
                         raw_index=r['raw_index'],url=r['model_url']))
    board=dict(date=meta['retrieved_utc'][:10].replace('-','.'),label='全球大模型能力指数',
               metric='Intelligence Index',subtitle='Artificial Analysis · Intelligence Index',
               source=URL,file='aa_source/table.html.txt',source_sha256=meta['raw_table_sha256'],
               retrieved_utc=meta['retrieved_utc'],method='原站默认折叠表前 35 行，按原表行序编号，整数得分照录。逐行核对原始指数，无精确同分。',
               count=len(allrows),scored=len(slots),visible=len(rows),rows=rows)
    return board,allrows
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--unpack',type=Path,help='folder with the saved, dated HTML inputs')
    parser.add_argument('--root',type=Path,default=ROOT)
    parser.add_argument('--write',action='store_true',help='write aa.json and the two CSV projections')
    args=parser.parse_args()
    root=args.root.resolve()
    if args.unpack:unpack(args.unpack,root)
    board,allrows=generate(root)
    target=root.parent/'aa.json'
    if args.write:
        target.write_bytes(dump(board).encode('utf8'))
        for name,rows in [('top35.csv',board['rows']),('default_table.csv',allrows)]:
            with (root/name).open('w',encoding='utf-8-sig',newline='') as f:
                csvout=csv.DictWriter(f,fieldnames=list(rows[0].keys()))
                csvout.writeheader()
                csvout.writerows(rows)
    else:
        if target.is_file():
            assert json.loads(target.read_bytes())==board,'aa.json differs from the snapshot'
        for name,rows in [('top35.csv',board['rows']),('default_table.csv',allrows)]:
            csvrows=list(csv.DictReader((root/name).open('r',encoding='utf-8-sig',newline='')))
            assert [{k:str(v) for k,v in r.items()} for r in rows]==csvrows
    print('OK:',board['date'],board['count'],'collapsed rows,',board['scored'],'scored,',board['visible'],'selected')
if __name__=='__main__':
    main()
