"""The illuminated city, rural house and articulated student, from the original production."""
from forge import *
import json


def track(t, keys):
    """Time-parametric C1 curve through lens marks, with limited tangents."""
    keys=np.asarray(keys,dtype=float)
    if t<=keys[0,0]: return keys[0,1:]
    if t>=keys[-1,0]: return keys[-1,1:]
    j=np.searchsorted(keys[:,0],t)-1
    def vel(i):
        if i<=0 or i>=len(keys)-1:return np.zeros(keys.shape[1]-1)
        a,b,c=keys[i-1:i+2]
        l=(b[1:]-a[1:])/(b[0]-a[0]);r=(c[1:]-b[1:])/(c[0]-b[0])
        return np.where(l*r>0,2*l*r/np.where(l*r>0,l+r,1.),0.)
    a,b=keys[j:j+2];dt=b[0]-a[0];u=(t-a[0])/dt
    return a[1:]+(b[1:]-a[1:])*(u*u*(3-2*u))+dt*u*(1-u)*((1-u)*vel(j)-u*vel(j+1))


def patch(d,pts,c):
    """Triangulate a small concave, planar outline in its dominant plane."""
    v=np.asarray(pts,dtype=float)
    normal=np.cross(v,np.roll(v,-1,axis=0)).sum(axis=0)
    j=np.argmax(abs(normal))
    q=v[:,[(j+1)%3,(j+2)%3]]
    ids=list(range(len(pts)))
    if normal[j]<0:ids.reverse()
    fs=[]
    def cross(a,b,p):
        x,y=q[b]-q[a];u,v=q[p]-q[a]
        return x*v-y*u
    while len(ids)>3:
        for i,b in enumerate(ids):
            a,e=ids[i-1],ids[(i+1)%len(ids)]
            if cross(a,b,e)<1e-11:continue
            if any(min(cross(a,b,k),cross(b,e,k),cross(e,a,k))>=-1e-12 for k in ids if k not in (a,b,e)):continue
            fs.append((a,b,e));ids.pop(i)
            break
        else:
            fs.extend((ids[0],ids[i],ids[i+1]) for i in range(1,len(ids)-1))
            ids=[];break
    if len(ids)==3:fs.append(tuple(ids))
    if fs:d.mesh(v,fs,c)


def paper(d,pts,z,c):
    patch(d,[(x,y,z) for x,y in pts],c)


def oval(d,pos,scale,c,n=16):
    with d.group(pos,scale=scale):d.ball(O,1,c,n)


def strip(d,edges,c):
    d.mesh([p for e in edges for p in e],[(i,i+1,i+3,i+2) for i in range(0,len(edges)*2-2,2)],c)


def disc(d,pos,r,c,n=48):
    x,y,z=pos
    d.mesh([pos]+[(x+r*cos(tau*i/n),y+r*sin(tau*i/n),z) for i in range(n)],[(0,i+1,1+(i+1)%n) for i in range(n)],c)


def annulus(d,pos,r0,r1,c,n=64,a0=0,a1=tau):
    x,y,z=pos
    strip(d,[[(x+cos(t)*r,y+sin(t)*r,z) for r in (r0,r1)] for t in np.linspace(a0,a1,n+1)],c)


def billboard(d,x,y,z,w,h,c):
    d.quad((x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z),c)


# ---- 10.34. A single light, then a tower, a street, and a city. ------------
def water_tank(d,x,y,z,s):
    with d.group((x,y,z),scale=s):
        d.cyl((0,4.3,0),2,3.7,(K,K,B),12)
        d.cyl((0,6.68,0),2.25,1.12,K,12,r2=.08)
        for i in [-1,1]:
            for j in [-1,1]:
                d.beam((i*1.28,0,j*1.28),(i*1.1,2.5,j*1.1),.24,K)
            d.beam((-1.2,0,i*1.2),(1.15,2.5,i*1.15),.11,K)
            d.beam((1.2,0,i*1.2),(-1.15,2.5,i*1.15),.11,K)
        for h in (2.6,4.5,5.95):d.cyl((0,h,0),2.08,.16,K,12)


def downtown(d):
    rng=random.Random(791)
    entries=[]
    def pane(x,y,z,w,h,axis,c,time):
        b=max(0,min(47,round((time-10.34)*22)))
        entries.append((b,x,y,z,w,h,axis,c))
    # The center pane and its 447 neighbours retain the steel ingots' aspect.
    x0=1.525;w=48.8;dep=31
    d.box((x0,49,-dep/2-.3),(w,98,dep),K)
    d.box((x0,49,-dep/2-.25),(w+.28,98,.14+dep),K)
    for i in range(16):
        x=(i-7)*3.05
        for j in range(28):
            y=54+(j-14)*3.25
            billboard(d,x,y,-.025,2.4,1.12,B)
            tm=10.34 if (i,j)==(7,14) else 10.66+hypot((i-7)*.93,(j-14)*.8)*.032+rng.random()*.06
            pane(x,y,0,2.4,1.12,0,W,tm)
            billboard(d,x,y+.91,-.055,2.4,.065,B)
        d.box((x+1.525,51,.01),(.27 if i%4!=3 else .44,92,.49),(K,K,B))
    for j in range(28):
        for i in range(10):
            pane(x0+w/2+.19,54+(j-14)*3.25,-2-3*i,1.38,1.08,1,W if rng.random()<.45 else B,11.08+rng.random()*.21)
    def crown(x,y,z,w,dep,h,style):
        mat=(K,K,B)
        d.box((x,y+h/2,z),(w,h,dep),mat)
        for j in range(1,6):
            xx=x+w*(j/6-.5)
            d.box((xx,y+h*.55,z+dep/2),(.4,h*1.1,.5),B)
        for j in range(1,int(h/4)):
            pane(x,y+j*3.9,z+dep/2+.16,w*.84,.7,0,W,11.12+.41*rng.random())
        if style:
            d.cyl((x,y+h+3.5,z),w*.34,7,mat,8,r2=w*.21)
            d.cyl((x,y+h+11,z),w*.2,8,mat,8,r2=w*.06)
            d.cyl((x,y+h+20,z),.54,12,K,6,r2=.17)
            d.ball((x,y+h+26,z),.47,W,6)
    crown(x0,98,-15,39,25,11,False)
    crown(x0,109,-15,27,21,10,False)
    crown(x0,119,-15,14,13,10,True)
    for i in (-1,1):
        d.box((x0+i*23.5,49,-11),(3.8,99,26),(K,K,B))
        for h in (96,98,100):
            d.box((x0+i*23.5,h,-11),(3.9,.5,26.4),B)
    # Staggered brick bays and setback towers. Windows light in travelling bands.
    def block(x,z,w,dep,h,k,l):
        front=z+dep/2;right=x+w/2
        high=h>88;close=z>-290 and -330<x<440
        d.box((x,h/2,z),(w,h,dep),K)
        if k%3==1:
            d.box((right-.43,h*.48,z),(.93,h*.95,dep-1.6),B)
            for jj in range(-3,4):d.box((right+.04,h*.47,z+jj*dep*.14),(.17,h*.94,.85),K)
        if x<0:d.box((x-w*.5,h*.49,z),(.36,h*.97,dep*.56),B)
        d.box((x,h,z),(w+.36,.4,dep+.36),B if k%4!=0 else K)
        d.box((x-.12*w,h+1.25,z),(w*.49,2.6,dep*.52),K)
        if (h>100 and k%3!=1 or k%24==2) and x<225:
            crown(x,h+.3,z,w*.72,dep*.76,h*.13,False)
            crown(x,h*1.13+.3,z,w*.44,dep*.53,8+min(23,h*.088),k%2==0)
            if k%2:
                d.box((x,h*1.16+18,z),(w*.19,17,dep*.24),K)
                d.cyl((x,h*1.16+29,z),1,24,K,10,r2=.08)
        elif high:
            d.box((x,h+5.5,z),(w*.81,11,dep*.78),K)
            for ii in (-1,1):
                d.box((x+ii*w*.31,h+13,z),(.95,5,1.2),K)
                d.box((x+ii*w*.31,h+6,z+dep*.4),(.96,10,1),W)
        elif k%3==1 and close:water_tank(d,x+w*.24,h,z+dep*.25,.8+rng.random()*.5)
        elif k%3==2:
            d.box((x+w*.28,h+3,z),(.45,11,.45),K)
            d.box((x+w*.28,h+7,z),(4,.18,.18),K)
        if k%5==0 or high:
            for i in (-.45,-.32,.32,.45):
                d.box((x+w*i,h*.53,front+.04),(.61,h*.998,.52),B if k%4==0 else K)
        if not close and rng.random()<.2:return
        floor=3.7 if close else 5.1
        rows=int((h-3)/floor)
        for side,length in enumerate((w,dep)):
            if side and (x>300 or not close):continue
            pitch=(3.65 if close else 5.4)
            cols=max(2,int((length-2)/pitch))
            pitch=(length-2)/cols
            arrival=11.02+min(.94,abs(x)*.00163+abs(z)*.00178)+.17*rng.random()
            for j in range(rows):
                if rng.random()<(.18 if close else .33):continue
                y=3+j*floor
                lit=.54 if close else .28
                full=(j+3*k)%8==0 and k%4==0
                for i in range(1 if full else cols):
                    if not full and rng.random()>lit:continue
                    q=0 if full else (i+.5-cols/2)*pitch
                    a=length*.86 if full else pitch*(.53 if k%2 else .37)
                    b=1.13 if k%2 else 1.73
                    c=W if rng.random()<(.93 if side==0 else .27) else B
                    pane(right+.091 if side else x+q,y,z+q if side else front+.087,a,b,side,c,arrival+.15*j/max(rows,1)+.17*rng.random())
    special={(-2,-1):105,(-4,-2):163,(2,-1):134,(1,-3):115,(-3,-4):152,(3,-5):137,(9,0):97}
    k=0
    for j in range(1,-11,-1):
        for i in range(-13,15):
            if j==0 and i==0 or j==1 and -1<=i<=1 or abs(i-5)<=1:continue
            if j<-4 and rng.random()<.28:continue
            x=i*52+rng.uniform(-3,3);z=j*51-19+rng.uniform(-4,4)
            h=rng.uniform(28,96) if j<0 else rng.uniform(24,61)
            if j<-3 and rng.random()<.2:h*=1.48
            if i>=3:h*=.56
            block(x,z,rng.uniform(25,41),rng.uniform(23,40),special.get((i,j),h),k,j);k+=1
    return entries


def city_lights(d,t):
    # The building model contains the unlit panes. Separate, cached wave fronts
    # make a light permanent once its electrical circuit is closed.
    with d.model('flight.blocks') as bake:
        if bake:
            entries=downtown(d)
            d.flight_waves=[[] for _ in range(48)]
            for e in entries:d.flight_waves[e[0]].append(e[1:])
    for key in range(min(48,1+max(0,floor((t-10.34)*22)))):
        with d.model(('flight.w',key)) as bake:
            if bake:
                for x,y,z,w,h,side,c in d.flight_waves[key]:
                    if not side:billboard(d,x,y,z,w,h,c)
                    else:d.quad((x,y-h/2,z-w/2),(x,y+h/2,z-w/2),(x,y+h/2,z+w/2),(x,y-h/2,z+w/2),c)


def bridge(d):
    # Twin gothic arches, trussed roadway and stiffening girders.
    z=208;y=26
    d.box((30,y-1.2,z),(844,2.4,18),K)
    for side in (-1,1):
        zz=z+side*8.7
        for yy in (y-2.6,y+.29):d.box((30,yy,zz),(844,.29,.4),B)
        for i in range(-75,83):
            a=i*5.2
            d.beam((a,y-2.62,zz),(a+5.2,y+.34,zz),.22,B)
            d.beam((a,y+.29,zz),(a+5.2,y-2.67,zz),.19,B)
            d.box((a,y-.91,zz),(.22,3.8,.22),K)
        d.box((30,y+1.6,zz),(844,.3,.45),K)
        # The main cables sag to the deck in between the pylons.
        for xa,xb,ya,yb,sag in [(-317,-51,30,107,28),(-51,169,107,107,70),(169,435,107,30,28)]:
            def point(u):return (mix(xa,xb,u),mix(ya,yb,u)-4*u*(1-u)*sag,zz)
            arc=[point(i/64) for i in range(65)]
            d.path(arc,.61,K)
            d.path([(x,h+.47,b+.31) for x,h,b in arc],.186,W,4)
            for i in range(1,64):
                x,h,b=arc[i]
                if h>y+1.4:d.beam((x,y+1.2,b),(x,h,b),.313,B if side>0 else K)
        for i in range(-16,19):
            x=24*i+8
            d.box((x,y+3.82,zz),(.24,7.7,.24),K)
            d.beam((x,y+7,zz),(x,y+8,zz-2*side),.22,K)
            d.box((x,y+7.9,zz-side*2),(.64,.32,1.45),W)
    for x in (-51,169):
        d.box((x,9,z),(17,21,41),(K,K,B))
        d.box((x,19.5,z),(18,1.6,42),K)
        for s in (-1,0,1):
            zz=z+14*s
            d.box((x,64.3,zz),(10,90,5.7),(K,K,B))
            d.box((x,63.5,zz),(11,85,5.12),K)
            d.box((x+5.52,66,zz),(.13,78,1.16),B)
            d.box((x+5.52,66,zz+2.47),(.215,78,.221),W)
            d.box((x,109.6,zz),(10.8,3.2,6.42),(K,K,B))
            d.box((x,111.6,zz),(10,1.1,5.9),K)
            for t in (-1,1):
                d.box((x+5.21*t,102,zz),(.83,7.2,.9),B)
        for s in (-1,1):
            for i in (-1,1):
                a=z+7*s
                d.beam((x,79,a+5*i),(x,90,a),3.32,K,10)
                for f in (-5.01,5.01):
                    d.tri((x+f,78,a+5*i),(x+f,91,a+5*i),(x+f,91,a),K)
            for i in range(4):
                for sg in (-1,1):
                    u=(x+sg*4.94,92.5+2.8*i,z+s*7)
                    d.box(u,(.18,.71,6.7),B)
        d.box((x,99,z),(9.75,17.5,32),K)
        for h in (90,93,106):d.box((x,h,z),(11,.91,35),(K,K,B))
        for s in (-1,1):
            d.box((x+5.1*s,66,z+16.69),(.34,89.6,.8),B)
            d.box((x+5.1*s,109.95,z+16.98),(.62,2.51,.35),W)
        for h in (48,61,77):
            d.box((x,h,z+16.8),(10.6,.45,.35),B)
    # Elevated passenger railway closer to the city.
    z=133;y=16
    d.box((0,y,z),(1300,2,8),K)
    for j in (-3.8,-2.1,2.1,3.8):
        d.box((0,y+1.17,z+j),(1300,.21,.22),W if j>3 else B)
    for i in range(-32,33):
        x=i*18
        for j in (-3.2,3.2):
            d.box((x,7.9,z+j),(1.1,16,1.1),(K,K,B))
            for s in (-1,1):d.beam((x,8,z+j),(x+6*s,15,z+j),.9,K)
        d.box((x,y-1.9,z),(1.4,1.5,10),K)
        for j in range(9):d.box((x+j*2,y+1,z),(.68,.36,9.1),K)


def coupe(d,c):
    with d.model(('flight.coupe',c)) as bake:
        if not bake:return
        # Rounded fenders and a split windshield, no postwar tail fins.
        d.box((0,.66,0),(4.91,.7,1.95),c)
        d.box((-.18,1.24,0),(2.23,.72,1.69),K)
        d.box((-.18,1.58,0),(2.32,.16,1.79),c)
        for k in (-1,1):
            d.box((-.18+1.28*k,1.24,0),(.19,.9,1.73),c,rot=(0,0,.52*k))
            d.box((-.18,1.29,k*.87),(.16,.58,.1),c)
            d.box((.86*k,.95,0),(2.35,.22,1.43),c)
            for j in (-1,1):
                d.cyl((k*1.57,.38,j*.97),.42,.17,K,10,rot=(pi/2,0,0))
                d.cyl((k*1.57,.38,j*1.07),.19,.04,W,8,rot=(pi/2,0,0))
            d.box((2.46,.79,k*.67),(.1,.27,.31),W)
        d.box((2.5,.49,0),(.1,.12,2.05),W)


def streamliner(d):
    with d.model('flight.train') as bake:
        if not bake:return
        for i in range(8):
            x=-22.3*i
            d.box((x,2.54,0),(21.8,3.64,3.7),W if i==0 else K)
            d.box((x,4.48,0),(21.74,.41,3.12),W)
            for side in (-1,1):
                z=side*1.87
                d.box((x,1.59,z),(21.81,.34,.05),B if i==0 else W)
                if i>0:
                    for j in range(-6,7):d.box((x+1.48*j,2.83,z),(1.05,1.28,.046),W)
                else:
                    d.box((x,2.94,z),(21.7,1.54,.052),K)
                    for j in range(10):d.box((x+j-9,2.91,z+side*.06),(.18,1.28,.08),W)
                for j in (-9,-7,7,9):d.cyl((x+j,.49,z*.87),.63,.32,K,8,rot=(pi/2,0,0))
        d.box((11.36,2.43,0),(1.8,3.08,3.68),W,rot=(0,0,.51))
        d.box((12.96,1.17,0),(2.43,1.42,3.68),W)
        d.box((12.52,2.84,0),(.42,1.25,3.7),K,rot=(0,0,.51))


def industry(d):
    rng=random.Random(293)
    d.box((0,-4,0),(3600,5,3300),B)
    d.box((0,-1.5,-665),(2400,6,1473),K)
    d.box((270,-1.8,80),(167,6,700),K)
    for i in range(480):
        x,z=rng.uniform(-720,700),rng.uniform(65,393)

        if 182<x<352:continue
        d.box((x,0,z),(rng.uniform(3,27),.06,rng.uniform(.22,1.02)),W if rng.random()<.18 else K)
    for x,z,w in ((265,7,1),(375,41,.78),(275,-173,.94),(403,-159,1.23),(261,-328,.97)):
        with d.group((x,0,z),scale=w):
            for b in range(3):
                x0=b*28-28
                d.box((x0,8,0),(28,16,74),K)
                for j in range(-3,4):
                    zz=j*10
                    d.box((x0,17.8,zz),(27.8,5.7,1.6),B)
                    d.box((x0,17.8,zz+.9),(27.5,2.6,.21),W)
                    d.box((x0,17.8,zz-4.51),(27.95,1,11.53),K,rot=(-.49,0,0))
                    for k in range(-4,5):d.box((x0+3*k,17.8,zz+1.12),(.39,3,.4),K)
                for j in range(-4,5):
                    d.box((x0+2.8*j,9,37.32),(1.81,7,.67),W)
            for i in range(3):
                h=68+i*4.45;xx=22*i-26
                d.cyl((xx,h/2,-47),4.19,h,(K,K,B),12,r2=2.3)
                d.cyl((xx,h-.61,-47),2.81,1.39,K,12)
                for j in range(3):d.cyl((xx,h-4.5-j*2.78,-47),2.58+j*.09,.8,W,12)
            for i in range(3):
                d.cyl((48.1,10.2,i*19-22),8.23,20.4,(K,K,B),20)
                d.cyl((48.1,21.38,i*19-22),8.45,2.4,K,16,r2=3.51)
                for j in (3,13,19.6):d.cyl((48.1,j,i*19-22),8.47,.37,W,16)
            for i in range(4):
                x=52.7+i*1.53
                d.path(((x,1,39),(x,14.3,39),(x,14.3,22),(24,14.3,22)),.57,W if i%2 else B)
    for i in range(4):
        z=88+31*i;x=294+13*(i%2)
        d.cyl((x,16,z),11,32,K,24)
        d.cyl((x,34,z),11,4,B,24,r2=1)
        for j in range(3):d.cyl((x,20+j*5,z),11.2,.61,W,24)
    # Low, layered city silhouette far behind the towers.
    for j in range(210):
        x=j*12-1260;h=35+rng.random()**2*95
        d.box((x,h/2,-846),(rng.uniform(11,32),h,35),K)
        d.box((x,h,-846),(8,24,6),K)



# The bright third wire is a single catenary that takes over the frame.
def pylon(d):
    knots=[(0,6.52),(31,3.25),(53,1.95),(71,1.28),(89,1.34),(96,.25)]
    for (y,r),(h,f) in zip(knots,knots[1:]):
        n=round((h-y)/6)
        for j in range(n):
            a,b=mix(y,h,j/n),mix(y,h,(j+1)/n)
            w,s=mix(r,f,j/n),mix(r,f,(j+1)/n)
            for i in (-1,1):
                for k in (-1,1):
                    d.beam((i*w,a,k*w),(i*s,b,k*s),.33,K)
                    if i==1 and k==1:
                        d.beam((i*w,a,k*w+.18),(i*s,b,k*s+.18),.058,W)
                    d.beam((i*w,a,k*w),(-i*s,b,k*s),.16,K)
                    d.beam((i*w,a,k*w),(i*s,b,-k*s),.16,K)
                d.beam((i*w,a,w),(i*w,a,-w),.2,K)
                d.beam((w,a,i*w),(-w,a,i*w),.2,K)
    for y,w in ((63,14),(76,10),(90,14)):
        for i in (-1,1):
            for k in (-1,1):
                d.beam((0,y,k*1.1),(i*w,y,k*.7),.34,K)
                if k==1:d.beam((0,y+.16,1.31),(i*w,y+.16,.91),.055,W)
                d.beam((0,y+3.5,k*1.1),(i*w,y,k*.7),.34,K)
                for j in range(6):
                    x=w*j/6
                    d.beam((i*x,y,k*.77),(i*(x+w/6),y+3.5*(1-(j+1)/6),k*.77),.18,K)
            d.beam((i*w,y,.86),(i*w,y,-.86),.38,K)
            d.rod((i*w,y,0),(i*w,y-4,0),.22,K,6)
            for j in range(8):d.cyl((i*w,y-.64-.39*j,0),.47,.22,W if j%2 else K,8,r2=.3)
            d.box((i*w,y-3.95,0),(1.1,.42,.79),K)


def grid(d):
    for i in range(-1,7):
        z=182-i*166
        with d.group((246,0,z)):
            with d.model('flight.pylon') as fresh:
                if fresh:pylon(d)
        for y,w in ((59,14),(72,10),(86,14)):
            for s in (-1,1):
                hot=y==86 and s==1
                x=246+s*w
                arc=[(x,y-36*u*(1-u),z-166*u) for u in np.linspace(0,1,53)]
                d.path(arc,.137 if hot else .092,W if hot else K)
    for s in (-1,1):
        for j in range(8):
            x=246+14*s
            d.box((x,.73,j*4.2-121),(1.8,4,1.8),B)


def stack_smoke(d,t):
    for x,z,s in ((283,-40,1),(375,41,.78),(403,-159,1.23),(319,-218,.94)):
        h=76.9*s if x==283 else 72.45*s
        if x!=283:x-=4*s;z-=47*s
        with d.group((x,h,z),scale=s):
            edges=[];glint=[]
            for u in np.linspace(0,1,27):
                a=15.3*u-1.84*t+x
                dx=42*u**1.73+sin(a)*u*2.7;dy=49*u-15*u*u+u*2.32*sin(a*.56)
                width=1.83+sin(u*pi)*4.8+u*.63*sin(1.74*a)-1.81*u**8
                vx=width*(1-u*.66);vy=width*u
                edges.append(((dx-vx,dy+vy,0),(dx+vx,dy-vy,0)))
                r=.034+.14*(1-u)*sin(pi*u)
                glint.append(((dx-vx,dy+vy,.15),(dx-vx+r,dy+vy-r,.15)))
            strip(d,edges,K)
            strip(d,glint[:18],B)


def clay_roof(d,w,z,y,depth,dy,detail=False):
    shade=A if detail else GRAY
    for side in (-1,1):
        edges=[]
        for u in np.linspace(0,1,5):
            h=y+dy*(1-u)**1.32
            zz=z+u*side*depth/2
            edges.append(((-w/2,h,zz),(w/2,h,zz)))
        strip(d,edges,(K if detail else CAST) if side>0 else shade)
        for i in (-1,1):
            d.path([(v[(i+1)//2]) for v in edges],.066,shade)
        if detail and side>0:
            for x in np.linspace(-w/2,w/2,int(w/.129)):
                arc=[(x,a[1],a[2]) for a,b in edges]
                d.path(arc,.048,K,6)
                d.rod((x,y,z+depth*.5),(x,y,z+depth*.5+.06),.05,A,7)
                d.rod((x,y,z+depth*.5+.06),(x,y,z+depth*.5+.069),.04,K,7)
            for x in np.linspace(-w/2,w/2,int(w/.37)):
                d.beam((x,y+.09,z+depth*.5-.42),(x,y-.101,z+depth*.5-.07),.093,K)
    d.rod((-w*.514,y+dy,z),(w*.514,y+dy,z),.105,K)
    d.rod((-w*.514,y+dy+.073,z),(w*.514,y+dy+.073,z),.05,shade)
    for i in (-1,1):
        d.rod((i*w*.5,y+dy+.012,z),(i*w*.538,y+dy+.15,z),.07,K)


def elm(d,rng,high=5.8):
    def branch(p,q,r,depth):
        d.rod(p,q,r,K,6,r2=r*.61)
        delta=np.asarray(q)-p
        if depth:
            for j in range(2):
                v=rz(rng.uniform(-.67,.64)+.41*(2*j-1))@ry(rng.uniform(-.61,.61))@delta
                branch(q,q+v*(rng.uniform(.51,.87)),r*.62,depth-1)
        else:
            for k in range(3):
                a=rng.uniform(.4,1.4)*high*.083
                offset=np.array([rng.uniform(-.34,.34),rng.uniform(-.18,.12),rng.uniform(-.27,.27)])
                oval(d,q+offset,(a*1.25,a*.67,a),K,7)
    branch(np.zeros(3),np.array([.21,high*.354,0]),high*.034,4)
    branch(np.array([.091,high*.18,0]),np.array([high*.16,high*.38,-.08]),high*.026,3)


def valley(d):
    rng=random.Random(1950)
    d.box((0,-2.07,0),(1200,4,1200),K)
    for j in range(19):
        # Irregular level fields cut obliquely across the valley floor.
        a=j*12-94
        widths=[(a*.28+12*sin(x*.021),x) for x in range(-210,210,8)]
        for s in (-1,1):
            crop=[((s*(a+x),-.04,z),(s*(a+x+rng.uniform(.044,.47)),-.04,z)) for x,z in widths]
            if s>0 and abs(a)>14:strip(d,crop,D)
    for j in range(4):
        z=-80-j*49
        points=[(x,z+rng.uniform(-5,5)) for x in range(-200,205,6)]
        edges=[]
        for x,z0 in points:
            h=3+j*4+(1.4+j*2)*sin(.071*x+j*2)+3*cos(.12*x+j)+rng.uniform(0,5.9)
            edges.append(((x,0,z0+18),(x,h,z0)))
        strip(d,edges,A if j==3 else GRAY if j==2 else CAST if j==1 else WINE)
    for j in range(-8,10):
        for i in range(-11,12):
            if rng.random()<.38 or -2<=i<=2 and -1<=j<=4 or -1<=i<=2 and j>0:continue
            x=10.6*i+rng.uniform(-.86,1.21);z=j*9.4+rng.uniform(-2,1)
            with d.group((x,0,z),rot=(0,(i%4)*.12-.14,0),scale=.84+.23*rng.random()):
                d.box((0,1.17,0),(7,2.45,4),K)
                clay_roof(d,7.7,0,2.31,5,1.2)
                d.box((1.94,2.55,1),(.34,2.3,.39),K)
                if rng.random()<.191:
                    for k in range(3):billboard(d,-1.9+.35*k,1.36,2.053,.46,.818,HONEY)
                if rng.random()<.65:d.box((6,1,0),(1.23,2.36,4),D)
    for i in range(10):
        with d.group((rng.choice([-1,1])*rng.uniform(8.2,15.7),0,rng.uniform(-9,12))):
            elm(d,rng,rng.uniform(4.78,7.03))
    with d.group((-4.87,0,.61)):elm(d,rng,6)
    # Fence and short courtyard wall.
    for s in (-1,1):
        d.box((s*4.4,.64,2.9),(.31,1.44,6.1),D)
        for i in range(15):
            x=s*(1.73+.21*i)
            d.beam((x,0,5.73),(x+rng.uniform(-.09,.1),rng.uniform(.65,1.2),5.73),.1,K)
        for h in (.3,.76):d.beam((s*1.7,h,5.79),(s*4.63,h-.16,5.83),.09,A)


def village_house(d):
    # The front shutter is open. The camera passes through the real aperture.
    for x,w in ((-2.47,3.14),(2.47,3.14)):
        d.box((x,1.22,.01),(w,2.54,.24),K)
        d.box((x,1.08,.133),(w,1.71,.021),D)
    d.box((0,.33,0),(1.82,.72,.26),K)
    d.box((0,2.22,0),(1.82,.57,.26),K)
    d.box((0,1.235,-3.97),(8,2.51,.2),K)
    for side in (-1,1):
        d.box((side*3.96,1.21,-2),(.24,2.49,4),K)
        d.box((side*.88,1.17,.15),(.113,2.34,.13),A)
        d.box((side*.84,1.17,.22),(.081,2.34,.133),K)
        d.box((side*3.63,1.18,.23),(.18,2.36,.18),K)
        d.box((side*3.63,1.2,.337),(.12,2.4,.06),A)
    for y in (.64,1.94,2.16,2.29):
        d.box((0,y,.17),(8.2 if y>2 else 1.97,.122,.15),K)
        d.box((0,y+.064,.218),(8.2 if y>2 else 1.97,.022,.066),A)
    d.box((0,.61,.37),(2.07,.121,.59),K)
    d.box((0,.61,.67),(2.07,.021,.065),A)
    for side in (-1,1):
        # Lattice panel, red slashes are the light grazing the wooden ribs.
        with d.group((side*.84,.72,.16),rot=(0,side*.58,0)):
            d.box((-side*.232,.56,-.03),(.464,1.106,.067),A)
            for i in range(6):
                x=-side*i*.092
                d.box((x,.56,.018),(.021,1.12,.051),K)
                d.box((x,.56,.049),(.006,1.12,.011),R)
            for h in (0,.1,.17,.36,.72,.93,1,1.1):
                d.box((-side*.23,h,.018),(.462,.028,.058),K)
            for i in range(5):
                for h in (0,.92):
                    a=-side*i*.092
                    d.beam((a,h,.049),(a-.092*side,h+.1,.049),.013,K)
                    d.beam((a-.092*side,h+.1,.049),(a,h+.17,.049),.013,K)
            d.box((-side*.478,.55,.045),(.071,1.15,.123),K)
            d.box((-side*.502,.55,.11),(.013,1.15,.015),R)
            for h in (.02,.05,1.07,1.1):
                d.box((-side*.237,h,.06),(.475,.034,.079),K)
        # Old lintel and recessed side walls.
        for i in range(8):
            d.box((side*(2.31+.129*i),1.13,.203),(.116,1.72,.052),K)
        for h in (.37,1.86):
            d.box((side*2.77,h,.252),(1.09,.068,.078),A)
    clay_roof(d,8.81,-1.93,2.38,5.72,1.35,True)
    d.box((2.76,3.66,-2.38),(.41,1.09,.44),K)
    d.box((2.76,4.19,-2.38),(.52,.11,.55),K)
    # Shadows on the foundation and a leaning wooden wheel.
    for i in range(34):
        d.box((-3.9+i*.234,.14,.2),(.215,.23,.22),K)
    with d.group((1.95,.46,.55),rot=(-.32,-.06,0)):
        annulus(d,O,.443,.491,K,44)
        annulus(d,(0,0,.01),.443,.453,A,44)
        for i in range(7):d.box((0,0,0),(.026,.899,.023),K,rot=(0,0,i*pi/7))
        disc(d,(0,0,.056),.084,K)
    for i in range(11):
        x=-2.23+i*.052
        d.rod((x,0,.46),(x+.29,1.1+.07*cos(6*i),.21),.019,K,5)
    d.box((0,2.45,-1.94),(8,.24,4),K)


def room(d):
    d.box((0,.697,-.99),(1.73,.1,.69),K)
    d.box((0,.748,-.99),(1.74,.021,.702),A)
    d.box((0,.719,-.633),(1.743,.013,.013),R)
    for x in (-.8,.8):
        for z in (-.728,-1.27):d.box((x,.33,z),(.061,.69,.061),K)
    d.box((0,.001,-1.25),(7.7,.04,3.47),D)
    d.box((0,1.2,-1.78),(7.5,2.55,.11),K)
    # A broad, backlit paper window occupies the right side of the room.
    with d.group((-.806,0,0)):
        paper_window(d)
    paper(d,[(-2.5,.51),(-2.51,1.9),(-.635,1.48),(-.60,.56)],-1.707,A)
    for x in (-2.43,-2.39,-2.01,-1.83,-1.12):
        d.box((x,1.18,-1.682),(.023,1.26,.034),K,rot=(0,0,.08))
    paper(d,[(-2.19,1.84),(-.671,1.45),(-.669,1.21),(-2.18,1.5)],-1.697,R)
    for x in (-1.91,-.658,.833):
        d.box((x,1.28,-1.643),(.081,2.16,.128),K)
        d.box((x+.048,1.28,-1.575),(.022,2.13,.015),A)
    d.box((.009,.728,-1.527),(2.27,.105,.174),K)
    # A small stack of school papers. No visible writing.
    for i in range(3):d.box((-.285,.762+i*.003,-.881),(.275,.002,.198),W if i!=2 else PAPER,rot=(0,-.32+.06*i,0))
    
    d.tri((-.153,.764,-.84),(.056,.763,-.997),(.69,.763,-.811),R)
    d.tri((-.655,.764,-1.29),(-.29,.764,-1.29),(-.106,.764,-1.007),K)


def paper_window(d):
    d.box((.884,1.32,-1.676),(1.42,1.18,.062),A)
    d.box((.926,1.507,-1.64),(1.277,.749,.03),W)
    for j in range(9):
        x=.293+j*.158
        d.box((x,1.507,-1.579),(.009 if j%4 else .019,.749,.071),R)
    for y in (1.136,1.659,1.791,1.866):
        d.box((.926,y,-1.578),(1.319,.013 if 1.1<y<1.6 else .026,.079),R)
    for j in range(8):
        for y,s in ((1.792,-1),):
            x=.293+j*.158
            d.beam((x,y,-1.592),(x+.079,y+.073*s,-1.592),.012,K)
            d.beam((x+.079,y+.073*s,-1.592),(x+.158,y,-1.592),.012,K)


def glassware(d):
    # A wick lamp, with a thin bell chimney and separate fluted metal burner.
    for y,r,h,c,r2 in [
        (.008,.077,.014,K,.074),(.017,.074,.005,W,.074),(.022,.069,.009,K,.059),
        (.047,.057,.045,(K,A,R),.072),(.073,.072,.013,K,.071),(.087,.071,.018,(K,A,R),.051),
        (.099,.051,.009,K,.026),(.109,.024,.016,(K,A,W),.024),
        (.12,.029,.008,W,.038),(.136,.039,.026,K,.047),
        (.152,.047,.006,W,.048),(.158,.048,.008,K,.046)]:
        d.cyl((0,y,0),r,h,c,44,r2=r2)
    for i in range(27):
        with d.group(rot=(0,i*tau/27,0)):

            d.box((0,.136,.044),(.0034,.016,.0031),W,rot=(.349,0,0))
    d.rod((.018,.125,0),(.066,.12,0),.003,W)
    d.rod((.059,.12,0),(.065,.12,0),.012,(K,R,W),20)
    d.rod((0,.16,0),(0,.173,0),.008,K,10)
    d.rod((0,.165,0),(0,.172,0),.005,A,10)
    for y in (.326,.33):
        d.cyl((0,y,0),.0245,.0025,K,38)
    # Curved glass is drawn only at its edges and its sharp reflections.
    profile=[(.158,.044),(.17,.048),(.19,.0507),(.204,.05),(.222,.045),(.237,.039),(.255,.031),(.267,.0275),(.285,.025),(.316,.023),(.33,.024)]
    for s in (-1,1):
        d.path([(s*r,h,0) for h,r in profile],.0018,K)
        d.path([(s*(r-.001),h,.00155) for h,r in profile[1:]],.00064,W)
        d.path([(s*(r-.0107),h,.025) for h,r in profile[2:6]],.00087,R)
    for i in range(4):
        t=.11+i*.049
        d.path([((r-.0004)*cos(t),h,r*sin(t)) for h,r in profile[1+(i%2):5+i]],.00081,W)
    for z in (.0,.001):
        d.path([(-.0232,h,z) for h in (.278,.319)],.0011,W)
    # Ivory highlight on the pressed glass reservoir.
    strip(d,[[(-.046+x,h,.052),(-.038+x,h,.056)] for x,h in ((.005,.041),(.002,.051),(0,.063))],W)


def lamp(d,t):
    with d.group((0,.76,-.995)):
        with d.model('flight.wick') as bake:
            if bake:glassware(d)
        sway=sin(t*15.4)+.45*sin(34*t+1.7)+.42*sin(8*t)
        # Independently animated cross sections keep the wick anchored.
        with d.group((0,.17,0),rot=(0,atan2(d.flight_eye[0],d.flight_eye[2]+.995),0)):
            for dz,c,s in ((-.001,GOLD,1.42),(0,MELT,1.19),(.001,CREAM,1)):
                v=[]
                for u,r in [(0,.004),(.085,.009),(.18,.011),(.25,.0112),(.39,.0092),(.57,.0061),(.82,.0028),(1,0)]:
                    h=u*(.053+sway*.0022)*s
                    x=(u**1.58*.0053*sway+.0011*sin(u*6+t*19)*u)*s
                    v.append(((x-r*s,h,dz),(x+r*s,h,dz)))
                strip(d,v,c)
            d.tri((-.0032,0,.0016),(.0002,.014,.0016),(.0031,0,.0016),R)



# ---- 18.93. Behind the child's shoulder. ----------------------------------
def student_face(d):
    # Cross sections follow the jaw, the mouth, the nose and the orbital ridge.
    slices=[
        (-.018,-.045,.025,.034),(.001,-.062,.046,.043),(.009,-.071,.069,.046),
        (.016,-.078,.079,.051),(.022,-.082,.082,.055),(.03,-.088,.078,.058),
        (.036,-.091,.081,.06),(.041,-.093,.078,.061),(.045,-.094,.082,.062),
        (.054,-.095,.079,.064),(.061,-.096,.082,.067),(.067,-.096,.089,.068),
        (.073,-.096,.087,.069),(.083,-.096,.08,.07),(.091,-.093,.077,.07),
        (.102,-.091,.076,.07),(.111,-.09,.081,.071),(.121,-.086,.083,.071),
        (.134,-.08,.079,.068),(.15,-.073,.072,.063),(.168,-.06,.053,.049),
        (.181,-.041,.026,.034),(.186,-.022,.016,.017)]
    def xyz(u,row,delta=0):
        y,a,b,w=row
        base=min(b,.078) if .06<=y<=.074 else b
        x=a+(base-a)*(.5+.5*cos(u))
        ridge=max(0,1-abs(u)/.31)
        return (x+(b-base)*ridge+cos(u)*delta,y,(w+delta)*sin(u))
    for k0,k1,c in ((-pi,-1.09,K),(-1.09,-.59,A),(-.59,.96,W),(.96,1.29,R),(1.29,pi,K)):
        p=np.linspace(k0,k1,2+int(8*(k1-k0)))
        n=len(p)
        points=[xyz(u,v) for v in slices for u in p]
        d.mesh(points,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(slices)-1) for i in range(n-1)],c)
    def feature(ids,c):
        patch(d,[xyz(a,slices[i],.0017) for a,i in ids],c)
    for s in (-1,1):
        # Eyebrow, lashes and pupil.
        feature([(s*a,i) for a,i in ((.26,16),(.42,17),(.57,17),(.74,16),(.47,16),(.35,16))],K)
        feature([(s*a,i) for a,i in ((.27,14),(.37,15),(.50,15),(.69,14),(.43,14))],K)
        oval(d,xyz(s*.384,slices[14],.0024),(.0043,.0062,.0061),K,12)
        d.ball(xyz(s*.368,slices[14],.00718),.00206,W,8)
        d.path([xyz(s*a,slices[i],.0017) for a,i in ((.23,14),(.33,15),(.505,15),(.66,14),(.79,14))],.0017,K)
        d.path([xyz(s*a,slices[i],.0017) for a,i in ((.025,10),(.09,10),(.12,10))],.00087,K)
        d.path([xyz(s*a,slices[i],.0018) for a,i in ((.003,7),(.16,7),(.25,7))],.00094,K)
        oval(d,(-.014,.077,s*.067),(.016,.022,.008),W)
        oval(d,(-.014,.079,s*.074),(.009,.013,.004),R)
        d.path([(-.008,.068,s*.078),(-.004,.079,s*.078),(-.009,.085,s*.078),(-.015,.083,s*.078)],.002,K)
        # The cheek and the underside of the jaw remain flat colour shapes.
        d.path([xyz(s*a,slices[i],.0015) for a,i in ((.91,4),(.78,3),(.58,2))],.00069,R)
    # One continuous cropped haircut with an uneven fringe.
    outline=[]
    for u in np.linspace(-pi,pi,69):
        a=abs(u)
        k=round(np.interp(a,[0,.4,.8,1.04,1.2,1.39,1.65,1.91,2.37,pi],[17,18,17,16,13,15,17,13,7,4]))
        k=max(2,min(20,k+round(.9*cos(17*u)+.63*sin(41*u))))
        outline.append((u,k))
    for i in range(len(outline)-1):
        a,k=outline[i];b,j=outline[i+1]
        v=[]
        for h in range(9):
            ia=round(mix(k,len(slices)-1,h/8));ib=round(mix(j,len(slices)-1,h/8))
            v.append((xyz(a,slices[ia],.0068),xyz(b,slices[ib],.0068)))
        strip(d,v,K)
    oval(d,(-.011,.147,0),(.091,.052,.076),K,28)
    oval(d,(-.047,.104,0),(.057,.073,.07),K,24)
    for i in range(9):
        a=i*.207
        p=np.array((-.014+.042*cos(a),.18+.008*sin(a),.007+.02*sin(a)))
        d.rod(p,p+(.011*cos(a),.01+.003*sin(7*a),.003),.008,K,6,r2=.0001)
    # Thin reflected strip on the back of the hair.
    d.path([(-.078,.156,.041),(-.059,.175,.051),(-.036,.184,.049)],.0015,A)


def schoolchild(d,t):
    look=ease(19.43,20.2,t)
    breath=sin(t*3.1)*.002
    pivot=(-.396-.033*look,.936+.051*look+breath,-.676-.024*look)
    with d.group(pivot,rot=ry(-.11+.92*look)@rz(-.43+.81*look)):
        with d.model('flight.student') as fresh:
            if fresh:student_face(d)
    # A student's short cotton jacket. Separate neck, cuff, elbow and wrist.
    d.rod((-.421,.834,-.711),pivot,.047,A,16,r2=.041)
    shoulder=np.array((-.44,.877+.031*look,-.691))
    hip=np.array((-.503,.571,-.665))
    d.rod(hip,shoulder,.117,K,18,r2=.105)
    d.box((-.51,.459,-.648),(.301,.049,.328),K)
    d.box((-.51,.461,-.479),(.298,.019,.015),A)
    for s in (-1,1):
        d.rod(hip+(-.004,-.029,.066*s),(-.31,.53,-.876+.069*s),.065,K,10,r2=.057)
        d.rod((-.31,.53,-.876+.069*s),(-.38,.161,-.941+.097*s),.058,K,10,r2=.041)
        oval(d,(-.342,.128,-.996+.101*s),(.067,.041,.087),K,10)
        for j in (-1,1):
            d.beam((-.51+j*.123,.438,-.648+.13*s),(-.51+j*.155,.013,-.648+.155*s),.028,K)
    oval(d,shoulder-(0,.039,0),(.097,.092,.14),K,18)
    d.cyl((-.44,shoulder[1]+.029,-.697),.073,.044,R,20,rot=(0,0,-.19),r2=.063)
    d.cyl((-.44,shoulder[1]+.036,-.697),.075,.026,K,20,rot=(0,0,-.19),r2=.07)
    d.path([(-.417,shoulder[1]+.043,-.638),(-.373,shoulder[1]+.028,-.671),(-.342,shoulder[1]-.035,-.685)],.0032,W)
    for s in (-1,1):
        a=shoulder+(0,-.024,.1*s)
        b=np.array((-.378,.799,-.758+.133*s))
        hand=np.array((-.22-.025*s,.798,-.94+.071*s))
        wrist=lerp(b,hand,.754)
        d.rod(a,b,.058,K,14,r2=.048)
        d.rod(b,wrist,.049,K,14,r2=.037)
        d.ball(a,.056,K);d.ball(b,.048,K)
        d.rod(lerp(b,wrist,.91),wrist,.04,A,14,r2=.039)
        d.rod(lerp(b,wrist,.84),lerp(b,wrist,.87),.041,R,14,r2=.042)
        d.rod(wrist,hand,.022,W,14,r2=.016)
        oval(d,hand,(.032,.017,.024),W)
        for j in range(4):
            q=hand+(.013,0,.0096*(j-1.5))
            d.rod(q,q+(.034-.002*j,-.015,-.006),.0041,W,8,r2=.0037)
        if s==1:
            d.path([a+(.013,.054,.008),a+(.044,.032,.027),b+(.04,.044,.012),wrist+(-.013,.031,.017)],.0035,R)
            d.rod(hand+(.014,-.022,-.021),hand+(-.043,.103,.005),.0039,K)
            d.rod(hand+(.014,-.022,-.021),hand+(-.04,.095,.009),.0018,W)
            d.rod(hand+(.016,-.025,-.022),hand+(.011,-.011,-.018),.0004,A,r2=.0035)
