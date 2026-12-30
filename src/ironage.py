"""1949–2025. One calibrated floor and one uninterrupted comparison after the hook.
Time is local to this 18-second reel. Annual anchors are true observations.
"""
from letterpress import *
import foundry
import iron_plate as plate
import iron_yard as yard
from steel import grip

CUTS=[2.4]
RUN=18.
SERIES=dataset('iron')
METRIC=SERIES['tonnes_per_full_casting']
ANNUAL={y:(c,a) for y,c,a in SERIES['annual']}
assert list(ANNUAL)==list(range(1949,2026))
assert next(y for y,(c,a) in ANNUAL.items() if c>a)==1993
assert next(y for y,(c,a) in ANNUAL.items() if c>=100000000)==1996

# Exact holds at the years called out in the history. Other years occupy
# consecutive intervals. Easing is confined to each movement between observations.
KEYS=((5.462,1949),(6.421,1960),(7.296,1970),(8.19,1980),(9.19,1990),
      (9.43,1991),(9.81,1992),(10.19,1992),(10.96,1993),(11.4,1993),
      (11.697,1994),(12.053,1995),(12.23,1995),(12.588,1996),
      (13.062,1996),(13.696,2000),(14.84,2010),(15.937,2020),
      (16.52,2025),(17.50,2025))


def observation(t):
    val=1949.
    for (a,i),(b,j) in zip(KEYS,KEYS[1:]):
        if t<a:break
        val=mix(i,j,ramp(a,b,t))
        if t<b:break
    y=int(val)
    z=min(2025,y+1)
    offset=val-y
    step=offset
    # Published year marks have no synthetic numbers; only physical transport
    # in the yard progresses between them.
    f=sm(.153,.726,offset)
    if y==1992:
        step=sm(.01,.975,offset)
        f=sm(.602,.824,offset)
    display=y if f<.5 else z
    a,b=ANNUAL[y],ANNUAL[z]
    units=tuple(mix(i,j,step)/METRIC for i,j in zip(a,b))
    return val,y,z,f,display,units


def amount(tonnes):
    if tonnes%10000==0:return f'{tonnes//10000:,}'.replace(',',' ')
    return f'{tonnes/10000:,.1f}'.replace(',',' ')


def camera_move(d,t):
    # Low over the casting after the hook. End in a mirrored overhead view.
    pull=ease(2.57,4.03,t)
    approach=sm(4.945,6.376,t)
    cross=ease(8.384,9.856,t)
    high=sm(13.616,14.986,t)
    far=sm(13.282,14.704,t)
    slow=sm(14.603,16.86,t)
    x=-89.4*far+1.46*slow
    z=-12.18+16.85*approach-3.84*cross-49.90*high+1.97*slow
    anchor=lerp((-2.73,.525,yard.Z0+.145),(x,0,z),pull)
    alpha=mix(.251,.686-.072*approach+.221*cross-.151*high+.019*slow,pull)
    yaw=-.832*(1-pull)+.022*high
    crane=sm(13.023,14.75,t)
    dist=mix(sqrt(6.46+sm(2.4,3.75,t)*4),sqrt(123+24.37*approach-20.76*cross+262.41*crane+11.28*slow),pull)**2
    roll=-.081*(1-pull)-.034*high
    direction=ry(yaw)@np.array((0.,sin(alpha),cos(alpha)))
    # A near plane following the boom prevents z-fighting on the coplanar
    # millimetre-scale trim at the far end of the shot.
    d.camera(anchor+dist*direction,anchor,34-5*far,roll,near=max(.15,dist*.075))


def stencil(d,s,x,z,w,h,c,face='900'):
    k,r=plate.glyph(d,s,face,380 if len(s)>1 else 550)
    d.decal(k,(x,.031,z),w,h,c,(-pi*.5,0,0))


def first_print(d,t):
    u=1-ease(5.209,5.491,t)
    if u<.002:return
    with d.group((-26.37,0.,.284),scale=(u,1,u)):
        stencil(d,'约',-13.91,-1.92,3.14,3.6,K)
        stencil(d,'1',-9.88,-1.92,4.123,10.7,R,'bar')
        stencil(d,':',-5.11,-1.92,2.39,7.61,K,'bar')
        stencil(d,'448',5.94,-1.92,15.221,10.743,B,'bar')
        d.box((0,.016,5.618),(28.4,.06,.231),GOLD)
        stencil(d,'每块钢锭代表15.8万吨',0,9.475,26.7,3.22,K)
    # A short stencilled pointer identifies the very first pour.
    for i in range(4):
        d.box((-yard.X0,.006,yard.Z0+1.54+i*.85),(.163*u,.061,.537),R)


def long_shot(d,t):
    year,a,b,flip,display,units=observation(t)
    d.sky(W);d.sun((-.398,.829,.334))
    camera_move(d,t)
    yard.platform(d)
    yard.structures(d,t,year)
    for s,n in zip((-1,1),units):yard.bed(d,s,n,t<3.434,t)
    yard.outbound(d,t,year)
    if t<4.28:
        with d.group((-yard.X0-21*sm(3.076,3.95,t),1.783+27.31*sm(2.76,3.717,t),yard.Z0-7.1*ease(3.16,4.2,t)),(0,-.106,0)):
            grip(d,t,K,R)
    if t<5.492:first_print(d,t)
    # The steel yard dims but its year drum stays in the same optical register
    # as the first electric lights. One tiny furnace window survives the edit.
    dusk=sm(17.224,17.984,t)
    if dusk:
        d.overlay(K,dusk)
        d.disk(440,734,13,FIRE,dusk*.12,n=12)
        d.disk(440,734,6,HONEY,dusk*.33,n=10)
        d.disk(440,734,2.8,CREAM,dusk,n=8)
    cn,us=map(amount,ANNUAL[display])
    if 1949<display<2020:
        cn,us=(f'{n/10000:,.1f}'.replace(',',' ') for n in ANNUAL[display])
    caption='粗钢年产量 · 万吨'
    if t>=17.384:
        reverse=(2025,2010,1990,1970,1950,1949)
        f=5*clamp((t-17.384)/.558)
        i=min(4,int(f))
        a,b,flip=reverse[i],reverse[i+1],sm(0,.945,f-i)
        cn=us=''
        caption='年发电量' if t>17.898 else ''
    plate.header(d,a,b,flip,cn,us,caption,1-ease(3.302,3.851,t))


def scene(d,t):
    t=min(RUN,max(0.,t))
    if t<CUTS[0]:
        foundry.hearth(d,23.23+(26.08-23.23)*t/CUTS[0])
    else:
        long_shot(d,t)
    if abs(t-CUTS[0])<.236:
        foundry.hook(d,26.08+t-CUTS[0])
