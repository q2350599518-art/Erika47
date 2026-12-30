"""Machined eight-part blossom, four-part eye and their individually latched type."""
from letterpress import *
from .stage import CORE,LOCK
from .marks import mark

with np.load(ASSETS/'pressings.npz') as storage:
    PARTS={k:storage[k] for k in storage.files}
def solid(d,part,width,depth,c=W):
    with d.group(scale=(width,width,depth)):
        with d.model(('machined',part,c)) as build:
            if build:
                for k in ['f','w']:
                    arr=PARTS[part+k]
                    faces=np.arange(len(arr)*4).reshape(-1,4)
                    pts=arr.reshape(-1,3)
                    if k=='f':
                        d.mesh(pts,faces,c)
                        d.mesh(pts-(0,0,1),faces[:,::-1],CAST)
                    else:d.mesh(pts,faces,(K,CAST,GOLD))

def ease_lock(a,b,t):
    u=clamp((t-a)/(b-a))
    k=sm(0,.86,u)
    return k
def words(d,t,key,start,end,w,dy,dz,x=0):
    for j in range(6):
        dt=(end-start)*.40*j/5
        p=ease_lock(start+dt,end-(end-start)*.40+dt,t)
        if p==0:continue
        y=dy-.36*(1-p)
        with d.group((x,y,dz-.85*(1-p)),(-pi*.56*(1-p),0,0)):
            solid(d,key+str(j),w,.084)
def huawei(d,t):
    # The blossom pivots at the narrow heel of each original SVG leaf.
    # Flight paths bend inwards, first the outside shoes, then the tall centre pair.
    for idx,j in enumerate((5,2,4,3,7,0,6,1)):
        side=1 if j<4 else -1
        i=idx//2
        u=ease_lock(4.88+.037*idx,5.38+.036*idx,t)
        if u<=0:continue
        q=1-u
        s=sin(pi*u)
        x0=-2.285;y0=.423
        pivot=(.34*side,-1.003,0)
        y=(.24+.41*i)*q
        ang=(.26+.34*i)*q
        x=side*(1.66+.14*i)*q
        lift=(.65+.51*i)*s-1.79*q*q
        with d.group((x0+x,y0+y,.168+lift)):
            with d.group(pivot,(.93*q,-side*(1.12*q-.13*s),side*ang)):
                with d.group(tuple(-a for a in pivot)):
                    solid(d,'petal'+str(j),4.195,.145)
    words(d,t,'hw',5.39,5.786,4.19,-1.727,.173,-2.285)
    # Two separate existing brands on the same carrier. At the downbeat
    # a brass contact closes and the matching Ascend wordmark is printed.
    a=ease_lock(5.27,5.79,t)
    if a>0:
        with d.group((.049,0,.112)):
            d.box(O,(.042,3.58*max(.001,a),.064),GOLD)
            for sg in (-1,1):
                d.cyl((0,sg*1.80*a,0),.088,.088,GOLD,6,(pi/2,0,0))
    for i,letter in enumerate('昇腾'):
        a=ease_lock(5.32+i*.053,5.778+i*.021,t)
        if a:
            with d.group((1.497+1.737*i,.92,.174-.81*(1-a)),(-1.6*(1-a),0,0)):
                for m in range(3,-1,-1):
                    type3(d,letter,(0,0,-m*.036),1.55,1.63,(W if t>=5.805 else HONEY) if not m else CAST,size=400)
    b=ease_lock(5.51,5.835,t)
    if b:
        with d.group((2.361,-1.027,.179-.85*(1-b)),(1.31*(1-b),0,0)):
            mark(d,'ascend',4.02,1.46,W if t>=5.824 else HONEY,CAST,.131)
def nvidia(d,t):
    for i,j in enumerate((3,1,2,0)):
        u=ease_lock(1.581+.096*i,2.167+.109*i,t)
        if not u:continue
        sg=(-1,1,-1,1)[i]
        q=1-u
        z=.187+sin(pi*u)*(.841+.248*i)-q*1.33
        orig=((-1.31,0,0),(.53,0,0),(-.93,0,0),(.07,0,0))[i]
        with d.group((sg*q*(1.42+i*.23),.755+q*(.81 if i<2 else -.65),z)):
            with d.group(orig,(q*(.24-.37*i),sg*1.47*q,sg*(q*1.51))):
                with d.group(tuple(-a for a in orig)):
                    solid(d,'eye'+str(j),4.23,.178)
    words(d,t,'nv',2.137,2.612,6.43,-1.482,.187)
    for s in (-1,1):
        a=sm(1.68,2.61,t)
        for j in range(4):
            x=s*(4.08-j*.338)
            h=.55+.53*j
            u=ease_lock(1.765+j*.075,2.323+j*.078,t)
            if u>0:
                d.box((x,.68,.044),(.156,.015+h*u,.059),COBALT if t>=2.61 else NAVY,(0,0,-s*.083))
                d.box((x-s*.083*h*u*.5,.68+h*u*.5,.085),(.15,.052,.088),GOLD)
def draw(d,t,side):
    if t<(4.849 if side<0 else 1.57):return
    q=t-LOCK[side]
    depth=0.
    with d.group(CORE[side]):
        with d.group((0,0,.038+depth)):
            if side<0:huawei(d,t)
            else:nvidia(d,t)
