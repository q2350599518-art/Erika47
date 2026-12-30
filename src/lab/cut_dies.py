"""Offline SVG machining. Read the actual cubic curves, cut by closed subpath,
trapezoidize the filled outline with even-odd counters and machine the return walls.
The prepared meshes are shipped with the project.
"""
import numpy as np
from fontTools.svgLib.path import parse_path
from pathlib import Path
import xml.etree.ElementTree as ET
src=Path(__file__).resolve().parents[2]/'assets'
def root(k):return ET.parse(src/'brand/svg'/(k+'.svg')).getroot()
class Cutter:
    def __init__(self):self.loops=[]
    def moveTo(self,p):self.cur=[np.asarray(p)]
    def lineTo(self,p):self.cur.append(np.asarray(p))
    def curveTo(self,b,c,d):
        a=self.cur[-1]
        t=np.linspace(0.,1.,18)[:,None][1:]
        self.cur.extend(a*(1-t)**3+3*np.asarray(b)*(1-t)**2*t+3*np.asarray(c)*(1-t)*t**2+np.asarray(d)*t**3)
    def closePath(self):
        self.loops.append(np.array(self.cur))
    endPath=closePath
def loops(e):
    if e.tag.endswith('polygon'):return [np.fromstring(e.get('points'),sep=' ').reshape(-1,2)]
    if e.tag.endswith('rect'):
        x,y,w,h=map(float,map(e.get,('x','y','width','height')))
        return [np.array([[x,y],[x+w,y],[x+w,y+h],[x,y+h]])]
    c=Cutter()
    parse_path(e.get('d'),c)
    return c.loops
def die(paths):
    polys=[]
    for p in paths:
        for a,b in zip(p,np.roll(p,-1,axis=0)):
            if np.linalg.norm(a-b)>1e-8:
                polys.append([(*a,0),(*a,-1),(*b,-1),(*b,0)])
    p=np.concatenate(paths); b=np.concatenate([np.roll(l,-1,axis=0) for l in paths])
    a0=np.minimum(p[:,1],b[:,1]);a1=np.maximum(p[:,1],b[:,1])
    levels=np.unique(p[:,1])
    caps=[]
    for low,high in zip(levels,levels[1:]):
        if high-low<1e-8:continue
        mid=(high+low)/2
        sel=(a0<mid)&(a1>mid)
        p0,p1=p[sel],b[sel]
        dx=(p1[:,0]-p0[:,0])/(p1[:,1]-p0[:,1])
        left=p0[:,0]+dx*(low-p0[:,1])
        right=p0[:,0]+dx*(high-p0[:,1])
        order=np.argsort(left+right)
        for i,j in order.reshape(-1,2):
            caps.append([(left[i],low,0),(left[j],low,0),(right[j],high,0),(right[i],high,0)])
    return np.array(caps,'f4'),np.array(polys,'f4')
def make(tag,parts):
    pts=np.concatenate([np.concatenate(p) for p in parts])
    mn=pts.min(0);mx=pts.max(0);center=(mn+mx)*.5
    scale=np.array((1,-1))/(mx[0]-mn[0])
    out[tag+'ratio']=np.array((mx[1]-mn[1])/(mx[0]-mn[0]))
    for i,ps in enumerate(parts):
        ps=[(p-center)*scale for p in ps]
        cap,walls=die(ps);key=tag+str(i)
        out[key+'f']=cap
        out[key+'w']=walls
        print(key,len(cap),'@',np.round(np.mean(np.concatenate(ps),axis=0),2))
if __name__=='__main__':
    out={}
    h=root('huawei');n=root('nvidia')
    make('petal',[[p] for p in loops(h[-1])])
    make('eye',[[p] for p in loops(n[1])])
    make('hw',[loops(h[i]) for i in [0,1,5,2,3,4]])
    paths=loops(n[0])
    make('nv',[[paths[i] for i in ii] for ii in [[1],[4],[0],[2,3],[5],[6,7]]])
    np.savez_compressed(src/'pressings.npz',**out)

