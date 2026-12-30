"""Counter-rotating four-lane carriers on the existing skyline yokes.

Both hydraulic rams take the same normalized time supplied by stage.SLOTS.
Reflection is confined to the drive path, never applied to the brand mesh.
"""
from forge import *

TWINS=('hunyuan','nova')
# Named pin positions refer to metal in the vector, not bounding-box centres.
SEATS={'hunyuan':((-.165,-.448),(.165,-.448)),
       'nova':((-.033,-.447),(.033,-.447))}
# The two dark fields and the through-cut crescent are part of Tencent's mark.
ETCH={'hunyuan_1':K,'hunyuan_3':K,'hunyuan_2':PAPER}
# The large bottom plate is the first to climb; two independent satellites
# ride outer rails. Counterparts rotate the opposite way about the shaft.
LANES={'hunyuan':(1,0,2,3), 'nova':(0,1,3,2)}
DIRECTIONS={'hunyuan':((-0.42, .91),(.48,-.88),(.99,.13),(-.92,-.39)),
            'nova':((-.29,-.957),(.29,.957),(-.957,.29),(.957,-.29))}
DEPTH=.066

def trunnion(u):
    tilt=(1-sm(.13,.515,u))*pi/2
    lift=1-sm(.084,.475,u)
    # Guide the folded plates forward of the supports. The stack's
    # plates stay separated by .118 m per unit size during the planar move.
    clearance=.154*sm(.13,.348,u)*(1-sm(.55,.71,u))
    return mat((0,-.609*lift,.73*sin(tilt)+.068*lift+clearance),rx(tilt))

# Captive studs on the broadest parts of each surface, in native die coordinates.
PINS={'hunyuan':((-.052,.295),(-.038,-.341),(.115,-.095),(-.342,.199)),
      'nova':((0.,-.412),(0.,.412),(-.409,0.),(.409,0.))}

def rig(d,key,u,cap,centroids):
    """Current climbs the stem. Two rear cylinders raise the folding cassette."""
    side=-1 if key=='hunyuan' else 1
    ink,flash=(R,FIRE) if side<0 else (B,COBALT)
    feed=sm(.0,.177,u)
    retract=1-sm(.514,.756,u)
    lock=sm(.746,.808,u)
    y=-.562
    with d.model(('twin lift',side)) as first:
        if first:
            d.box((0,y-.62,-.083),(.048,1.145,.069),K)
            d.box((0,y-.62,-.046),(.018,1.149,.008),ink)
            d.box((0,y-.124,-.024),(.351,.084,.135),(K,D,CAST))
            for i in (-1,1):
                d.box((i*.184,y-.119,.031),(.037,.116,.038),K)
                d.box((i*.111,y-.123,.052),(.068,.026,.012),ink)
    if feed:
        d.box((0,y-1.19+.563*feed,-.039),(.019,1.126*feed,.012),flash)
        crest=sin(pi*feed)
        if crest>.002:d.box((0,y-1.19+1.126*feed,-.032),(.025,.13*crest,.012),CREAM)
    # A tapered spindle drives four independently keyed radial slides.
    # The jaws disengage before the spindle retracts through the aperture.
    stow=0. if side<0 else .094
    reach=1-sm(.335+stow,.414+stow,u)
    hold=1-sm(.414+stow,.462+stow,u)
    if retract>.001:
        frame=trunnion(u)
        base=np.array((0,y-.021,-.241))
        axle=lerp(base,frame[:3,3]-.168*frame[:3,2],retract)
        for i in (-1,1):
            a=base+(i*.138,0,0)
            head=axle+(i*.138,0,0)
            d.beam(a,head,.028,(K,D,CAST),.033)
            d.beam(a,lerp(a,head,.56),.044,K,.058)
            d.beam(a+(0,0,.032),lerp(a,head,.54)+(0,0,.032),.007,ink,.004)
            cap(d,head,.024)
        d.rod(axle-(.154,0,0),axle+(.154,0,0),.026,K,12)
        if hold:
            with d.group(frame[:3,3],frame[:3,:3]):
                front=-.168+.505*hold
                d.rod((0,0,-.168),(0,0,front),.017,K,10)
                d.cyl((0,0,front),.022,.009,GOLD,10,(pi/2,0,0))
                if reach:
                    for j,centroid in enumerate(centroids):
                        xpin,ypin=PINS[key][j]
                        relative=frame[:3,:3].T
                        seat=drive(key,j,u,centroid)@np.array((xpin,ypin,-DEPTH,1))
                        pin=relative@(seat[:3]-frame[:3,3])
                        shaft=np.array((0,0,pin[2]-.018))
                        tip=lerp(shaft,pin-(0,0,.018),reach)
                        d.beam(shaft,tip,.019,K,.016)
                        d.beam(shaft+(0,0,.009),tip+(0,0,.009),.005,ink,.004)
                        d.cyl(tip,.017*reach,.036,K,10,(pi/2,0,0))
    if lock>0:
        d.box((0,y-.125,.051),(.094*lock,.015,.017),HONEY)

def drive(key,j,u,centroid):
    """A shared trunnion turns four separate depth lanes upright.
    The pieces translate and pivot within their lane before the axial press.
    All in-plane motion has stopped when the four plates come into contact.
    """
    side=-1 if key=='hunyuan' else 1
    rank=LANES[key][j]
    x,y=centroid
    dx,dy=DIRECTIONS[key][j]
    carriage=trunnion(u)
    open_=sm(.122+.012*rank,.40+.015*rank,u)
    home=1-sm(.366+.012*rank,.648,u)
    yaw=side*(1.19-.146*rank)*home
    throw=(.153+.022*open_ if key=='hunyuan' else .028+.147*open_)*home
    orient=rz(yaw)
    centre=orient@np.array((x+throw*dx,y+throw*dy,0.))
    spin=side*(-1 if rank%2 else 1)*(.44+.068*rank)*home
    # The register closes at .800; the very small rebound belongs to the
    # common base, so no two faces can cross during the detent.
    press=1-ease(.596,.80,u)
    z=(.044+rank*.118)*press
    t=ramp(.80,.923,u)
    # Motion ends at contact.
    plate=mat((centre[0],centre[1],z),rz(yaw+spin))@mat((-x,-y,0))
    return carriage@plate

def pair(d,key,u,centroids,solid,cap):
    rig(d,key,u,cap,centroids)
    for j,p in enumerate(centroids):
        name=key+'_'+str(j)
        if u>=.923:
            solid(d,name,DEPTH)
        else:
            m=drive(key,j,u,p)
            with d.group(m[:3,3],m[:3,:3]):
                solid(d,name,DEPTH)


