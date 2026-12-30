"""Build watertight, rigid moving dies from the supplied normalized SVG masters.
One-time build only. Depends on numpy, fontTools, shapely>=2.1. No extra dependencies in the film renderer.
"""
import math,re,json
from pathlib import Path
from xml.etree import ElementTree as ET
from math import sin,cos,pi,tau,atan2,hypot
from fontTools.svgLib.path import parse_path
from fontTools.pens.basePen import BasePen
from fontTools.misc.transform import Transform
import numpy as np
import shapely as sh
from shapely import Polygon,box
from shapely.affinity import translate,rotate,scale
from PIL import Image,ImageDraw
B=Path(__file__).resolve().parents[2]/'assets'

OUT=B/'emblems';OUT.mkdir(exist_ok=True)
keys='deepseek kimi qwen glm doubao minimax chatgpt claude gemini grok llama_icon copilot'.split()
class Pen(BasePen):
 def __init__(self,transform):
    super().__init__(None);self.xform=transform;self.parts=[]
 def _moveTo(self,p):
    self.pt=self.xform.transformPoint(p)
    self.path=[self.pt]
 def _lineTo(self,p):
    self.pt=self.xform.transformPoint(p); self.path.append(self.pt)
 def _curveToOne(self,a,b,c):
    a,b,c=map(self.xform.transformPoint,(a,b,c))
    def step(p,a,b,q,l=0):
        def mid(v,w):return ((v[0]+w[0])/2,(v[1]+w[1])/2)
        if l>=11 or max(math.dist(a,mid(p,mid(p,q))),math.dist(b,mid(q,mid(p,q))))<self.tol*.66 or (proj(a,p,q)<self.tol and proj(b,p,q)<self.tol):
            self.path.append(q); return
        pa,ab,bq=mid(p,a),mid(a,b),mid(b,q)
        x,y=mid(pa,ab),mid(ab,bq);m=mid(x,y)
        step(p,pa,x,m,l+1);step(m,y,bq,q,l+1)
    step(self.pt,a,b,c);self.pt=c
 def _closePath(self):
    if len(self.path)>=3:
        p=Polygon(self.path)
        if not p.is_valid:p=p.buffer(0)
        self.parts.append(p)
    self.path=[]
 def _endPath(self):self._closePath()
def proj(a,p,q):
 return abs((q[0]-p[0])*(p[1]-a[1])-(q[1]-p[1])*(p[0]-a[0]))/max(1e-9,math.dist(p,q))
def collect(root,x=Transform()):
 for fn,p in re.findall(r'(\w+)\(([^)]+)\)',root.get('transform','')):
    vals=[float(v) for v in re.split(r'[,\s]+',p.strip())]
    if fn=='matrix':x=x.transform(vals)
    else:x=getattr(x,fn)(*vals)
 if root.tag.endswith('path'):
    pen=Pen(x)
    pen.tol=1/9500
    parse_path(root.get('d'),pen)
    yield pen.parts
 for child in root:yield from collect(child,x)
def normsvg(key):
 root=ET.parse(B/'brand/svg'/(key+'.svg')).getroot()
 x,y,w,h=map(float,root.get('viewBox').split())
 groups=list(collect(root,Transform().scale(1/max(w,h),-1/max(w,h))))
 paths=[sh.symmetric_difference_all(part) for part in groups]
 full=sh.union_all(paths)
 l,b,r,t=full.bounds
 def normalize(p):return scale(translate(p,-l,-b),1/(r-l),1/(t-b),origin=(0,0))
 full=normalize(full)
 return full,[normalize(p) for p in paths],(r-l)/(t-b),[[normalize(p) for p in q] for q in groups]
def largest(p):
 if p.geom_type=='Polygon':return [p]
 return sum((largest(q) for q in sh.get_parts(p) if q.geom_type in ('Polygon','MultiPolygon')),[])
def divide(k,p,parts,groups):
 if k=='kimi':
    body,dot=groups[0]
    post=body&box(-1,-1,.155,2)
    arms=body-post
    leg=arms&Polygon([(.209,0),(.44,.409),(1,.405),(1,-.1),(.209,-.1)])
    return [post,arms-leg,leg,dot]
 if k=='deepseek':
    return [p&Polygon([(a-.124,-.03),(b-.124,-.03),(b+.124,1.03),(a+.124,1.03)]) for a,b in zip(np.linspace(-.13,1.13,23),np.linspace(-.13,1.13,23)[1:]) if not(p&Polygon([(a-.124,-.03),(b-.124,-.03),(b+.124,1.03),(a+.124,1.03)])).is_empty]
 if k=='qwen':return groups[0]
 if k=='glm':return parts
 if k=='doubao':
    fixed=[groups[0][0],groups[1][1],groups[2][0],groups[1][0]]
    bounds=[-.1,.197,.394,.595,.805,1.1]
    return fixed+[parts[3]&box(a,-.1,b,.241) for a,b in zip(bounds,bounds[1:])]
 if k=='minimax':
    bounds=[-.1]+[i/24 for i in (2.071,4.907,7.744,10.604,13.44,16.278,19.115,21.929)]+[1.1]
    return [p&box(a,-.1,b,1.1) for a,b in zip(bounds,bounds[1:])]
 if k=='chatgpt':
    # Six copies of a seam passing from the inner hexagon, along the underpass
    # of one strap, through an aperture, then joining the adjacent exterior lobe.
    pts=np.array([(0,0),(45.614,26.336),(68.742,12.98),(85,3.58),(104,-7.4),(104,-99.43),(104,-145.73),(145,-200)])
    def turn(a):return (pts@np.array([[cos(a),sin(a)],[-sin(a),cos(a)]]))/400.1384615+.5
    return attach([p&Polygon(np.concatenate([turn(j*pi/3),turn((j+1)*pi/3)[:0:-1]])) for j in range(6)])
 if k=='claude':
    valleys=[(162,131.9),(168.15,110.57),(142.3,89.3),(125.9,95.97),(98.55,92.1),(99.9,120.45),(99.4,134.75),(109.4,148.42),(123.25,156.6),(135.1,164.14),(160.4,166.39),(161.07,143.34)]
    cx,cy=129.8,131
    return attach(sectors(p,[(x-cx,cy-y) for x,y in valleys],(cx-6.2)/235.6,1-(cy-6.2)/235.6))
 if k=='gemini':return sectors(p,[(1,-1),(1,1),(-1,1),(-1,-1)])
 if k=='grok':
    # Two semicircles, two blades of the narrowing slash.
    slash=parts[0]&Polygon([(.273,.231),(.964,1.136),(1.13,1.04),(1.04,.643),(.868,.567),(.733,.607)])
    lower=parts[1]&Polygon([(-.1,.13),(.18,.301),(.314,.151),(.342,-.1),(-.1,-.2)])
    return attach([parts[0]-slash,parts[1]-lower,slash,lower])
 if k=='llama_icon':
    # Two continuous bands. Ten pinned knuckles on each band.
    result=[]
    for side in (-1,1):
        fragment=p&(box(-.1,-.1,.5,1.1) if side<0 else box(.5,-.1,1.1,1.1))
        dirs=[(-side*cos(.742-j*tau/10),sin(.742-j*tau/10)) for j in range(10)]
        result.extend(sectors(fragment,dirs,.5+side*.265,.45))
    return result
 if k=='copilot':
    upper=parts[0];low=parts[-1]
    l1=upper&box(-.1,.75,1.1,1.1);l2=upper&box(-.1,-.2,1.1,.49)
    r1=low&box(-.1,-.1,1.1,.25);r2=low&box(-.1,.51,1.1,1.1)
    return [l1,upper-l1-l2,l2,r1,low-r1-r2,r2]
def attach(q):
 out=[];chips=[]
 for s in q:
    head,*tail=sorted(largest(s),key=lambda x:-x.area)
    out.append(head);chips.extend(tail)
 for piece in chips:
    k=max(range(len(out)),key=lambda j:piece.boundary.intersection(out[j].boundary).length)
    out[k]=out[k]|piece
 return out
def sectors(p,dirs,x=.5,y=.5):
 a=np.asarray(dirs);a=a/np.linalg.norm(a,axis=1)[:,None]*4+(x,y)
 return [p&Polygon([(x,y),v,w]) for v,w in zip(a,np.roll(a,-1,axis=0))]
def bakedsolid(shape,w,h):
 F=[]; side=[]
 for polygon in largest(shape):
    if polygon.area<1e-9: continue
    polygon=sh.orient_polygons(polygon)
    tris=sh.get_parts(sh.constrained_delaunay_triangles(polygon))
    if len(tris):
        tr=sh.get_coordinates(tris).reshape(-1,4,2)[:,:3,:]
        F.append(tr)
    for loop in [polygon.exterior,*polygon.interiors]:
        xy=sh.get_coordinates(loop);side.append(np.stack([xy[:-1],xy[1:]],1))
 if not F:return None
 def rect(v):return (v-.5)*(w,h)
 f=rect(np.concatenate(F))
 rings=rect(np.concatenate(side))
 return f.astype('f4'),rings.astype('f4')
def main():
 info={};data={}
 colors=['#f8ca63','#ea5145','#89bfeb','#e6f5eb','#70974f','#a2a7ef','#d99856','#b73c4a','#45a889','#d085b4']
 sample=Image.new("RGB",(1344,1100),"#242120")
 for i,k in enumerate(keys):
    p,paths,r,groups=normsvg(k)
    pieces=divide(k,p,paths,groups)
    pieces=[q for q in pieces if q.area>1e-7]
    w,h=min(1,r),min(1,1/r)
    test=sh.union_all(pieces)
    err=test.symmetric_difference(p).area/p.area
    overlap=sum(q.area for q in pieces)/test.area-1.
    print(k,len(pieces),round(r,4),'loss',round(err,5),'overlap',round(overlap,5),'parts',[(round(q.centroid.x,2),round(q.centroid.y,2)) for q in pieces])
    info[k]=dict(ratio=r,loss=err,overlap=overlap)
    info[k]['parts']=[]
    x,y=336*(i%4)+11,365*(i//4)+20
    draw=ImageDraw.Draw(sample);draw.text((x,y-15),k,'#ffffff')
    for j,q in enumerate(pieces+[p]):
        name=f'{k}_{j}' if j<len(pieces) else k
        tris,rings=bakedsolid(q,w,h)
        data[name+'_F']=tris;data[name+'_S']=rings
        if j==len(pieces):break
        a,b,c,d=q.bounds
        info[k]['parts'].append([round(float((q.centroid.x-.5)*w),6),round(float((q.centroid.y-.5)*h),6)])
        for tri in tris:
            quad=tri+(w*.5,-h*.5)
            draw.polygon([(x+u*313,y-v*313) for u,v in quad],colors[j%len(colors)])
 (OUT/'dies.json').write_text(json.dumps(info,indent=2),'utf-8')
 np.savez_compressed(OUT/'dies.npz',**data)
 review=Path(__file__).resolve().parents[2]/'renders'
 review.mkdir(exist_ok=True)
 sample.save(review/'parts.png')
if __name__=='__main__':main()



