"""Airframes drawn and lofted here, entirely from planes and curves.
Positive X = flight direction. Y = dorsal. Z = starboard.
Station locations are artistic layout coordinates. No flight performance is modelled.
"""
from letterpress import *
from works import mast,truss,gantry
from people import figure,sleeve
NOSE={'f22':9.48,'j10':8.52,'j20':10.36}
END={'f22':-9.47,'j10':-8.29,'j20':-10.04}
DIST={k:NOSE[k]-END[k] for k in NOSE}
# Upper ridge, shoulder, chine, lower quarter and keel cross sections.
STEALTH=[(1,0),(.866,.427),(.469,.71),(.22,.919),(.104,1),(-.126,.971),(-.755,.613),(-.987,.398),(-1,0)]
ROUND=[(1,0),(.925,.385),(.705,.707),(.374,.921),(0,1),(-.414,.911),(-.723,.69),(-.91,.387),(-1,0)]
def span(d,points,form,paints,offset=0):
    for sg in (-1,1):
        def row(s):
            x,y,h,w=s
            return [(x,y+a*h,offset+sg*b*w) for a,b in form]
        p=row(points[0])
        for j,station in enumerate(points[1:]):
            q=row(station)
            for i,c in enumerate(paints):
                if c is None:continue
                if sg>0:d.quad(p[i],q[i],q[i+1],p[i+1],c)
                else:d.quad(p[i],p[i+1],q[i+1],q[i],c)
            p=q
def rail(d,a,b,w,c):
    d.rod(a,b,w,c,6)
def lens(d,x,y,length,width,h,dark=False,frame=True):
    # Multi-station canopy, armoured brow, rear bulkhead and a helmet silhouette.
    pts=[(.496,0,.053),(.439,.269,.457),(.36,.54,.702),(.25,.809,.893),(.104,.979,.984),(-.05,1,1),(-.181,.92,.92),(-.32,.71,.83),(-.457,.317,.471),(-.50,0,.053)]
    with d.group((x,y,0)):
        shell=[(length*k,.018,h*v,width*s) for k,v,s in pts]
        def top(i,a,b=1.):
            pos,height,radius=pts[i]
            return (pos*length,h*height*cos(a)+.018+(.025 if abs(a)<.15 else .0),b*width*radius*sin(a))
        arc=[0,.212,.402,1.108,1.421,1.773] if frame and not dark else [0,.361,.738,1.108,1.421,1.773]
        glass=[HONEY if dark else CREAM,GOLD if dark else HONEY,CAST if dark else GRAY,K,K]
        profile=[(cos(a),sin(a)) for a in arc]
        if frame and not dark:
            # A real hollow opening between two ribs, with a pilot and seat.
            span(d,shell[:3],profile,glass)
            span(d,shell[2:8],profile,[CREAM,HONEY,None,None,K])
            span(d,shell[7:],profile,glass)
            mid=[(j[0],j[1]+j[2],0) for j in shell[2:8]]
            d.mesh(mid+[(mid[-1][0],.02,0),(mid[0][0],.02,0)],[list(range(len(mid)+2))],GRAY)
            d.box((0,.151,0),(1.731,.205,.854),D)
            d.box((-.396,.312,0),(.164,.609,.467),K,(0,0,.118))
            d.box((-.437,.564,0),(.266,.143,.513),D)
            d.box((-.093,.219,0),(.443,.426,.377),K,(0,0,.162))
            d.ball((.021,.421,0),(.188,.181,.162),K,16)
            d.ball((.007,.494,0),(.187,.154,.174),HONEY,14)
            d.ball((.108,.446,0),(.125,.113,.177),D,16)
            d.ball((.151,.345,0),(.081,.081,.113),CAST,11)
            d.path([(.203,.323,0),(.264,.269,0),(.243,.148,0)],.038,K,7)
            d.box((.684,.134,0),(.343,.251,.581),K,(0,0,-.331))
            for sg in (-1,1):
                d.rod((-.014,.407,sg*.143),(.006,.451,sg*.157),.074,CAST,10)
                d.rod((.155,.492,sg*.153),(.203,.467,sg*.126),.012,HONEY,8)
                d.path([top(k,.434,sg) for k in range(2,8)],.017,W,6)
                d.path([top(k,1.341,sg) for k in range(2,8)],.023,K,6)
        else:
            span(d,shell,profile,glass)
        for sg in (-1,1):
            d.path([top(i,1.514,sg) for i in range(len(pts))],.052,K,7)
            d.path([top(i,.18,sg) for i in range(1,7)],.019,CREAM,5)
            for j in ([2,7] if frame else [7]):
                d.path([top(j,a,sg) for a in arc],.043,K,7)
                d.path([top(j,a,sg) for a in arc[:2]],.023,L,7)
            if not dark:
                d.tri(top(2,1.031,sg),top(3,.515,sg),top(4,.732,sg),W)
            d.tri(top(5,1.166,sg),top(7,1.305,sg),top(7,.604,sg),K)
        # Cut into the canopy with a narrow engraved line to retain the silhouette at distance.
        d.path([top(i,0) for i in range(len(pts))],.024,ICE if dark else GOLD,7)
def planform(d,outline,sg,y,th,upper,lower,bevel,dy=0):
    """Convex lifting surface with actual thickness and a narrow leading bevel."""
    z0=outline[0][1]
    p=[(x,y+(z-z0)*dy,sg*z) for x,z in outline]
    q=[(x,h-th,z) for x,h,z in p]
    d.mesh(p,[list(range(len(p)))],upper)
    d.mesh(q,[list(range(len(p)))],lower)
    for i in range(len(p)):
        d.quad(p[i-1],p[i],q[i],q[i-1],bevel if i<2 else K)
    return [np.array(v) for v in p]
def flypanel(d,p,c,under=False,depth=.009):
    u=(0,-depth if under else depth,0)
    d.mesh([np.asarray(q)+u for q in p],[list(range(len(p)))],c)
def wing(d,profile,sg,shade,mid,shadow,edge,y,thick=.171,dy=-.025,tip=True):
    a,b,c,e=planform(d,profile,sg,y,thick,mid,K,edge,dy)
    # Three distinct ink facets. Flap and slat follow each panel's actual hinge line.
    strip=lerp
    flypanel(d,[a,b,strip(b,c,.203),strip(a,e,.162)],shade)
    flypanel(d,[strip(a,e,.196),strip(b,c,.207),strip(a,e,.843)],edge if edge==SLATE else PAPER)
    flypanel(d,[strip(a,e,.546),strip(b,c,.28),strip(b,c,.856),strip(a,e,.928)],shadow,depth=.016)
    flypanel(d,[e,strip(a,e,.832),strip(b,c,.812),c],shade,depth=.025)
    d.beam(a,b,.051,K)
    d.beam(c,e,.048,K)
    def loc(i,j):return strip(strip(a,b,i),strip(e,c,i),j)+(0,.029,0)
    for u0 in [.497,.752]:
        d.beam(loc(u0,.827),loc(u0,1),.019,K)
    d.beam(loc(.15,.832),loc(.972,.818),.017,K)
    if tip:
        flypanel(d,[loc(.876,.159),loc(.954,.181),loc(.954,.879),loc(.876,.909)],R if edge!=SLATE else B)
    d.beam(b,c,.072,shadow)
    d.beam(b,lerp(b,c,.18),.061,CREAM)
    if edge!=SLATE:
        with d.group(loc(.556,.505),rot=rx(-pi/2-dy*sg)@rz(pi/2),scale=.91):
            d.box((0,0,0),(.318,1.52,.038),R)
            star(d,(0,0,.038),.407,R,pi/2)
            star(d,(0,0,.047),.219,HONEY,pi/2)
    else:
        with d.group(loc(.588,.546),rot=rx(-pi/2-dy*sg)@rz(pi/2),scale=.784):
            d.cyl((0,0,.019),.372,.047,NAVY,18,(pi/2,0,0))
            d.box(O,(.312,1.662,.032),NAVY)
            d.box((0,0,.038),(.064,1.495,.021),SLATE)
            star(d,(0,0,.09),.297,ICE)
def fin(d,profile,z,sg,cant,root,cn,light=False):
    # Local XY fin with outward cant about its root chord.
    with d.group((0,root,z*sg),rot=(cant*sg,0,0)):
        pts=[np.array((x,y,.059*sg)) for x,y in profile]
        other=[(x,y,-.059*sg) for x,y in profile]
        a,b,c,e=pts
        for i in range(4):d.quad(pts[i-1],pts[i],other[i],other[i-1],K)
        for side in [-1,1]:
            def plane(coords,col,depth=.063):
                d.mesh([(x,y,side*depth) for x,y,z in coords],[list(range(len(coords)))],col)
            plane(pts,K if not light else L)
            plane([a,b,c,lerp(c,e,.28),lerp(a,e,.523)],PAPER if cn else COBALT,.069)
            plane([a,lerp(a,b,.625),lerp(c,e,.26),lerp(a,e,.551)],W if cn else B,.075)
            plane([lerp(a,b,.774),b,c,lerp(c,e,.207)],R if cn else NAVY,.079)
            plane([lerp(a,b,.666),lerp(a,b,.713),lerp(c,e,.264),lerp(c,e,.322)],GOLD if cn else SLATE,.087)
            plane([lerp(a,e,.067),lerp(a,e,.248),lerp(a,b,.595)],K,.092)
            if cn:
                center=lerp(lerp(a,e,.50),lerp(b,c,.39),.491)
                d.box((center[0],center[1],.106*side),(1.27,.231,.025),R)
                star(d,(center[0],center[1],.127*side),.327,R)
                star(d,(center[0],center[1],.133*side),.192,CNSTAR)
            else:
                mid=lerp(lerp(a,e,.46),lerp(b,c,.45),.395)
                for j in range(3):d.box((mid[0]-.244+j*.241,mid[1],.125*side),(.105,.516,.021),SLATE,(0,0,-.335))
            d.beam((c[0],c[1],.12*side),(e[0],e[1],.12*side),.038,K)

def round_engine(d,x,y,z,r,lip=GRAY):
    with d.group((x,y,z),scale=r):
        # View down -X into individual overlapping petals.
        for i in range(22):
            a=tau*i/22
            with d.group(rot=(a,0,0)):
                d.quad((1.144,.954,-.157),(1.144,.954,.157),(-.018,.847,.115),(-.065,.847,-.101),CAST if i%3 else GRAY)
                d.quad((1.063,.981,-.122),(.962,.966,.109),(.631,.934,.114),(.616,.937,-.094),K)
                d.beam((1.077,.966,-.14),(-.005,.859,-.102),.024,K)
                d.beam((-.013,.814,-.102),(-.034,.573,.028),.046,D)
        for pos,rad,leng,c in [(.363,.923,1.01,K),(.121,.841,.442,lip),(-.017,.759,.208,K),(.053,.595,.461,D),(-.208,.508,.164,K),(-.283,.187,.078,K)]:
            d.cyl((pos,0,0),rad,leng,c,48,(0,0,-pi/2))
        for i in range(21):
            with d.group((-.302,0,0),rot=(tau*i/21,0,0)):
                d.tri((0,.229,0),(0,.479,-.096),(0,.487,.005),D if i%3 else CAST)
                d.beam((.008,.777,.0),(.016,.84,.052),.032,GRAY)
def square_engine(d,z):
    with d.group((-7.726,-.161,z)):
        d.box((.183,0,0),(1.595,.812,1.625),K)
        for s in (-1,1):
            d.box((-.589,.397*s,0),(.322,.091,1.651),SLATE)
            d.box((-.47,0,.789*s),(1.206,.734,.083),CAST)
            d.box((-.803,0,.743*s),(.085,.66,.054),GRAY)
            for i in range(7):
                w=(i-3)*.218
                d.box((-.19,.486*s,w),(1.52,.073,.196),CAST if i%3 else GRAY,(0,0,.074*s))
                d.box((.3,.556*s,w),(.469,.035,.207),B)
                d.box((-.897,.416*s,w),(.183,.087,.173),K)
        d.box((-.647,0,0),(.04,.523,1.482),D)
        d.box((-.682,0,0),(.034,.357,1.347),K)
        for i in range(9):d.box((-.713,-.032,(i-4)*.141),(.022,.254,.034),CAST)
def shoulder(d,x,z,w,h,sg,dark):
    """Faceted side inlet with a portable raised lip and a dark throat."""
    c,edge,shine=(NAVY,B,SLATE) if dark else (K,GRAY,W)
    p=[(x,.12,z*sg),(x+.457,.107,(z+w*.91)*sg),(x-.091,-h*.86,(z+w)*sg),(x-.443,-h,(z+.231)*sg)]
    q=[(a-3.971,b+.084,y*1.093) for a,b,y in p]
    for i,k in enumerate((D,edge,K,c)):
        d.quad(p[i-1],p[i],q[i],q[i-1],k)
    mid=np.array(p).mean(axis=0)
    d.mesh(p,[(0,1,2,3)],K)
    for i in range(4):
        d.beam(p[i-1],p[i],.077,shine if i in (1,2) else c)
        d.beam(lerp(p[i-1],mid,.197)+(.036,0,0),lerp(p[i],mid,.197)+(.036,0,0),.026,CAST)
    d.tri(p[1],p[2],(x-3.187,.021,(z+w*1.034)*sg),K if dark else WINE)
def raptor(d):
    # Narrow point, chine and wide shoulder break around the cockpit.
    span(d,[(9.48,.037,.013,.014),(9.131,.03,.199,.253),(8.27,.009,.422,.574),(7.56,.035,.535,.736)],
         STEALTH,[SLATE,SLATE,COBALT,B,NAVY,K,K,K])
    span(d,[(7.56,.035,.535,.736),(6.38,.026,.692,.899),(5.17,.008,.756,1.133),(4.02,0,.835,1.458),(3.313,-.04,.92,1.974),(1.079,-.085,.981,2.165),(-2.147,-.067,1.004,2.172),(-4.163,-.113,.914,2.419),(-6.38,-.085,.745,2.338),(-7.253,-.204,.505,1.693)],
         STEALTH,[SLATE,COBALT,B,NAVY,NAVY,K,K,K])
    lens(d,5.89,.559,3.534,.613,.763,True,False)
    for sg in (-1,1):
        shoulder(d,3.923,.779,1.202,1.109,sg,True)
        span(d,[(1.679,.13,.624,.857),(-1.917,.064,.934,1.007),(-4.687,.079,.918,1.026),(-6.858,-.094,.793,.952),(-7.337,-.15,.57,.889)],STEALTH,[SLATE,COBALT,B,NAVY,D,K,K,K],sg*1.065)
        wing(d,[(1.713,1.886),(-3.818,6.783),(-4.912,6.691),(-6.237,1.865)],sg,NAVY,B,K,SLATE,.17,.204,-.041,False)
        planform(d,[(5.058,.894),(3.527,1.93),(.489,2.261),(-1.171,1.993),(1.07,.868)],sg,.174,.201,COBALT,K,SLATE,-.037)
        d.tri((4.45,.243,1.191*sg),(3.519,.194,1.909*sg),(2.039,.195,1.229*sg),SLATE)
        # Canted fins and clipped rear stabilators.
        fin(d,[(-2.938,.013),(-5.08,2.891),(-6.689,2.897),(-7.905,0)],1.733,sg,.435,.361,False)
        a,b,c,e,f=planform(d,[(-5.71,1.644),(-6.951,4.639),(-8.371,4.743),(-9.47,2.827),(-7.876,1.446)],sg,-.113,.123,COBALT,K,SLATE,-.052)
        flypanel(d,[b,c,e,lerp(f,a,.166),lerp(a,b,.643)],NAVY)
        d.beam(c,e,.057,K);d.beam(e,f,.074,K)
        d.box((-5.339,.131,2.095*sg),(4.54,.247,.592),(K,NAVY,B))
        square_engine(d,sg*1.003)
        d.beam((7.66,-.02,.75*sg),(5.293,-.053,1.142*sg),.039,ICE)
        d.beam((6.097,-.154,.916*sg),(4.597,-.26,1.209*sg),.052,NAVY)
        d.beam((.101,.916,.707*sg),(-4.287,.794,1.322*sg),.056,NAVY)
        d.tri((-.706,.989,.721*sg),(-6.302,.837,1.017*sg),(-3.242,1.009,1.246*sg),B)
        d.tri((-5.911,.852,1.371*sg),(-6.786,.711,.698*sg),(-6.119,.841,.601*sg),NAVY)
        d.beam((-.548,.991,.707*sg),(-1.831,1.006,1.194*sg),.013,NAVY)
        d.beam((2.49,.801,.662*sg),(1.736,.865,.543*sg),.061,K)
        d.tri((7.534,.148,.745*sg),(5.238,.236,1.099*sg),(4.363,.194,1.282*sg),K)
    d.box((-7.091,.033,0),(3.698,.351,.289),(K,NAVY,SLATE))
    d.tri((-8.922,.214,-.156),(-8.922,.214,.156),(-9.221,.153,0),SLATE)
    d.box((1.121,.963,0),(2.492,.081,.499),COBALT)
    for i in range(5):d.box((2.121-.144*i,1.01,0),(.062,.016,.366),K)
    d.tri((1.417,.986,0),(.406,.902,0),(.874,1.303,0),K)

def canard(d,sg,outline,y,dihedral=0):
    a,b,c,e=planform(d,outline,sg,y,.124,PAPER,K,W,dihedral)
    flypanel(d,[a,b,lerp(c,b,.47),lerp(a,e,.45)],W)
    flypanel(d,[e,c,lerp(c,b,.372),lerp(e,a,.163)],GRAY,depth=.017)
    flypanel(d,[lerp(a,b,.81),b,c,lerp(e,c,.81)],R,depth=.026)
    d.beam(a,b,.044,K)
    d.beam(c,e,.054,K)
    d.beam(b,c,.063,R)
    d.beam(lerp(a,e,.776),lerp(b,c,.68),.016,CAST)
    for j in range(2):
        x,z=lerp(a,e,.41+.18*j)[[0,2]]
        d.rod((x,y-.067,z*.8),(x,y-.067,z*1.27),.085,K,9)

def flash(d,x,y,z,sg,sz):
    with d.group((x,y,sg*z),scale=(sz,sz,sg*sz)):
        d.box((0,0,.006),(1.356,.226,.041),R)
        star(d,(0,0,.037),.356,R)
        star(d,(0,0,.054),.207,HONEY)
        for j in [-1,1]:d.box((j*.521,0,.032),(.205,.048,.015),W)
def ventral_fin(d,x,z,y,sg):
    # The ventral strakes ride in the slipstream, outboard of the exhaust.
    with d.group((x,y,z*sg),rot=(-.367*sg,0,0)):
        a,b,c,e=planform(d,[(1.025,0),(.725,-.069),(-.948,-.081),(-1.09,0)],1,0,.046,CAST,K,GRAY)
        p=[(.98,.051,.0),(-.492,-.691,.0),(-1.06,-.663,.0),(-.835,.174,.0)]
        d.mesh(p,[(0,1,2,3)],K)
        d.beam(p[1],p[2],.044,R)
def scoop(d):
    # Raised single under-chin lip and a series of narrowing throat sections.
    def profile(x,height,width,cy):
        return [np.array((x+DX,cy+Y*height,Z*width)) for DX,Y,Z in
            [(.143,.7,0),(.155,.911,.72),(.124,.715,.96),(.056,.387,1),(-.148,-.52,.98),(-.274,-.966,.674),(-.313,-1,0),(-.274,-.966,-.674),(-.148,-.52,-.98),(.056,.387,-1),(.124,.715,-.96),(.155,.911,-.72)]]
    prev=profile(3.516,.469,.87,-.879)
    d.mesh(prev,[(0,1,2,3,4,5,6,7,8,9,10,11)],K)
    for i in range(12):
        d.beam(prev[i],prev[i-1],.076,W if i not in (5,6,7,8) else GRAY)
        mid=(3.522,-.89,0)
        d.beam(lerp(prev[i],mid,.175)+(.052,0,0),lerp(prev[i-1],mid,.175)+(.052,0,0),.022,CAST)
    for station in [(1.84,.594,.944,-.762),(-.729,.694,.95,-.638),(-3.6,.628,.768,-.533),(-5.034,.428,.69,-.517)]:
        q=profile(*station)
        for i,c in enumerate([PAPER,PAPER,L,GRAY,CAST,K,K,K,K,CAST,GRAY,L]):
            d.quad(prev[i-1],prev[i],q[i],q[i-1],c)
        prev=q

def inspection(d,sg,at,z0,y0,slope):
    """Flush, matching inspection seams on the two different mainplanes."""
    x,z=at
    def point(q,u=0.,h=0.):
        return np.array((x-.514*q+u,y0+(z+q-z0)*slope+.0187+h,sg*(z+q)))
    d.rod(point(-.77),point(.417),.0026,GRAY,7)
    d.rod(point(-.77,.009),point(.417,.009),.0027,CREAM,7)
    for q in [-.655,-.488,-.327,-.168,.169,.336]:
        d.cyl(point(q,-.021),.0076,.005,GRAY,10)
        d.cyl(point(q,-.021,.003),.0043,.004,L,10)

def j10(d):
    # Neutral ivory over a black belly, with vermilion identification panels.
    span(d,[(8.52,-.126,.015,.015),(8.221,-.112,.152,.174),(7.559,-.084,.345,.368),(6.421,-.033,.499,.548),(6.196,-.023,.543,.59)],
         ROUND,[W,GRAY,GRAY,CAST,K,K,K,K])
    span(d,[(6.196,-.023,.543,.59),(5.414,0,.575,.642),(4.111,.022,.578,.696),(3.135,.031,.65,.782),(1.529,-.014,.769,.894),(.187,-.094,.875,1.012),(-2.389,-.145,.932,.995),(-5.284,-.167,.856,.869),(-6.785,-.181,.796,.769),(-7.57,-.176,.698,.698)],
         ROUND,[CREAM,W,PAPER,L,GRAY,CAST,K,K])
    # Fairing between cockpit and tail.
    span(d,[(3.46,.631,.225,.46),(2.49,.594,.313,.571),(.517,.731,.212,.479),(-2.648,.723,.136,.349),(-5.001,.597,.086,.211)],
         ROUND,[PAPER,W,GRAY,GRAY,K,K,K,K])
    scoop(d)
    lens(d,4.236,.477,3.236,.537,.832,False,True)
    for sg in (-1,1):
        wing(d,[(1.48,.78),(-4.451,4.996),(-5.298,4.94),(-5.763,.73)],sg,PAPER,W,L,GRAY,.112,.179,-.042)
        inspection(d,sg,(-3.207,2.712),.78,.112,-.042)
        canard(d,sg,[(4.571,.544),(2.511,2.223),(1.923,2.201),(2.449,.704)],.154,.075)
        ventral_fin(d,-5.45,.533,-.746,sg)
        d.rod((-4.112,-.09,4.973*sg),(-5.44,-.089,4.954*sg),.056,K,9)
        d.beam((6.303,.01,.593*sg),(5.062,.06,.698*sg),.044,R)
        d.beam((3.341,-.629,.861*sg),(1.234,-.537,.954*sg),.065,R)
        d.beam((2.891,-.48,.861*sg),(2.142,-.313,.941*sg),.064,PAPER)
        d.tri((1.028,-.108,.941*sg),(-4.539,-.221,1.013*sg),(-3.446,-.614,.896*sg),R)
        d.tri((2.226,.363,.821*sg),(-3.264,.474,.946*sg),(-1.559,.019,1.034*sg),PAPER)
        d.beam((-3.839,.15,.889*sg),(-6.421,.128,.747*sg),.053,CAST)
        for i in range(3):
            d.box((3.04-i*.157,-.751,.939*sg),(.071,.195,.034),K,(0,0,-.25))
        flash(d,-2.427,.285,1.006,sg,.737)
        d.beam((6.255,.253,.524*sg),(6.298,-.263,.54*sg),.042,K)
        d.beam((5.87,.507,.307*sg),(5.121,.586,.362*sg),.023,CAST)
    fin(d,[(-2.762,.0),(-5.64,3.548),(-6.832,3.532),(-7.061,-.071)],0,1,0,.463,True)
    d.box((-6.431,.744,0),(2.102,.289,.369),(K,CAST,PAPER))
    d.box((-6.206,3.976,0),(1.387,.126,.16),R)
    d.tri((1.415,.78,0),(.791,.905,0),(1.015,1.272,0),K)
    d.cyl((-7.181,-.174,0),.762,.437,(CAST,K,GRAY),32,(0,0,-pi/2))
    round_engine(d,-8.055,-.177,0,.818)
    d.box((-1.911,.858,0),(1.021,.026,.303),GRAY)
    for j in range(5):d.box((-1.589-.144*j,.88,0),(.061,.033,.274),K)

def j20(d):
    # Long chine, broken leading edge, two close-set nozzles and two canted fins.
    span(d,[(10.36,-.038,.02,.012),(9.89,-.033,.199,.259),(9.15,-.014,.39,.519),(7.519,.025,.569,.802)],
         STEALTH,[W,L,L,GRAY,CAST,K,K,K])
    span(d,[(7.519,.025,.569,.802),(6.608,.012,.667,.992),(5.489,-.026,.733,1.27),(4.628,-.041,.793,1.644),(3.691,-.116,.956,1.90),(.682,-.142,1.003,2.083),(-1.602,-.177,1.019,2.132),(-5.803,-.182,.891,2.019),(-8.221,-.17,.731,1.72),(-9.09,-.157,.63,1.558)],
         STEALTH,[CREAM,W,PAPER,L,GRAY,CAST,K,K])
    lens(d,5.994,.536,3.764,.631,.801,False,False)
    # Dorsal spine, not a third engine.
    span(d,[(5.017,.5,.334,.625),(4.031,.589,.401,.813),(1.895,.74,.278,1.086),(-1.121,.759,.186,1.239),(-3.462,.744,.068,1.137)],ROUND,[CREAM,W,PAPER,L,GRAY,CAST,K,K])
    for sg in (-1,1):
        shoulder(d,4.707,.632,1.229,1.109,sg,False)
        span(d,[(2.475,-.058,.691,.903),(-.974,.018,.949,1.094),(-3.382,-.045,1.014,1.032),(-6.337,-.091,.963,.986),(-8.113,-.137,.788,.898),(-9.047,-.184,.747,.819)],ROUND,[W,PAPER,L,GRAY,CAST,K,K,K],sg*.964)
        # Leading-edge extension and broad, clipped delta mainplane.
        planform(d,[(4.981,1.146),(3.508,2.283),(1.571,2.641),(-2.689,2.248),(-2.417,1.311)],sg,.204,.258,L,K,W,-.049)
        wing(d,[(1.922,1.962),(-4.636,6.694),(-6.429,6.598),(-7.712,1.471)],sg,PAPER,W,L,GRAY,.21,.21,-.038)
        inspection(d,sg,(-3.727,3.544),1.962,.21,-.038)
        canard(d,sg,[(5.52,.902),(3.03,3.702),(2.148,3.704),(2.542,1.117)],.332,.036)
        fin(d,[(-4.716,0),(-6.529,2.825),(-8.076,2.798),(-8.453,-.115)],1.829,sg,.465,.342,True)
        # Tail side fairings and two small downward strakes.
        planform(d,[(-3.984,1.776),(-6.51,2.397),(-9.132,2.154),(-9.576,1.728)],sg,-.093,.304,GRAY,K,PAPER)
        ventral_fin(d,-7.308,1.867,-.316,sg)
        d.box((-8.084,-.191,sg*1.964),(2.566,.328,.363),(K,CAST,L))
        d.cyl((-8.566,-.177,sg*.969),.858,.412,(CAST,K,GRAY),32,(0,0,-pi/2))
        round_engine(d,-9.791,-.177,.969*sg,.922,L)
        d.beam((7.505,.096,.836*sg),(5.46,.18,1.261*sg),.046,K)
        d.tri((7.503,.101,.837*sg),(5.36,.38,1.276*sg),(4.747,.153,1.547*sg),R)
        d.tri((5.201,.127,1.98*sg),(4.803,-.622,1.974*sg),(.761,-.393,2.149*sg),R)
        d.beam((5.016,.219,1.964*sg),(1.226,.191,2.277*sg),.082,K)
        d.beam((.52,.168,2.323*sg),(-2.923,.232,2.045*sg),.071,L)
        d.tri((2.416,.267,1.875*sg),(1.72,.256,2.566*sg),(-3.193,.219,1.985*sg),PAPER)
        d.tri((2.12,.204,2.203*sg),(-4.904,.091,2.294*sg),(-4.329,-.264,2.137*sg),R)
        d.beam((-2.81,.086,2.254*sg),(-3.999,.076,2.117*sg),.041,K)
        for i in range(5):d.box((4.533-.158*i,-.351,2.01*sg),(.046,.241,.041),K,(0,0,-.264))
        # Tapering top panels over the twin engine housings.
        d.beam((1.765,.898,.611*sg),(-2.351,.997,.998*sg),.021,GRAY)
        d.beam((-2.351,.997,.998*sg),(-6.986,.873,1.009*sg),.035,GRAY)
        d.beam((-6.904,.882,1.004*sg),(-8.346,.621,.978*sg),.037,CAST)
        for i in range(3):d.beam((-7.53-.132*i,.798-.037*i,1.213*sg),(-7.46-.132*i,.823-.037*i,.746*sg),.046,D)
    d.box((-7.151,.204,0),(4.279,.441,.51),(K,GRAY,PAPER))
    d.box((-7.271,.472,0),(2.648,.078,.123),CAST)
    d.box((-1.301,-1.157,0),(6.515,.063,1.955),CAST)
    d.box((-1.19,-1.212,0),(6.218,.055,1.822),D)
    for sg in (-1,1):
        d.beam((2.968,-1.185,.313*sg),(2.059,-1.248,.816*sg),.068,GRAY)
        d.beam((2.059,-1.248,.816*sg),(-4.641,-1.208,.847*sg),.052,K)
        d.beam((1.779,-1.253,.754*sg),(-3.737,-1.211,.819*sg),.034,CAST)
        for i in range(6):
            x=-3.81+i*1.074
            d.box((x,-1.229,.835*sg),(.146,.061,.088),GRAY)
        d.quad((-5.101,-.133,3.037*sg),(-6.997,-.099,3.424*sg),(-6.21,-.157,6.191*sg),(-4.583,-.164,6.067*sg),D)
        d.beam((-6.301,-.186,6.184*sg),(-4.778,-.171,6.224*sg),.084,R)
        d.beam((-2.579,-.152,5.165*sg),(.224,-.056,3.274*sg),.068,CAST)
        d.beam((-6.298,-.145,4.664*sg),(-4.843,-.119,4.977*sg),.068,K)
        # Small registration bars on the underside stay readable during the overhead pass.
        for i in range(4):
            x=-5.813+i*.247
            d.box((x,-.188,5.582*sg),(.159,.038,.417),(D,CAST,GRAY))
    d.box((-1.183,-1.269,0),(6.117,.043,.044),K)
    d.tri((3.115,.937,0),(2.335,.99,0),(2.602,1.251,0),K)
    for j in range(6):d.box((1.662-j*.14,1.019,0),(.065,.052,.397),GRAY)









