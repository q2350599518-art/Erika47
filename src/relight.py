"""Three returns after the Ascend relay closes. Local frame 0 = master 7946.
The 51st and 99th frame changes land on attacks in the supplied music.
No captions or sound layers. Night exposures are private copies of the earlier dies.
"""
from letterpress import *
from works import chimney,truss,train
import iron_yard as yard
import power_country as country
import flight as city
from blocks import cabinet

CUTS=[51/60,99/60]
LENGTH=158/60


def blackout(d,key,build,lit):
    """Reprint a daytime die in dark inks without mutating shared mesh data."""
    if lit:
        build()
        return
    with d.model(('reprise/unlit',key)) as bake:
        if not bake:return
        build()
        raw,_=d.bake()
        dark=np.full(len(palette),D,dtype='f4')
        dark[[SOOT,K,D]]=K
        dark[[R,A,FIRE,MELT]]=WINE
        if isinstance(key,tuple) and key[0]=='city':
            dark[[R,A,FIRE,WINE]]=D
        dark[[W,ICE,GOLD,GRAY,CREAM,HONEY]]=CAST
        dark[[B,COBALT]]=NAVY
        data=raw.copy()
        data[:,6:]=dark[raw[:,6:].astype('i4')]
        for a in d.bucket:a.clear()
        d.bucket[1].append(data)


def dusk(d,x,y,z,r,f):
    """Three asymmetrical ink passes behind the working silhouettes."""
    d.sky(WINE)
    d.sun((-.38,.69,.58))
    with d.group((x,y,z)):
        diag(d,(-170,-33,0),(170,11,0),(0,-82,0),K)
        diag(d,(-170,-26,0),(170,29,0),(0,-21,0),A)
        diag(d,(-170,-21,0),(170,34,0),(0,-3,0),R)
        diag(d,(-170,-11,0),(170,44,0),(0,-1,0),R)
        city.disc(d,(0,0,1),r,WINE,80)
        if f>0:
            city.disc(d,(0,0,1.1),r*sm(.0,.88,f),FIRE,80)
            if f>.135:city.disc(d,(0,0,1.2),r*.933*sm(.135,1.,f),HONEY,80)
            if f>.272:city.disc(d,(0,0,1.3),r*.907*sm(.272,1.,f),W,80)
    # A common rhythm of distant sheds beneath both skies.
    with d.model(('reprise/silhouette',z)) as bake:
        if bake:
            for i in range(-12,13):
                q=i*4.12
                h=7+5.6*cos(i*18.31)**2
                d.box((q,h*.5,z+9.24),(4.38,h,3.47),K)
                if i%2:
                    chimney(d,q,z+9.34,h+4.6,K,A,.339)
                    chimney(d,q+1.2,z+9.24,h+3.3,K,A,.237)
                for j in range(4):
                    d.box((q-1.32+j*.768,h-1.93,z+11.),(.475,.55,.094),A if j%3 else R)


def surge(d,pts,head,width,trail=1.75,ember=R):
    """A bright runner and a held red conductor follow the physical wire."""
    if head<=0:return
    total=len(pts)-1
    h=head*total
    for i in range(min(total,ceil(h))):
        a,b=pts[i],pts[i+1]
        v=clamp(h-i)
        if v<.001:continue
        edge=b if v==1 else lerp(a,b,v)
        d.beam(a,edge,width,ember)
        if i+1>=h-trail:
            p=lerp(a,b,clamp(h-trail-i))
            d.beam(p,edge,width*1.28,MELT)
        if i+1>=h-.67:
            p=lerp(a,b,clamp(h-.67-i))
            d.beam(p,edge,width*1.66,CREAM)


def sparks(d,x,z,t,seed):
    # Bright flakes rise with the first tap, then fall on ballistic arcs.
    if t<=0:return
    for j in range(26):
        age=t-(.014*(j%7))-.155*(j//13)
        if age<=0:continue
        a=seed+j*1.79463
        vel=np.array((5.987*sin(a),5.91+7.15*cos(4.6*a)**2,3.88*cos(a)+1.73))
        p=np.array((x+.64*sin(a*2.),.83,z))+vel*age
        p[1]-=21.44*age*age
        if p[1]<.34:continue
        vel[1]-=42.88*age
        d.beam(p,p-vel*(.017+.028*(j%4)/4),.034+.033*(j%3)/3,CREAM if j%3 else MELT)


def mill(d,f):
    """The same three-bay rolling shed as 1949, seen now from the hot side."""
    u=clamp(f/51.)
    boom=sm(.01,.94,u)
    eye=lerp((-2.64,5.777,18.768),(2.825,6.944,25.411),boom)
    aim=lerp((.057,2.497,1.631),(2.187,5.111,-2.278),boom)
    d.camera(eye,aim,47.4-4.9*boom,.049-.078*boom,.175,340)
    dusk(d,-9.3,13.35,-27.57,10.61,sm(1,30,f))
    d.box((0,-.38,0),(160,.724,160),K)
    # Same source casting hall on three terraces of the works.
    for i in (-2,-1,0,1,2):
        x=i*16.58
        v=f-(12.4+10.4*i)
        with d.group((x,0,-abs(i)*1.381)):
            blackout(d,('mill',i),lambda:yard.shop(d,0,0,-1,1,i,f/60 if v>0 else 0.),v>0)
            if v>0:
                for k in range(4):
                    h=(2.6,4.031,6.25,7.919)[k]
                    q=sm(k*2,9+k*2,v)
                    if q>0:
                        d.cyl((-1,h,-4),(.784*(2.99 if k<2 else 2.663-1.04*(k-2))),.114*q,MELT,18)
                for j in (-1,0,1):
                    a=v-3.7*j
                    if a<=0:continue
                    pos=.944+4.264*j
                    k=sm(0.,6.,a)
                    d.box((pos,.614+.39*k,5.41),(2.66,1.33*k,.103),FIRE)
                    d.box((pos,.611+.36*k,5.487),(2.393,1.057*k,.068),MELT)
                    d.box((pos,.611+.33*k,5.544),(2.044,.839*k,.064),CREAM)
                    if abs(i)<2:sparks(d,pos,5.599,a/60.,i*11+j*.3)
    # Eighteen tracks begin at the same red comb as the Huawei faceplate.
    for j in range(18):
        h=j-8.5
        x=.921+h*.66
        q=x+h*.156
        z0=6.21+abs(h)*.103
        begin=(x,.096,5.421)
        turn=(x,.096,z0)
        corner=(q,.096,z0+abs(h)*.24)
        end=(q,.096,18.6)
        d.path([begin,turn,corner,end],.091,WINE,4)
        for p1,p2 in ((begin,turn),(turn,corner),(corner,end)):
            d.beam(p1,p2,.139,R)
        p=((f*.035-.011*abs(h)+.229)%1)
        z=5.474+12.8*p
        xx=mix(x,q,ramp(z0,z0+abs(h)*.24,z))
        d.box((xx,.148,z),(.191,.049,.912),FIRE)
        d.box((xx,.226,z+.158),(.177,.086,.397),CREAM if j%4 else HONEY)
    # The casting bed takes the same travelling light as the three doors.
    for j in (-1,0,1):
        for i in range(4):
            x=-10.59+j*3.05
            v=f-17.-j*3-i*1.4
            with d.group((x,.126,5.91+i*1.431)):
                blackout(d,'casting',lambda:yard.casting(d,-1,True),v>0.)
                if v>0.:
                    d.box((0,.738,0),(2.032,.032,.731),MELT if v<17. else FIRE)
                    if v<6.:d.box((.8-.28*v,.792,0),(.37,.041,.578),CREAM)
    # Feeder exits frame right in the same direction as the first city line.
    with d.group((11.85,0,-.21),scale=.174):
        with d.model('flight.pylon') as make:
            if make:city.pylon(d)
    for j in range(2):
        line=[(2.84+22*u,9.94+2.457*j+u*2.23-4.77*u*(1-u),-.067) for u in np.linspace(0,1,23)]
        d.path(line,.063,K,5)
        surge(d,line,(f-31-j*1.78)/18.,.156,2.65,FIRE)
    d.overlay(K,.21*(1-sm(1,21,f)))


def grid(d,f):
    """Loaded lines propel the old city from left to right under the pylons."""
    u=f/48.
    eye=(-15.72+15.78*u,8.235+1.902*u,48.581+7.9*u)
    aim=(-8.198+17.45*u,14.084-1.405*u,-3.951)
    d.camera(eye,aim,38.47+.947*u,-.042+.067*u,.217,340)
    dusk(d,-17.,23.1,-81,21.75,.998)
    d.sun((-.46,.806,.366))
    d.box((0,-.54,0),(260,1.,220),K)
    wave=-43.8+2.36*f
    water(d,wave,f)
    # Original electrical chapter housing, turbine hall and wind park.
    for row in range(3):
        for k in range(16):
            x=-62.+k*8.27+row*1.53
            y=.689+.436*row+.33*sin(k*4.518+row*6.13)
            kind=(row*3+k)%7
            with d.group((x,0,-16.45-13.72*row),scale=(1.24,y,1.01)):
                blackout(d,('city',kind),lambda:country.wall(d,-1,kind),wave-7.52*row>x+3.15)
    for k in (-1,0,1):
        x=21.16*k
        if k==0:
            with d.group((4.58,0,-7.27),scale=.729):
                blackout(d,'stacks',lambda:country.thermal(d,-1),wave>3.72)
                for i in (-1,0,1):country.stack_plume(d,i*3.41,15.966+i*1.04,-1.87,f/60+i)
        else:
            with d.group((x,0,-7.73),scale=.782):
                blackout(d,'reactor',lambda:country.reactor(d),wave>x)
        for j in range(2):
            with d.group((x+6.27+j*7,0,-10.917),scale=.917):
                country.rotor(d,f/60,j+1.5*k)
    # A short commuter train and the red contact strip over the bridge.
    with d.model('reprise/line') as yes:
        if yes:
            d.box((0,3.077,5.19),(137,.683,2.08),K)
            d.box((0,3.008,6.33),(137,.14,.17),WINE)
            for i in range(-9,10):
                x=i*7.1
                d.box((x,1.41,5.322),(.775,2.818,1.557),K)
                for side in (-1,1):
                    d.beam((x,1.136,6.063),(x+side*2.021,2.963,6.063),.279,K)
    if wave>-49:
        d.box((.5*(wave-49),3.008,6.443),(wave+49,.101,.167),FIRE)
    train(d,-29.768+1.081*f,3.434,5.442,1.13,W,A,6)
    pole=.292
    for n in (-2,-1,0,1,2):
        x=n*30.8-3.68
        z=7.74-n*3.882
        with d.group((x,0,z),scale=pole):
            with d.model('flight.pylon') as yes:
                if yes:city.pylon(d)
        for k,(h,b) in enumerate(((59,14),(72,10),(86,14))):
            for s in (-1,1):
                a=x+s*b*pole
                if wave>a:d.ball((a,h*pole,z),.195,CREAM if k else MELT,7)
                if n==2:continue
                arc=[(a+30.8*p,h*pole-10.38*p*(1-p),z-p*3.882) for p in np.linspace(0,1,24)]
                d.path(arc,.081,K,6)
                surge(d,arc,(wave-a-2.17*k)/30.8,.218,3.,FIRE if s>0 else R)
    d.overlay(K,.083*(1-sm(0.,19.,f)))


def water(d,wave,f):
    # The city lights and the white train reflect off a split-ink river.
    d.box((0,-.055,22.74),(170.,.156,26.27),D)
    with d.model('reprise/water') as fresh:
        if fresh:
            rng=random.Random(785)
            for i in range(280):
                d.box((rng.uniform(-46,46),.044,rng.uniform(9.72,31.)),
                      (rng.uniform(.24,3.87),.021,rng.uniform(.034,.18)),K)
    for j in range(-12,13):
        x=j*3.72
        if x>wave:continue
        with d.group((x+.19*sin(f*.142+j),0,10)):
            with d.model(('reprise/ripple',j%5)) as fresh:
                if fresh:
                    rng=random.Random(j%5)
                    for i in range(15):
                        k=rng.uniform(.228,2.97)
                        a=rng.uniform(0.,16.)
                        d.box((rng.uniform(-1.44,1.44),.074+.002*i,a),
                              (k,.015,rng.uniform(.083,.251)),
                              (A,R,HONEY,CAST,WINE,WINE)[rng.randint(0,5)] if i%3 else WINE)
    for i in range(28):
        x=-29.768+1.081*f-.76*i
        z=10.174+.54*sin(i*.683+f*.072)
        d.box((x,.16,z),(.729,.024,.154),HONEY if i%3 else W)


def room(d,f):
    """Live power follows the two copper rails and climbs the fronts of the racks."""
    u=clamp(f/59.)
    push=clamp((f-37.)/22.)**2
    eye=(-.317+.84*u-.612*push,1.296+1.231*u,16.818-10.945*u-10.74*push)
    aim=(.084-.864*u+.688*push,2.176+.621*u,-2.33-12.64*u-10.82*push)
    d.camera(eye,aim,55.46-9.47*u-15.31*push,.031-.082*u+.129*push,.078,180)
    d.sky(NAVY)
    d.sun((-.49,.791,.457))
    with d.model('reprise/room') as new:
        if new:
            d.box((0,-.211,0),(29.,.416,100.),K)
            d.box((0,5.438,-7.),(31.,.16,63.),D)
            d.box((0,2.58,-16.8),(16.73,7.18,.47),B)
            for j in range(-3,4):
                # These seven ribs converge at the same rightward vanishing point
                # as the cool flag field after the cut.
                a=2.46+j*.621
                b=2.46+j*.119
                d.quad((-6.5,a-.144,-16.39),(6.5,b-.029,-16.39),
                       (6.5,b+.029,-16.39),(-6.5,a+.144,-16.39),COBALT)
            # A glimpse of the other side's foundry through the end of the aisle.
            for x in (-1.8,1.5):
                with d.group((x,0,-15.83),scale=.102):
                    yard.shop(d,0,0,1,1,0,0)
            truss(d,0,.63,-15.12,7,.132,K,27,.024,.088)
            for k in range(28):
                z=16.73-k*1.39
                d.box((0,.017,z),(3.848,.029,.035),CAST)
                if k%2==0:
                    d.box((0,4.849,z),(9.27,.38,.28),K)
                    d.box((0,4.643,z),(6.1,.065,.26),CAST)
                    for s in (-1,1):
                        d.beam((s*1.827,4.92,z),(s*1.055,4.277,z),.119,K)
                        d.box((s*1.628,4.331,z),(.285,.132,.343),GOLD)
            for s in (-1,1):
                d.box((s*1.46,.078,0),(.842,.106,96.61),D)
                d.box((s*1.943,.185,0),(.483,.363,96.61),K)
                d.box((s*1.748,4.379,-3),(.461,.339,65.7),K)
                for k in range(4):
                    d.box((s*(1.18+k*.188),.16,0),(.109,.108,96.61),WINE)
                    d.box((s*(1.527+k*.138),4.461,-3),(.097,.183,65.7),WINE)
    head=16.67-.867*f
    for s in (-1,1):
        for j in range(4):
            z=head+.33*j+.499*s
            if z<17.8:
                for y in (.219,4.191):
                    x=s*((1.18+j*.188) if y<1 else (1.527+j*.122))
                    d.box((x,y,(z+18.07)*.5),(.092,.067,18.07-z),FIRE if j%2 else A)
                    d.box((x,y+.032,z),(.128,.105,1.313),W if j%2 else MELT)
        for i in range(22):
            z=13.097-i*1.296
            if z>eye[2]+.82:continue
            age=(z-head)-s*.95
            with d.group((s*2.655,2.392,z),(0,-s*1.509,0)):
                on=age>0
                blackout(d,'rack',lambda:cabinet(d,-1,on,True),on)
                if not on:continue
                lit=clamp(age/5.772)
                n=ceil(lit*16)
                with d.model(('reprise/lights',n,i%3)) as make:
                    if make:
                        for j in range(n):
                            y=(j-7.5)*.24
                            d.box((-.386,y,.89),(.131,.082,.03),CREAM if j%3 else MELT)
                            for k in (0,1,2,3):
                                d.box((-.126+k*.121,y,.888),(.076,.061,.023),FIRE if (j+k)%4 else HONEY)
                            if j%4==1:
                                d.box((-.038,y+.087,.891),(.853,.031,.023),FIRE if i%3 else HONEY)
                        d.box((0,2.152,.843),(.998,.073,.046),CREAM if i%3==1 else FIRE)
                if lit<1:
                    d.box((0,-1.86+lit*3.74,.908),(1.06,.06,.052),CREAM)
                if i%2==0:
                    d.box((0,2.236,2.524),(.143,.076,3.334),PAPER if i%4==0 else FIRE)
    d.overlay(K,.134*(1-sm(0,18,f)))


def scene(d,t):
    f=max(0.,min(t,LENGTH))*60
    if t<CUTS[0]:mill(d,f)
    elif t<CUTS[1]:grid(d,f-51)
    else:room(d,f-99)
