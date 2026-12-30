"""Cut-paper weather. Every piece casts its own occluding outline at its
actual scene depth. The bank stays in world space while the two generations
disappear and emerge on opposite sides of it.
"""
from letterpress import *
from flight import track

# Angular strata. Each upper edge is cut twice to give the impression of a
# sharp light border catching the sun and a shadow extending away from it.
CLOUDS=[
    (CREAM,W,PAPER,TINT),(W,PAPER,TINT,L),(ICE,SMOKE,SLATE,COBALT),
    (W,SMOKE,SLATE,B),(SLATE,COBALT,B,NAVY),(COBALT,B,NAVY,K),
    (TINT,L,GRAY,CAST),(CREAM,PAPER,SMOKE,SLATE),(PAPER,TINT,L,GRAY)
]
SILHOUETTES=[
 [(-.538,.046),(-.414,.127),(-.357,.297),(-.282,.319),(-.235,.545),(-.171,.613),
  (-.148,.819),(-.079,.963),(.007,1),(.067,.936),(.104,.742),(.117,.492),(.154,.535),
  (.198,.509),(.239,.342),(.242,.249),(.294,.252),(.346,.161),(.386,.099),(.564,.014)],
 [(-.558,.003),(-.441,.087),(-.395,.221),(-.327,.233),(-.308,.383),(-.258,.456),
  (-.214,.441),(-.191,.355),(-.177,.417),(-.127,.446),(-.074,.362),(-.041,.656),
  (.018,.905),(.087,.996),(.168,.901),(.209,.724),(.238,.397),(.307,.354),(.367,.109),(.532,.045)],
 [(-.594,.033),(-.366,.113),(-.265,.282),(-.204,.266),(-.179,.534),(-.105,.716),
  (-.05,.709),(-.005,.864),(.077,1),(.142,.934),(.173,.759),(.182,.591),(.216,.528),
  (.247,.305),(.296,.286),(.326,.144),(.572,.042)]
]

def billow(d,x,y,z,w,h,paint,kind=0):
    with d.group((x,y,z),scale=(w,h,1)):
        with d.model(('sky_billows',paint,kind)) as make:
            if not make:return
            lip,top,mid,base=CLOUDS[paint]
            path=SILHOUETTES[kind%len(SILHOUETTES)]
            for (a,u),(b,v) in zip(path,path[1:]):
                d.quad((a,-.016,0),(a,u,0),(b,v,0),(b,-.016,0),top)
                d.quad((a,u,.016),(b,v,.016),(b,v*.918,.016),(a,u*.918,.016),lip)
            d.tri((path[0][0],-.016,.019),(-.056,-.143,.019),(path[-1][0],-.016,.019),mid)
            d.quad((-.388,.019,.025),(-.285,.107,.025),(.134,.037,.025),(.262,-.054,.025),mid)
            d.tri((-.222,.084,.036),(-.099,.308,.036),(.219,.093,.036),mid)
            d.tri((-.204,-.057,.047),(.19,.015,.047),(.489,-.022,.047),base)
            d.tri((-.422,.049,.054),(-.186,.127,.054),(.095,.057,.054),top)
            d.tri((-.266,.047,.062),(.012,.062,.062),(.27,-.005,.062),lip)
            d.tri((-.133,.273,.071),(-.042,.468,.071),(.043,.285,.071),mid)
            d.tri((-.061,.384,.079),(.034,.304,.079),(.219,.168,.079),top)

def ridgeline(d,x,y,z,h,setting):
    """A repeating 32-unit engraving in three ink values."""
    colorset=[(W,PAPER,TINT),(PAPER,TINT,L),(W,SMOKE,SLATE),(SMOKE,SLATE,COBALT),
              (SLATE,B,NAVY),(GRAY,CAST,D),(L,GRAY,CAST)]
    with d.group((x,y,z),scale=(1,h,1)):
        with d.model(('sky_ridge',setting)) as make:
            if not make:return
            glint,lit,shadow=colorset[setting]
            rng=random.Random(7401+setting*31)
            for k in range(12):
                xp=k*32/12
                peak=rng.uniform(.331,1.25) if k else .453
                reach=rng.uniform(2.91,5.083)
                a=(xp-reach,-.203,.093*k)
                b=(xp-.37*reach,.473*peak,.093*k)
                c=(xp,peak,.093*k)
                q=(xp+reach,.045,.093*k)
                j=(xp+reach*.375,.481*peak,.093*k)
                e=(xp+reach*.164,.076,.093*k+.022)
                d.quad(a,b,c,e,shadow)
                d.quad(e,c,j,q,lit)
                d.tri(c,(xp-.39*reach,.479*peak,.093*k+.037),lerp(c,e,.451),lit)
                d.tri(c,lerp(j,c,.291),lerp(c,e,.327),glint)
                d.tri(lerp(c,e,.181),lerp(a,b,.659),lerp(c,b,.555),lit)
                d.tri(lerp(c,b,.731),lerp(a,b,.321),lerp(a,b,.704),glint)
                d.tri(lerp(c,e,.382),(xp+.102*reach,.489*peak,.093*k+.052),
                      (xp+.49*reach,.141*peak,.093*k+.053),shadow)
            d.quad((0,-.016,.014),(32,-.016,.014),(32,-25,.014),(0,-25,.014),shadow)

def sky(d,t,cam,marks):
    eye,basis,fov=cam
    d.sky(PAPER)
    d.sun((.516,.812,.243))
    # The travelling set rotates with the lens. Later in the dive the wing
    # itself is the only visible surface.
    if t>=25.804:return
    rise=sm(2.87,5.84,t)
    warm=sm(12.87,15.56,t)
    inner=6.95<=t<10.2
    tilt=-radians(marks[7])
    if inner:tilt+=.321*sm(8.62,10.28,t)
    loc=t if t<10.2 else t-.81*sm(12.78,14.61,t)
    with background(d,eye,basis,fov,dist=574):
        with d.group(rot=(0,0,tilt)):
            # Pale upper lights and a low diagonal cross the long side of
            # the composition. The blue lead has the entire upper sky.
            k=1.14 if inner else (.714 if t<6.95 else 0.)
            diag(d,(-24,3.593,-1.12),(24,.638,-1.12),(0,15,0),W)
            diag(d,(-22,1.14,-1.11),(22,4.63,-1.11),(0,13,0),W)
            diag(d,(-22,-.814,-1.09),(22,6.221,-1.09),(0,17,0),W)
            diag(d,(-23,.226,-1.08),(23,9.547,-1.08),(0,14,0),PAPER)
            diag(d,(-23,2.262,-1.07),(23,7.814,-1.07),(0,13,0),TINT)
            # A single round setting sun is a fixed graphic reference for the
            # long approach. The two planes and upper clouds travel across it.
            sx=5.682-.436*loc if t<6.95 else -5.23-.338*(t-7.2) if inner else 7.23-.887*(loc-10.2)
            sy=1.914+(.36 if inner else .766*rise)-.823*warm
            r=1.052+.474*rise+.11*warm
            d.cyl((sx,sy,-.894),r+.036,.048,TINT,96,(pi/2,0,0))
            d.cyl((sx,sy,-.803),r,.051,CREAM,96,(pi/2,0,0))
            for j in range(3):
                y=sy+.393-j*.843
                d.tri((sx-5.2,y+.07,-.733+j*.043),(sx+2.208,y-.142,-.733+j*.043),
                      (sx-.627,y+.035,-.733+j*.043),W if j<2 else PAPER)
            # High streaks drift slowly. Halftone shadows in the valley travel
            # much faster, and are interrupted by the two lower layers.
            for lane,(rate,ych,paint) in enumerate([(.634,3.31,0),(1.611,-3.466,1)]):
                offset=(lane*3.15-loc*rate)%29
                for j in (-2,-1,0):
                    for n,(off,w,h) in enumerate([(0,10.162,1.31),(9.78,11.21,.758),(17.996,14.21,1.96)]):
                        x=offset+j*29+off
                        if abs(x)>19:continue
                        y=ych+.392*sin(n*4.021+2*lane)
                        if lane:y+=.623*k
                        billow(d,x,y,-.326+.464*lane+.099*n,w,h,paint,n)
            skyline= -4.02 if inner else -4.551-.522*rise+1.493*warm
            if t<6.95:skyline-=.481*rise
            if 21.25<t:skyline-=.844*sm(21.2,22.085,t)
            # An angular dark ground is reserved for the wingtip edges.
            for i,(drop,rate,h,style) in enumerate([
                    (0,1.712,1.736,2),(1.043,3.573,2.114,3),(2.078,6.272,2.41,4)]):
                x=(i*9.3-rate*loc)%32
                y=skyline-drop
                for j in (-2,-1,0):
                    if x+32*j>14 or x+32*(j+1)<-14:continue
                    ridgeline(d,x+j*32,y,1.227+i*1.647,h,style)
            for i,(x,w,r) in enumerate([(0,8,2.31),(8.7,13,2.32),(17.59,7,2.028),(23.46,11,1.931)]):
                a=(x-2.156*loc+16)%31-16
                if abs(a)>13:continue
                billow(d,a,skyline+.063,2.668+i*.121,w,r*.54,7,i%3)

def passing(d,t,cam):
    """Several different focal planes, seen in front of and between hulls."""
    eye,basis,fov=cam
    banks=[
        (1.372,6,4.41,20.2,4.614,2,24.61,-1),
        (1.62,5,-6.931,17.1,3.277,3,10.61,1),
        (2.93,12,-5.931,18.1,2.434,7,11.73,1),
        (3.97,28,-5.911,18.82,3.451,1,14.92,1),
        (4.13,18,5.11,17.84,2.762,0,21.37,-1),
        (5.26,77,-7.79,17.44,3.917,7,6.384,1),
        (6.62,63,-8.53,14.62,4.27,3,8.731,1),
        (6.94,13,-5.48,14.2,2.553,7,39.41,1),
        (7.29,4.8,4.94,11.1,1.522,7,43.26,-1),
        (7.65,1.493,-6.072,17,1.654,1,48.91,1),
        (8.08,1.427,5.202,17,1.796,0,62.75,-1),
        (8.625,3.43,-5.728,12.7,1.27,3,44.731,1),
        (8.905,3.26,5.977,11.5,1.84,7,42.57,-1),
        (9.346,8.463,-4.97,14.7,2.42,2,46.27,1),
        (9.874,12.37,5.54,9.23,1.54,7,43.12,-1),
        (10.328,37.95,-6.81,18.03,2.845,3,22.17,1),
        (11.19,41.56,6.103,17.1,2.681,0,14.48,-1),
        (12.193,27.48,-7.318,17.19,3.63,4,11.28,1),
        (15.309,13.71,-6.31,16.64,3.871,0,21.536,1),
        (15.553,18.23,5.84,14.67,2.995,1,26.24,-1),
        (16.489,31.433,-5.42,14.1,1.652,7,19.437,1),
        (17.224,26.86,5.46,16.2,1.477,0,16.13,-1),
        (18.975,38.13,-6.848,18.631,2.218,7,9.411,1),
        (19.914,22.71,5.833,11.831,1.543,0,16.211,-1),
        (20.831,13.938,-5.981,17.881,3.813,1,37.631,1),
        (21.116,3.643,5.639,14.211,3.183,7,53.792,-1),
        (21.588,6.731,-6.291,17.572,3.022,0,39.783,1),
        (22.128,24.873,5.518,11.431,2.831,7,24.761,-1),
        (23.746,28.121,-7.911,13.271,3.182,3,16.821,1),
        (24.483,31.631,5.234,12.612,2.072,0,17.213,-1),
        (24.992,18.43,-5.261,16.91,5.412,7,33.343,1),
        (25.163,11.43,5.252,16.74,5.372,0,32.37,-1),
        (25.361,14.63,-5.884,14.89,4.247,3,37.63,1)]
    for i,(at,depth,base,w,h,style,speed,s) in enumerate(banks):
        x=(at-t)*speed
        if abs(x)>10+.67*w:continue
        with background(d,eye,basis,fov,depth):
            with d.group(rot=(0,0,.071 if i%2 else .152)):
                billow(d,x,base,.012,w,h*s,style,i%3)
                billow(d,x-4.091,base-.137*s,.178,w*.849,h*.624*s,style,(i+1)%3)

def puff(d,x,y,z,rx,ry,rz,paint,k):
    # Shallow three-dimensional carved lobes. A thin lit edge surrounds a
    # broad, dark base. Off-centre stations prevent the mass looking spherical.
    with d.group((x,y,z),scale=(rx,ry,rz)):
        with d.model(('cloud_depth',paint,k%5)) as make:
            if not make:return
            rim,lit,mid,low=CLOUDS[paint]
            n=19
            def section(i,s):
                a=tau*i/n
                ra=1+.064*cos(3*a+k*1.32)+.052*sin(4*a+k*.751)
                X=cos(a)*ra
                Y=sin(a)*ra
                if Y<0:Y*=.839
                b=.231*((k%3)-1)
                return (X*s-.18*(1-s)+b*Y*s,Y*s-.204*(1-s),sqrt(max(0,1-s*s)))
            for i in range(n):
                a=tau*(i+.5)/n
                c=.798*sin(a)+.55*cos(a)
                for j,(r,s) in enumerate([(1,.934),(.934,.694),(.694,.375),(.375,.0)]):
                    col=[rim if c>.512 else lit if c>-.142 else low,
                         lit if c>.371 else mid if c>-.674 else low,
                         lit if c>.898 else mid if c>-.613 else low,mid][j]
                    e=section(i,r);v=section(i+1,r);w=section(i+1,s)
                    if s>0:d.quad(e,v,w,section(i,s),col)
                    else:d.tri(e,v,w,col)

def ledge(d,t):
    # The volume occupies a fixed interval of the set. The camera is always
    # outside. Three broad banks lie behind, between and in front of the jets.
    with d.group((.461*sin(t*.64),.427*sin(t*.856),0)):
        with d.model('sky_squall') as make:
            if make:
                def shelf(z,start,finish,y,j,style):
                    x=(start+finish)*.5;w=finish-start
                    puff(d,x,y,z,w*.536,12.4,1.26,style,j%5)
                    puff(d,x-.303*w,y+2.41,z+1.121,w*.222,6.61,1.271,style,(j+1)%5)
                    puff(d,x+.328*w,y+.472,z+1.521,w*.196,7.117,1.52,style,(j+2)%5)
                    if j%2==0:
                        billow(d,x-.125*w,y-5.618,z+2.445,w*.793,6.719,style,(j+1)%3)
                for j in range(7):
                    y=31-j*12
                    shelf(-26+.31*j,-24+6.914*cos(j*1.522),49+4*sin(j*1.322),y,j,1 if j<3 else 7)
                    shelf(-3.501+.145*j,-13+6.19*cos(2.527*j),41+.769*cos(j*1.19),y,j,2 if j!=3 else 3)
                    x=[-9,-6,-3,-6,8,4,2][j]
                    end=[43,46,43.3,42.9,46,51,57][j]
                    shelf(16.424+.168*j,x,end,y,j,3 if j<3 else 4 if j in (3,4) else 5)
        with d.group((.311*sin(t*1.361),.373*cos(t*1.529),0)):
            # The mouth of the storm, then the dark hood caught in backlight.
            for i,a in enumerate([
                (-8,6.,3.2,9,7.152,1.68,7),(-3,-5.3,9.415,14,6.441,2.1,3),
                (10.82,-11.6,20.74,7.625,4.81,2.21,4),(11,-4.181,20.632,11.36,7.57,1.511,3),
                (19.658,-17.76,23.08,14.512,12.113,1.853,5),(19,-1.141,22.42,13,9.018,1.441,4),
                (26.6,-6.421,21.22,11,7.671,1.2,3),(26,-8.45,23.22,14,6.61,1.788,4),
                (33,7.61,22.1,14,7.927,1.812,3),(38.3,6.54,21.2,9.85,9.11,1.442,2),
                (41,-8.896,21.31,10.89,8.113,2.32,4),(43,-8.94,23.73,10.94,6.273,1.74,5),
                (40.76,-.84,20.74,5.86,4.48,1.552,3),(41.94,5.438,20.63,7.12,3.961,.863,2),
                (39.482,2.817,21.422,7.641,4.16,1.674,4),(51,-11.316,23.478,11.15,5.986,1.63,5),
                (33,-2.646,23.98,9.61,4.632,1.448,5),(28,.355,24.23,11.991,6.681,1.588,4),
                # Back the lower shelf with real cloud volume. Otherwise the
                # near nozzle reappears in the notch between these two banks.
                (4.35,-23.88,21.29,8.23,5.44,1.66,5),
                (6.2,-9.85,18.46,5.4,2.92,1.12,4)]):
                puff(d,*a,i%5)
        with d.group((.432*sin(1.47*t),.468*sin(t*.97),0)):
            for i,(x,y,z,w,h,paint) in enumerate([
                (-6,8.36,12.438,33.71,6.021,2),(-.46,1.527,18.447,21,4.251,3),
                (8.476,-8.69,23.863,18.71,4.03,4),(10.396,-17.74,25.729,22,7.19,5),
                (21.762,-13.43,26.326,26.4,6.817,5),(27.55,-4.973,26.037,30.64,4.317,4),
                (32.428,1.232,26.411,24.722,3.126,4),(37.741,5.25,24.995,33.26,2.82,3),
                (39.429,-3.611,25.712,20.926,2.861,5),(42.218,-5.811,26.531,29.261,2.848,4)]):
                billow(d,x,y,z,w,h,paint,i%3)
