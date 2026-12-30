"""Extruded die-cut marks, derived from the alpha contour of the approved artwork."""
from forge import *
@functools.lru_cache(22)
def edge(k):
    if k.startswith('../type/'):
        file=BASE/'cache'/'type'/(Path(k).name+'.png')
    else:
        file=ASSETS/'logos'/(k+'.png')
    im=Image.open(file).getchannel('A')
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
