"""Extruded die-cut marks, derived from the alpha contour of the approved artwork."""
from forge import *
@functools.lru_cache(22)
def edge(k):
    im=Image.open(ASSETS/'logos'/(k+'.png')).getchannel('A')
    ratio=min(1,300/max(im.size));a,b=round(im.width*ratio),round(im.height*ratio)
    v=np.pad(np.asarray(im.resize((a,b),Image.Resampling.LANCZOS),dtype=float)/255.,1)
    pts=[];faces=[];f=[]
    # Subpixel marching squares, no external geometry package
    for j,i in zip(*np.nonzero((v[:-1,:-1]>.5).astype('i')+(v[1:,1:]>.5)+(v[:-1,1:]>.5)+(v[1:,:-1]>.5))):
        vals=[v[j,i],v[j,i+1],v[j+1,i+1],v[j+1,i]]
        if min(vals)>.5:continue
        e=[]
        for ii in range(4):
            u,vr=vals[ii],vals[(ii+1)%4]
            if (u>.5)==(vr>.5):continue
            t=(.5-u)/(vr-u);x,y=[(t,0),(1,t),(1-t,1),(0,1-t)][ii]
            e.append(((i+x-.5)/a-.5,.5-(j+y-.5)/b,vr>.5))
        if not e:continue
        for r in range(0,len(e),2):
            aa,bb=e[r:r+2]
            if aa[2]:aa,bb=bb,aa
            n=len(pts)
            for x,y,z in [(aa[0],aa[1],0),(bb[0],bb[1],0),(bb[0],bb[1],-1),(aa[0],aa[1],-1)]:pts.append((x,y,z))
            faces.append((n,n+1,n+2,n+3))
    return np.asarray(pts),faces
def mark(d,key,ww=5.8,hh=5.6,face=W,side=K,thick=.54):
    name='logos/'+key;tx=d.image(name);sc=min(ww/tx.width,hh/tx.height);w=tx.width*sc;h=tx.height*sc
    with d.group(scale=(w,h,thick)):
        with d.model(('depth',key,side)) as make:
            if make:
                v,faces=edge(key)
                d.mesh(v,faces,side)
        d.decal(name,(0,0,.001),1,1,face)
        d.decal(name,(0,0,-1.002),1,1,side if type(side)==int else side[0])
