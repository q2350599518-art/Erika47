"""The old press becomes two steel nameplates. The counter of 钅 is an actual
aperture. Both stages share one optical axis and a single moving perspective.
The last camera pose is exactly the local start of foundry.hearth.
"""
from calibre import *
from foundry import hearth
from functools import lru_cache
Z=4.85
SKEW=.077
LINE=2.71
FIRST=-13.08
TRACK=3.317
IRON=FIRST+6*TRACK
HOLE=(-.379,.108)
AX=IRON+HOLE[0]
AY=LINE+HOLE[1]
MOUTH=rz(SKEW)@np.array((AX,AY,Z))
S=.019
OFFSET=MOUTH-np.array((0,0,.485+36.988*S))
TOPLINE='雄关漫道真如铁，'
BOTTOM='而今迈步从头越。'
SIGNED='毛泽东《忆秦娥·娄山关》'

@lru_cache(None)
def glyph():
    with np.load(ASSETS/'iron_type.npz') as f:return dict(f)
def slab(d,key,z,col):
    with d.group((0,0,z)):
        with d.model(('passage die',key,col)) as first:
            if first:
                tri=glyph()[key].reshape(-1,2)
                p=np.column_stack((tri,np.zeros(len(tri))))
                d.mesh(p,np.arange(len(tri)).reshape(-1,3),col)
def extrusion(d,key,z0,z1,col):
    with d.group((0,0,z0),scale=(1,1,z1-z0)):
        with d.model(('passage edge',key,col)) as first:
            if first:
                for (x,y),(u,v) in glyph()[key]:
                    d.quad((x,y,0),(u,v,0),(u,v,1),(x,y,1),col)
def die(d,t):
    # Black lead type breaks its plane and acquires real steel sidewalls.
    q=ease(2.025,2.552,t)
    r=sm(2.233,2.587,t)
    h=.019+.183*q
    extrusion(d,'edges',.001,h,(K,CAST,D))
    slab(d,'top',h,K)
    if q<.003:return
    # The fuller and the die have different chamfers. Scarlet is initially
    # hidden under the plate, then shows in the narrow channel between them.
    slab(d,'rim',-.035+.081*r,A)
    slab(d,'hot',-.045+.147*r,FIRE)
    if r>.22:extrusion(d,'hotedges',-.002,.071*r,(WINE,A,FIRE))
    slab(d,'inset',h+.0017,D)
    with d.group((0,0,h+.003),scale=(1,1,max(q,.001))):
        with d.model('iron:studs') as first:
            if first:
                for y,x0,x1 in [(.445,-1.146,-.383),(-.221,-1.286,-.268),(.827,.015,1.288),(.023,.062,1.293)]:
                    for a in (-1,1):
                        d.box(((x0+x1)*.5,y+a*.128,.002),(x1-x0,.018,.016),K)
                        d.box(((x0+x1)*.5,y+a*.133,.008),(x1-x0,.004,.009),CAST)
                    n=max(2,round((x1-x0)/.235))
                    for x in np.linspace(x0+.022,x1-.022,n):
                        d.cyl((x,y,.008),.041,.016,K,12,BOLT)
                        d.cyl((x,y,.016),.029,.014,(K,CAST,CAST),6,BOLT)
                        d.box((x,y+.004,.023),(.028,.006,.005),K,(0,0,.417))
                for a in SIDE:
                    d.box((.676+a*.138,.485,.002),(.017,1.788,.014),K)
                for j in range(7):
                    d.cyl((.676,.17*j+.203,.021),.026,.012,K,8,BOLT)
    # The glowing rail follows the aperture, never covering a stroke.
    if r>.002:
        with d.group((*HOLE,.001)):
            for a in SIDE:
                d.box((0,.132*a,.098*r),(.428*r,.012,.022),FIRE)
                d.box((0,.126*a,.113*r),(.322*r,.005,.009),MELT)
                d.box((.227*a,.008*a,.077*r),(.012,.191*r,.018),FIRE)
def rect(d,x0,x1,y0,y1,z0,z1,c):
    d.box(((x0+x1)*.5,(y0+y1)*.5,(z0+z1)*.5),(x1-x0,y1-y0,z1-z0),c)
def stock(d,x0,x1,y0,y1,z0,z1,c):
    # Four meeting edges make a physical bore through the enamel and its backing.
    a,b=AX-.228,AX+.228
    u,v=HOLE[1]-.125,HOLE[1]+.125
    rect(d,x0,x1,y0,u,z0,z1,c);rect(d,x0,x1,v,y1,z0,z1,c)
    rect(d,x0,a,u,v,z0,z1,c);rect(d,b,x1,u,v,z0,z1,c)
def throat(d,t):
    q=ease(2.442,2.667,t)
    with d.group((AX,HOLE[1],0)):
        if q<1:
            for a in SIDE:
                d.box((0,a*(.068+.181*q),-.028),(.486,.136,.046),W)
        if t<2.268:return
        with d.model('iron portal') as init:
            if init:
                for a in SIDE:
                    d.box((0,a*.132,-.217),(.613,.04,.433),D)
                    d.box((a*.228,0,-.221),(.027,.293,.45),K)
                    for j in range(8):
                        z=-.037-.056*j
                        d.box((0,a*.117,z),(.452,.014,.036),WINE)
                        d.box((0,a*.113,z),(.423,.012,.008),A if j%2 else FIRE)
                        d.box((0,a*.109,z+.006),(.276,.004,.005),MELT)
                        d.box((a*.211,0,z),(.015,.262,.012),CAST)
                        d.box((a*.202,0,z+.004),(.004,.233,.007),GOLD)
                        for sign in SIDE:
                            d.beam((a*.168,sign*.115,z),(a*.21,sign*.069,z),.008,K,.016)
                    for j in range(3):
                        x=a*(.061+j*.062)
                        d.box((x,a*.111,-.217),(.006,.013,.418),K)
def first_stamp(d):
    with d.model('poem:first') as init:
        if not init:return
        stock(d,-21.42,10.59,-2.801,2.764,-.237,-.083,(K,CAST,K))
        stock(d,-21.11,10.36,-2.555,2.531,-.082,0,W)
        d.box((10.117,0,.013),(.389,5.069,.02),A)
        d.box((-5.53,2.751,-.122),(32.34,.104,.205),GOLD)
        for j in range(5):
            d.box((-18.053+.617*j,.009,.029),(.277,5.042,.038),A,(0,0,-.124))
        for k in SIDE:
            for x in [-14.792,9.656]:screw(d,x,k*2.202,.018,.107)
        for j,ch in enumerate(TOPLINE):
            if ch=='铁':continue
            x0=FIRST+j*TRACK
            if ch=='，':
                type3(d,ch,(x0-.989,-.893,.016),.95,1.371,K,size=540)
            else:
                type3(d,ch,(x0,-.002,.016),3.183,3.119,K,size=786)
def second_stamp(d):
    with d.model('poem:second') as init:
        if not init:return
        d.box((4.3,-.122,-.194),(32.95,5.798,.423),K)
        d.box((4.32,-.015,.009),(32.254,5.145,.126),A)
        for k in SIDE:
            d.box((4.307,k*2.576,.044),(32.488,.062,.152),WINE)
            screw(d,-11.526,k*2.212,.071,.144)
        for j,ch in enumerate(BOTTOM):
            x=-9.311+TRACK*j-(.854 if ch=='。' else 0)
            y=-.884 if ch=='。' else 0
            ht=1.137 if ch=='。' else 3.119
            for dx,dy,z,c in ((.083,-.115,.09,WINE),(0,0,.111,W)):
                type3(d,ch,(x+dx,y+dy,z),3.183,ht,c,size=786)
        # A small, keyed colophon below the line of type.
        with d.group((7.289,-3.823,-.148)):
            d.box((.026,-.08,-.069),(14.098,1.768,.326),K)
            d.box((-6.715,0,.124),(.16,1.215,.093),GOLD)
            type3(d,SIGNED,(.166,.013,.137),12.873,1.009,W,size=238)
def poem(d,t):
    with d.group((0,0,Z),(0,0,SKEW)):
        for i,q in enumerate((ease(.017,.336,t),ease(.376,.729,t))):
            if q<=.00001:continue
            sign=2*i-1
            x=sign*((35.6 if i else 33.4)*(1-q))
            with d.group((x,-2.819 if i else LINE,.16 if i else 0),(.057*(1-q),0,0)):
                if i==0:
                    first_stamp(d);throat(d,t)
                    with d.group((IRON,0,0)):die(d,t)
                elif t<2.56:second_stamp(d)
                if t<2.46:
                    with d.model(('poem:gear rack',i)) as fresh:
                        if fresh:
                            for j in range(34):
                                d.box((sign*(j*.792-9.305),sign*(-2.951),-.231),(.488,.319,.219),K)
        for s in SIDE:
            p=sm(.028,.473,t) if s<0 else sm(.421,.835,t)
            x=s*(17.751+(1-p)*8.41)
            speed=min(t,.85)
            if t<2.42:
                wheel(d,(x,-4.009*s,.651),2.755,s*1.971*speed,CAST,GOLD,K,36)
                wheel(d,(x-2.799*s,-6.966*s,.673),1.057,-s*4.897*speed,GOLD,HONEY,K,18)
# The hot charge sits beyond the dark counter-form of the metal type.
def date_press(d,t):
    k=sm(2.705,2.914,t)
    leave=ease(3.533,3.823,t)
    with d.group((0,2.394+4.881*(1-k)+12.038*leave,6.15-1.219*leave),(.104*(1-k),0,0),1.142):
        d.box((0,0,-.556),(16.997,5.841,1.019),(D,K,K))
        for s in SIDE:
            d.box((0,s*2.697,-.072),(17.332,.122,.282),GOLD)
            d.box((s*8.417,5.89,-.325),(.527,12.12,.442),D)
            screw(d,s*8.418,-2.27,.041,.162)
            wheel(d,(s*9.385,.171,-.835),1.692,s*7.112*min(t,3.317),K,GOLD,CAST,26)
            for j in range(4):
                d.box((s*8.552,1.226-.713*j,.049),(.264,.376,.341),GOLD if j==0 else CAST)
        hits=(2.836,2.966,3.086,3.209)
        years=('2026','2010','1990','1970','1949')
        i=sum(t>=a for a in hits)
        change=sm(hits[i-1],hits[i-1]+.109,t) if i else 1.
        for j in range(4):
            flap(d,((j-1.5)*3.897,.013,.017),3.868,5.017,years[max(0,i-1)][j],years[i][j],change,D if j%2 else K,W if i!=4 else CREAM,'bar',.851,805)
def industrial(d,t):
    # Same furnace, rollers and reversible ingot cradles as the director's cut.
    # Cropping happens at the optical bore. No dissolved or projected footage.
    with d.group(OFFSET,scale=S):
        with d.group((0,-7.33-15*sm(3.475,3.709,t),-6.815)):
            d.box((0,0,-.097),(66,10.721,.802),D)
            for j in range(3):d.box((0,1.52-j*2.078,.37),(68,.115,.141),GOLD)
            for j in range(-18,19):d.box((j*1.386,-1.25,.409),(.603,6.217,.088),K)
        with d.group((0,-2.405-15.7*(1-sm(2.346,2.866,t)),-11),scale=(4.85,4.85,1.431+3.419*sm(3.591,3.982,t))):
            hearth(d,23.23,True)
        if t<3.964:
            for s in SIDE:turning(d,s,t,8.26)
            billets(d,t)
        if t<3.833:date_press(d,t)
    # The old mouth's optical tone comes in only once the camera is inside.
    d.tiles.clear()
    d.overlay(WINE,.098*sm(2.881,3.42,t))
def camera_move(d,t):
    if t<2.946:
        # Physical distances from the face of the die. Tangent-limited rail.
        # Hold both lines of verse before tracking along the top line.
        z=float(track(t,[(0,36.988-Z),(1.58,36.988-Z),(1.98,31.736),
                 (2.12,29.53),(2.243,19.812),(2.337,8.725),(2.413,5.949),
                 (2.514,5.199),(2.596,3.203),(2.687,1.064),(2.756,.282),
                 (2.857,-.214),(2.946,-.485)])[0])
        passage=ease(1.934,2.429,t)
        aim=passage*MOUTH
        aim[2]=Z-1.99
        aim[0]-=HOLE[0]*passage*(1-sm(2.48,2.716,t))
        aim[1]-=HOLE[1]*passage*(1-sm(2.48,2.716,t))
        eye=aim+np.array((.048*sin(sm(2.1,2.665,t)*pi),0,1.99+z))
        d.camera(eye,aim,36.617,SKEW*sm(2.102,2.576,t)*(1-sm(2.729,2.945,t)),near=max(.0028,z*.026))
    else:
        f=ease(3.556,4.,t)
        eye=lerp((0,0,36.988),(0,-2.405+.307*4.85,-11+1.927*4.85),f)
        aim=lerp(O,(.158*4.85,-2.405+.219*4.85,-11),f)
        d.camera(OFFSET+S*eye,OFFSET+S*aim,36.617-1.017*f,near=.0028)
def scene(d,t):
    # Dissipate the remaining rotational momentum before the first line locks.
    if t<2.442:
        age=8+.265*(1-(1-ramp(0,.53,t))**2)
        total(d,8.,age)
        a=.876*sm(0,.465,t)
        if a>.0001:
            d.decal('',(0,0,2.013),85,60,(K,a))
            # Subdue the comparison numerals below the credit.
            d.decal('',(0,-8.73,2.044),46,6.58,(K,.717*sm(.203,.713,t)))
    if t>=2.442:
        industrial(d,t)
    if t<2.946:
        poem(d,t)
    camera_move(d,t)

