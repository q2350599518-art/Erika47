"""A pair of working power districts. Placement is absolute; only civil works are mirrored.
The core lock-up is provided separately, on a 9.3 x 4.7 plate at z=7.35.
"""
from letterpress import *
from .works import truss,mast,cable,chimney,gantry,train,smog,furnace
from .summit import station,tread,vista,hall,silicon
from .plateau import heat_sink

CORE_X=14.4
CORE_Y=3.55
FACE_Z=7.35
WING_X=9.75
# Splayed outer rails recover the near-core perspective overlap in the hero shot.
OUTBOARD=WING_X+3.61
INBOARD=WING_X+.628
LOCK={-1:5.84,1:2.62}
WING_KEYS={-1:(('kunlun','kunlun'),('thead','alihead')),1:(('amd','amd'),('tpu','gtpu'))}

def tones(side):
    return (R,WINE,FIRE,A) if side<0 else (B,NAVY,COBALT,SLATE)

def shaft(d,x,y,z,r,clr,turn=0):
    with d.group((x,y,z),(0,0,turn),r):
        with d.model(('pc-shaft',clr)) as bake:
            if bake:
                d.cyl(O,.92,.21,(K,D,clr),32,(pi/2,0,0))
                d.cyl((0,0,.115),.71,.025,K,32,(pi/2,0,0))
                for j in range(18):
                    with d.group(rot=(0,0,tau*j/18)):
                        d.box((.95,0,0),(.24,.17,.2),clr)
                        if j%3==0:d.box((.48,0,.135),(.56,.12,.04),clr)
                d.cyl((0,0,.148),.32,.075,clr,24,(pi/2,0,0))
                d.cyl((0,0,.194),.205,.076,K,6,(pi/2,0,0))
                d.cyl((0,0,.245),.11,.05,GOLD,6,(pi/2,0,0))

def fan(d,x,y,z,a,clr):
    with d.group((x,y,z),(0,a,0)):
        with d.model(('pc-fan',clr)) as bake:
            if bake:
                d.cyl(O,.864,.05,K,38)
                d.cyl((0,.044,0),.747,.055,D,38)
                for j in range(9):
                    with d.group(rot=(0,tau*j/9,0)):
                        d.quad((.17,.083,-.04),(.64,.108,-.23),(.703,.139,.101),(.177,.101,.076),clr)
                d.cyl((0,.11,0),.218,.18,K,16)
                d.cyl((0,.224,0),.121,.047,GOLD,12)

def core(d,t,side):
    """The coolant manifold, split armour, contacts and isolation switch."""
    clr,dark,lit,iron=tones(side)
    t0=LOCK[side]
    engage=t>=t0
    u=sm(*( (4.5,5.15) if side<0 else (1.22,2.10) ),t)
    col=clr if engage else dark
    sub=lit if engage else clr
    with d.group((CORE_X*side,0,3.0)):
        with d.model(('pc-engine',side,engage)) as bake:
            if bake:
                # Base, racks and ceramic package.
                d.box((0,.19,0),(11.72,.39,8.83),K)
                d.box((0,.388,0),(11.69,.092,8.74),col)
                d.box((0,3.43,.04),(11.21,6.08,8.33),(K,D,K))
                d.box((0,6.38,0),(11.61,.28,8.56),col)
                d.box((0,6.58,0),(11.51,.13,8.39),K)
                d.box((0,3.55,4.25),(9.94,5.02,.177),dark)
                d.box((0,3.55,4.299),(9.59,4.808,.102),K)
                d.box((0,6.51,4.262),(11.62,.041,.15),sub)
                for s in (-1,1):
                    d.box((0,3.55+s*2.466,4.351),(9.722,.086,.041),col)
                    d.box((s*4.849,3.55,4.35),(.105,4.87,.04),sub)
                    d.box((s*5.316,3.54,4.12),(.734,5.66,.34),D)
                    d.box((s*5.627,3.56,4.31),(.124,5.56,.23),sub)
                    for j in range(19):
                        y=1.1+.276*j
                        d.box((s*5.235,y,4.36),(.43,.118,.19),col)
                        d.box((s*5.102,y,4.474),(.18,.088,.05),GOLD if j%6==0 else K)
                    for j in range(24):
                        z=-3.87+j*.315
                        d.box((s*5.679,3.54,z),(.309,5.48,.104),(K,col,sub))
                        d.box((s*5.774,3.52,z),(.19,.095,.094),GOLD)
                    for j in range(10):
                        x=s*(2.265+j*.136)
                        d.box((x,6.915,0),(.067,.54,7.46),(D,col,sub))
                    for z in (-2.57,0,2.57):
                        d.cyl((s*4.692,6.679,z),.993,.116,sub,32)
                    # Braided supply pipes down each sidewall.
                    for j in range(3):
                        z=3.6-j*.281
                        d.path([(s*4.88,6.708,z),(s*5.7,6.708,z),(s*5.941,6.41,z),
                                (s*5.941,.86,z),(s*5.613,.495,z)],.077,GOLD if j==0 else sub,8)
                for j in range(42):
                    x=(j-20.5)*.229
                    d.box((x,.741,4.261),(.14,.493,.148),sub if j%8 else GOLD)
                    d.box((x,.731,4.353),(.109,.244,.052),GOLD if j%8 else K)
                    d.box((x,6.209,4.281),(.138,.192,.169),col if j%4 else GOLD)
                for j in range(9):
                    for s in [-1,1]:
                        d.box(((j-4)*.455,6.711,s*(2.14+.123*abs(j-4))),(.156,.092,.961),GOLD if j%4==0 else sub)
                with d.group((0,6.702,0),scale=1.13):silicon(d,col if engage else D)
        for s in (-1,1):
            for j,z in enumerate((-2.57,0,2.57)):
                heat=max(0.,t-t0)
                phase=.419*t+heat*6.1*sm(0,.38,heat)
                fan(d,s*4.692,6.787,z,s*(phase+j),sub)
            if engage:
                n=int((t-t0)*7)%9
                d.box((s*5.23,1.11+.276*n,4.483),(.38,.066,.026),W)
        # Rigid book-fold heat armour. Each half contains eight hinged metal
        # leaves and three bands. Folding changes the projection, not the parts.
        for i in range(3):
            f=sm(i*.078,.836+.078*i,u)
            ang=1.502*f
            span=.6038*cos(ang)
            dz=.6038*sin(ang)
            for s in (-1,1):
                y=1.897+i*1.651
                sideX=4.857+.632*sm(.67,1.,f)
                for j in range(8):
                    cx=sideX-(7.5-j)*span
                    with d.group((s*cx,y,4.543+dz*.5),(0,-s*((-1)**j)*ang,0)):
                        with d.model(('pc-lock-fins',side,j in (0,1),j==0)) as bake:
                            if bake:
                                d.box(O,(.598,1.613,.036),(D,K,dark))
                                d.box((0,0,.025),(.554,1.479,.01),K)
                                if j>1:
                                    for k in range(7):
                                        d.box((0,.591-k*.197,.041),(.516,.107,.017),dark)
                                elif j==0:
                                    for x,c in [(-.153,clr),(0,GOLD),(.153,clr)]:
                                        d.box((x,0,.042),(.082,1.365,.018),c)
                                else:
                                    d.box((0,0,.036),(.363,1.25,.014),D)
                                    for q in [-1,1]:
                                        d.cyl((0,q*.388,.054),.116,.022,K,8,(pi/2,0,0))
                                        d.cyl((0,q*.388,.074),.073,.021,GOLD,6,(pi/2,0,0))
                # Visible roller outside the principal letter area.
                d.cyl((s*(sideX-8*span),y,4.543),.047,1.581,clr,9)
        for s in (-1,1):
            shift=sm(.01,.59,u)
            shaft(d,s*(.93+4.531*shift),3.55,5.206-.459*sm(.72,.995,u),.464,clr,-s*(u*6.54+max(0,t-t0)*.488))

def wings(d,t,side):
    """Unmirrored official insignia on two independently deploying carriages."""
    clr,dark,lit,iron=tones(side)
    start,end=(3.52,4.51) if side<0 else (.5,1.32)
    for i,(key,plate) in enumerate(WING_KEYS[side]):
        s=2*i-1
        u=ramp(start+i*.094,end-.094+i*.094,t)
        outer=s==side
        x=CORE_X*side+s*(OUTBOARD if outer else INBOARD)
        with d.group((x,0,-3.22)):
            with d.model(('pc-rails',side)) as bake:
                if bake:
                    for j in range(17):d.box((0,.057,-4.86+.581*j),(5.96,.1,.125),dark)
                    for a in [-1,1]:
                        d.box((a*2.57,.114,0),(.235,.249,11.88),D)
                        d.box((a*2.57,.261,0),(.069,.057,11.87),GOLD)
        if u<=0:continue
        v=sm(0,.89,u)
        travel=1-v
        bounce=0.
        pos=(x+(s*1.41 if outer else 0)*travel,-5.87*(1-sm(0,.514,u))+.211,-7.12*travel+bounce)
        with d.group(pos,(0,-s*(.306 if outer else .093)*v,0),(.906,.941,.968)):
            station(d,key,clr,active=True,raise_=sm(.197,.974,u),show=False)
            label(d,plate,(0,2.44,3.157),5.536,2.019,W)
            for a in (-1,1):
                d.box((a*2.967,2.412,3.132),(.041,2.089,.038),lit)
                d.box((a*3.44,.372,3.222),(.126,.218,.029),GOLD)

def board(d,t,side):
    """Continuous copper and ceramic tracks from edge to switching yard."""
    clr,dark,lit,iron=tones(side)
    dt=t-LOCK[side]
    on=dt>0
    with d.model(('pc-foundation',side)) as bake:
        if bake:
            d.box((57,-3.16,-30),(110.38,6.07,149),K)
            d.box((57,-.101,-30),(110.38,.107,149),K)
            d.box((1.885,-3.138,-30),(.168,6.186,149),D)
            for j in range(5):
                d.box((1.787,-.41-.69*j,-30),(.1,.106,149),dark if j%3 else clr)
            for j in range(3):
                d.box((2.072+.189*j,.081,-27),(.091,.197,135),GOLD if j==0 else dark)
            for j in range(32):
                z=-84+j*4.
                d.box((2.24,.177,z),(.8,.436,.212),D)
                d.box((2.23,.435,z),(.637,.035,.166),clr)
            for k in [-1,0,1]:
                x=CORE_X+k*(OUTBOARD if k==1 else INBOARD)
                z0=3.33 if k else 7.38
                count=8 if k else 18
                for i in range(count):
                    f=i-(count-1)*.5
                    a=x+f*.349
                    b=x+f*(.514 if k else .499)
                    p=z0+.936+abs(f)*.193
                    pts=[(a,.015,z0),(a,.015,p),(b,.015,p+abs(b-a)),(b,.015,41.)]
                    for m,n in zip(pts,pts[1:]):d.beam(m,n,.138 if not k else .111,dark,.069)
                    d.box((a,.126,z0+.292),(.17,.249,.548),GOLD if i%3 else iron)
                    d.box((a,.148,z0+.413),(.184,.174,.222),D)
            for j in range(6):
                x=20.581+j*.19
                d.box((x,.042,13),(.107,.115,48),dark)
    # Printed feed lines are tied to both ends of every acceleration rack.
    # The deck has copper vias and ceramic regulators in the service lanes.
    with d.model(('pc-via',side)) as bake:
        if bake:
            for bank in [-1,1]:
                for row in range(11):
                    z=8.37+row*2.367
                    b=CORE_X+bank*4.576
                    d.box((b,.124,z),(.61,.19,.753),D)
                    d.box((b,.228,z),(.354,.039,.513),dark)
                    for dz in [-.224,0,.224]:
                        d.box((b,.158,z+dz),(.814,.096,.069),GOLD)
                    for j in [-1,1]:
                        x=b+.066*j
                        d.box((x,.068,z+1.192),(.052,.047,1.717),clr)
                        for m in [0,1]:
                            q=z+.446+m*1.48
                            d.cyl((x,.092,q),.057,.055,GOLD,7)
                    for j in range(3):
                        via=CORE_X+bank*(1.742+.499*j)
                        q=z+.186*j
                        d.cyl((via,.077,q),.132,.075,dark,9)
                        d.cyl((via,.124,q),.091,.035,GOLD,9)
                        d.cyl((via,.149,q),.058,.018,K,9)
            # Branch leads between the underframe contact comb and the PCB.
            for j in range(18):
                f=j-8.5
                a=CORE_X+f*.349
                b=CORE_X+f*.499
                p=8.316+abs(f)*.193
                d.box((a,.067,7.985),(.105,.045,.36),clr)
                d.beam((a,.062,p),(b,.062,p+abs(b-a)),.102,clr,.037)
    if 0<dt<.52:
        # The crest exits the comb before the power surge reaches the server rooms.
        # Its V follows the converging copper runs rather than a lens overlay.
        for j in range(18):
            f=j-8.5
            a=CORE_X+f*.349
            b=CORE_X+f*.499
            p=8.316+abs(f)*.193
            z=7.773+max(0,dt-.006*abs(f))**1.36*34.7
            x=mix(a,b,ramp(p,p+abs(b-a),z))
            d.box((x,.211,z),(.214,.093,.794),lit)
            d.box((x,.276,z+.223),(.202,.065,.294),W if j%4 else HONEY)
            d.box((a,.254,7.716),(.126,.101,.493),lit)
    for k in [-1,0,1]:
        x=CORE_X+k*(OUTBOARD if k==1 else INBOARD)
        z0=3.49 if k else 7.38
        count=8 if k else 18
        for j in range(count):
            f=j-(count-1)*.5
            xx=x+f*(.514 if k else .499)
            start=4.+z0
            surge=clamp((dt-.008*abs(f)-.041*abs(k)-(.024 if k else .168))*1.96)
            if surge>0:
                length=(40.-start)*surge
                d.box((xx,.064,start+length*.5),(.118,.058,length),clr if j%5 else lit)
                if surge<1 and (k or dt>.26):d.box((xx,.102,start+length),(.162,.077,.816),W if j%4==0 else lit)
            z=(dt*5.76+f*.58+k*1.06)%15.
            if not on:z=(9.-t*10.-f*.324)%18.
            d.box((xx,.101,start+z),(.098,.069,.947+.281*(j%4)),W if j%4==0 else lit if on else clr)

def district(d,t,side):
    clr,dark,lit,iron=tones(side)
    dt=t-LOCK[side]
    board(d,t,side)
    charged=dt>.19
    vista(d,clr if charged else dark,side if charged else 2*side)
    # Switchgear on the far terraces. A single travelling contact, no flicker.
    with d.model(('pc-west-campus',side,charged)) as build:
        if build:
            for i in range(9):
                x=5.7+4.768*i
                h=5.93+(i%4)*1.127
                z=-29.77-(i%3)*3.82
                d.box((x,h*.5,z),(4.289,h,2.892),K)
                d.box((x,h+.033,z),(4.351,.086,2.975),clr if charged else D)
                for j in range(7):
                    y=h-.45-.586*j
                    for p in range(6):
                        x0=x-1.732+p*.682
                        c=dark if (p+j)%4 or not charged else clr
                        d.box((x0,y,z+1.468),(.532,.143,.042),c)
                d.box((x+1.753,h+.052,z),(.164,.13,2.989),clr)
                for j in range(3):
                    d.box((x-1.357+j*.954,h+.315,z),(.72,.62,2.07),D)
                    d.box((x-1.357+j*.954,h+.644,z),(.726,.071,2.082),dark)
            # Strengthen the receding steel horizon with service lights.
            for j in range(7):
                x=6.1+j*6.956
                h=8.7+1.92*((j+1)%3)
                z=-51.6-j*.83
                d.box((x,h*.5,z),(6.74,h,3.222),K)
                for l in range(5):
                    d.box((x,h-.43-l*.832,z+1.641),(5.74,.125,.044),dark if l%3 else clr)
                for k in range(4):d.box((x-2.66+k*1.66,h-.82,z+1.641),(.462,.144,.073),lit if (j+k)%5==0 and charged else dark)
            # Brass contact rail under the express line.
            d.box((21,5.93,-11.23),(34.9,.044,.061),GOLD if charged else dark)
    if charged:
        for i in range(9):
            x=5.7+4.768*i
            h=5.93+(i%4)*1.127
            z=-29.77-(i%3)*3.82
            j=int((dt*2.479+i*2)%7)
            p=(int(dt*1.312)+i*3)%6
            d.box((x-1.732+p*.682,h-.45-.586*j,z+1.512),(.47,.115,.03),lit)
    # High-speed line. The centre of the ravine stays clear of moving trains.
    train(d,16.5+.116*t+2.7*max(0,t-13.57)+(2.67 if side>0 else 0),6.108,-11.8,.686,W,K,4)
    smog(d,36.7,15.38,-62,.53,t,K)
    for j in range(2 if side==-1 else 3):
        for i in range(24):
            with d.group((4.28+i*1.04,0,-4.49-j*1.832),scale=(1,1.27,1)):tread(d,clr if dt>.13+j*.084+i*.025 else dark)
    for bank in [-1,1]:
        for row in range(4):
            z=10.37+row*5.48
            n=3 if row==0 else 4
            for j in range(n):
                x=14.4+bank*(5.39+1.01*j)
                with d.group((x,0,z),(0,-bank*.346*row,0),(1.04,.724 if row==2 and bank<0 else .566+row*.228,1.24)):
                    tread(d,clr if dt>0 else dark)
                    if dt>0:
                        d.box((.114,.217+.192*(int((t*4+j+row)%11)),.583),(.139,.093,.029),W)
            for j in range(5):
                x=14.4+bank*(5.21+j*.49)
                d.box((x,.239,z+1.36),(.249,.476,.728),GOLD if j%3 else clr)
                d.box((x,.501,z+1.36),(.248,.052,.558),D)
                d.box((x,.313,z+1.742),(.179,.111,.052),dark)
                d.box((x,.096,z+2.55),(.095,.051,1.62),clr if dt>.081 else dark)
            for j in [-1,1]:
                x=14.4+bank*(4.96+2.67*(j>0))
                with d.group((x,0,z+3.52),scale=(1.,.64 if row==1 and bank<0 else 1.,1.)):
                    with d.model(('pc-bus',side)) as new:
                        if new:
                            d.cyl((0,.692,0),.208,1.384,D,16)
                            d.cyl((0,.732,0),.218,.731,dark,16)
                            for yy in [.183,.462,.978,1.326]:
                                d.cyl((0,yy,0),.231,.069,clr if yy<.86 else GOLD,16)
                            d.cyl((0,1.4,0),.128,.116,D,12)
    for j in range(2):
        x=14.4+(-1)**j*6.512
        z=20.28+j*8.185
        if side<0:
            if j==0: mast(d,x,0,z,.38,K)
            else:furnace(d,x,z,.272,K,clr)
        else:
            with d.group((x,0,z),scale=.438):heat_sink(d,clr)
        for k in range(3):d.box((x-1.12+.52*k,.784,z-3.38),(.44,1.478,.972),dark)
    # Gearboxes power the longitudinal running gear alongside the six racks.
    for i in [0,1]:
        x=20.678+i*1.632
        d.box((x,1.09,3.55),(1.644,1.098,.23),D)
        d.box((x,.41,3.55),(1.373,.832,.21),dark)
        shaft(d,x,1.31,3.784,.809,clr,(-1)**i*.73*t+i*.17454)
    # Insulated feeder currents travel along the actual three sagging cables.
    if dt>0:
        for i in [1,2,3]:
            x=7.62+i*8.6
            for j in range(3):
                u=(t*.481+.237*j+.323*i)%1
                y=6.39+i+j*.7+u-3.68*u*(1-u)
                d.box((x-8.6+8.6*u,y,-8.782),(.286,.111,.089),W,(0,0,atan2(1-3.68*(1-2*u),8.6)))
    for k in range(4):
        x=32.881+3.79*k
        with d.group((x,0,-2.2),scale=(.459,1.267+.268*k,.775)):hall(d,clr)

def draw(d,t,side):
    """Public entry point. Camera, core artwork and flags belong to the master shot."""
    with d.group(scale=(side,1,1)):
        district(d,t,side)
    core(d,t,side)
    wings(d,t,side)
