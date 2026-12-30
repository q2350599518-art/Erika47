"""A machine room whose bays carry a common 10,000 B300e unit."""
from blocks import *
from flight import track
from flip import flap,ratchet
from compute import gear
from functools import lru_cache

S=teams['array'];NROW=S['rows']
AMT={-1:S['CN']['median']//teams['unit_B300e'],1:S['US']['median']//teams['unit_B300e']}
P=1.034
YX=5.765
JEWELS=['bytedance','alibaba','tencent','zhipu','deepseek','minimax','moonshot','']
FRONT=(pi/2,0,0)
@lru_cache(None)
def sockets(side):
    cols=AMT[side]//NROW
    assert NROW*cols==AMT[side]
    wells=[]
    for r in range(NROW):
        # Two elevated shuttles enter from opposite sides, then drop into the shared grid.
        stagger=(r%3)*.038
        for j in range(cols):
            hand=1 if (r//2)%2==0 else -1
            x=side*(2.03+P*j);y=YX-P*r
            lag=j if hand>0 else cols-1-j
            a=(-.112+r*.065+lag*.031 if side<0 else 2.036+(14-r)*.043+lag*.045)+stagger
            wells.append((x,y,hand,a,r,j))
    return wells

def rails(d):
    with d.model('field:relief') as add:
        if not add:return
        diag(d,(-69,22,-4.94),(69,-36,-4.94),(0,10,0),TINT)
        diag(d,(-61,2,-4.98),(61,24,-4.98),(0,9,0),PAPER)
        for side in (-1,1):
            ink,light=(R,FIRE) if side<0 else (B,COBALT)
            d.box((side*10.2,-.01,-.859),(20.45,22.6,1.26),(K,CAST,D))
            d.box((side*10.19,-1.46,-.238),(20.27,15.655,.093),K)
            for k in [-1,1]:
                d.box((side*10.24,k*11.352,-.33),(20.54,.252,.965),(K,CAST,K))
                d.box((side*10.24,k*11.344,.158),(20.54,.076,.021),GOLD)
                d.box((side*20.43,0,.05),(.251,22.69,.93),(D,CAST,K))
                d.box((side*20.419,0,.521),(.067,22.69,.027),GOLD)
                for i in range(18):
                    d.box((side*(.6+i*1.144),11.65*k,-.452),(.67,.384,.362),K)
                    d.box((side*(.6+i*1.144),11.73*k,-.247),(.248,.132,.07),GOLD)
            for i in range(5):
                d.box((side*(20.86+.418*i),.0,-1.31),(.27,24,.41),(K,D,CAST))
            for k in range(28):
                y=11.12-k*.823
                d.box((side*20.67,y,-.241),(.406,.461,.273),(K,CAST,ink))
            x=.5*(2.03*2+P*(AMT[side]//NROW-1))*side
            for i in range(NROW):
                for sgn in (-1,1):
                    d.box((x,YX-P*i+sgn*.358,-.071),(AMT[side]//NROW*P,.137,.186),(K,D,CAST))
                    d.box((x,YX-P*i+sgn*.325,.03),(AMT[side]//NROW*P,.045,.024),GOLD)
                d.box((side*1.313,YX-P*i,.086),(.201,.254,.073),ink)
            for i in range(15):
                d.box((side*1.19,5.765-i*P,-.105),(.578,.808,.09),D)
            for y in [6.535,-9.287]:
                d.box((10.32*side,y,.043),(19.744,.196,.289),(K,D,GRAY))
                d.box((10.32*side,y,.21),(19.644,.054,.047),HONEY)
        for x,ys in [(0,15.85),(-16.411,15.61),(14.27,15.61)]:
            d.cyl((x,-1.415,-.102),.213,ys,(D,CAST,GRAY),16)
            for i in range(NROW):
                d.cyl((x,YX-P*i,-.082),.249,.674,(K,CAST,GOLD),16)
                d.cyl((x,YX-P*i,.085),.337,.181,(K,D,GRAY),18)
        # The measurement caption is engraved across the lower frame.
        d.box((0,-10.249,-.014),(40.36,1.536,.545),K)
        type3(d,'中国企业使用量含境外算力',(-19.668,-10.222,.278),12.87,.894,W,align=1)
        type3(d,'每块折合 1 万张 B300',(1.04,-10.199,.278),10.885,.89,HONEY)
        d.box((-5.33,-10.255,.271),(.084,1.001,.045),GOLD)
        d.box((7.046,-10.255,.271),(.084,1.001,.045),GOLD)
        # Title and dates are on one piece of sheet stock, in front of the aluminium chest.
        d.box((0,10.16,-.103),(40.47,2.105,.538),W)
        type3(d,'中国',(-19.61,10.173,.19),4.672,1.623,R,align=1,size=420)
        type3(d,'VS',(-15.69,10.143,.192),2.621,1.23,K,align=1,face='bar',cond=1.17)
        type3(d,'2026年底估计 · B300等效算力',(19.49,10.149,.187),20.933,1.209,K,align=-1,cond=.963)
        for j in range(3):
            d.box((-2.791+j*.345,10.15,.212),(.182,1.261,.047),GOLD,(0,0,-.205))
        # Red contributors share a feed rail. Its bays do not represent individual sizes.
        d.box((-18.423,-1.493,.105),(3.147,15.478,.617),(K,D,WINE))
        for j in range(8):
            for i in (-1,1):
                d.box((-18.424+i*1.356,5.252-j*1.927,.438),(.116,.329,.107),GOLD)
        for side in (-1,1):
            d.box((10.23*side,7.804,-.079),(19.96,2.261,.588),(K,D,R if side<0 else B))
        d.box((-18.2375,7.748,.219),(3.06,2.08,.018),W)
        with d.group((-19.70,8.723,.263)):plateflag(d,-1,2.925)
        
        type3(d,'中国企业',(-16.197,7.785,.238),7.728,1.478,W,align=1,cond=1.07)
        for side,x in [(-1,-1.55),(1,18.762)]:
            type3(d,'万',(x,7.797,.26),1.51,1.38,W)
            d.cyl((side*.608,6.927,.253),.071,.058,GOLD,6,FRONT)
        d.box((17.305,-1.393,.028),(5.355,15.41,.39),NAVY)
        for i in (-1,1):
            for j in range(3):
                d.box((17.29+(j-1)*1.31,-1.39+i*4.92,.29),(.402,4.22,.197),K)
                d.box((17.29+(j-1)*1.31,-1.39+i*4.92,.394),(.155,4.22,.049),COBALT)
            for x in [15.134,19.488]:
                d.box((x,-1.39+i*4.733,.372),(.186,4.653,.211),GOLD)

def clank(t):
    # Cyclic pitch in the return drum.
    return .46*t+1.15*sm(0,1.88,t)+1.45*sm(2.09,3.724,t)
def ticker(d,side,t,count):
    cols=AMT[side]//NROW
    g=count if count<1000 else 999
    x=-5.681 if side<0 else 14.572
    for j,v in enumerate(str(g).zfill(3)):
        b=(g-1)%1000 if g else 0
        with d.group((x+1.874*(j-1),7.804,.387)):
            flap(d,O,1.846,2.12,str(b).zfill(3)[j],v,1. if g!=AMT[side] else sm(1.765 if side<0 else 3.625,1.881 if side<0 else 3.769,t),K,W,sz=520)
def blocks(d,t):
    for side in (-1,1):
        count=0
        for x,y,hand,a,r,j in sockets(side):
            f=sm(a,a+.492,t)
            if f<=0:continue
            q=sm(a+.222,a+.497,t)
            if q>.993:count+=1
            p=(1-f)
            # An interleaved stack of carriers feeds through a deep elevating pocket.
            xp=x+hand*p*(4.94+.041*(hand*j))
            z=.105+1.848*(1-q)+sin(pi*f)*(.18+r%3*.28)
            with d.group((xp,y,z),(pi/2,-hand*(1-f)*1.491,0)):
                chip(d,side,2 if (side>0 and j==6 and r==7) else 1 if t<1.17 else 0)
        ticker(d,side,t,count)
        for j in range(NROW):
            state=(t>1.01+j*.061 if side<0 else t>3.113+(14-j)*.044)
            d.box((side*1.318,YX-j*P,.137),(.195,.068,.044),(HONEY if side<0 else ICE) if state else K)

def registers(d,t):
    for i,k in enumerate(JEWELS):
        y=5.253-1.927*i
        q=1. if i==0 else ease(-.166+i*.103,.114+i*.103,t)
        with d.group((-18.424,y,.511+.581*sin(pi*q)),((1-q)*pi*.97,0,0)):
            d.box(O,(2.525,1.826,.204),(K,A,K))
            if k:label(d,k,(0,0,.122),1.93,1.254,W)
            else:type3(d,'其他企业',(0,-.005,.124),2.23,.701,W)
    phase=clank(t)
    for j in range(11):
        gear(d,0,5.39-j*1.381,.215,.762,(-1)**j*phase+.196*(j%2),CAST if j%2 else GOLD)
    for s in (-1,1):
        gear(d,17.287,-1.392+s*4.438,.59,1.477,.516*phase+.111,COBALT,K)
        gear(d,17.287,-1.392+s*6.506,.59,.712,-1.032*phase+.211,GOLD)
    gear(d,17.287,-1.392,.819,2.94,-.245*phase,HONEY)
    f=ease(3.562,4.061,t)
    with d.group((17.287,-1.392,1.24+1.85*sin(f*pi)),(0,pi*(1-f),0)):
        d.cyl(O,2.194,.278,(K,NAVY,K),56,FRONT)
        d.cyl((0,0,.15),2.054,.071,(K,NAVY,B),56,FRONT)
        if f>.5:label(d,'chatgpt',(0,0,.208),3.256,3.256,W)
    for a,x,y,xsize,ysize,txt,w,h,base,ink in [
        (3.804,-8.759,10.178,8.26,1.879,'OpenAI',7.907,1.556,W,B),
        (3.704,6.65,7.814,9.245,2.095,'OpenAI',8.464,1.683,B,W),
        (3.764,13.725,-10.198,12.421,1.422,'OpenAI 团队可用算力',11.361,.885,K,W)]:
        q=sm(a,a+.276,t)
        with d.group((x,y,.261+.807*sin(pi*q)),((1-q)*pi*.971,0,0)):
            d.box(O,(xsize,ysize,.122),(K,D,base))
            if q>.5:type3(d,txt,(0,0,.079),w,h,ink,size=412 if len(txt)<9 else 240,cond=1.029)

def iron(d,t):
    d.sky(W);d.sun((-.48,.832,.706))
    rails(d);blocks(d,t);registers(d,t)
MOVES=[
 (0,-18.424,5.253,.633+1.081*(1.254*1600/1382)/1.011,-18.424,5.253,.633,34.8,0),
 (.157,-18.677,4.248,3.916,-18.224,4.532,.613,35.185,-.037),
 (.491,-21.22,.287,11.869,-14.271,2.204,.239,36.39,-.108),
 (1.047,-16.677,-3.971,19.603,-10.688,.499,.184,35.88,-.043),
 (1.876,-10.289,-.823,36.384,-7.579,.054,.054,35.81,-.024),
 (2.427,-2.555,-1.572,32.24,-1.067,-.868,.201,35.669,-.0104),
 (2.957,6.527,-4.609,27.972,4.716,-1.263,.263,36.474,.033),
 (3.456,6.089,-3.277,31.813,3.693,-.741,.169,35.924,.023),
 (4.058,0,0,38.727,0,0,0,35.6,0),
 (7.023,0,0,38.109,0,0,0,35.6,0)]
def scene(d,t):
    iron(d,t)
    vec=track(t,MOVES);eye,focus=vec[:3],vec[3:6]
    # A single blue die is indexed into the same shoe on the export belt.
    q=sm(7.023,451/60,t)
    if q>0:
        sock=np.array((2.03+6*P,YX-7*P,.105))
        goal=sock+np.array((0,0,.334))
        focus=lerp(focus,goal,sm(.0,.789,q))
        direction=rx(pi/2)@ry(.535)@np.array((0,sin(.862),cos(.862)))
        aim=unit(lerp((0.,0.,1.),direction,sm(.392,.998,q)))
        eye=focus+aim*exp(mix(log(38.109),log(.684),q))
        d.sun(lerp((-.48,.832,.706),(-.347,-.46,.837),sm(.842,.993,q)))
    # Rigid transform T=Rx(90°) Ry(90°) to the gate's horizontal mount.
    d.camera(eye,focus,vec[6],mix(vec[7],.6088516023020631,sm(.134,.979,q)),.016)
def recall(d,u):
    iron(d,4.48+u)
    z=mix(39.129,38.151,sm(0,1,u))
    d.camera((0,0,z),O,35.6,0.)

