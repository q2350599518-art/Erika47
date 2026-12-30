"""Repaint the three inherited airframes and build a fourth silhouette.
All dimensions are compositing coordinates. The last machine is deliberately
anonymous. The silhouettes have no weapons or external stores.
"""
from airframe import *
NOSES = {**NOSE, 'arrow':12.48}
THROATS={
 'f22':[(-8.451,-.16,j*1.003) for j in (-1,1)],
 'j10':[(-8.309,-.177,0)],
 'j20':[(-10.059,-.177,j*.969) for j in (-1,1)],
 'arrow':[(-10.89,-.12,1.786*j) for j in (-1,0,1)]}
# A painted join on the near underside of the wing. The next shot picks it up.
STRIPE_Z=6.36
STRIPE_Y=-.292
STRIPE_THICK=.041
STRIPE_X=-4.76
STRIPE_DISTANCE=STRIPE_THICK*.5/tan(radians(42*.5))*1080/26

def arrow(d):
    # Kinked diamond leading edge, nearly straight clipped trailing panels.
    # The right and left pieces meet at the centre. There is no upright fin.
    for sg in (-1,1):
        def P(x,z,h=0):return (x,h,sg*z)
        def face(c,*vertices,h=0.):d.mesh([P(x,z,h) for x,z in vertices],[tuple(range(len(vertices)))],c)
        top=.15
        panels=[
            [(12.48,0),(1.822,4.765),(-10.879,2.782),(-10.649,0)],
            [(1.822,4.765),(-7.513,11.989),(-8.026,11.797),(-10.879,2.782)],
            [(1.822,4.765),(-10.879,2.782),(-2.18,3.471)]]
        for i,r in enumerate(panels[:2]):planform(d,r,sg,top,.432,R if i else A,K,CAST)
        face(R,(11.21,.052),(1.851,4.523),(-9.974,2.764),(-10.46,.01),h=.167)
        face(FIRE,(1.775,4.792),(-7.493,11.955),(-6.024,9.649),(-1.442,4.179),h=.161)
        face(WINE,(1.726,4.634),(-5.594,8.802),(-7.246,6.126),(-8.108,3.784),h=.162)
        face(A,(1.614,4.669),(-5.819,9.316),(-6.418,8.772),(-6.786,4.54),h=.172)
        face(R,(1.535,4.541),(-5.612,7.283),(-7.524,4.722),(-6.479,3.739),h=.181)
        face(WINE,(.916,3.544),(-7.349,4.477),(-9.682,2.591),(-2.988,2.721),h=.182)
        face(CREAM,(9.796,1.071),(1.823,4.731),(1.691,4.341),(4.69,3.041),h=.191)
        face(PAPER,(1.822,4.74),(-7.441,11.921),(-6.269,10.735),(-1.062,6.352),h=.194)
        face(CAST,(1.509,4.367),(-3.23,6.341),(-3.409,6.758),h=.201)
        face(A,(-5.878,10.586),(-7.46,11.919),(-8.02,11.761),(-8.494,10.22),h=.185)
        # The outer panels are separated by short dark joints.
        def trailing(z):return -10.874+.3165*(z-2.782)
        for i,(z1,z2) in enumerate(zip([2.804,4.502,6.373,8.416,9.919,10.881],[4.502,6.373,8.416,9.919,10.881,11.693])):
            a,b=trailing(z1),trailing(z2)
            length=1.891 if i<4 else (1.381 if i==4 else .597)
            face([WINE,A,WINE,A,D,WINE][i],(a,z1),(a+length+.112,z1),(b+length,z2),(b,z2),h=.211)
            face(K,(a,z1),(a+length+.112,z1),(a+length-.262,z1+.022),(a+.063,z1+.068),h=.218)
            face(CAST,(a,z1),(a+.098,z1),(b+.095,z2),(b,z2),h=.219)
            face(K,(a+length,z1),(a+length+.112,z1),(b+length,z2),(b+length-.095,z2),h=.223)
            if i==5:face(GOLD,(a+.109,z1+.052),(a+.46,z1+.052),(b+.435,z2-.166),(b+.108,z2-.182),h=.231)
        d.beam(P(1.817,4.765,.152),P(-7.507,11.975,.152),.072,K)
        d.beam(P(12.37,.055,.125),P(1.83,4.748,.154),.051,CAST)
        d.beam(P(-3.013,6.701,.207),P(-6.612,9.654,.207),.024,K)
        d.beam(P(-3.274,6.436,.207),P(-6.796,9.413,.207),.017,WINE)
        for j in range(3):
            d.beam(P(-3.082-j*.19,6.32,.212),P(-3.493-j*.186,6.266,.212),.051,A)
        with d.group(P(-4.681,6.231,.249),rot=rx(-pi/2)@rz(-pi/2),scale=1.273):
            d.box(O,(1.841,.334,.027),WINE)
            d.box((0,0,.025),(1.806,.192,.017),FIRE)
            star(d,(0,0,.041),.448,WINE)
            star(d,(0,0,.055),.314,HONEY)
        # Carbon underside. A pale lap seam occupies the empty central panel.
        face(D,(1.196,4.367),(-7.398,11.74),(-6.695,10.141),(-.212,4.682),h=-.289)
        face(A,(-7.11,9.896),(-7.44,11.797),(-7.952,11.719),(-8.39,10.161),h=-.291)
        face(CAST,(-8.274,4.32),(-10.222,4.317),(-8.588,9.75),(-7.102,9.762),h=-.291)
        face(W,(-8.362,STRIPE_Z-STRIPE_THICK*.5),(-.764,STRIPE_Z-STRIPE_THICK*.5),
             (-.764,STRIPE_Z+STRIPE_THICK*.5),(-8.362,STRIPE_Z+STRIPE_THICK*.5),h=STRIPE_Y)
        d.beam(P(-7.366,9.119,-.314),P(-8.509,5.533,-.314),.066,D)
        d.beam(P(-8.682,5.533,-.314),P(-9.208,3.684,-.314),.057,A)
        d.beam(P(-7.423,10.354,-.311),P(-8.112,10.394,-.311),.077,PAPER)
        # Blend the central ridge into the broad shoulder in a handful of ink planes.
        span(d,[(5.71,-.021,.161,.121),(3.413,-.021,.654,.701),(.321,-.087,.798,1.444),
                (-3.114,-.057,.849,1.567),(-7.726,-.074,.735,1.438),(-10.157,-.101,.414,1.042)],
             STEALTH,[R,FIRE,R,A,WINE,D,K,K],offset=sg*1.722)
        shoulder(d,4.224,1.522,1.074,.983,sg,False)
        d.tri(P(2.955,2.963,.387),P(-3.832,3.387,.424),P(-8.331,2.726,.478),A)
        d.tri(P(4.409,2.58,-.603),P(-5.967,3,-.531),P(-1.346,3.692,-.253),WINE)
        d.beam(P(4.82,2.271,.33),P(1.182,3.449,.181),.044,WINE)
        d.beam(P(-6.448,3.177,.501),P(-9.68,2.819,.404),.062,CAST)
        for i in range(4):
            d.beam(P(-7.521-i*.226,1.269,.666-i*.054),P(-7.448-i*.226,2.009,.651-i*.054),.084,CAST)
    span(d,[(12.48,.0,.151,.013),(11.36,.013,.268,.473),(9.62,.016,.486,.961),(7.926,.043,.646,1.52),
            (5.24,.023,.812,1.963),(.34,-.033,1.031,2.541),(-4.14,-.01,.941,2.657),
            (-8.426,-.081,.721,2.425),(-10.718,-.133,.41,2.348)],STEALTH,
         [FIRE,R,R,A,WINE,CAST,D,K])
    lens(d,7.438,.583,4.519,.946,.833,True,False)
    # Short dorsal fairing and its mouth.
    span(d,[(3.906,.528,.672,1.012),(2.571,.46,.832,1.187),(-.134,.428,.828,1.182),
            (-4.036,.391,.742,.991),(-9.216,.087,.596,.932)],
         STEALTH,[PAPER,FIRE,R,A,WINE,D,K,K])
    d.quad((3.92,1.113,-.839),(3.92,1.113,.839),(4.267,.823,1.009),(4.267,.823,-1.009),K)
    d.beam((3.955,1.157,-.887),(3.955,1.157,.887),.081,PAPER)
    d.beam((4.315,.813,-1.062),(4.315,.813,1.062),.078,WINE)
    for sg in (-1,1):
        d.beam((3.938,1.125,.849*sg),(4.316,.821,1.071*sg),.089,A)
        d.beam((9.297,.336,.73*sg),(6.294,.46,1.022*sg),.043,W)
        d.beam((7.181,.592,.973*sg),(5.281,.608,1.327*sg),.042,WINE)
    for x,y,z in THROATS['arrow']:
        with d.group((x,y,z)):
            d.box((.989,0,0),(2.002,.762,1.739),(D,CAST,GRAY))
            d.box((.187,.029,0),(.391,.636,1.642),D)
            d.box((-.017,.003,0),(.075,.431,1.449),K)
            d.box((-.062,.019,0),(.035,.249,1.203),A)
            d.box((-.084,.014,0),(.031,.089,1.035),MELT)
            for i in range(5):
                d.box((.646,.421,(i-2)*.33),(1.072,.075,.303),GRAY if i%2 else CAST,(0,0,.057))
            for sg in (-1,1):d.box((.724,0,.843*sg),(1.701,.823,.082),K)

def inherited(d,name):
    """Bake with the original topology. Only the livery changes."""
    {'j10':j10,'j20':j20,'f22':raptor}[name](d)
    v,decs=d.bake()
    faces=v.reshape(-1,3,9)
    x,y,z=faces[:,:,:3].mean(axis=1).T
    z=abs(z)
    c=faces[:,:,6:9]
    remap=np.arange(len(colors),dtype=int)
    if name=='f22':
        mask=((z>1.74)&(y<.218))|((z<1.74)&(y<-.40))
        remap[K]=NAVY
        remap[D]=B
        remap[CAST]=COBALT
        c[mask]=remap[c[mask].astype(int)]
    else:
        remap[[CREAM,W,PAPER,L,GRAY,CAST]]=[FIRE,R,A,WINE,WINE,D]
        # Preserve metal around the nozzle, the helmet, gold canopy and stars.
        mask=(x>(-7.01 if name=='j10' else -8.716)) & (y<1.948) & ~(
              ((x>2.697 if name=='j10' else x>4.133)) & (y>.613) & (z<.786))
        c[mask]=remap[c[mask].astype(int)]
        # A bright rim on the tail and a softer ivory nose.
        mask=(y>=1.948)&(x<-2.715)
        remap[[W,PAPER,L,GRAY,A,R]]=[R,A,WINE,WINE,R,FIRE]
        c[mask]=remap[c[mask].astype(int)]
    d.bucket=batch()
    d.bucket[1].append(v)
    d.bucket[3].extend(decs)
    # Hand-applied bevels on top of the original skins.
    for sg in (-1,1):
        def p(x,y,z):return (x,y,z*sg)
        if name=='f22':
            def at(x,z,offset=.0):return p(x,-.034-(z-1.886)*.041-offset,z)
            d.quad(at(1.237,2.13,.017),at(-3.827,6.621,.017),at(-4.821,6.598,.017),at(-5.851,2.108,.017),B)
            d.tri(at(1.214,2.128,.028),at(-3.838,6.617,.028),at(-2.681,4.527,.028),COBALT)
            d.quad(at(-4.777,6.579,.036),at(-4.411,6.569,.036),at(-4.962,2.415,.036),at(-5.804,2.423,.036),NAVY)
            d.beam(at(-4.304,5.066,.051),at(-2.746,5.257,.051),.049,NAVY)
            d.beam(p(3.697,-.722,1.945),p(1.062,-.568,2.047),.052,SLATE)
            d.tri(p(3.265,-.977,1.061),p(-2.221,-1.052,1.094),p(-3.315,-.935,1.472),B)
            d.beam(p(-1.603,-1.061,.712),p(-5.664,-.906,.687),.059,B)
        if name=='j10':
            d.beam(p(2.817,.312,.747),p(-1.842,.161,1.066),.062,CREAM)
            d.tri(p(2.786,.286,.817),p(1.451,.326,.942),p(-2.179,.104,1.022),W)
            d.tri(p(1.418,.144,.812),p(-4.478,-.034,4.951),p(-3.393,.031,3.75),PAPER)
            d.beam(p(-4.482,-.031,4.966),p(-5.288,-.031,4.94),.076,CREAM)
            d.beam(p(-5.703,3.988,.087),p(-6.74,3.979,.082),.094,W)
            d.beam(p(-3.956,.541,.827),p(-5.571,.417,.714),.041,A)
        if name=='j20':
            d.beam(p(5.221,.164,1.966),p(1.247,.147,2.369),.089,PAPER)
            d.tri(p(1.919,.26,2.003),p(-4.64,.081,6.699),p(-5.161,.08,6.352),W)
            d.beam(p(-6.944,2.842,3.144),p(-7.913,2.834,3.102),.079,W)
            d.beam(p(5.237,.37,1.287),p(2.99,.477,3.699),.043,W)
            d.beam(p(3.928,-.252,2.046),p(1.283,-.116,2.157),.049,FIRE)
            d.beam(p(8.366,.051,.719),p(5.686,.184,1.193),.062,PAPER)

def aviator(d):
    # Detail for the one open canopy in the close travelling shot. The cuff,
    # oxygen hose, dark visor and twin headset rings sit behind the real ribs.
    with d.group((4.236,.477,0)):
        for s in (-1,1):
            d.beam((-.261,.361,s*.127),(-.329,.154,s*.223),.042,A)
            d.beam((-.239,.378,s*.128),(-.116,.167,s*.236),.038,HONEY)
            d.box((-.164,.233,s*.211),(.092,.098,.041),CAST,(0,0,.383))
            d.beam((-.192,.227,s*.237),(-.121,.245,s*.237),.016,GRAY)
            d.cyl((-.058,.429,s*.148),.089,.054,K,15,(pi/2,0,0))
            d.cyl((-.058,.429,s*.173),.068,.027,CAST,12,(pi/2,0,0))
            d.cyl((-.058,.429,s*.192),.045,.017,A,12,(pi/2,0,0))
            d.cyl((-.058,.429,s*.206),.032,.011,GOLD,12,(pi/2,0,0))
            d.beam((-.096,.529,s*.137),(-.016,.542,s*.168),.027,W)
            d.tri((.054,.521,s*.168),(.178,.505,s*.163),(.139,.483,s*.176),PAPER)
            d.beam((.063,.397,s*.172),(.136,.357,s*.112),.018,GRAY)
            # A sliver of reflected sky along the outer shell.
            d.beam((-.131,.606,s*.119),(-.006,.619,s*.111),.016,CREAM)
            for x in (-.706,-.622,-.538,.643,.717):
                d.cyl((x,.067,s*.478),.014,.017,HONEY,8,(pi/2,0,0))
            d.beam((.486,.134,s*.251),(.627,.328,s*.351),.024,CAST)
            d.quad((.588,.264,s*.328),(.628,.318,s*.341),(.654,.288,s*.334),(.637,.216,s*.328),SMOKE)
        d.ball((.176,.365,0),(.089,.078,.121),D,12)
        d.beam((.179,.405,.102),(.228,.334,.111),.027,GRAY)
        d.beam((.188,.344,.114),(.139,.328,.121),.022,CAST)
        p=[(.218,.334,.075),(.294,.246,.12),(.261,.173,.169),(.191,.146,.187),(.126,.074,.189)]
        d.path(p,.032,K,8)
        for a,b in zip(p,p[1:]):
            for j in range(3):
                d.rod(lerp(a,b,j/3),lerp(a,b,(j+.37)/3),.033,GRAY if j==1 else CAST,7)
        d.beam((-.361,.446,.182),(-.402,.627,.208),.029,GRAY)
        d.beam((-.446,.602,.274),(-.348,.602,.274),.021,CAST)

def body(d,jet):
    with d.model(('sky_airframe',jet)) as make:
        if make:
            if jet=='arrow':arrow(d)
            else:inherited(d,jet)
            if jet=='j10':aviator(d)

def engines(d,name,heavy):
    with d.model(('sky_jets',name,heavy)) as make:
        if not make:return
        for x,y,z in THROATS[name]:
            if name in ('j20','j10'):
                rad=.476 if name=='j20' else .402
                for j,k,c in ((.009,1.065,A),(.029,.956,FIRE),(.051,.826,MELT),(.078,.714,HONEY),(.097,.441,CREAM)):
                    d.cyl((x-j,y,z),rad*k,.034,c,28,(0,0,pi/2))
                # A short, faceted tongue of heat. Never detached from the lip.
                if heavy:
                    d.rod((x-.071,y,z),(x-1.813,y,z),.344,MELT,12,.094)
                    d.rod((x-.083,y,z),(x-1.651,y,z),.269,CREAM,12,.019)

def aircraft(d,pose,t,mode='calm'):
    jet,p,m=pose
    with d.group(p,m):
        body(d,jet)
        heavy=mode=='strain'
        if jet in ('j10','j20'):engines(d,jet,heavy)
    if mode=='bare':return
    with d.group(p):
        # Converging individual exhausts transition to a single brush stroke.
        src=[m@q for q in THROATS[jet]]
        end=np.mean(src,axis=0)-[3.542,0,0]
        width=.266 if jet=='j10' else .336
        color=COBALT if jet=='f22' else R
        for s in src:
            d.rod(s,end,.174 if jet=='f22' else .247,color,7,width)
        ext=79 if mode=='calm' else 12.55
        if jet=='f22' and 13<t<18.2:ext=5.8+73.2*sm(15.61,16.73,t)
        edge=NAVY if jet=='f22' else WINE
        d.rod(end,end-(ext,0,0),width,color,7,.024)
        d.rod(end+(0,-width*.81,.042),end-(ext*1.08,width*.41,0),.092,edge,6,.023)
        if jet!='f22':
            d.rod(end+(.902,.094,.096),end-(ext*.486,-width*.516,.036),.091,FIRE,6,.017)
            if heavy:
                d.rod(end+(.667,.016,.196),end-(8.6,-.06,-.225),.072,HONEY,6,.007)
