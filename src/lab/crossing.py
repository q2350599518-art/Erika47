"""Foreground at the service entrance and a pair of rising grid lines."""
from letterpress import *
from .works import truss,train,mast
def causeway(d,t):
    # A rail line over the incoming camera at 3s. No screen-space transition.
    with d.group((-14.4,0,29.85)):
        with d.model('steel causeway') as build:
            if build:
                for i in (-1,1):
                    d.box((6.48*i,2.168,0),(.69,4.51,1.27),K)
                    d.box((6.48*i,2.25,.63),(.315,4.5,.072),WINE)
                    d.beam((6.48*i,2.5,0),(4.15*i,4.45,0),.398,K,.75)
                    d.box((6.48*i,4.04,0),(2.3,.32,1.58),A)
                d.box((-11,4.39,0),(44,.37,1.54),K)
                d.box((-11,4.621,0),(44,.091,1.36),A)
                for sg in (-1,1):
                    truss(d,-11,4.38,.71*sg,44,.42,A,49,.052,.08)
                    d.box((-11,4.751,sg*.32),(44,.069,.102),L)
                    for j in range(14):
                        d.box(((j-6.5)*1.48,4.19,sg*.58),(.81,.064,.205),HONEY if j%4 else CAST)
        if 2.93<t<4.33:train(d,-1.93+24.5*(t-3.17),4.768,0,.86,W,K,5)
    # The other side is a cable riser, through which the first shot travels.
    with d.group((14.4,0,29.14)):
        with d.model('east switchway') as new:
            if new:
                truss(d,0,4.02,0,12.47,.86,B,10,.089,.36)
                for sg in (-1,1):
                    d.box((6.172*sg,2.135,0),(.376,4.29,.76),K)
                    d.box((6.172*sg,2.135,.371),(.076,4.29,.034),COBALT)
                    d.beam((sg*6.1,2.31,0),(4.34*sg,4.02,0),.142,NAVY,.263)
                d.box((0,4.91,0),(12.5,.17,.97),K)
                for j in range(11):
                    d.box((j-5,3.93,.195),(.51,.072,.086),GOLD if j%4==0 else SLATE)
                for j in range(3):
                    d.rod((-6.21,5.07,.31*(j-1)),(6.21,5.07,.31*(j-1)),.112,COBALT if j==1 else K)
def pylons(d,t):
    for side in (-1,1):
        c=B if side==1 else R
        detail=COBALT if side==1 else FIRE
        with d.group(scale=(side,1,1)):
            x0=6.182;z0=-6.745
            with d.model(('corona',side)) as new:
                if new:
                    mast(d,x0,0,z0,1.005,K)
                    for i in range(3):
                        for j in range(2):
                            y=9.968-1.91*i
                            p=[(x0+(2.78+.56*i)*(1-2*j)+p*9.73,y-1.19*p*(1-p)+2*p,z0-17.79*p) for p in np.linspace(0,1,19)]
                            d.path(p,.031,c,5)
            for i in range(3):
                for j in range(2):
                    y=9.968-1.91*i
                    p=(t*.56-j*.5-i*.23)%1.
                    if t<6:continue
                    x=x0+(2.78+.56*i)*(1-2*j)+p*9.73
                    f=y-1.19*p*(1-p)+2*p
                    d.rod((x,f,z0-17.79*p),(x+.44,f+.1,z0-17.79*p-.807),.058,HONEY if j else detail,6)
def draw(d,t):
    if t<4.5:causeway(d,t)
    pylons(d,t)
