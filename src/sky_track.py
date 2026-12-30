"""Continuous positions and cameras. Camera keys are independent of frame rate.
The first movement translates with the group. The camera then remains outside
a stationary cloud bank, finally riding with the new machine during the pass.
"""
from sky_hulls import *
from flight import track
MARKS=dataset('skyward')
CUTS=MARKS['cuts']
SINGLE,INSIDE,ENTER,CHANGE=CUTS
PARALLEL=18.2
BREAK=20.61
WAIT_END=14.6
LEAVE=22.55
LEVEL=5.36

STATIONS=np.asarray(MARKS['four_by_two'],dtype=float)

def advance(t):
    # One inertial trajectory through both edits. The first two lenses ride
    # with the formation, the third is on its own dolly outside the cloud.
    return 39.*(t-ENTER)

def flight_path(t):
    # Fixed station vectors and a single, slow trim change. Both diamonds
    # share this pose, including during fractional shutter samples.
    off=(advance(t),0.,0.)
    attitude=rz(.054+.0027*sin(.79*(t-ENTER)))@rx(.251+.009*sin(.68*(t-ENTER)))
    return [('j10',p,attitude) for p in STATIONS+off]

def lead(t):
    return 'f22',np.array((advance(t),13.39,1.8)),rx(-.022+.197*sm(2.28,5.57,t))

def formation(t):
    pack=flight_path(t)
    marks=track(t,MARKS['lead' if t<INSIDE else 'close'])
    anchor=pack[7][1] if t>=INSIDE else np.array((advance(t),0.,0.))
    marks[:3]+=anchor
    marks[3:6]+=anchor
    return marks,[lead(t)]+pack

def _rail(keys):
    # Natural cubic through the existing camera marks. The lens carries its
    # acceleration through a mark instead of braking and relaunching there.
    keys=np.array(keys,dtype=float)
    x=keys[:,0];y=keys[:,1:]
    dt=np.diff(x)
    v=np.diff(y,axis=0)/dt[:,None]
    a=np.zeros_like(y)
    side=np.diag(dt[1:-1],1)
    coeff=side+side.T+np.diag(2*(dt[1:]+dt[:-1]))
    a[1:-1]=np.linalg.solve(coeff,6*np.diff(v,axis=0))
    def sample(t):
        i=min(len(dt)-1,max(0,np.searchsorted(x,t)-1))
        b=(t-x[i])/dt[i];c=1-b
        return c*y[i]+b*y[i+1]+dt[i]**2/6*((c**3-c)*a[i]+(b**3-b)*a[i+1])
    return sample

_inbound=_rail(MARKS['cloud'][:9])

def cloud_track(t):
    # Rejoin the original dolly after the last exhaust has disappeared.
    if t>=13.33:return track(t,MARKS['cloud'])
    m=_inbound(t)
    if t<=12.98:return m
    return lerp(m,track(t,MARKS['cloud']),ease(12.98,13.33,t))

def nose_position(t):
    return 164.61+23*(t-PARALLEL)

def gap(t):
    if t<PARALLEL:return -38*max(0,1-(t-WAIT_END)/(PARALLEL-WAIT_END))**1.571
    if t<LEAVE:return 0.
    return 7.616*(t-LEAVE)**2

def chase(t):
    # Orientations only change around the longitudinal axis in the alignment
    # and overtake. Thus the longitudinal gap is also the physical nose gap.
    x=nose_position(t)
    change=sm(20.73,21.84,t)
    lev=LEVEL+change*2.13
    sway=sin(pi*sm(PARALLEL,BREAK,t))
    blue=('f22',np.array((x-NOSES['f22'],lev+.107*sway,0.)),rx(.388-.027*sway))
    red='j20' if t<CHANGE else 'arrow'
    b=(.411+.181*(1-sm(15.29,17.98,t))-.066*sway)*(1-sm(BREAK,21.161,t))
    if red=='arrow':
        b=.586*sm(21.351,22.231,t)+.101*sm(22.58,23.996,t)
        b*=1-sm(24.69,25.47,t)
    p=np.array((x+gap(t)-NOSES[red],-lev+.228*sway,0.))
    return blue,(red,p,rx(b))

def pursuit(t):
    blue,red=chase(t)
    if t<PARALLEL:
        marks=track(t,MARKS['cloud'])
    elif t<CHANGE:
        marks=track(t,MARKS['wing_in'])
        lift=sin(pi*sm(PARALLEL,BREAK,t))
        marks[2]+=1.07*lift
        marks[0]+=.423*lift;marks[3]+=.423*lift
        marks[:3]+=red[1];marks[3:6]+=red[1]
    else:
        marks=track(t,MARKS['wing_out'])
        # The actual cream seam on the underside is now 26 px tall and
        # meets the next layout at y=728 on the left and y=352 on the right.
        if t>=25.781:
            k=sm(25.781,25.9,t)
            marks[1]+=(STRIPE_Y-STRIPE_DISTANCE+1.677)*k
            marks[7]+=(-degrees(atan2(376,1920))+11.081)*k
        marks[:3]+=red[1];marks[3:6]+=red[1]
    return marks, [blue,red] if 14.899<=t<25.251 else [red]

def arrange(t):
    if t<ENTER:return formation(t)
    if t<13.99:
        marks=cloud_track(t)
        if t<13.33:return marks,flight_path(t)
        return marks,[]
    return pursuit(t)

def camera_for(d,t,marks):
    eye,aim,fov=marks[:3],marks[3:6],marks[6]
    # Close focusing distances apply only in the wing match and cockpit.
    near=.032 if INSIDE<=t<ENTER or 20.96<t<21.54 or t>=25.31 else .291
    # At the vertical tilt, define an explicit compound roll to avoid the
    # singularity of a Y-up camera. The wing seam settles into a shallow slash.
    if 25.63<t:
        s=sm(25.63,25.912,t)

        # Avoid the camera utility's special case exactly at the pole.
        if eye[2]-aim[2]<.0023:eye[2]=aim[2]+.0023
        w=unit(aim-eye)
        a=atan2(-w[1]*w[0],-w[2])
        roll=(1-s)*radians(marks[7])+s*(a-atan2(376,1920))
        basis=platecam(d,eye,aim,fov,roll,near)
    else:basis=platecam(d,eye,aim,fov,radians(marks[7]),near)
    return eye,basis,fov
