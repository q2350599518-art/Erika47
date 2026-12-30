"""Cast one heavy Noto Sans SC glyph in the same ink as the other six.
Build-time only. All geometry required at runtime lives in assets/iron_type.npz.
"""
from forge import ASSETS
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon
from shapely import union_all,constrained_delaunay_triangles
from shapely.affinity import translate,scale
import numpy as np
class Outline(BasePen):
    def __init__(self):
        super().__init__(None)
        self.contours=[]
    def _moveTo(self,p): self.line=[np.array(p)]
    def _lineTo(self,p): self.line.append(np.array(p))
    def _qCurveToOne(self,p,q):
        a=self.line[-1]
        for u in np.linspace(1/14,1,14):
            self.line.append((1-u)**2*a+2*(1-u)*u*np.array(p)+u*u*np.array(q))
    def _closePath(self):
        raw=Polygon(self.line).buffer(0)
        if not raw.is_empty:self.contours.append(raw)
def parts(shape):
    return [shape] if shape.geom_type=='Polygon' else list(shape.geoms)
def tess(g):
    return np.array([np.asarray(t.exterior.coords)[:3] for t in constrained_delaunay_triangles(g).geoms],'f4')
def loops(g):
    edges=[]
    for q in parts(g):
        for line in [q.exterior,*q.interiors]:
            pts=np.asarray(line.coords)
            edges.extend(zip(pts[:-1],pts[1:]))
    return np.array(edges,'f4')
def build():
    a=TTFont(ASSETS/'fonts'/'NotoSansSC.ttf')
    glyphs=a.getGlyphSet(location={'wght':900})
    p=Outline();glyphs[a.getBestCmap()[ord('铁')]].draw(p)
    g=union_all(p.contours)
    x,y,u,v=g.bounds
    g=scale(translate(g,-(x+u)*.5,-(y+v)*.5),3.168/(u-x),3.086/(v-y),origin=(0,0)).simplify(.00085)
    # The opening sits in the counter between the two horizontal strokes of 钅.
    from shapely.geometry import LineString
    print('bounds',g.bounds,'layers',len(parts(g)))
    print(g.intersection(LineString([(-2,.112),(2,.112)])))
    print(g.intersection(LineString([(-.385,-2),(-.385,2)])))
    hot=g.buffer(.019,join_style='mitre',mitre_limit=1.55)
    rim=g.buffer(.037,join_style='mitre',mitre_limit=1.55)
    inset=g.buffer(-.019,join_style='mitre',mitre_limit=1.55)
    np.savez_compressed(ASSETS/'iron_type.npz',top=tess(g),edges=loops(g),
                        hot=tess(hot),rim=tess(rim),inset=tess(inset),hotedges=loops(hot))
if __name__=='__main__':build()

