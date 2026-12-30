"""A three-pole isolator with a common handle. The worker and lever share their wrist target."""
from letterpress import *
import people
from flight import disc, annulus, billboard
from works import cable,truss
from voltage import bulb

PIVOT=np.array((.387,1.071,.093))
RADIUS=.589
STOP=-.349
THROW=2.724

def insulator(d,x,y,z):
    with d.group((x,y,z)):
        with d.model('pwr.switch.bell') as new:
            if new:
                d.cyl((0,0,-.147),.065,.302,(K,D,GRAY),16,(pi*.5,0,0))
                for i in range(6):
                    p=-.038-i*.048
                    d.cyl((0,0,p),.086,.027,(K,L,W),14,(pi*.5,0,0),r2=.064)
                d.cyl((0,0,.013),.074,.082,(K,CAST,GOLD),12,(pi*.5,0,0))

def switchboard(d):
    with d.model('pwr.switch.cabinet') as new:
        if not new:return
        d.box((.2,1.,-.92),(8,4.2,.18),WINE)
        diag(d,(-3,.27,-.81),(3,1.88,-.81),(0,2.4,0),R)
        diag(d,(-3,.328,-.8),(3,1.938,-.8),(0,.077,0),A)
        diag(d,(-3,1.51,-.78),(3,2.71,-.78),(0,.53,0),PAPER)
        for x in (-1.47,-.129,1.18):
            d.box((x,1.58,-.7),(.077,4.04,.131),K)
            d.box((x-.037,1.58,-.61),(.008,4.04,.013),A)
        truss(d,-.49,.792,-.59,6.,.216,K,32,.019,.064)
        for j in range(4):
            cable(d,(-1.811,2.18-j*.051,-.55),(1.76,2.51-j*.051,-.55),.64,.009,K,22)
        # Main switchgear, the fuse block and an insulated retaining back.
        d.box((.828,1.18,-.451),(1.342,2.44,.264),K)
        d.box((.821,1.18,-.31),(1.236,2.374,.031),CAST)
        d.box((.818,1.18,-.294),(1.179,2.37,.016),D)
        d.box((.828,1.36,-.278),(1.104,1.16,.024),K)
        for side in (-1,1):
            x=.793+side*.5
            d.box((x,1.291,-.251),(.024,1.72,.027),A)
            for y in (.73,1.995):
                d.cyl((x,y,-.23),.029,.042,HONEY,6,(pi*.5,0,0))
        for i in range(3):
            x=.332+i*.12
            d.box((x,.692,-.221),(.046,.629,.051),HONEY if i==2 else GOLD)
            d.box((x,1.925,-.21),(.046,.456,.049),GOLD)
            for j in range(5):
                d.box((x,.855+j*.034,-.169),(.072,.018,.109),PAPER)
        x0,y0,z0=PIVOT
        x1=x0-RADIUS*sin(STOP)
        y1=y0+RADIUS*cos(STOP)
        for x,y in [(x0,y0),(x1,y1)]:
            insulator(d,x,y,.006)
            d.box((x,y,.051),(.141,.123,.097),(K,A,GOLD))
            d.cyl((x,y,.105),.057,.18,GOLD,16,(pi*.5,0,0))
            d.cyl((x,y,.206),.038,.043,D,6,(pi*.5,0,0))
        for i in range(3):
            z=.028+i*.076
            d.box((x1+.039,y1-.059,z),(.094,.134,.042),(K,GOLD,HONEY))
            d.box((x1+.061,y1+.008,z),(.111,.031,.046),HONEY,(0,0,.32))
            d.rod((x1+.067,y1-.026,z),(x1+.095,1.8,z),.01,GOLD,6)
        for j in range(4):
            y=1.063+j*.046
            d.box((.899,y,-.208),(.366,.026,.079),D)
            d.box((.899,y+.013,-.169),(.365,.009,.012),CAST)
        # An electrical hazard stencil cut directly into the ochre enamel.
        x,y,z=.921,1.382,-.212
        for a,c in [(.132,GOLD),(.104,K)]:
            d.tri((x-a,y-.612*a,z),(x+a,y-.612*a,z),(x,y+1.049*a,z),c)
            z+=.003
        d.tri((x,y+.061,z),(x-.034,y-.005,z),(x+.006,y-.004,z),HONEY)
        d.tri((x-.011,y+.014,z),(x+.031,y+.017,z),(x-.003,y-.047,z),HONEY)
        # Main contacts glow through these openings, never through the insulating board.
        for i in range(3):
            d.cyl((.824+i*.11,.901,-.216),.043,.099,CAST,12,(pi*.5,0,0))
        for j in range(3):
            x=.838+j*.092
            d.cyl((x,.619,-.145),.033,.241,(K,GRAY,W),10)
            for y in (.483,.761):d.cyl((x,y,-.145),.043,.071,GOLD,10)

def breaker(d,t):
    u=sm(1.6,2.85,t)
    swing=ease(1.912,THROW,t)
    # The camera tracks the worker's shoulder first, then follows the handle to the jaw.
    focus=lerp((-.042,1.351,.041),(.142,1.368,.054),u)
    eye=lerp((.244,1.193,2.321),(.438,1.383,1.867),u)
    d.camera(eye,focus,36.7,radians(-3.92+2*u),.021,76)
    d.sun((-.58,.77,.51))
    d.sky(R)
    switchboard(d)
    arm=.792+.043*sin(sm(1.61,1.95,t)*pi)
    theta=mix(arm,STOP,swing)
    with d.group(PIVOT,rot=(0,0,theta)):
        with d.model('pwr.switched') as new:
            if new:
                for j in range(3):
                    z=.072*j-.075
                    d.box((0,.29,z),(.063,.604,.032),K)
                    d.box((.01,.29,z+.017),(.031,.532,.013),GOLD)
                    d.box((-.013,.29,z+.018),(.008,.532,.012),HONEY)
                d.cyl((0,RADIUS,.039),.054,.336,(K,A,R),18,(pi*.5,0,0))
                d.cyl((0,RADIUS,.107),.046,.201,K,16,(pi*.5,0,0))
                d.cyl((0,RADIUS,.199),.056,.036,R,16,(pi*.5,0,0))
                d.cyl((0,RADIUS,.228),.022,.028,GOLD,6,(pi*.5,0,0))
    grip=PIVOT+np.array((-RADIUS*sin(theta),RADIUS*cos(theta),.188))
    hip=lerp((-.671,-.035,.098),(-.477,-.083,.122),swing)
    with d.group(hip,rot=(0,0,-.043-.082*swing),scale=1.026):
        people.figure(d,t,0,-.027+.109*swing,goggles=False)
    shoulder=hip+np.array((.254+.118*swing,1.342,.144))
    elbow=lerp((-.344,1.037,.31),(.222,1.331,.312),swing)
    people.sleeve(d,shoulder,elbow,grip,.118,light=PAPER,hold=.83,tilt=.224-.243*swing)
    for j in range(3):
        d.cyl((.824+j*.11,.901,-.155),.028,.018,
              CREAM if t>=THROW+.027*j else WINE,14,(pi*.5,0,0))
    with d.group((.9,1.728,-.038),rot=(0,0,.029*sin(t*3.1)),scale=.216):
        bulb(d,t>=THROW)
    if t>=THROW:
        d.overlay(HONEY,.08*sm(THROW,THROW+.045,t)*(1-sm(THROW+.045,THROW+.18,t)))
