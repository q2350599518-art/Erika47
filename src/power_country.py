"""Electric districts. The two horizons share the same camera and physical ground plane."""
from letterpress import *
from works import chimney, truss, mast, cable, train
import flight as F
import voltage as V

# The steel chapter hands a single amber speck to the central window of this house.
WINDOW = np.array((-39.31465575, 0., -1.72903129))
PORTAL_X = -12.16
PORTAL_Z = 32
SPAN = 32.
SCALE = .39

def outskirts(d):
    """Successive inked ridges. Only the closest river carries etched white reflections."""
    rng=random.Random(1295)
    for side,dark,ink,light in [(-1,WINE,A,R),(1,NAVY,B,COBALT)]:
        x=side*340
        d.box((x,-.53,-30),(680,1,520),K)
        # The skyline is deliberately split along the spine of a common transmission tower.
        d.quad((0,-95,-580),(x*2,-95,-580),(x*2,325,-580),(0,325,-580),dark)
        d.quad((0,-60,-470),(x*2,-60,-470),(x*2,186,-470),(0,82,-470),ink)
        d.quad((0,41,-450),(x*2,130,-450),(x*2,148,-450),(0,59,-450),light)
        d.quad((0,98,-447),(x*2,201,-447),(x*2,227,-447),(0,124,-447),dark)
        F.disc(d,(side*201,59,-420),44,PAPER if side<0 else ICE,92)
        for j,(z,k) in enumerate([(-314,ink),(-201,dark),(-160,K),(-96,D)]):
            edges=[]
            for i in range(80):
                x=i*side*(6.-j*.91)
                h=(4-j)*(.9+7*max(.2,1+sin(i*.28+j*1.3)*.71+cos(i*.69)*.34))
                h*=.76 if side>0 else 1.
                v=z+11*sin(x*.12)
                edges.append(((x,-.35,v+10),(x,h+rng.uniform(.4,4.5),v)))
            F.strip(d,edges,k)
        # Distinct vertical cut for the distant sawtooth industrial roofs.
        for i in range(60):
            w=rng.uniform(2.1,4.7)
            x=(i*3.8+2.5)*side
            h=(.67+.54*rng.random())*(9. if side<0 else 19.)
            d.box((x,h*.5,-77-rng.uniform(.6,3)),(w,h,7),K)
        for i in range(6):
            x=side*(i*12+3)
            d.path([(x+j*side*3.73,.029,21+sin(j*.44+i)*1.85+i*.87)
                    for j in range(8)],.047,CAST,4)
    # The returning edge of the red backdrop keeps the blue right-hand sky beyond
    # the ridge as the camera backs out through the village window.
    d.quad((-.003,-2.,-545),(-.003,-2.,-104),(-.003,96,-104),(-.003,298,-545),WINE)
    d.quad((-.015,-1.,-436),(-.015,-1.,-109),(-.015,18,-109),(-.015,82,-436),A)
    # Cut-in water and a causeway seen along the harbour side.
    d.box((88,.007,16),(176,.046,34),NAVY)
    for i in range(395):
        x,z=rng.uniform(2.1,85),rng.uniform(.5,32.)
        w=min(rng.uniform(.13,3.1),x*.67)
        c=K if i%4 else B if i%7 else ICE
        d.box((x,.045,z),(w,.04,rng.uniform(.034,.181)),c)
    # Lathe-turned insulators on rural telegraph poles.
    for i in range(8):
        x=-101+i*14.
        with d.group((x,0,1)):
            d.cyl((0,3.57,0),.118,7.16,K,9,r2=.079)
            d.box((0,6.87,0),(.19,.143,2.02),K)
            for s in (-1,1):
                d.beam((0,6.18,0),(0,6.88,s*.79),.061,K)
                d.cyl((0,7.,s*.91),.074,.235,GOLD,8)
                if i:cable(d,(-14,7.098,s*.91),(0,7.098,s*.91),1.24,.039,K,14)
    # Distant roadside fields follow the valley.
    for i in range(25):
        x=-6-i*4.
        edge=[((x-z*.061+.72*sin(z*.16),.006,z),
               (x-z*.061+.72*sin(z*.16)-.166,.006,z)) for z in range(-16,77,3)]
        F.strip(d,edge,D if i%3 else WINE)
    for j in range(17):
        z=1.12+j*4.26
        x=WINDOW[0]+17.4*(1-exp(-z*.047))
        w=3.2+.071*z
        d.box((x,.026,z),(w,.057,4.87),D,rot=(0,.5*exp(-z*.055),0))
        d.box((x+.45*w,.057,z),(.079,.02,4.89),CAST,rot=(0,.5*exp(-z*.055),0))

@lru_cache(None)
def homesteads():
    rng=random.Random(1972)
    pts=[]
    for j in range(-4,7):
        z=j*7.81+1
        for i in range(11):
            x=-5.2-i*10.23
            if rng.random()>.74:continue
            if abs(x-WINDOW[0])<9 and abs(z-WINDOW[2])<9:continue
            if z>0 and abs(x-(WINDOW[0]+17.4*(1-exp(-z*.047))))<6:continue
            if abs(x-PORTAL_X)<8 and z>0:continue
            if z>1 and abs(x+38)<6:continue
            pts.append((x,z,rng.uniform(-.36,.29),rng.uniform(.67,1.06),rng.uniform(0.,.16)))
    return tuple(pts)

def cottage(d):
    with d.model('pwr.cottage') as new:
        if new:
            d.box((0,1.13,0),(7,2.36,4),K)
            d.box((0,1.12,2.01),(6.92,2.24,.055),D)
            F.clay_roof(d,7.76,0,2.22,5.17,1.13)
            d.box((0,2.31,2.58),(7.94,.099,.093),WINE)
            d.box((1.91,2.77,-.1),(.52,2.16,.52),K)
            for i in (-3,-1,1,3):
                d.box((i*1.03,1.15,2.077),(.117,2.31,.145),K)
            d.box((1.5,.9,2.123),(1.25,1.8,.11),K)
            for i in (-2.,0.,2.44):
                d.box((i,1.28,2.146),(1.22,1.05,.029),K)
            for j in (-1,1):
                d.box((3.514*j,1.19,.64),(.041,.89,1.29),D)

def cottage_windows(d):
    with d.model('pwr.cottage_windows') as new:
        if not new:return
        for i in (-2.,0.,2.44):
            for x in (-.276,.276):
                F.billboard(d,i+x,1.28,2.17,.478,.82,HONEY if i>1 else CREAM)
            d.box((i,1.29,2.19),(1.13,.072,.06),K)
        for j in (-1,1):
            d.box((3.547*j,1.19,.64),(.02,.81,1.21),GOLD)

def commons(d):
    with d.model('pwr.road') as new:
        if not new:return
        outskirts(d)
        with d.group(WINDOW):
            F.village_house(d)
            for i in (-1,1):
                for k in range(11):
                    x=i*(1.22+k*.333)
                    d.beam((x,0,3.67),(x+.12*i,.95+.063*sin(2*x),3.67),.105,K)
                for h in (.35,.78):
                    d.beam((1.11*i,h,3.65),(4.86*i,h-.11,3.65),.11,WINE)
            # The glow is added independently of the cached wall below.
        for j,(x,z,a,s,delay) in enumerate(homesteads()):
            with d.group((x,0,z),rot=(0,a,0),scale=s):
                cottage(d)
                if j%17==5:
                    F.billboard(d,-2.,1.28,2.18,.71,.58,GOLD)
        rng=random.Random(101)
        for x,z in [(-45.,-2.),(-53.,-1.),(-35.1,-6.),(-30.,-5.1),(-20.,-13.)]:
            with d.group((x,0,z)):
                for p,q in [((0,0,0),(.1,3.47,0)),((.11,2,0),(-1,3.3,0)),((0,2.6,0),(.82,4,0))]:
                    d.rod(p,q,.135,K,7,r2=.08)
                for _ in range(11):
                    d.ball((rng.uniform(-1.43,1.53),rng.uniform(3,5.01),rng.uniform(-.71,.65)),
                           (rng.uniform(.6,1.45),rng.uniform(.4,1.09),.69),K,7)

def village(d,t):
    commons(d)
    if t<2.67:
        # The small warm aperture occupies exactly the previous chapter's last light.
        with d.group(WINDOW):
            F.billboard(d,0,1.28,-.077,1.2,1.21,HONEY)
            F.billboard(d,0,1.28,-.018,.97,.88,CREAM)
            d.box((0,1.27,.033),(.068,1.284,.031),A)
            d.tri((-.41,.061,.274),(.39,.066,.278),(-.827,.107,5.19),GOLD)
            d.tri((.19,.067,.28),(1.87,.081,4.637),(-.818,.107,5.192),HONEY)
            u,v,_=d.project((0,1.28,0))
            for j in range(3):
                d.disk(u,v,15.+j*9.,GOLD,.154-.035*j,n=22)
            d.disk(u,v,3.61,CREAM,.96,n=12)
        return
    if t<5.6:
        with d.group(WINDOW):interior(d,t)
    else:
        with d.group(WINDOW):
            F.billboard(d,0,1.27,-.07,1.37,1.31,CREAM)
    if t<4.36:return
    for j,(x,z,a,s,delay) in enumerate(homesteads()):
        if t<4.325+delay+hypot(x+39,z+2)*.017:continue
        with d.group((x,0,z),rot=(0,a,0),scale=s):cottage_windows(d)
    for j in range(1,13):
        if t<4.48+j*.096:break
        z=1.12+j*4.26
        x=WINDOW[0]+17.4*(1-exp(-z*.047))-.59*(3.2+.071*z)
        with d.group((x,0,z)):
            with d.model('pwr.courtyard_light') as fresh:
                if fresh:
                    d.box((0,2.63,0),(.123,5.26,.123),K)
                    d.beam((0,4.85,0),(1.3,5.54,0),.121,CAST)
                    d.box((1.43,5.44,0),(.666,.167,.378),K)
                    d.box((1.43,5.32,0),(.591,.104,.321),CREAM)
                    d.tri((.13,.089,-1.37),(.91,.089,1.43),(3.39,.089,1.29),GOLD)

def interior(d,t):
    with d.model('pwr.room') as new:
        if new:
            F.room(d)
            V.drawing(d)
    with d.group((.013,1.256,-.884),rot=(0,0,.021*sin(3.5*t)),scale=.202):
        V.bulb(d,t>=2.77)
    F.schoolchild(d,mix(19.216,20.42,sm(3.13,4.14,t)))

def wall(d,side,k):
    """A screen of workers’ flats or a setback tower. Separate colours keep the reds localized."""
    dark,lit,edge,fill=(WINE,R,A,HONEY) if side<0 else (NAVY,COBALT,B,ICE)
    with d.model(('pwr.crown',side,k)) as fresh:
        if not fresh:return
        rng=random.Random(k+side*59)
        # Width 6, height 15. A small vocabulary of distinct crowns and facade rhythms.
        d.box((0,7.5,0),(6.,15,6),(K,K,edge))
        d.box((0,15.06,0),(6.11,.19,6.19),lit)
        d.box((0,15.37,0),(4.08,.56,3.82),K)
        for s in (-1,1):d.box((s*2.79,7.5,3.04),(.113,14.93,.134),edge)
        if k in [0,3,6]:
            for j in range(3):
                a=4.28-j*1.04
                d.box((0,15.4+j*.84,0),(a,.94,a),(K,dark,edge))
                d.box((0,15.62+j*.84,.5*a),(a*.94,.104,.124),fill if j%2 else lit)
            d.cyl((0,18.91,0),.29,2.2,edge,8,r2=.09)
            d.ball((0,20.,0),.138,CREAM,6)
        for j in range(1,14):
            h=j*1.047
            if k%3==0:
                F.billboard(d,0,h,3.05,4.87,.294,fill if j%3 else lit)
                continue
            for i in range(-3,4):
                if rng.random()<( .43 if side<0 else .34):continue
                F.billboard(d,i*.76,h,3.05,.453,.394 if k%2 else .61,fill if rng.random()>.29 else lit)
            for s in (-1,1):
                if j%3:
                    d.quad((s*3.017,h,2.41),(s*3.017,h+.24,2.41),
                           (s*3.017,h+.24,-2.51),(s*3.017,h,-2.51),lit)
        for j in range(4):
            d.box(((j-1.5)*1.44,7.44,3.092),(.106,14.85,.11),K if k%2 else edge)

def harbour(d,t):
    with d.model('pwr.harbour') as new:
        if new:
            # Use the original elevated railway, the river crossing and its masonry arches.
            with d.group((52.,0,-16.9),scale=.123):
                F.bridge(d)
            rng=random.Random(1911)
            for j in range(4):
                for i in range(15):
                    x=4.72+i*(8.6+j*.77)+rng.uniform(-.68,.98)
                    h=(rng.uniform(.39,.99)+.21*j)
                    if j==2 and i in (3,4,7):h=1.92 if i==4 else 1.62
                    if j==0 and i in (0,1,9,10,11):continue
                    with d.group((x,0,-13.4-j*14.3),scale=(1.178,h,1.12)):
                        wall(d,1,(i+3*j)%7)
            # A close, second causeway closes the river perspective at the right edge.
            d.box((85.,-.019,42.),(170.,.127,20.3),NAVY)
            for i in range(221):
                x,z=rng.uniform(.3,66),rng.uniform(33,52)
                d.box((x,.073,z),(min(1.45,x),.046,.077),B if i%3 else K)
            for k in range(16):
                x=2.1+k*4.2
                d.box((x,1.095,53.1),(.44,2.19,.526),K)
                for side in (-1,1):
                    d.beam((x,1.57,53.15),(x+side*.856,2.163,53.15),.21,K)
                d.box((x,2.472,53.24),(4.21,.13,.14),B)
                d.box((x,2.31,53.24),(4.21,.361,.693),K)
                d.box((x,2.89,53.23),(4.21,.084,.128),COBALT)
                if k%2==0:
                    d.box((x,3.96,53.1),(.09,3.33,.1),K)
                    d.box((x,5.41,53.1),(.054,.587,.085),COBALT)
                    d.box((x,5.73,53.1),(.343,.196,.19),ICE)
            for x in (6.,93.):
                with d.group((x,0,-8.),scale=.82):
                    thermal(d,1)
            for i in range(5):
                x=9.+i*21.65
                with d.group((x,0,19.8),scale=.181):
                    with d.model('flight.pylon') as yes:
                        if yes:F.pylon(d)
                if i:
                    for h in (10.68,13.04,15.55):
                        cable(d,(x-21.65,h,19.8),(x,h,19.8),1.97,.059,K,16)
    with d.group((.13+((t+5)*.17)%1*108,2.116,-.54),scale=.123):F.streamliner(d)
    for i in range(9):
        x=.76+(7.3*i+4.72*t)%63.8
        with d.group((x,2.49,53.58),scale=.254):
            F.coupe(d,ICE if i%3==1 else COBALT)
    for lane in (-1,1):
        for j in range(11):
            x=(j*10.8+lane*5.67*t+5)%106
            with d.group((x,3.2,8.68+.52*lane),rot=(0,pi*(lane==-1),0),scale=.177):
                F.coupe(d,ICE if j%2 else COBALT)
    if t>6.:
        # Additional districts visible only after the crane starts climbing.
        for i in range(5):
            k=sm(6.03+i*.64,6.92+i*.64,t)
            with d.group((21.+i*17.3,-35*(1-k),-39.),scale=(1.19,1.25+i*.119,1.14)):
                wall(d,1,(i*3+1)%7)

def thermal(d,side):
    edge=A if side<0 else B
    top=R if side<0 else COBALT
    with d.model(('pwr.turbine',side)) as new:
        if not new:return
        for j in range(3):
            x=(j-1)*3.41
            h=14.92+j*1.044
            chimney(d,x,-1.87,h,K,top,.656)
            d.cyl((x,h*.96,-1.87),.503,.48,W,12)
        d.box((0,2.51,1.22),(12.2,5.,5.),(K,K,edge))
        for j in range(6):
            x=(j-3)*2.
            d.tri((x,5.,3.773),(x+2.,5.,3.773),(x+2.,6.19,3.773),edge)
            for k in range(2):
                F.billboard(d,x+.52+k*.9,3.52,3.76,.687,1.52,W)
        truss(d,0,1.91,3.82,12,.53,edge,12,.09,.19)
        for j in (-1,1):
            d.cyl((j*5.44,2.,3.22),1.24,4,(K,K,edge),14)
            d.cyl((j*5.44,4.32,3.22),1.26,.68,edge,14,r2=.35)

def stack_plume(d,x,h,z,t,c=CAST):
    a=[]
    for i in range(18):
        u=i/17
        q=u*4.22+.19*sin(4*u+t*2.87)
        y=h+u*4+sin(8.43*u-t*3.33)*u*.49
        w=(.45+1.16*sin(pi*u))*sqrt(1-.96*u**2)
        a.append(((x+q-w,y,z),(x+q+w,y,z)))
    F.strip(d,a,c)

def dam(d,t):
    with d.model('pwr.dam') as new:
        if new:
            d.box((0,3.79,0),(17.,7.58,4.8),D)
            d.box((0,7.66,0),(17.42,.39,5.21),A)
            for j in range(9):
                x=(j-4)*2
                d.box((x,3.74,2.44),(.553,7.51,.65),CAST)
                d.beam((x,6.4,2.54),(x,.04,5.46),.56,K)
                d.box((x,7.83,2.33),(.167,.84,.15),K)
                if j<8:
                    F.billboard(d,x+.99,6.95,2.51,1.51,.714,HONEY)
                    d.quad((x+.34,5.82,2.549),(x+1.67,5.82,2.549),
                           (x+1.71,.059,5.13),(x+.29,.059,5.13),GRAY)
            truss(d,0,8.19,2.43,16.91,.53,K,14,.085,.12)
    for i in range(16):
        z=(.75*t+i*.437)%1
        x=(i//2-4)*2+.62+.58*(i%2)
        d.beam((x,5.8-5.74*z,2.58+z*2.58),(x,5.53-5.74*z,2.71+z*2.58),.118,CREAM)

def reactor(d):
    with d.model('pwr.reactor') as new:
        if not new:return
        for x in (-3.32,3.32):
            d.cyl((x,3.22,0),2.74,6.47,(K,CAST,PAPER),18)
            d.ball((x,6.36,0),(2.74,2.52,2.74),(K,D,PAPER),20)
            for j in (3,5.89):
                d.cyl((x,j,0),2.86,.41,R,16)
            d.box((x,1.4,2.6),(5.8,2.78,1.11),K)
            for k in range(6):
                F.billboard(d,x-2.32+k*.94,1.98,3.195,.581,.49,HONEY)
        # Two broad hyperboloid cooling towers.
        for x in (-4,4):
            profile=[(0,3.92),(2,3.12),(4.4,2.71),(7.5,2.19),(9.8,2.01),(12.5,2.31),(13.6,2.53)]
            for (a,r),(b,r2) in zip(profile,profile[1:]):
                d.cyl((x,(a+b)*.5,-5.27),r,b-a,(K,CAST,TINT),22,r2=r2)
            d.cyl((x,13.68,-5.27),2.63,.27,K,22)
            d.cyl((x,13.52,-5.27),2.67,.205,A,22)

def rotor(d,t,offset=0.):
    with d.model('pwr.tower') as new:
        if new:
            d.cyl((0,6,0),.28,12,(K,W,PAPER),9,r2=.126)
            d.box((0,12.,-.26),(.47,.44,1.28),K)
    with d.group((0,12.,.42),rot=(0,0,t*1.636+offset)):
        with d.model('pwr.rotor') as new:
            if new:
                for i in range(3):
                    with d.group(rot=(0,0,tau*i/3)):
                        d.tri((-.12,.16,0),(.236,1.36,0),(-.119,5.56,0),W)
                        d.tri((-.12,.16,0),(.11,.19,0),(.236,1.36,0),PAPER)
                        d.beam((-.119,5.39,0),(-.097,5.81,0),.091,FIRE)
                d.ball((0,0,.112),.28,R,9)

def photovoltaic(d):
    with d.model('pwr.photovoltaic') as new:
        if new:
            for j in range(3):
                z=j*3.24
                for i in range(5):
                    x=(i-2)*3.37
                    d.box((x,1.,z),(.157,2.01,.13),K)
                    d.box((x,1.42,z-.23),(3.51,.185,.175),A)
                    with d.group((x,2.01,z),rot=(-.91,0,0)):
                        d.box((0,0,0),(3.38,3.1,.2),R)
                        d.box((0,0,.113),(3.24,2.88,.06),D)
                        for k in range(5):
                            d.box(((k-2)*.65,0,.16),(.045,2.9,.026),SMOKE)
                        for k in (-1,1):
                            d.box((0,k*.5,.18),(3.31,.057,.023),TINT)
                        if (j+i)%4==1:
                            d.tri((-1.59,1.39,.17),(.48,1.39,.17),(-1.58,-.13,.17),GRAY)
                        d.box((0,1.45,.175),(3.29,.064,.047),HONEY)

def china(d,t,year):
    """Generation facilities are illustrative. Load is encoded only by the lamp field."""
    if t<4.53:return
    # The workers’ quarter extends across the back, between the mills and the uplands.
    for j in range(3):
        for i in range(12):
            start=(1956 if j==0 else 1987 if j==1 else 1998)+i*2.38
            if year<start:continue
            x=-6.7-i*9.06
            v=sm(start,start+4.8,year)
            h=(.38+.366*j+.024*((i*5+j*9)%12))
            if j==2 and i in (4,6):h*=1.47
            with d.group((x,-(1-v)*21*h,-30.6-j*14.96),scale=(1.28,h,1.11)):
                wall(d,-1,(i+3*j)%7)
    for j,x in enumerate((-23.5,-81.,-93.)):
        k=sm(1951+13*j,1968+13*j,year)
        if k<=0:continue
        with d.group((x,-23*(1-k),-12.),scale=1.154):
            thermal(d,-1)
            if k>.83:
                for m in range(3):stack_plume(d,(m-1)*3.41,14.92+m*1.044,-1.87,t+m,CAST)
    if year>=1964:
        with d.group((-54.,-12*(1-sm(1964,1976,year)),-7.),scale=1.03):dam(d,t)
    if year>=1991:
        with d.group((-40.,-22*(1-sm(1991,1995,year)),-15.),scale=1.09):reactor(d)
    for i in range(6):
        a=2003+i*2.3
        if year<a:continue
        with d.group((-70.2+i*10.87,-24*(1-sm(a,a+2.5,year)),-2.5-i*.89),
                     scale=.916+.234*((i*7)%3)):
            rotor(d,t,i*1.931)
    for i in range(2):
        if year<2011+i*3:continue
        with d.group((-31.8-i*18.4,-5.8*(1-sm(2011+i*3,2013+i*3,year)),18.4),
                     rot=(0,.16,0),scale=1.06):
            photovoltaic(d)
    # The connecting line advances over the foothills and the original roofs.
    for j in range(7):
        x=-8.6-j*16.9
        a=1954+j*5.6
        if year<a:break
        k=sm(a,a+3.95,year)
        with d.group((x,-20*(1-k),-21.),scale=1.35):
            mast(d,0,0,0,1,K)
        if j==0 or k<.02:continue
        for h in (8.42,10.987,13.53):
            arc=[(x+16.9*(1-k*v),h-6.9*v*k*(1-v*k),-21.) for v in np.linspace(0,1,11)]
            d.path(arc,.059,GOLD if j<5 and year<a+8 else R,4)
    if year>1976:
        p=sm(1976,1985,year)
        with d.group((-65,-8.*(1-p),12.23)):
            with d.model('pwr.line') as yes:
                if yes:
                    d.box((0,4.56,0),(119,.57,3.56),K)
                    d.box((0,4.79,1.82),(119,.11,.147),FIRE)
                    for i in range(-6,7):
                        x=i*9.6
                        d.box((x,2.19,0),(.92,4.47,2.47),K)
                        for s in (-1,1):
                            d.beam((x,2.45,1.01),(x+s*2.31,4.46,1.01),.39,K)
            train(d,((t-6)*13.16+20)%119-59.5,4.84,0,1.38,W,A,6)
