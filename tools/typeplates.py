"""Bake original, plain type substitutes. Run with launcher.py typeplates.

This command needs the tools extra. The renderer uses the baked output, so a
normal render needs neither a network request nor vector-building libraries.
All coordinates are in a unit square, +Y up until rasterization. No brand
artwork or third-party web resources are inputs to this script.
"""
from pathlib import Path
import json
import sys
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw
from fontTools.ttLib import TTFont
import shapely as sh
from shapely.affinity import scale, translate
from shapely.geometry import box, Polygon

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from cast_iron import Outline
from lab.mech_forge import bakedsolid, largest
from lab import cut_dies

ASSETS = ROOT / "assets"
LABELS = {
    "aa_amazon": "AMAZON", "aa_baidu": "百度", "aa_inclusionai": "IA",
    "aa_subquadratic": "SQ", "aa_thinkingmachines": "TM", "aa_xiaomi": "小米",
    "alibaba": "阿里", "aligroup": "Alibaba", "alihead": "平头哥  T-HEAD",
    "amd": "AMD", "anthropic": "AN", "ascend": "Ascend", "bytedance": "字节",
    "chatgpt": "OA", "claude": "CL", "cohere": "CO", "copilot": "CP",
    "deepseek": "DS", "doubao": "豆包", "gemini": "GE", "glm": "GLM",
    "google": "G", "grok": "GR", "gtpu": "Google TPU", "huawei": "华为",
    "huawei_flower": "华为", "hunyuan": "混元", "hw": "华为", "hwb": "HUAWEI",
    "kimi": "K", "kunlun": "昆仑芯", "llama": "LL", "llama_icon": "LL",
    "minimax": "MM", "mistral": "M", "moonshot": "月", "nvidia": "NVIDIA",
    "qwen": "千问", "spacexsi": "SpaceX", "stepfun": "阶跃", "tencent": "腾讯",
    "thead": "T-HEAD", "tpu": "TPU", "xai": "xAI", "zhipu": "智谱",
}
# Number of moving parts is the contract with src/lab/assembly.py.
SPECS = {
    "deepseek": ("DEEP", "SEEK", 18), "kimi": ("KIMI", "", 4),
    "qwen": ("千问", "QWEN", 3), "glm": ("智谱", "GLM", 6),
    "doubao": ("豆包", "DOUBAO", 9), "minimax": ("MINI", "MAX", 9),
    "chatgpt": ("OPEN", "AI", 6), "claude": ("CLAUDE", "", 12),
    "gemini": ("GEMINI", "", 4), "grok": ("GROK", "", 4),
    "llama_icon": ("LLAMA", "", 20), "copilot": ("CO", "PILOT", 6),
    "hunyuan": ("混元", "HUNYUAN", 4), "nova": ("NOVA", "", 4),
}

@lru_cache(None)
def font(cjk):
    path = ASSETS / "fonts" / ("NotoSansSC.ttf" if cjk else "BarlowCondensed.ttf")
    f = TTFont(path)
    return f.getBestCmap(), f.getGlyphSet(location={"wght": 900} if cjk else None), f["head"].unitsPerEm

class TypePen(Outline):
    def _closePath(self):
        if len(self.line) < 3:
            return
        ring = Polygon(self.line)
        winding = 1 if ring.exterior.is_ccw else -1
        if not ring.is_empty and abs(ring.area) > 1e-9:
            self.contours.append((ring.buffer(0),winding))

    def filled(self):
        # Nonzero fill. Overlapping stems of a variable Chinese font have
        # equal winding and must stay opaque. O and B have opposite counters.
        edges = sh.union_all([g.boundary for g,_ in self.contours])
        faces = sh.get_parts(sh.polygonize(sh.get_parts(edges)))
        keep = []
        for face in faces:
            point = face.representative_point()
            if sum(w for g,w in self.contours if g.contains(point)) != 0:
                keep.append(face)
        return sh.union_all(keep)

@lru_cache(None)
def glyph(char):
    cmap, table, units = font(ord(char) > 127)
    pen = TypePen()
    table[cmap[ord(char)]].draw(pen)
    g = pen.filled()
    g = scale(g, xfact=1/units, yfact=1/units, origin=(0, 0))
    return translate(g, xoff=-g.bounds[0]).simplify(.00075)

def text_shapes(text):
    x, paths = 0., []
    for c in text:
        if c.isspace():
            x += .21
            continue
        g = translate(glyph(c), xoff=x)
        paths.append(g)
        x = g.bounds[2] + (.041 if ord(c) < 128 else .06)
    return paths

def fit(g, x, y, w, h):
    a, b, c, d = g.bounds
    return translate(scale(translate(g, -a, -b), w/(c-a), h/(d-b), origin=(0, 0)), x, y)

def mask(text, path):
    g = sh.union_all(text_shapes(text))
    a, b, c, d = g.bounds
    ratio = (c-a)/(d-b)
    w, h = (640, round(640/ratio)) if ratio >= 1 else (round(640*ratio), 640)
    im = Image.new("L", (w*2, h*2))
    pen = ImageDraw.Draw(im)
    for p in largest(fit(g, 0, 2*h-1, 2*w-1, -(2*h-1))):
        pen.polygon(list(p.exterior.coords), fill=255)
        for line in p.interiors:
            pen.polygon(list(line.coords), fill=0)
    out = Image.new("LA", (w,h), (255,0))
    out.putalpha(im.resize((w,h), Image.Resampling.LANCZOS))
    out.save(path)

def line(s, y, h, w=1.):
    return fit(sh.union_all(text_shapes(s)), (1-w)/2, y, w, h)

def plate(top, bottom):
    if bottom and not top.isascii():
        return sh.union_all([line(top, .372, .628), line(bottom, 0, .265, .91)]), 1.23
    if bottom:
        return sh.union_all([line(top, .537, .463, .57 if top == "CO" else 1.),
                             line(bottom, 0, .464, .54 if bottom == "AI" else 1.)]), 1.08
    return sh.union_all([box(0,0,1,.078), line(top, .167, .666), box(0,.922,1,1)]), 1.42

def slices(g, count, slope=0.):
    def band(left, right):
        return Polygon([(left-slope,-.01),(right-slope,-.01),
                        (right+slope,1.01),(left+slope,1.01)])
    # Area quantiles prevent empty sliders in the negative space between letters.
    edges = [-1.]
    for j in range(1, count):
        a,b = -.2,1.2
        for _ in range(18):
            x = (a+b)*.5
            if (g & band(-1,x)).area < j*g.area/count:
                a = x
            else:
                b = x
        edges.append((a+b)*.5)
    edges.append(2.)
    return [g & band(a,b) for a,b in zip(edges,edges[1:])]

def badge(key, spec, meta, mesh):
    top, bottom, n = spec
    g, r = plate(top, bottom)
    pad = .94 if key in ("deepseek","chatgpt","minimax","kimi") else .865 if key in ("nova","claude","gemini","grok","llama_icon","copilot") else .895
    g = scale(g, pad, 1., origin=(.5,.5))
    if key in ("claude", "chatgpt", "gemini", "qwen"):
        parts = []
        for j in range(n):
            a = (j-.5)*2*np.pi/n
            b = (j+.5)*2*np.pi/n
            xy = [(.5+3*np.cos(t), .5+3*np.sin(t)) for t in np.linspace(a,b,8)]
            parts.append(g & Polygon([(.5,.5), *xy]))
    elif key in ("hunyuan", "nova", "grok", "kimi"):
        parts = [g & box(x,y,x+.5,y+.5) for x,y in [(0,0),(.5,0),(0,.5),(.5,.5)]]
    elif key in ("glm", "copilot"):
        parts = [p for row in (box(0,.5,1,1),box(0,0,1,.5)) for p in slices(g & row,3)]
    else:
        parts = slices(g, n, .093 if key in ("deepseek","doubao") else 0)
    assert len(parts) == n and min(p.area for p in parts) > 1e-6
    loss = (sh.union_all(parts) ^ g).area / g.area
    overlap = abs(sum(p.area for p in parts)/g.area-1)
    assert max(loss,overlap) < 1e-5, (key,loss,overlap)
    w,h = min(1,r), min(1,1/r)
    meta[key] = dict(ratio=r, parts=[], loss=round(loss,10), overlap=round(overlap,10), lettering=True)
    for j,p in enumerate([*parts,g]):
        name = f"{key}_{j}" if j < len(parts) else key
        mesh[name+"_F"],mesh[name+"_S"] = bakedsolid(p,w,h)
        if j < len(parts):
            meta[key]["parts"].append([round((p.centroid.x-.5)*w,7), round((p.centroid.y-.5)*h,7)])

def cores():
    cut_dies.out = {}
    for stem,text,count,height in [
        ("petal","华为",8,.64),("eye","英伟达",4,.55),
        ("hw","HUAWEI",6,.178),("nv","NVIDIA",6,.184),
    ]:
        if stem in ("petal","eye"):
            glyphs = slices(line(text,0,1),count,.048)
        else:
            glyphs = text_shapes(text)
        union = sh.union_all(glyphs)
        a,b,c,d = union.bounds
        paths = []
        for g in glyphs:
            q = scale(g, 1/(c-a), -height/(d-b), origin=(0,0))
            paths.append([np.asarray(loop.coords)[:-1] for p in largest(q) for loop in [p.exterior, *p.interiors]])
        cut_dies.make(stem,paths)
    np.savez_compressed(ASSETS/"pressings.npz",**cut_dies.out)

def main():
    logos = ASSETS/"logos"
    logos.mkdir(exist_ok=True)
    for name,text in LABELS.items():
        mask(text, logos/(name+".png"))
    root = ASSETS/"emblems"
    root.mkdir(exist_ok=True)
    for twins in (False,True):
        name = "twin_dies" if twins else "dies"
        meta,mesh = {},{}
        for k,s in SPECS.items():
            if (k in ("hunyuan","nova")) == twins:
                badge(k,s,meta,mesh)
        (root/(name+".json")).write_text(json.dumps(meta,indent=2)+"\n", encoding="utf8", newline="\n")
        np.savez_compressed(root/(name+".npz"),**mesh)
    cores()
    print("Baked",len(LABELS),"text masks and",len(SPECS),"articulated title plates.")

if __name__ == "__main__":
    main()
