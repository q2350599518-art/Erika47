"""Final relay. A mechanical plunger, four banks of circuits and a single
camera move through the real rack aisle into the opening of the original deck.
All times in seconds from frame 7631. No text or sound cues.
"""
from exchange import *
from works import arc
from blocks import cabinet
from flight import track

ORIGIN=np.array((.549,1.294,.302))
ANGLE=-.711
FRONT=(pi/2,0,0)
AXIS=ry(ANGLE)
DURATION=129/60
LATCH=.989
ROWS=(1.043,1.159,1.278,1.391)
CONTACT=.916
RELEASE=1.113
SIDE=(-1,1)
CENTER=.079
FIRST=-.733
PITCH=.538
BAYS=13
LAST=FIRST-(BAYS-.5)*PITCH
def plunger(t):
    # 20 mm of physical switch travel, positive return and damped stop.
    q=sm(CONTACT,LATCH,t)-sm(RELEASE,1.245,t)
    if t>1.245:q-=.047*sin((t-1.245)*42)*exp(-32*(t-1.245))
    return .084-.020*q
def finger_pose(t,p):
    # The gloved fingertip is a sphere. Keep its centre one radius above the
    # contact plane for the whole of the stroke, even at sub-frame samples.
    withdraw=ease(1.18,1.627,t)
    centre=ORIGIN+AXIS@np.array((-.005,-.004,plunger(t)+.018))
    tip=centre+np.array((-.342*(1-p)-.136*withdraw,-.039*(1-p)-.089*withdraw,.060*(1-p)+.066*withdraw))
    palm=tip+np.array((-.139,-.055,.061))
    return palm,tip
def status(d,x,y,z,width,power,lens=0):
    # A diffusing strip with an amber rim. The ceramic mask is always present.
    if power<=.0001:return
    h=.012
    d.box((x,y,z),(width,h,.002),WINE)
    d.decal('',(x,y,z+.00175),width*1.01,h*1.12,(R,power))
    d.decal('',(x-width*.061,y,z+.00206),width*.755,h*.563,(CREAM,power))
    if lens:
        d.decal('',(x,y,z+.00231),width*1.181,h*1.89,(FIRE,.118*power))
def console(d,t):
    delay=sm(LATCH-.008,LATCH+.049,t)
    with d.group(ORIGIN,(0,ANGLE,0)):
        with d.model('relay:machined rack') as make:
            if make:
                d.box((.307,-.046,-.223),(1.177,1.599,.411),(K,D,CAST))
                for x in (-.245,.863):
                    d.box((x,0,.006),(.058,1.535,.059),K)
                    d.box((x-.019,0,.041),(.005,1.53,.009),GOLD)
                    for k in range(22):
                        d.box((x+.006,.697-k*.067,.042),(.016,.022,.004),CAST)
                d.box((.307,0,-.008),(1.071,.487,.039),K)
                d.box((.303,.003,.005),(1.044,.427,.031),PAPER)
                for s in (-1,1):
                    d.box((.303,s*.228,.017),(1.042,.014,.021),GOLD)
                    for j in range(4):
                        y=s*(.315+j*.129)
                        d.box((.302,y,-.018),(1.026,.117,.105),(K,D,K))
                        d.box((.303,y+.049,.037),(.99,.008,.006),CAST)
                        for i in range(3):
                            x=.043+.259*i
                            d.box((x,y,.039),(.247,.085,.021),D)
                            for n in range(13):
                                d.box((x-.104+.017*n,y,.052),(.006,.05,.009),K)
                            d.box((x+.028,y+.014,.059),(.158,.007,.015),GRAY)
                        d.box((-.147,y,.053),(.095,.069,.025),D)
                        d.box((-.146,y,.068),(.053,.017,.009),K)
                        d.box((.737,y,.054),(.082,.073,.027),CAST)
                        for a in (-1,1):hexhead(d,.737+a*.022,y,.072,.011)
                for x in [-.186,.793]:
                    for y in (-.176,.184):hexhead(d,x,y,.026,.016)
                # Captive metal boss and two flat contact keys, no legend.
                for r,z,c in ((.102,.032,CAST),(.097,.034,K),(.089,.038,GRAY),
                               (.084,.042,D),(.078,.044,K),(.074,.048,HONEY),(.071,.051,K)):
                    washer(d,0,0,z,r,c,72,.013)
                for a in range(12):
                    k=tau*a/12
                    d.box((.092*cos(k),.092*sin(k),.038),(.007,.003,.004),ICE if a in (2,3,4) else D,(0,0,k))
                arc(d,(0,0,.044),.081,.0019,ICE,.31*pi,.522*pi,20)
                for s in (-1,1):
                    hexhead(d,s*.139,.002,.031,.011)
                    d.box((.003,.135*s,.025),(.139,.005,.011),GRAY)
                for j in range(8):
                    d.box((-.097+.027*j,-.165,.026),(.014,.015,.011),CAST)
                d.box((.462,.001,.037),(.569,.358,.055),K)
                for r in range(4):
                    y=.121-.08*r
                    d.box((.459,y,.068),(.548,.075,.025),D)
                    d.box((.459,y+.036,.085),(.543,.004,.007),CAST)
                    d.box((.232,y,.087),(.056,.04,.013),K)
                    for m in range(6):
                        x=.303+.0674*m
                        d.box((x,y,.085),(.058,.048,.013),K)
                        d.box((x,y+.004,.093),(.044,.02,.009),CAST)
                        for q in range(4):d.box((x-.015+.01*q,y-.012,.098),(.004,.009,.002),GRAY)
                    d.box((.702,y,.084),(.029,.058,.022),CAST)
                    hexhead(d,.702,y,.096,.009)
        h=plunger(t)
        # Metal rim stays fixed. Stem, cap, and the IEC mark move together.
        with d.group((0,0,h)):
            with d.model('relay:power') as make:
                if make:
                    washer(d,0,0,-.006,.055,K,64,.036)
                    washer(d,0,0,-.017,.054,GOLD,64,.005)
                    washer(d,0,0,-.009,.054,CAST,64,.007)
                    washer(d,0,0,-.004,.052,(WINE,A,CAST),64,.018)
                    washer(d,0,0,-.0007,.050,WINE,64,.0043)
                    washer(d,0,0,0,.048,A,64,.002)
                    arc(d,(0,0,.0006),.029,.0032,W,.712*pi,1.576*pi,44)
                    d.box((0,.021,.00065),(.0066,.034,.002),W)
        with d.model('relay:unlit ring') as make:
            if make:
                washer(d,0,0,.0517,.065,CAST,70,.003)
                washer(d,0,0,.0524,.056,K,70,.003)
        if delay>.001:
            with d.group((0,0,.0545)):
                with d.model('relay:lit ring') as make:
                    if make:
                        arc(d,O,.061,.0051,FIRE,0,tau,60)
                        arc(d,(0,0,.0046),.061,.0029,CREAM,0,tau,60)
            
            for k in range(8):
                status(d,-.097+.027*k,-.165,.032,.014,sm(LATCH+.023*k,LATCH+.031+.023*k,t))
        for j,time in enumerate(ROWS):
            k=sm(time-.024,time+.026,t)
            y=.121-.08*j
            status(d,.232,y,.096,.037,k,1)
            for m in range(6):
                status(d,.303+.0674*m,y+.004,.099,.043,sm(time+.011*m,time+.011*m+.033,t),1)
            for s in SIDE:
                status(d,-.146,s*(.315+.129*j),.077,.055,k,1)
                if k>0:
                    d.box((.001,s*(.315+.129*j),.057),(.007,.046,.015),R)
                    for m in range(3):
                        d.decal('',(.075+.259*m,s*(.315+.129*j)+.014,.071),.149,.006,(FIRE,k*.66))
def glove(d,palm,tip,t):
    # Sewn upper and lower surfaces of the three finger segments are articulated.
    p=palm+np.array([-.032,.051,.026])
    a=lerp(p,tip,.46)+np.array([0,.018,.013])
    b=lerp(a,tip,.48)+np.array([0,.006,.007])
    strength=sm(.976,1.029,t)*(1-.86*sm(1.211,1.67,t))
    for i,(u,v) in enumerate(((p,a),(a,b),(b,tip))):
        d.rod(u,v,.022-.0012*i,K,14,.020-.001*i)
        d.ball(v,.018,K,14)
        # A directional fold on the outward side leaves the underside in ink.
        along=unit(v-u)
        facing=unit(np.cross(along,(0,1,0)))
        top=unit(np.cross(facing,along))
        shine=.0208-.0011*i
        front=facing*shine
        # The stitched top ends on the crown. Leave an ink crescent
        # around the 18 mm contact pad, including at maximum depression.
        stop=v-along*(.011 if i==2 else 0)
        d.rod(u+front*.58+top*.002,stop+front*.572+top*.002,.0146-.0005*i,ICE,12,.0124)
        d.ball(stop+front*.6+top*.003,.0124,ICE,16)
        if i<2:
            d.rod(v+front*1.241-top*.005,v+front*1.18+top*.012,.00152,CAST,6)
        if strength>.003:
            light=facing*(shine+.005)
            end=stop-along*(.0052 if i==2 else 0)
            a0=lerp(u,end,1-strength)
            d.rod(a0+light-top*.006,end+light-top*.006,.00225,R if i==2 else MELT,8)
            d.rod(lerp(a0,end,.59)+light+top*.007,end+light+top*.007,.00175,CREAM,7)
    if strength>.003:
        from gloveforms import reflected
        with d.group(palm,(0,0,.037),scale=.001):
            reflected(d,strength)
def reflex(d,t,p):
    # The two reflections are registered to pixels inside the existing goggle
    # cutout. They move with its pivot rather than with the camera.
    k=sm(.995,1.114,t)
    if k<=.001:return
    with d.group((-.399+.143*p,-.037,.021),(0,0,-.023-.061*p),1.036):
        with d.group((-.027,1.495,.026),(0,0,-.121-.032*p+.013*sin(3.7*t))):
            for i,v in enumerate(ROWS):
                u=sm(v,v+.086,t)
                if u>0:
                    x=.062+.019*i
                    d.decal('',(x,.151+.001*i,.019),.01,.017,(FIRE,.16+.32*u),(0,0,-.28))
                    d.decal('',(x+.003,.156+.001*i,.021),.0037,.011,(CREAM,.77*u),(0,0,-.28))
            d.decal('',(.108,.121,.024),.073,.004,(A,.88*k),(0,0,-.091))
            d.decal('',(.125,.116,.023),.063,.003,(CREAM,.71*k),(0,0,-.116))
        
def array_face(d,t,index,near=False):
    with d.group(scale=.393):
        cabinet(d,-1,0,True)
        for j in range(4):
            at=1.038+.112*j if near else 1.341+.112*j+.041*index
            if t<at:continue
            with d.group((0,1.437-.96*j,0)):
                with d.model(('relay:four banks',j)) as build:
                    if build:
                        for i in range(4):
                            y=.36-.24*i
                            d.box((-.282,y,.880),(.317,.04,.011),A)
                            d.box((-.319,y,.891),(.251,.018,.008),FIRE)
                            for a in range(5):
                                x=-.094+a*.106
                                d.box((x,y,.881),(.073,.079,.026),WINE)
                                d.box((x,y+.004,.898),(.045,.048,.013),CREAM if (a+i)%3 else HONEY)
                            d.box((.451,y,.844),(.024,.105,.011),R)
                        d.box((0,.466,.823),(.941,.013,.029),R)
def power_hall(d,t):
    # The original rack instances wrap around two sides of an open aisle.
    for i in range(-4,5):
        if i==0:continue
        x=CENTER+.441*np.sign(i)+i*.491
        with d.group((x,1.214,-.371-.041*(i%2))):
            array_face(d,t,abs(i)-1,True)
    for i in range(BAYS):
        z=FIRST-i*PITCH
        for s in SIDE:
            with d.group((CENTER+s*.928,1.214,z),(0,-s*pi*.5,0)):
                array_face(d,t,i)
        with d.group((CENTER,1.22,z)):
            with d.model('relay:service bay') as init:
                if init:
                    d.box((0,-.927,0),(2.32,.055,PITCH+.002),K)
                    d.box((0,.919,0),(2.32,.047,PITCH+.001),D)
                    d.box((0,.872,.203),(1.53,.076,.113),K)
                    d.box((0,.83,.209),(1.236,.012,.087),CAST)
                    for a in SIDE:
                        for k in range(5):
                            x=a*(.137+.074*k)
                            d.box((x,-.89,0),(.026,.018,PITCH+.001),WINE if k in (1,2,4) else CAST)
                        for b in (-1,1):
                            d.box((a*.568,.806*b,.226),(.042,.208,.066),CAST)
                            d.box((a*.546,.806*b,.235),(.011,.117,.036),GOLD)
                            d.box((a*.527,.85*b,0),(.053,.072,PITCH+.002),WINE)
                        d.box((a*.452,.871,0),(.108,.097,PITCH+.002),CAST)
            # Lamps chase up each row before the wave travels to its neighbour.
            lit=sm(1.391+.051*i,1.46+.051*i,t)
            if lit>0:
                d.box((0,.82,.201),(.887*lit,.016,.076),CREAM)
                for sign in SIDE:
                    for k in range(4):
                        x=sign*(.137+k*.074)
                        d.box((x,-.877,.268*(1-lit)),(.021,.009,PITCH*lit+.001),FIRE if k in (0,2) else R)
                    d.box((sign*.511,.833,.267*(1-lit)),(.04,.037,PITCH*lit+.001),R)
                    d.box((sign*.488,.826,.267*(1-lit)),(.013,.015,PITCH*lit+.001),HONEY)
    with d.model('relay:entrance') as fresh:
        if fresh:
            for j in range(4):
                d.box((0,2.12+j*.091,-.427),(8,.046,.071),D if j!=2 else R)
                for i in SIDE:
                    d.box((CENTER+i*.614,1.2,-.388),(.082,1.782,.055),K)
                    d.box((CENTER+i*.597,1.2,-.346),(.021,1.761,.014),A)
            for i in SIDE:
                d.box((CENTER+i*1.712,.414,-.236),(2.372,.446,.452),K)
                d.box((CENTER+i*1.714,.634,-.171),(2.381,.04,.375),R)
            d.box((CENTER,.18,-.221),(4.118,.152,1.911),D)
            d.box((CENTER,2.394,-.222),(8.33,.566,.296),D)
            for s in SIDE:
                d.box((CENTER+s*.582,1.212,LAST),(.174,1.818,.037),K)
                d.box((CENTER+s*.516,1.212,LAST+.022),(.015,1.801,.01),FIRE)
                d.box((CENTER,1.212+.811*s,LAST),(1.469,.173,.052),K)
                d.box((CENTER,1.212+.732*s,LAST+.033),(1.436,.018,.012),GOLD)
    if t<1.863:
        with d.group((CENTER,1.22,LAST-.01)):
            q=ease(1.485,1.857,t)
            for s in SIDE:
                x=s*(.321+.794*q)
                d.box((x,0,0),(.643,1.845,.042),K)
                d.box((x-s*.284,0,.026),(.029,1.858,.026),R)
                d.box((x-s*.257,0,.034),(.012,1.868,.017),GOLD)
# Plate and forearm share the same axis as in the three previous shots.
KEYS=[
 (0,-.051,1.216,2.279,.048,1.314,.194,36.073,-1.461),
 (.245,-.135,1.211,1.997,.142,1.314,.252,35.88,-1.128),
 (.659,.032,1.271,1.328,.311,1.294,.351,35.12,-.24),
 (.93,.254,1.309,1.032,.475,1.291,.36,30.20,.783),
 (1.051,.299,1.326,1.057,.538,1.278,.364,31.29,.918),
 (1.252,.123,1.374,1.398,.528,1.314,.332,36.892,1.16),
 (1.494,.132,1.363,2.058,.183,1.362,.234,39.082,1.25),
 (1.62,.156,1.398,1.759,.177,1.421,-.741,43.724,1.213),
 (1.741,.223,1.486,.847,.175,1.465,-1.081,50.881,.885),
 (1.838,.233,1.465,-.395,.093,1.318,-2.339,57.71,-1.62),
 (1.974,.113,1.163,-2.983,CENTER,1.053,-5.173,62.8,-4.56),
 (2.104,CENTER,1.026,-6.362,CENTER,.937,-8.964,66.65,-6.533),
 (2.172,CENTER,1.022,-8.38,CENTER,.936,-10.978,66.87,-6.852)]
def axes(eye,aim,roll):
    fore=unit(np.asarray(aim)-np.asarray(eye));right=unit(np.cross(fore,(0,1,0)))
    return np.stack([right,unit(np.cross(right,fore)),-fore],axis=1)@rz(roll)
def city(d,t,eye,aim,fov,roll):
    # Give the hall's end portal real geometry, not a video cutout. Match the
    # city camera at the preceding sub-frame of the original Chinese approach.
    from lab import reveal,lens
    dt=t-DURATION
    # Strictly increasing city time, velocity matched to shot 16 at the exit.
    ld=3.043+.103*dt+(.96-.103)*.047*expm1(dt/.047)
    le,la,lf,lr=lens.deck(ld)
    to_world=axes(eye,aim,roll)@axes(le,la,lr).T
    with d.group(eye,to_world,scale=7.25):
        with d.group(-np.array(le)):
            reveal.world(d,ld)
    return mix(fov,lf,sm(1.917,2.133,t))
def scene(d,t,operator):
    d.sky(K);d.sun((-.38,.711,.642))
    p=sm(.079,CONTACT,t)
    palm,tip=finger_pose(t,p)
    power_hall(d,t)
    if t<1.875:
        console(d,t)
        operator(d,t,3,p,palm)
        glove(d,palm,tip,t)
        reflex(d,t,p)
    v=track(t,KEYS);eye,aim,fov,roll=v[:3],v[3:6],v[6],radians(v[7])
    if t>=1.485:
        fov=city(d,t,eye,aim,fov,roll)
    d.camera(eye,aim,fov,roll,near=.008)



