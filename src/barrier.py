"""Two belts. The brass stop is on the near lane only. Modules move toward −Z, from the American works into the Chinese yard."""
from blocks import *
from works import mast,truss,gantry,chimney
from functools import lru_cache
from marks import edge
from compute import gear
from flight import track
ACT=dataset("control")
START=34.3
HIT=35.42
PIVOT=np.array((-3.72,2.575,.916))
FOV=35.6
RIM=2*tan(radians(FOV/2))
def belt(d,width,feed,open_lane):
    w=width
    with d.model(('roller shell',w,open_lane)) as new:
        if new:
            for sg in [-1,1]:
                d.box((w*.5*sg,-.639,0),(.211,1.132,48),(K,CAST,GRAY))
                d.box((w*.5*sg,-.321,0),(.246,.129,46),GOLD)
                for q in [-1,1]:
                    d.box((w*.5*sg,-.127,q*12),(.283,.236,23.924),R if q<0 else B)
                for i in range(19):
                    z=(i-9)*2.161
                    d.box((w*.5*sg,-1.409,z),(.31,1.126,.31),K)
                    d.beam((w*.5*sg,-.91,z),(w*.5*sg,-1.912,z+1.09),.144,CAST)
            for i in range(-33,47):
                z=i*.433
                d.cyl((0,-.192,z),.194,w-.12,(K,CAST,GRAY if i%3 else L),12,(0,0,pi/2))
                d.cyl((0,-.232,z),.103,w+.449,(K,D,K),8,(0,0,pi/2))
                d.cyl((0,-.232,z),.057,w+.49,(D,GRAY,GOLD),6,(0,0,pi/2))
    for s in (-1,1):
        for i in range(-5,7):
            z=i*2.71+(-feed)%2.71
            d.box((s*(width*.5-.239),.009,z),(.089,.045,1.07),W if z>0 else HONEY)
def portal(d,y,t):
    # A pair of embossed glyphs physically bridge the upper and lower girders. Spaces remain open.
    for sg in [-1,1]:
        with d.group((sg*3.72,-.08,0)):
            with d.model(('gatebeam',sg)) as new:
                if new:
                    d.box((0,6.043,0),(.641,14.12,.987),(K,CAST,K))
                    d.box((-.255*sg,6.013,.559),(.121,13.08,.137),GOLD)
                    d.box((.176*sg,6.011,.591),(.156,13.19,.212),D)
                    for j in range(19):
                        h=.285+.619*j
                        d.box((0,h,.553),(.428,.161,.135),D)
                        d.cyl((0,h,.649),.063,.13,GOLD,8,(pi/2,0,0))
                    d.box((0,.33,0),(1.,.711,1.281),K)
            d.box((-.233*sg,7.86,.282),(.234,5.67,.281),GRAY)
            d.cyl((0,7.667,.714),.237,.285,CAST,32,(pi/2,0,0))
    with d.group((0,y,0)):
        with d.model('cut out stop') as new:
            if new:
                d.box((0,5.175,0),(7.661,1.116,.88),K)
                d.box((0,4.543,0),(7.17,.205,.642),D)
                d.box((0,.448,0),(7.707,.879,1.08),(K,K,D))
                d.box((0,.16,.51),(7.002,.043,.132),GOLD)
                d.box((0,.986,0),(7.06,.293,.72),K)
                d.box((0,1.137,0),(7.047,.083,.567),GOLD)
                d.box((0,5.83,-.119),(7.554,.293,.833),D)
                for s in (-1,1):
                    d.box((3.319*s,2.716,.069),(.239,4.46,.87),K)
                    for j in range(3):
                        d.box(((2.973+j*.115)*s,5.115,.482),(.067,.771,.046),HONEY,(0,0,-.304))
                    for i in range(5):
                        d.box(((1.534+.353*i)*s,5.995,.054),(.172,.288,.692),K)
                    d.box((s*2.35,8.16,0),(.31,4.866,.391),(K,GOLD,HONEY))
                    d.box((s*2.35,11.34,0),(.54,4.297,.576),K)
                # Structural cut-out. Both skins and all side walls are in model space.
                for a in range(13):
                    d.box(((a-6)*.498,2.814,-.398),(.476,3.279,.244),(K,CAST,D))
                    d.box(((a-6)*.498+.216,2.814,-.23),(.023,3.221,.096),CAST)
                mask,aspect=stamp(ACT['gate'],'900',1320)
                walls,faces=edge('../'+mask)
                with d.group((0,2.819,.544),scale=(5.711,3.005,.592)):
                    d.mesh(walls,faces,(K,CAST,GOLD))
                    d.decal(mask,(0,0,.004),1,1,W)
                    d.decal(mask,(0,0,-1.004),1,1,K)
                for sy in [1.228,4.288]:d.box((0,sy,-.19),(6.694,.066,.088),D)
                d.box((0,2.763,-.202),(6.694,.106,.061),CAST)
                # The two dates are mounted above the load so they remain visible from below.
                d.box((0,6.194,.179),(6.277,.933,.54),K)
                d.box((0,6.194,.478),(5.827,.856,.084),GOLD)
                d.box((0,6.194,.532),(5.711,.784,.034),K)
                for j,s in enumerate((-1,1)):
                    type3(d,ACT['events'][j]['date'],(1.438*s,6.188,.583),2.126,.57,HONEY,face='bar',size=227)
                    d.cyl((s*2.738,6.19,.563),.057,.06,HONEY,6,(pi/2,0,0))
                d.box((0,6.194,.56),(.035,.794,.142),GOLD)
                type3(d,ACT['text'],(0,5.154,.546),5.391,.667,W,size=277,cond=.741)
                for s in [-1,1]:
                    for i in range(11):
                        d.box((s*(.477+i*.236),.528,.561),(.154,.354,.06),CAST,(0,0,-.35))
                d.box((-2.256,.534,.596),(1.224,.607,.101),K)
                type3(d,ACT['authority'],(-2.256,.528,.668),.909,.423,HONEY,face='bar')
    if y<.35:
        # Hydraulic shoes catch the die before impact.
        for k in [-1,1]:
            d.cyl((k*3.129,.237,.607),.112,.203,GOLD,10,(pi/2,0,0))
def country(d,t):
    d.sky(W)
    with d.group((-7.228,10.442,-12.962),(0,-.395,0)):
        with d.model('export sky') as new:
            if new:plateflag(d,1,25.846)
    d.box((0,-1.999,0),(200,.139,200),PAPER)
    diag(d,(-71,-6,-28),(47,5,-28),(0,-13,0),R)
    diag(d,(-51,-7,-24),(49,3,-24),(0,-2,0),WINE)
    diag(d,(-56,11,-25),(38,22,-25),(0,1,0),PAPER)
    with d.group((0,-2,0)):
        for i in range(6):
            x=-21+i*4.72
            d.box((x,1.737,-16),(4,3.473,7),(K,A,R))
            chimney(d,x,-18,4.34+(i%3)*.711,K,R,.329)
            d.box((x,3.62,-16.014),(4.22,.34,7.1),R)
            for j in range(5):d.box((x-1.4+j*.699,2.34,-12.49),(.39,.723,.123),K)
        mast(d,-9,0,-11,.686,A)
        truss(d,0,1.311,-9,38,1.18,K,23,.117,.233)
        truss(d,0,2.212,-9,38,.553,R,29,.07,.224)
def thermal(d,gap,flow,t,near=-.69):
    """The same white-hot slot belongs to the export press and the open hearth."""
    if flow<.001:return
    for i,co in enumerate((FIRE,MELT,HONEY,CREAM)):
        z=near+.088*i
        h=max(.014,gap*(1.3-i*.215))
        d.box((0,.446*gap,z),(6.415-i*.108,h,.081),co)
    for i in range(6):
        h=(.474-.058*i)*gap
        d.box((0,h,near+.291),(6.12,.049,.166),CREAM)

def anchor(d):
    # Front faces are exactly .265 H, .140 H at the optical match to the hand switch.
    with d.group(PIVOT):
        with d.model('door stop spindle') as make:
            if not make:return
            d.cyl((0,0,-.27),.493,.397,(K,D,D),48,(pi/2,0,0))
            d.cyl((0,0,-.123),.389,.148,K,48,(pi/2,0,0))
            d.cyl((0,0,-.033),RIM*.1325,.066,HONEY,6,(pi/2,0,0))
            d.cyl((0,0,.001),RIM*.07*.996,.002,K,6,(pi/2,0,0))
def escapement(d,t):
    q=max(0.,t-HIT)
    movement=2.03*(min(t,HIT)-START)+.119*(1-exp(-11*q))
    for s in (-1,1):
        x=4.37*s
        d.box((x,1.719,.099),(.49,5.604,.712),K)
        d.box((x,1.761,.463),(.122,5.604,.052),D)
        gear(d,x,2.582,.676,.597,movement*s,GOLD)
        gear(d,x,1.264,.622,.819,-movement*.758*s,CAST,D)
        gear(d,x,3.536,.62,.419,-movement*1.445*s,CAST)
        d.cyl((3.72*s,8.512,.721),.611,.478,K,32,(pi/2,0,0))
        d.cyl((3.72*s,8.512,.944),.471,.134,CAST,32,(pi/2,0,0))
        for j in range(18):
            d.box((x,4.217+.24*j,.043),(.179,.051,.289),GOLD)
    anchor(d)
def load(d,t):
    u=ramp(34.988,HIT,t)
    contact=max(0,t-HIT)
    rebound=0.
    y=.018+6.738*(1-.891*u*u-.109*u)+rebound
    feed=5.77*min(t-START,HIT-START)
    z=2.412+5.77*(HIT-START)-feed
    center=np.array((.129,.084,z))
    country(d,t)
    belt(d,6.647,feed,False)
    with d.group((6.75,-.127,0)):
        belt(d,3.226,(t-START)*4.992,True)
        for j in range(-2,5):
            k=5.394*j+1.35-((t-START)*4.992)%5.394
            if -11.45<k<17.44:
                with d.group((0,.038,k),scale=1.634):chip(d,1,1)
                d.box((0,.028,k),(1.965,.069,1.885),NAVY)
    portal(d,y,t)
    escapement(d,t)
    # Main lane stops .84 m before the bottom shoe. Secondary lane stays in motion.
    with d.group(center,(0,-pi/2,0),2.813):chip(d,1,2)
    d.box((.129,.056,z),(3.23,.09,3.045),B)
    d.box((.129,.028,z),(3.327,.052,3.117),K)
    for i in range(-7,8):
        x=.129+i*.158
        d.box((x,.379,z+1.335),(.124,.132,.047),NAVY)
        d.box((x,.394,z+1.361),(.087,.084,.028),GOLD if i%3 else SLATE)
        d.box((x,.583,z+1.329),(.098,.061,.034),B)
    for i in range(4):
        zz=6.78+i*3.712-feed%3.712
        if zz-z<1.992:continue
        for j in (-1,1):
            d.beam((.125,.013,zz),(.125+j*.971,.013,zz+.532),.119,L,.032)
    return center
def setup(d,t):
    d.sun((-.46,.837,-.347))
    return load(d,t)
def gate(d,t):
    center=setup(d,t)
    # Match the selected drawer at exactly one physical die across the cut.
    pose=track(t,(
        (START,.684,.862,.535,-.054,.334),
        (34.446,1.89,.409,.522,-.058,.206),
        (34.846,4.003,.389,.606,-.076,.231),
        (35.429,4.915,.188,.998,-.051,.422),
        (37.497,5.024,.109,1.201,-.035,.568)
    ))
    radius,alpha,yaw,roll,ay=pose
    target=center+np.array((0.,ay*2.813,0.))
    eye=target+2.813*radius*(ry(-pi/2+yaw)@np.array((0,sin(alpha),cos(alpha))))
    amt=sm(34.547,35.477,t)
    rise=sm(35.303,37.73,t)
    eye=lerp(eye,lerp((-5.88,3.881,14.058),(-3.313,1.279,13.974),rise),amt)
    target=lerp(target,lerp((.904,2.698,.061),(.783,2.813,-.043),rise),amt)
    # Accelerating lateral pass behind the left jamb.
    transit=sm(37.547,38.05,t)
    eye=lerp(eye,(-3.905,1.903,.946),transit)
    target=lerp(target,(-3.905,1.903,.104),transit)
    d.camera(eye,target,FOV,roll*(1-transit),.037)
def recall(d,u):
    t=35.542+1.55*u
    setup(d,t)
    p=ease(.265,1.,u)
    eye=lerp((-3.652,1.712,14.152),(-5.779,2.872,12.44),sm(0,.826,u))
    target=lerp((.414,2.973,0),(-.248,2.65,0),sm(0,.885,u))
    eye=lerp(eye,PIVOT+(0,0,.5),p)
    target=lerp(target,PIVOT,p)
    d.camera(eye,target,FOV,-.04*(1-p),.018)
def scene(d,t):gate(d,t)
