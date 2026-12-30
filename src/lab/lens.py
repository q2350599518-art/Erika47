"""Finale. A physical rostrum camera, field of view in degrees and camera rolls in radians.
Lens changes are at matched cuts. The printed canvas has no moving parts.
"""
from letterpress import *
from .stage import SLOTS, DECK_SLOTS, CORE, LOCK, PAIR_IN, PAIR_OUT
from .flight import track

def flags(d,split=False):
    """Print both fields on a common rear wall. The stripes bleed past the trim."""
    with d.model(('finale screen / relief print 1',split)) as new:
        if not new:return
        d.box((-220,0,-116),(440,460,1),A)
        d.box((220,0,-116),(440,460,1),B)
        # Five stars on the 30x20 construction. Every satellite points to the first.
        with d.group((-110.1,46.45+(9 if split else 0),-112),scale=2.223):
            star(d,(5,-5,0),3,HONEY)
            for x,y in [(10,2),(12,4),(12,7),(10,9)]:
                star(d,(x,-y,0),1,HONEY,atan2(y-5,5-x))
        # 13 stripes, nine alternating ranks of six/five. The blue knockout keeps
        # the American field distinct even during a half-second match cut.
        with d.group((0,46.82,-112),scale=39.5):
            for i in range(13):
                d.box((5,-(i+.5)/13,-.007),(10,1/13+.00001,.009),B if i%2==0 else SLATE)
            d.box((.38,-3.5/13,.001),(.76,7/13,.004),NAVY)
            for j in range(9):
                for i in range(6-j%2):
                    star(d,((i*2+1+j%2)*.76/12,-(j+1)*.7/13,.004),.0308,TINT)
        # Fixed industrial divider, tapering into the central service channel.
        d.box((0,6,-108),(.54,144,.65),K)
        for side in (-1,1):
            d.box((side*.40,6,-107.9),(.10,144,.38),GOLD)
        if split:return
        d.box((0,-6,-78),(6,12,67),K)
        d.box((0,-5,0),(43,.1,165),K)

# A through-track over the supply traces. The C1 spline is specified directly
# in metres so there is no horizon snap at the crossover or the dawn of power.
DECK=[
    (-.27,12.13,1.44,40.1,   13.62,1.1,29.4,  69,-6.7),
    (0,   12.69,1.56,34.12,  14.69,.43,23.45, 69,-5.7),
    (.42, 13.21,2.11,29.48,  15.06,2.25,7.85, 61,-2.1),
    (.86, 12.32,6.49,27.22,  14.52,3.56,3.80, 45.2, 1.1),
    (1.41,12.53,7.15,26.42,  14.73,3.48,4.22, 44.2, 1.38),
    (1.90,14.46,4.92,18.98,  14.33,3.54,6.78, 43, 1.9),
    (2.27,13.58,3.78,17.28,  14.33,3.57,7.34, 39, .45),
    (2.62,14.4,3.59,16.58,   14.40,3.55,7.35, 38, 0),
    (2.82,14.51,5.94,20.41,  14.37,2.75,6.34, 51, -.88),
    (2.99,8.22,8.78,23.06,   2.27,1.31,11.58, 64, -6.5),
    (3.14,-6.82,8.24,32.06, -10.7,1.21,16.57, 69,-7.3),
    (3.31,-13.15,1.99,33.01,-14.8,.8,24.08, 69,5.8),
    (3.71,-13.37,2.71,29.53,-14.9,2.21,7.55,60,3.1),
    (4.14,-12.31,6.51,27.30,-15.31,3.34,3.77, 44.6,-1.4),
    (4.63,-12.54,7.04,26.45,-15.49,3.45,4.25, 43.73,-1.38),
    (5.10,-14.42,4.32,19.16,-14.34,3.54,6.94, 43,-1.83),
    (5.41,-13.86,3.68,17.28,-14.35,3.63,7.34, 39,-.5),
    (5.84,-14.4,3.63,16.67, -14.40,3.55,7.35, 38,0),
    (6.17,-14.72,7.52,23.61,-14.61,2.41,6.65, 53,2.25),
    (6.34,-15.66,10,23.55,-14.44,1.53,5, 58,3.5)]
# Paired arcs use an identical field at each match point. The two industrial
# lines alternately carry the eye, from the wings to the middle of the stage.
MACRO_TAKES=[(6.15,'claude'),(6.94,'glm'),(7.61,'gemini'),(8.31,'qwen'),
      (9.04,'grok'),(9.76,'kimi'),(10.61,'chatgpt'),(11.85,'deepseek'),(12.94,None)]
# The paired assembly replaces the turn between the two existing arcs.
CUTS=MACRO_TAKES[:2]+[(PAIR_IN,'pair'),(PAIR_OUT,'gemini')]+MACRO_TAKES[3:]
def deck(t):
    v=track(t,DECK)
    # The core locks on its base without moving the camera.
    return tuple(v[:3]),tuple(v[3:6]),float(v[6]),radians(v[7])

def view(key,u):
    x,y,z,w,h,a,b=DECK_SLOTS[key]
    side=1 if x>0 else -1
    q=sm(-.30,1.3,u)
    if key in ('claude','glm'):
        # Start in three-quarter perspective on the outboard duet. Swing into
        # the central mechanism without letting the nearer two plates cross it.
        eye=(x+side*mix(-4.6,-3.65,q),y+mix(-4.4,-1.4,q),z+mix(18.4,11.6,q))
        aim=(x+side*mix(6.22,.22,q),y+mix(-2.24,-.14,q),z+mix(3.7,.06,q))
        return eye,aim,mix(43,38,q),side*radians(mix(-5,-.8,q))
    if key in ('gemini','qwen'):
        eye=(x+side*mix(-6.45,-2.65,q),y+mix(-2.48,.72,q),z+mix(15.26,11.3,q))
        aim=(x+side*mix(.62,-.43,q),y+mix(-.66,.15,q),z)
        # Leave the leading and trailing points in frame as the four vanes arrive.
        gate=1-sm(.48,.82,u) if key=='gemini' else 0.
        return eye,aim,mix(40,37,q)+5.2*gate,side*radians(mix(-3.6,.9,q))
    if key in ('grok','kimi'):
        eye=(x+side*mix(-2.49,-5.38,q),y+mix(.67,-2.61,q),z+mix(13.2,12.3,q))
        aim=(x+side*mix(1.16,-.91,q),y+mix(.62,-.58,q),z)
        return eye,aim,mix(42,38,q),side*radians(mix(3.77,-.95,q))
    if key=='chatgpt':
        eye=(x+mix(-7.22,-4.61,q),y+mix(-2.9,.35,q),z+mix(19.13,15.61,q))
        aim=(x+mix(-.51,.17,q),y+mix(-.82,.06,q),z)
        return eye,aim,mix(41,38,q),radians(mix(-5.2,.33,q))
    eye=(x+mix(6.25,4.93,q),y+mix(-3.5,1.09,q),z+mix(18.8,14.25,q))
    aim=(x+mix(-.39,.12,q),y+mix(-2.26,.27,q),z)
    return eye,aim,mix(40.5,37.6,q),radians(mix(4.8,.83,q))

def finale(t):
    # Shoot through the throat of the city, easing out over the downstage
    # modules. Both casts keep their silhouettes for the full final four seconds.
    eye,aim,fov,roll=view('deepseek',1.)
    u=ease(12.94,14.044,t)
    v=sm(14.03,18.50,t)
    extra=sin(pi*u)
    endeye=(0.0,18.72+.55*v,46.21+1.96*v)
    endaim=(0.0,9.+.18*v,0.0)
    eye=lerp(eye,endeye,u)+np.array((-1.72,-3.75,0))*extra
    aim=lerp(aim,endaim,u)+np.array((-1.06,1.21,0))*extra
    return tuple(eye),tuple(aim),mix(fov,43.8,u)+extra*4.35,mix(roll,0,u)-extra*.041

def split(t):
    # A double press on a common camera axis. The black jamb carries the splice.
    u=sm(-.25,1.27,ramp(PAIR_IN,PAIR_OUT,t))
    eye=(0.,19.76,-2.38)
    aim=(0.,20.38,-17.)
    return eye,aim,41.8,0.
def path(t):
    if PAIR_IN<=t<PAIR_OUT:return split(t)
    if t<CUTS[0][0]:return deck(t)
    for (a,key),(b,_) in zip(MACRO_TAKES,MACRO_TAKES[1:]):
        if t<b:return view(key,(t-a)/(b-a))
    return finale(t)
def camera(d,t):
    eye,aim,fov,roll=path(t)
    d.camera(eye,aim,fov,roll,.052)
    d.sky(K)
    d.sun((-.39,.725,.641))
    # Close-up units frame a fixed section of the same print for every take.
    shift,lift,trim=0.,0.,1.
    if PAIR_IN<=t<PAIR_OUT:
        with d.group((0.,45.,-49.),scale=(.835,.835,1)):flags(d,True)
        return eye,aim,fov,roll
    if CUTS[0][0] <= t < CUTS[-2][0]:
        k=next(k for (a,k),(b,_) in zip(CUTS,CUTS[1:]) if a<=t<b)
        shift,lift,trim={'claude':(-32.,8.,1.),'glm':(24.,16.5,1.75),
                         'gemini':(-22.,10.,1.),'qwen':(36.,9.,1.45),
                         'grok':(-29.,10.,1.),'kimi':(33.,9.,1.51),
                         'chatgpt':(-36.,8.,1.)}[k]
    with d.group((shift,lift,0),scale=(trim,trim,1.)):flags(d)
    return eye,aim,fov,roll
