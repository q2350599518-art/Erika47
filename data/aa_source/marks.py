"""Rebuild six missing white-alpha marks from the creator files used on the AA table."""
from pathlib import Path
from PIL import Image
import io, re, numpy as np, resvg_py
FOLDER=Path(__file__).resolve().parent/'marks'
def mask(path):
    if path.suffix=='.jpg':
        # InclusionAI's small square avatar already has a black background.
        # Retain the pale silhouette and the tonal division between its two ramps.
        rgb=np.asarray(Image.open(path).convert('RGB'),dtype='float32')
        tone=np.clip((rgb@np.array([.38,.33,.29])-12)*1.15,0,255).astype('uint8')
        return Image.fromarray(tone).resize((768,768),Image.Resampling.LANCZOS)
    # Render the native paths, discarding only the surrounding square backdrop.
    svg=path.read_text(encoding='utf8')
    svg=re.sub(r'<rect width="48" height="48" fill="(white|#000000)"/>','',svg)
    rgba=Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg,width=2048,skip_system_fonts=True))).convert('RGBA')
    a=rgba.getchannel('A')
    if path.stem in ('baidu','xiaomi'):
        # The white letters on these two coloured shapes are negative space.
        a=Image.fromarray(np.minimum(np.asarray(a),255-np.asarray(rgba.getchannel('G' if path.stem=='baidu' else 'B'))))
        a=a.point(lambda x: min(255,round(x*255/(230 if path.stem=='baidu' else 255))))
    a=a.crop(a.getbbox())
    a.thumbnail((1024,1024),Image.Resampling.LANCZOS)
    return a
def build():
    for f in sorted(FOLDER.iterdir()):
        if f.suffix not in ('.svg','.jpg'):continue
        a=mask(f)
        assert a.getbbox() and a.getextrema()==(0,255),f.name
        image=Image.new('RGBA',a.size,(255,255,255,0))
        image.putalpha(a)
        image.save(FOLDER/('aa_'+f.stem.replace('-','')+'.png'))
if __name__=='__main__':
    build()
