"""Rolling mills, casting beds and internal railway for the long travelling shot."""
from letterpress import *
from works import truss,chimney,furnace,gantry,mast,cable
from steel import grip
from foundry import billet

# World units stay unchanged throughout the shot, including the crane move.
COLS,ROWS=16,56
SX,SZ=2.929,1.326
X0,Z0=3.94,-17.45
DX,DZ=58.,119.25
LOTS=COLS*ROWS
START=[(i%4*DX,i//4*DZ) for i in range(12)]


def casting(d,s,near=False):
    if near:
        billet(d,s)
        return
    with d.model(('ir/cast',s)) as bake:
        if not bake:return
        col,shade,edge=(R,WINE,W) if s<0 else (B,NAVY,ICE)
        # Same billet envelope as the close-up. No hidden flange faces at distance.
        for y,dep,width,depth,color in ((-.055,.055,2.77,1.146,K),(.313,.613,2.56,1.056,(K,K,shade)),
                                        (.625,.091,2.485,.986,W),(.67,.044,2.24,.865,col)):
            d.box((0,y,0),(width,dep,depth),color)
        d.box((0,.697,-.31),(2.22,.012,.087),edge)
        d.box((0,.325,.54),(2.206,.344,.037),shade)
        for side in (-1,1):d.box((side*1.09,.692,0),(.044,.03,.9),K)


def row(d,s,near):
    with d.model(('ir/row',s,near)) as bake:
        if bake:
            for i in range(COLS):
                with d.group((s*SX*i,0,0)):casting(d,s,near)


def bed(d,s,units,near,t):
    """A bed is a spatial address, never an independent normalization."""
    left=units
    for idx,(dx,dz) in enumerate(START):
        if left<1.e-5:break
        n=min(LOTS,left)
        full=int(n)//COLS
        remain=n-full*COLS
        with d.group((s*(X0+dx),.03,Z0-dz)):
            for j in range(full):
                with d.group((0,0,j*SZ)):row(d,s,near)
            # Anchor the partial last ingot to the start of the current pitch.
            for i in range(ceil(remain)):
                a=min(remain-i,1.)
                if a<.00001:continue
                with d.group((s*(SX*i-1.385*(1-a)),0,full*SZ),scale=(a,1.,1.)):
                    casting(d,s,near)
            if t>5.498 and n<LOTS:
                # The last pours are still hot, fading from their lip inward.
                for k in range(6):
                    unit=int(n)-k
                    if unit<0:break
                    j,i=divmod(unit,COLS)
                    a=clamp(n-unit)
                    if a<.005:continue
                    x=s*(SX*i-1.385*(1-a))
                    w=(2.066-.17*k)*a
                    d.box((x,.743,j*SZ+.049),(w,.029,.65-.086*k),
                          (CREAM if k==0 else MELT if k<3 else FIRE) if s<0 else (ICE if k<3 else SLATE))
        left-=n


def roadbed(d,length):
    with d.model(('ir/rails',length)) as bake:
        if not bake:return
        d.box((0,-.08,0),(length,.062,2.19),TINT)
        for k in range(int(length)):
            d.box((k-.5*length+.5,.006,0),(.182,.09,2.27),CAST)
        for s in (-1,1):
            d.box((0,.08,.806*s),(length,.194,.135),K)
            d.box((0,.186,.806*s),(length,.035,.076),GRAY)


def engine(d,s):
    c,shadow=(R,A) if s<0 else (B,NAVY)
    with d.model(('ir/engine',s)) as bake:
        if not bake:return
        # Short hood diesel, cab sunshade, louvred long hood and handrail.
        d.box((.18,.977,0),(8.9,.379,2.58),K)
        d.box((.157,1.135,0),(8.866,.208,2.59),c)
        d.box((-.83,1.931,0),(6.46,1.479,2.112),(K,shadow,c))
        d.box((3.82,1.675,0),(1.516,1.263,2.14),(K,shadow,c))
        d.box((2.356,2.152,0),(2.39,2.155,2.31),c)
        d.box((2.39,2.813,0),(2.422,.62,2.355),K)
        d.box((2.297,3.24,0),(2.844,.229,2.588),(K,K,W))
        d.box((4.615,1.52,0),(.071,.257,2.26),W)
        for j in range(7):d.box((-3.61+j*.58,2.742,0),(.144,.166,1.827),K)
        for i in (-1,1):
            d.box((2.067,2.83,1.187*i),(.885,.44,.042),W)
            d.box((4.625,2.01,.73*i),(.145,.32,.37),CREAM)
            d.box((-.965,1.56,1.269*i),(6.451,.053,.067),GOLD)
            for j in range(7):d.box((-3.897+j*.918,1.397,i*1.25),(.074,.471,.058),K)
            for k in (-1,1):
                x=i*2.736+k*.565
                d.rod((x,.633,-1.214),(x,.633,1.214),.444,K,10)


def hauler(d,s):
    with d.model(('ir/bogie',s)) as bake:
        if not bake:return
        col=R if s<0 else B
        d.box((0,.892,0),(7.24,.338,2.404),K)
        d.box((0,1.096,0),(6.994,.139,2.422),col)
        for j in (-1,1):
            for k in (-1,1):
                x=j*2.334+k*.478
                d.rod((x,.598,-1.19),(x,.598,1.19),.413,K,10)
            d.box((j*3.677,.82,0),(.24,.21,.387),K)
        for k in (-1,0,1):
            d.box((0,1.42,k*.684),(6.78,.47,.63),(K,D,CAST))
            d.box((0,1.698,k*.684),(6.59,.08,.562),col)
        for j in (-2.6,-2.38,2.38,2.6):
            d.box((j,1.465,0),(.096,.694,2.238),W)


def trainset(d,s,t,length,phase,z,n=5,speed=22):
    # A second rake enters while the previous one clears the yard.
    pitch=length+n*7.54+25.
    x=(t*speed+phase)%pitch-8.
    with d.group((s*x,0,z),(0,pi if s<0 else 0,0)):
        if x<length+8:engine(d,s)
        for i in range(n):
            a=8.397+i*7.54
            if not -4<x-a<length+5:continue
            with d.group((-a,0,0)):hauler(d,s)


def hall(d,s):
    """A three-bay rolling shed with sloping roofs and continuous clerestories."""
    with d.model(('ir/hall',s)) as bake:
        if not bake:return
        col,shade,glint=(R,A,HONEY) if s<0 else (B,NAVY,SMOKE)
        d.box((0,1.86,0),(15,3.74,5.38),K)
        for i in (-1,0,1):
            x=i*5.
            d.box((x,4.345,0),(5.27,.195,5.62),(K,shade,col),(0,0,.226))
            d.box((x+2.38,4.205,0),(.177,1.224,5.4),D)
            d.tri((x-2.51,3.72,2.691),(x+2.47,3.72,2.691),(x+2.47,4.89,2.691),shade)
            d.box((x+.07,1.211,2.68),(3.791,2.144,.12),shade)
            d.box((x+.07,1.047,2.858),(3.261,1.977,.114),D)
            for j in range(5):
                d.box((x-1.72+j*.831,3.121,2.717),(.612,.534,.083),glint if j!=2 else col)
        d.box((0,.232,2.792),(15.08,.355,.11),col)


def shop(d,x,z,s,scale,id,t):
    if scale<.003:return
    c,glint=(R,MELT) if s<0 else (B,ICE)
    # Plants occupy the dock behind the yard. No part overlaps the tonnage blocks.
    with d.group((x,.03,z),scale=scale):
        with d.model(('ir/hotplant',s,id%3)) as bake:
            if bake:
                furnace(d,-1,-4,.787,K,c)
                chimney(d,4.529,-5,13.77+id%3*1.57,K,c,.695)
                chimney(d,6.055,-4.5,12.469+id%3,K,c,.408)
                gantry(d,-3,-1,.468,K)
                with d.group((.91,0,2.871),scale=.852):hall(d,s)
                truss(d,-.64,5.045,-1.8,16.69,.633,K,11,.102,.44)
        for j in range(3):
            glow=.6+.4*sin(t*6+j*.81+id)
            d.box((.944+(j-1)*4.264,.987,5.39),(2.4,.206+glow*.346,.22),glint)
        with d.group((4.53,13.78+id%3*1.57,-5)):
            # Steam caught in the crosswind above one working stack.
            for i in range(5):
                u=((i*.2+t*.64+id*.237)%1)
                r=.257+u*.769
                d.ball((u*u*5+.069*sin(t*4+i),u*3.22,0),(r*1.467,r*.918,r*.88),GRAY if u<.58 else L,6)


def structures(d,t,year):
    """Steelworks and railway are atmospheric, with the floor reserved for the data."""
    modern=sm(1996,2013,year)
    for s in (-1,1):
        col=R if s<0 else B
        # Other mills on the east bank continue to run during the rise on the west.
        # First three rolling mills come up in different decades.
        for i in range(3):
            born=(1945,1953,1970)[i]
            scale=1. if s>0 else sm(born,born+3.6,year)
            x=s*(10.3+16.6*i)
            shop(d,x,-33.7,s,scale,i,t)
        growth=1 if s>0 else sm(1949,1973,year)
        for j in range(3):
            if j==0 and s<0 and year<1951:continue
            if s<0 and growth<(j+.1)/3:continue
            idx=1+j
            with d.group((s*53.1,0,-17.+j*21.),(0,.5*pi,0)):
                gantry(d,0,0,.566,K)
                chimney(d,-3.,-2.72,8.31+3.14*sin(j*7),K,col,.4)
        if s>0 or year>1950:
            z=-24.85 if s<0 else -21.86
            trainset(d,s,t,91,42+s*14,z,n=6,speed=15.7 if s<0 else 18.2)
        if s<0 and year>1960 or s>0:
            trainset(d,s,t+2.69,85,3,-21.86 if s<0 else -24.85,4,23.6)
    # Extra rolling capacity appears beyond the original west sidings entirely
    # in the same camera move as the additional casting districts.
    if year>1993:
        for j in range(1,5):
            g=sm(1993+2.1*j,1997+2.1*j,year)
            if g<.003:continue
            for k in range(3):
                shop(d,-10.3-j*DX-k*16.6,-33.7,-1,g,3*j+k,t)
            for k in range(3):
                with d.group((-53.1-j*DX,0,-15+k*26.),(0,.5*pi,0),g):
                    gantry(d,0,0,.727,K)
        for j in range(5):
            g=sm(1997+1.8*j,2001+1.8*j,year)
            if g<.003:continue
            for k in range(3):
                shop(d,-10.3-j*DX-k*16.6,-33.7-DZ,-1,g,j*3+k+9,t)
            for k in range(3):
                with d.group((-53.1-j*DX,0,-15+k*26.-DZ),(0,.5*pi,0),g):
                    gantry(d,0,0,.727,K)
    if modern>.01:
        with d.group((-101,0,0)):
            trainset(d,-1,t,181,135,-24.85,7,28.3)
            trainset(d,-1,t,181,9,-21.86,5,34.66)
        for i in range(3):
            with d.group((-94*i,0,0)):
                trainset(d,-1,t,94,15+i*26,-22-DZ,6,33)
        for j in range(2):
            with d.group((30+58*j,0,-63.4)):
                with d.model(('ir/east',j)) as new:
                    if new:
                        for k in range(3):
                            x=-19+k*18
                            with d.group((x,0,0)):hall(d,1)
                            with d.group((x,0,-7)):hall(d,1)
                            gantry(d,x,-14,.846,K)
                            chimney(d,x+2,-8,12+j*2,K,B,.565)
                            mast(d,x-4,0,-17,.867,K)
    # A railway with its own sleepers, distinct from the red and blue output.
    with d.model('ir/railway') as bake:
        if bake:
            for z in (-24.85,-21.86):
                with d.group((0,0,z)):roadbed(d,189)
            with d.group((0,0,0),(0,.5*pi,0)):
                roadbed(d,219)
                for s in (-1,1):d.box((0,.01,1.735*s),(221,.069,.309),K)
            for side in (-1,1):
                with d.group((side*51.48,0,5),(0,.5*pi,0)):roadbed(d,110)
            for s in (-1,1):
                c=R if s<0 else B
                for j in range(10):
                    d.box((s*2.117,.005,j*7.412-16.444),(.136,.064,4.06),c)
    if year>1993:
        with d.model('ir/rails-west') as bake:
            if bake:
                for z in (-24.85,-21.86):
                    with d.group((-208,0,z)):roadbed(d,227)
                    with d.group((-99,0,z-DZ)):roadbed(d,450)
                for j in range(5):
                    with d.group((-51.48-j*DX,0,-101.),(0,.5*pi,0)):roadbed(d,141)
                    if j:
                        with d.group((-51.48-j*DX,0,0),(0,.5*pi,0)):roadbed(d,110)
    # Suspended carriage shuttles at the two outer piers.
    for s in (-1,1):
        z=-13.7+6.77*sin(t*1.81+s)
        if s<0 and year<1954:continue
        with d.group((s*51.48,0,z),(0,-pi/2,0)):
            trainset(d,1,0,31,9,0,3,10)


def platform(d):
    with d.model('ir/pavement') as bake:
        if not bake:return
        d.box((0,-.594,0),(1100,.948,950),W)
        diag(d,(-442,-.115,56),(360,-.115,-149),(-10,0,-65),PAPER)
        diag(d,(-400,-.104,116),(211,-.104,-45),(-15,0,-39),PAPER)
        diag(d,(-445,-.101,34),(-15,-.101,-141),(-6,0,-48),TINT)
        for side in (-1,1):
            d.box((side*30,-.073,-23.24),(58,.073,6.21),PAPER)
            # The inspected slab rests on a separate handling plinth.
            x=side*X0
            d.box((x,-.068,Z0),(3.19,.084,1.81),R if side<0 else B)
            for r in range(4):
                x=side*(50+DX*r)
                d.box((x,-.086,-47.),(.158,.052,248),GOLD)
                d.box((x+side*1.59,-.081,-47.),(2.701,.051,248),TINT)
            for j in range(10):
                x=side*(60.55+j*.62)
                d.beam((x,-.043,-13.),(x+side*1.22,-.043,-10.9),.21,K)


def outbound(d,t,year):
    # The delivery shed masks trains at the junction as they enter the screen.
    with d.model('ir/dispatch') as bake:
        if bake:
            for z in (-27.036,-19.771):
                for x in (-5.824,5.824):
                    d.box((x,2.073,z),(.328,4.153,.271),K)
                truss(d,0,3.619,z,12.33,.721,K,11,.098,.435)
            for s in (-1,1):
                d.box((s*3.,4.57,-23.48),(6.37,.245,7.858),(K,D,CAST),(0,0,-.167*s))
                d.box((s*3.,4.716,-23.48),(3.897,.05,7.552),R if s<0 else B,(0,0,-.167*s))
            d.box((0,5.256,-23.48),(.457,.268,7.955),K)
            d.box((0,4.115,-19.553),(12.054,.315,.197),K)
            for i in range(8):
                d.box((-4.56+i*1.307,4.107,-19.446),(.836,.152,.085),HONEY)
    if t<3.8:return
    # An auxiliary workshop faces the sidings. Its separate east/west gates
    # leave all output cells visible on the rostrum.
    for s in (-1,1):
        col=R if s<0 else B
        for i in range(3):
            z=1.22+19.352*i
            g=1. if s>0 else sm(1951+8*i,1956+8*i,year)
            if g<.003:continue
            if s<0:g*=1.-sm(1996.61,2000.9,year)
            if g<.003:continue
            with d.group((s*60.2,0,z),(0,-s*pi*.5,0),scale=g):
                with d.model(('ir/dockside',s)) as bake:
                    if bake:
                        hall(d,s)
                        chimney(d,-5.28,-4.,12.27,K,col,.662)
                        chimney(d,-3.58,-4.2,9.2,K,col,.432)
                        truss(d,0,1.793,-4.,14.51,.599,K,13,.083,.281)
                        d.box((0,4.527,0),(.95,.485,4.581),K)
    if t<5.:return
    with d.model('ir/front-railway') as bake:
        if bake:
            for z in (61.6,65.15,76.074):
                with d.group((-98.8,0,z)):roadbed(d,560)
            for k in range(12):
                x=64.5-30*k
                truss(d,x,4.526,67.809,30.25,1.13,K,18,.21,.417)
                d.box((x-15,2.327,67.81),(.547,4.912,.519),K)
                d.box((x,5.581,67.81),(29.97,.162,.453),GOLD)
    if year<1997:return
    # The foreground export railway passes into view as the crane rises.
    for j in range(5):
        x=60.-j*61.
        with d.group((x,0,84.65),scale=1.35):
            with d.model(('ir/load',j==0)) as bake:
                if bake:
                    for i in (-1,0,1):
                        with d.group((i*14.32,0,0),scale=.946):hall(d,1 if j==0 else -1)
                    gantry(d,-8.,-6.915,1.02,K)
                    gantry(d,8.,-6.915,1.02,K)
                    for i in (-1,1):chimney(d,19.41*i,-4.,13.41,K,B if j==0 else R,.533)
        if j:
            with d.group((x,0,0)):
                trainset(d,-1,t,66,32*j,61.6 if j%2 else 65.15,5,23+2.03*j)
        else:
            trainset(d,1,t,111,35.2,61.6,6,23.42)

