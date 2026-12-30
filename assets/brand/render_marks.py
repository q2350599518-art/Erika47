"""Rebuild the white-alpha masks from their normalized vector sources.
Requires Pillow and resvg-py. The masks are provided so normal rendering is offline.
"""
from pathlib import Path
from PIL import Image
from xml.etree import ElementTree
import io, json, resvg_py

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'logos'
NAMES=('stepfun','mistral', 'cohere', 'anthropic', 'google', 'spacexsi', 'bytedance', 'hunyuan', 'moonshot', 'zhipu', 'tencent', 'alibaba', 'xai',
       'aligroup','alihead','hwb','gtpu','hw','huawei','huawei_flower','llama_icon','ascend','thead','kunlun','deepseek','kimi','qwen','doubao','glm','minimax',
       'nvidia','amd','tpu','chatgpt','claude','gemini','grok','llama','copilot')

def export(name):
    svg=(HERE/'svg'/(name+'.svg')).read_text('utf-8')
    _,_,width,height=map(float,ElementTree.fromstring(svg).get('viewBox').split())
    if name=='stepfun':
        # Preserve the 2,600 px prepress pass used for this historical mask.
        out=Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg,width=2600))).convert('RGBA')
        out=out.crop(out.getbbox())
        out.thumbnail((1600,1600),Image.Resampling.LANCZOS)
        out.save(OUT/(name+'.png'))
        a=out.getchannel('A')
        mass=sum(i*n for i,n in enumerate(a.histogram()))/(255*a.width*a.height)
        return dict(width=a.width,height=a.height,ratio=round(a.width/a.height,6),ink=round(mass,6))
    size=2400 if name in ('hwb','gtpu','hw','huawei','ascend','thead','kunlun','nvidia','amd','tpu') else 1600
    w=round(size*min(1.,width/height))
    data=resvg_py.svg_to_bytes(svg_string=svg,width=2*w,skip_system_fonts=True)
    a=Image.open(io.BytesIO(data)).convert('RGBA').getchannel('A')
    a=a.crop(a.getbbox())
    a=a.resize((w,round(w*a.height/a.width)),Image.Resampling.LANCZOS)
    a=a.crop(a.getbbox())
    assert max(a.size)>=1000 and a.getextrema()==(0,255),name
    out=Image.new('RGBA',a.size,(255,255,255,0))
    out.putalpha(a)
    out.save(OUT/(name+'.png'),compress_level=6)
    mass=sum(i*n for i,n in enumerate(a.histogram()))/(255*a.width*a.height)
    print(name,a.width,a.height,round(mass,3),flush=True)
    return dict(width=a.width,height=a.height,ratio=round(a.width/a.height,6),ink=round(mass,6))

if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    props={name:export(name) for name in NAMES}
    (HERE/'scale.json').write_text(json.dumps(props,indent=2,sort_keys=True),'utf-8')


