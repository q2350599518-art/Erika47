"""The open hearth, the pouring trough and their common unit in the yard."""
from blocks import *
from steel import man,ingot
from works import truss,mast,chimney,gantry,furnace,cable,smog
from barrier import thermal
from hist_bridge import web
def stream(d,t,mouth=False):
    # Perspectival channels and a rolling front in the open pouring trough.
    extent=.57+ease(23.208,24.319,t)*4.79
    for sign in [-1,1]:
        x=1.186*sign
        d.box((x,.042,2.716),(.258,.582,5.567),(K,D,GRAY))
        d.box((x-.106*sign,.336,2.738),(.074,.032,5.628),MELT)
        for j in range(8):
            d.box((sign*1.307,.096,.617+j*.661),(.206,.379,.151),(K,D,CAST))
    d.box((0,-.071,2.77),(2.15,.08,5.604),GRAY if t<23.355 else K)
    for i,c in enumerate((R,MELT,HONEY,CREAM)):
        h=(.09+i*.038)*(.1+.9*sm(23.23,23.68,t))
        half=1.06-i*.149
        d.box((0,.5*h,extent*.5-.134),(2*half,h,extent-.14*i+.64),c)
    for i in range(25) if t>23.613 else []:
        z=((t-23.23)*(3.5+(i%6)*.531)+i*1.3486)%5.7
        if z>extent-.35:continue
        x=.918*sin(i*1.42456)+.043*sin(z*10+i);s=.026+.055*sin(i*.749)**2
        length=min(1.43+.21*sin(1.56*i),extent-z-.21)
        if length<.01:continue
        c=(GOLD,CREAM,FIRE,HONEY,MELT)[i%5];k=.218-.094*x*x
        d.tri((x,k,z-.324),(x+s,k+.005,z+.041),(x+.231*s,k,z+length),c)
        d.tri((x-.26*s,k,z-.324),(x,k,z+length),(x-.4*s,k+.005,z+.06),c)
    if mouth:return
    with d.group((0,-.461,5.342),scale=.951):
        ingot(d)
        d.box((0,.741,.013),(2.04,.144,.833),MELT if t<24.65 else R)
        for side in (-1,1):
            d.box((0,.77,.481*side),(2.469,.211,.124),(K,CAST,D))
            d.box((1.137*side,.745,0),(.195,.194,1.012),K)
        if t<24.911:
            p=sm(24.18,24.65,t)
            if p>0:d.box((0,.816,0),(p*2.03,.03,.842),CREAM if p<.898 else HONEY)
    # Pairs of angular sparks emitted by the lip, with gravity.
    if t<23.33:return
    for j in range(17):
        a=((t-23.23)*1.818+j*.719)%1
        z=.236+1.126*a
        x=(-1)**j*(.21+.321*sin(j*7.23)+.533*a)
        y=.273+a*(1.56+.291*sin(j*9.15))-2.19*a*a
        if y>.171:d.beam((x,y,z),(x-.046,y-.042+.11*a,z-.06),.018,CREAM if j%2 else MELT)
def hearth(d,t,mouth=False):
    s=sm(23.23,24.961,t)
    rise=ease(23.939,25.337,t)
    travel=ease(23.21,24.97,t)
    back=sm(25.05,26.46,t)
    d.sky(W);d.sun((-.63,.81,.381))
    eye=bez((0,.307,1.927),(.542,.53,4.6),(1.133,.97,8.95),(.474,1.86,11.366),travel)
    eye+=np.array((1.497,.165,.771))*back
    aim=lerp((.158,.219,0),(-.174,1.655,3.178),s)
    aim+=np.array((.484,.051,0))*back
    d.camera(eye,aim,35.6,-.064*rise+.028*back)
    if not mouth:d.box((0,-.696,0),(230,.361,200),W)
    diag(d,(-32,4,-14),(20,9,-14),(0,-1.43,0),PAPER)
    diag(d,(-25,1,-12),(18,4,-12),(0,-6.43,0),R)
    with d.group((0,-.087,0)):
        truss(d,0,1.352,-1.111,36,.45,K,21,.057,.28)
        for i in range(3):
            x=-8.2+i*.928
            chimney(d,x,-4.26,6.33+i*.893,K,R,.322)
        for x in [-11.83,10.47]:
            furnace(d,x,-7.612,.45,K,R)
        gantry(d,-5.722,-2.617,.466,K)
        for s in [-1,1]:
            d.box((s*3,.476,-.425),(3.17,1.963,1.308),A)
            for i in range(7):d.box((s*(1.75+i*.482),.674,.245),(.276,1.281,.088),K)
            d.box((s*3,1.53,-.415),(3.37,.109,1.282),R)
        for x in (-6.415,6.455):
            d.box((x,1.36,2.51),(.244,5.412,.565),K)
            d.beam((x,-.1,2.51),(x*.651,3.55,2.51),.109,R)
    gap=.35+.199*sm(23.247,23.746,t)
    with d.group((0,gap,0)):
        d.box((0,.407,0),(6.438,.864,1.072),(K,K,D))
        d.box((0,.16,.51),(7.002,.043,.132),GOLD)
        d.box((0,.84,0),(6.74,.073,1.26),K)
        for j in [-1,1]:
            d.box((1.36*j,-.136,.313),(.43,1.553,.822),K)
            d.rod((1.38*j,.49,.357),(1.38*j,.49,.81),.15,GOLD,12)
    thermal(d,gap,1,t)
    d.box((0,-.248,-.281),(4.88,.457,1.78),R)
    stream(d,t,mouth)
    if mouth:
        d.box((0,-.743,-.65),(25,.455,1.28),CAST)
        d.overlay(WINE,.098)
        return
    # The date stands well behind the welder and in front of the far works.
    headline(d,'1949',(.194,3.382+.134*rise,-2.869),9.945,3.543,K,(0,.048,.064),1.109,face='bar')
    with d.group((-2.198,-.324,4.228),(0,.102,0),1.924):
        h=1.33-.223*ease(24.32,25.201,t)
        x=.716+.099*sm(24.43,25.2,t)
        d.path([(x-.39,-.331,.279),(x,h,.267),(x-.167,h+.197,.262)],.051,K,8)
        d.rod((x-.231,.11,.279),(x-.188,.356,.279),.1,CAST)
        man(d,t,hand=(x,h,.271),pose=.322,look=-.084+.14*sm(24.91,25.889,t),goggles=True)
    # A tapped and cooled specimen is revealed as the mould is drawn forward.
    if t>24.584:
        u=sm(24.584,25.376,t)
        with d.group((0,-.44+.621*u,5.429+.063*u),scale=.928):
            ingot(d)
            d.box((0,.689,0),(1.961,.032,.784),HONEY if u<.55 else W)
            d.box((0,.42,.531),(2.083,.049,.023),R)
    d.overlay(WINE,.098*(1-sm(23.24,23.755,t)))
def hook(d,t):
    # Articulated yoke crosses the lens at the cut, along the same axis in both fields.
    web(d,t,26.08,15611,.046,0)
    a=(t-26.08)/.672
    if abs(a)>=.75:return
    x=960-15611*(t-26.08)
    d.line((x-174,0),(x-140,440),23,K);d.line((x+95,0),(x+131,440),23,K)
    d.line((x-98,0),(x-67,440),9,GOLD)
    for h in range(26):
        angle1=-.143+pi*1.64*h/26;angle2=-.143+pi*1.64*(h+1)/26
        d.line((x+158*cos(angle1),723+177*sin(angle1)),(x+158*cos(angle2),723+177*sin(angle2)),34+h*3.241,K)
    d.line((x-3,261),(x-12,594),92,K)
    d.poly([(x-223,289),(x+236,289),(x+161,546),(x-159,546)],K)
    for j in range(5):d.line((x-148+j*70,342),(x-87+j*70,465),29,GOLD)
    d.disk(x,441,48,K,n=16)
    d.disk(x,441,23,HONEY,n=8)
def billet(d,side):
    """Reuse V1 chamfered casting. Print the national mark across the step, not a second scale."""
    with d.model(('billet2',side)) as once:
        if not once:return
        ingot(d,B if side>0 else R)
        c=B if side>0 else R
        d.box((0,.681,0),(2.069,.017,.807),c)
        d.box((0,.699,-.27),(2.075,.011,.151),ICE if side>0 else W)
        d.box((0,.317,.548),(2.18,.341,.041),c)
        for sg in [-1,1]:d.box((1.21*sg,.705,0),(.042,.03,.83),K)
        d.box((0,-.046,.016),(2.77,.069,1.146),K)

