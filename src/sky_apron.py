"""A single rising dolly move, shared between the power and aviation reels.
The track's zero falls 1.5 seconds before the cut to the flying machine.
"""
from letterpress import *
from flight import track
from sky_hangars import hangar,tower

# t, eye height, down angle in degrees, field of view, roll
APPROACH=[
    [-1.95,34,10,47,0],[-1.5,28,12,47,0],[-.7,16,25,47,0],
    [-.19,5.22,12.8,47,0],[.16,1.67,2.15,47,0],[.51,1.38,-.56,47,-.48],
    [.8,1.64,-1.69,47,-.97],[1.03,2.41,-6.27,45,-1.87],
    [1.29,6.57,-25.15,42,-4.1],[1.5,16.81,-43.83,39,-6.72],
    [1.73,28.9,-55,37,-8]
]

def strip_light(d,z,g):
    """The far lights are larger than the lamps so the rows survive reduction."""
    for side in (-1,1):
        x=12.916*side
        d.box((x,.082,z),(.78,.164,.59),K)
        d.box((x,.199,z),(.596,.092,.358),g)
        d.box((x,.275,z),(.453,.107,.321),CREAM)
        d.tri((x-.35,.035,z),(x+.35,.035,z),(x,.035,z+2.37),GOLD if g!=R else A)
        d.tri((x-.11,.038,z),(x+.11,.038,z),(x,.038,z+1.03),W)
        if g==R:
            d.box((x,.168,z+1.43),(.61,.32,.38),FIRE)
            d.box((x,.276,z+1.43),(.411,.14,.39),HONEY)

def airstrip(d):
    with d.model('sky_approach') as make:
        if not make:return
        d.box((0,-.302,-282),(700,.56,864),K)
        d.box((0,-.123,-282),(41,.236,864),D)
        d.box((0,-.062,-282),(25.90,.124,864),CAST)
        for s in (-1,1):
            for x,w,ink in [(12.34,.191,W),(11.85,.07,L),(8.53,.058,D),(5.938,.021,GRAY),(2.6,.046,K),(2.24,.04,K)]:
                d.box((s*x,.044,-282),(w,.006,864),ink)
            d.box((s*8.121,.035,-235.6),(.752,.011,319),D)
            for i in range(9):
                z=51.7-i*33.1
                with d.group((s*33.25,0,z),rot=(0,-pi*.5*s,0)):
                    if i==6 and s<0:continue
                    hangar(d)
                    d.box((.5,7.451,.264),(20,.137,.052),R if i%3 else GOLD)
                    for x in (-12.162,-4.728,4.721,12.162):
                        d.box((x,7.279,.277),(1.56,.284,.074),CREAM)
            for i in range(19):
                z=60.2-20.4*i
                x=18.149*s
                d.box((x,3.42,z),(.137,6.84,.133),K)
                d.box((x-.814*s,6.66,z),(2.33,.327,.292),K)
                for j in range(4):
                    d.box((x-(j*.471-.118)*s,6.639,z+.175),(.341,.205,.111),HONEY if j%2 else W)
                d.tri((x,6.29,z),(x,4.97,z),(x-1.704*s,6.29,z),D)
            # Distant rows of ground windows.
            for i in range(53):
                z=62.27-10.2*i
                x=18.722*s
                if i>24:d.box((x,.936,z),(5,1.871,8.74),D)
                for a in [0,1,3]:
                    d.box((x-2.6*s,1.161,z-a),(.23,.292,.634),GOLD if a==3 else PAPER)
            for i in range(7):
                x=(1.669+1.491*i)*s
                d.box((x,.043,4.21),(.824,.011,11.087),W)
            for i in range(3):
                d.box((s*6.114,.046,-92.88-i*71.4),(1.635,.019,12.515),PAPER)
        for i in range(-2,73):
            z=60.2-10.2*i
            strip_light(d,z,R if i<10 else HONEY)
            d.box((0,.039,z-2.595),(.319,.015,4.639),W)
            for q in (z,z+5.1):
                d.box((0,.014,q),(34.51,.019,.049),D)
                d.box((0,.014,q-.036),(26,.018,.023),K)
        with d.group((-31.51,0,-146.9),rot=(0,pi*.5,0),scale=1.364):
            tower(d)
            d.cyl((0,19.265,0),.184,.258,FIRE,8)
            d.cyl((0,19.34,0),.205,.068,HONEY,8)
            for i in range(12):
                a=(i+.5)*tau/12
                d.box((3.094*sin(a),13.912,3.094*cos(a)),(1.289,.251,.211),HONEY if i%2 else PAPER,(0,a,0))
        # Tall broadcast masts break the low horizon, with tip lamps.
        for x,z,h in [(-35,-205,19),(-52,-133,28),(44,-91,17),(66,-227,28),(73,-227,24)]:
            d.cyl((x,h*.5,z),.158,h,K,6,r2=.069)
            d.box((x,h,z),(.218,.351,.218),FIRE)
            for i in (-1,1):d.beam((x-7.62*i,0,z),(x,h*.867,z),.049,K)

def runway(d,t):
    h,down,fov,roll=track(t,APPROACH)
    a=radians(-down)
    eye=np.array((0,h,-87*(t+.70)))
    basis=platecam(d,eye,eye+(0,sin(a),-cos(a)),fov,radians(roll),.27)
    d.sun((-.37,.385,-.835))
    d.sky(W)
    # Painted spans in perspective, located behind the last marker light.
    with d.group((0,0,-795)):
        d.quad((-2200,-810,0),(2200,-810,0),(2200,1250,0),(-2200,1250,0),K)
        d.quad((-2200,85,1),(2200,185,1),(2200,1250,1),(-2200,1250,1),NAVY)
        d.quad((-2200,740,2),(2200,-80,2),(2200,1250,2),(-2200,1250,2),B)
        d.quad((-2200,736,3),(2200,155,3),(2200,1250,3),(-2200,1250,3),SLATE)
        d.quad((-2200,460,4),(2200,971,4),(2200,2500,4),(-2200,2500,4),SMOKE)
        d.quad((-2200,944,5),(2200,520,5),(2200,2500,5),(-2200,2500,5),W)
        # Red glow beneath the old silhouette of the power grid.
        for x,y,rad,z,col in [(36,28,95,6,WINE),(36,28,79,6.8,A),(36,28,63,7.6,FIRE),(36,28,43,8.4,HONEY)]:
            d.cyl((x,y,z),rad,.11,col,96,(pi/2,0,0))
        for k,c in enumerate([A,WINE,D]):
            for i in range(-15,15):
                x=(i+k*.286)*73
                y=47+13*sin(i*2.724+3*k)+17*sin(i*.8-k)-11*k
                d.tri((x-101,-8,14+4*k),(x,y,14+4*k),(x+126,-8,14+4*k),c)
        for i in range(14):
            x=692-163*i
            y=108+i*40+118*sin(i*1.49)
            d.tri((x-327,y+27,10),(x+138,y-34,10),(x+48,y-43,10),B if i<6 else SMOKE)
    airstrip(d)
    # A high shelf of paper cloud passes through the lens before the cut.
    if t>1.013:
        k=sm(1.012,1.55,t)
        with background(d,eye,basis,fov,18):
            for i,(x,H,c) in enumerate([(-5,1.2,SMOKE),(.4,2.41,PAPER),(6.4,3.14,W)]):
                with d.group((x,17.254-17.46*k+H,i*.23),rot=(0,0,.112)):
                    d.quad((-16,1.4,0),(16,-2.62,0),(16,11,0),(-16,11,0),c)
                    d.tri((-11,1.31,0),(-2,-2.3,0),(11,-.79,0),c)
