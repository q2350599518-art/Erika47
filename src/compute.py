"""One mechanical comparator. Carriages pivot out of the model ledger, the linear
racks engage a common shaft, and one brass nameplate travels to the foundry floor.
The same abstract unit also rides the gated conveyor. All times in programme seconds.
"""
from blocks import *
from flight import track
from works import truss
from functools import lru_cache
START=1414/60
BED=-11.75
HEAD=5.624
CENTRE=.13
TAG=13.839
SPACING=1.935
RULER=teams['ruler']
SPAN=RULER['length']
MAX=RULER['max_B300e']
UNIT=teams['unit_B300e']
ADEF=teams['array']
ROWS=teams['rows']
CN=tuple(r for r in ROWS if r['region']=='CN')
US=tuple(r for r in ROWS if r['region']=='US')
TAGS=tuple((s,i,r) for s,rr in ((-1,CN),(1,US)) for i,r in enumerate(rr))
# Physical reuse only where a company has a model in the preceding snapshot.
SOURCE={"OpenAI":1,"Anthropic":2,"Google DeepMind":6,"Meta MSL":24,
        "DeepSeek":35,"阿里巴巴 Qwen":34,"月之暗面":25,"腾讯 混元":28}
DEST={SOURCE[r['name']]:(s,i,r) for s,i,r in TAGS if r['name'] in SOURCE}
def paints(s):return (R,WINE,FIRE) if s<0 else (B,NAVY,COBALT)
def yrow(i):return 4.523-i*SPACING
def bar_width(row):return SPAN*(row['median_B300e']/MAX)
def reach(t):
    # A single driveshaft: brief clutch pick-up, constant feed, final eased stop.
    u=ramp(24.608,26.493,t);v=.066
    if u<v:u=u*u/(2*v)
    elif u>1-v:u=(1-v)-(1-u)**2/(2*v)
    else:u-=v*.5
    return SPAN*min(1.,u/(1-v))
def stroke(t,row):
    return min(reach(t),bar_width(row))
def gear(d,x,y,z,r,angle,pig=GOLD,rim=K):
    with d.group((x,y,z),(0,0,angle),r):
        with d.model(('gears 3',pig,rim)) as new:
            if new:
                d.cyl((0,0,-.13),.82,.26,(K,CAST,pig),36,(pi/2,0,0))
                d.cyl((0,0,.016),.62,.027,rim,36,(pi/2,0,0))
                for j in range(16):
                    with d.group(rot=(0,0,j*pi/8)):
                        d.box((.884,0,-.136),(.182,.17,.251),(K,CAST,pig))
                        if j%2==0:d.box((.407,0,.052),(.502,.086,.076),pig)
                d.cyl((0,0,.079),.229,.132,pig,24,(pi/2,0,0))
                d.cyl((0,0,.144),.166,.088,K,6,(pi/2,0,0))
                d.cyl((0,0,.201),.089,.049,HONEY,6,(pi/2,0,0))

def paper(d):
    with d.model('graph paper ground 1') as new:
        if new:
            d.box((0,0,-9),(230,135,.11),W)
            diag(d,(-55,-28,-8.92),(57,11,-8.92),(0,-37,0),PAPER)
            diag(d,(-35,5,-8.92),(42,33,-8.92),(0,20,0),PAPER)
            diag(d,(-31,4,-8.90),(42,31,-8.90),(0,.126,0),GOLD)
            diag(d,(-33,3.15,-8.90),(40,30.15,-8.90),(0,.048,0),K)
            diag(d,(-17.726,8.4,-4.93),(17.4,8.4,-4.93),(14,-14,0),TINT)
            diag(d,(-17.69,8.4,-4.93),(-17.69,-8.01,-4.93),(14,-14,0),TINT)
            for s in (-1,1):
                with d.group((s*18.1,-5,-3.44),(0,-s*.326,0)):
                    for i in range(3):
                        with d.group((s*i*1.36,0,0),scale=(1.,1.94,1.)):cabinet(d,s,1,False)
                d.box((s*16.817,-10.081,-2.54),(.335,4.34,.98),(K,D,CAST))
                d.beam((s*16.69,-6.8,-1.54),(s*21.78,-11,-1.84),.32,K)
            truss(d,0,-9.72,-2.21,41,.89,K,26,.079,.36)
def bench(d):
    with d.model('common zero comparator 2') as new:
        if not new:return
        d.box((0,-.04,-.71),(34.62,17.735,1.02),(K,D,K))
        # Ivory measuring bed, no colored maximum-length backgrounds.
        d.box((0,-1.009,-.132),(21.155,14.591,.078),W)
        d.box((0,-1.133,-.085),(.287,14.41,.053),K)
        for s in (-1,1):
            for i in range(7 if s<0 else 5):
                y=yrow(i)
                d.box((s*(CENTRE+SPAN/2),y-.765,-.061),(SPAN,.053,.031),TINT)
                for j in (-1,1):
                    d.box((s*(CENTRE+SPAN/2),y+.59*j,-.058),(SPAN,.024,.034),TINT)
                    d.box((s*(CENTRE+SPAN/2),y+.525*j,-.058),(SPAN,.025,.034),TINT)
                d.box((s*10.537,y,-.016),(.092,1.68,.165),CAST)
            for j in range(1,31):
                x=CENTRE+SPAN*j/30
                d.box((s*x,5.512,-.017),(.022,.257 if j%5 else .37,.06),CAST)
                if j%5==0:
                    bot=-7.906 if s<0 else -4.112
                    d.box((s*x,(5.351+bot)*.5,-.035),(.030,5.351-bot,.046),TINT)
                    value=j*MAX/30
                    type3(d,f'{value/10000:g}',(s*(x-.342*(j==30)),5.944,.011),1.061,.415,K,face='bar',size=200)
            # Outriggers, gear housings and brass trim only.
            d.box((s*17.127,-.112,-.152),(.505,17.739,.833),(K,D,K))
            d.box((s*17.247,-.045,.294),(.088,17.53,.061),GOLD)
            d.box((s*17.495,-.162,-.731),(.183,17.582,1.22),CAST)
            d.box((0,s*8.742,-.001),(35.096,.311,.925),(K,D,K))
            d.box((0,s*8.716,.473),(34.791,.065,.041),GOLD)
            d.box((0,s*8.962,-.192),(35.103,.076,.776),K)
            d.box((s*10.609,-1.117,.023),(.102,14.373,.165),K)
            for y in (8.38,-8.413):
                for i in range(4):d.box((s*(16.772-.241*i),y,.06),(.141,.169,.024),HONEY,(0,0,-.38))
        d.box((0,6.29,.023),(33.726,.123,.217),GOLD)
        d.box((0,6.377,.044),(33.734,.058,.172),CAST)
        d.box((0,-1.173,.302),(.226,14.54,.266),K)
        d.box((0,-1.158,.445),(.109,14.557,.023),GOLD)
        d.cyl((0,5.865,.528),.424,.189,K,32,(pi/2,0,0))
        type3(d,'0',(0,5.865,.642),.474,.584,HONEY,face='bar')
        # Teams and absolute values remain on independent plates.
        for s,title in [(-1,'中国'),(1,'美国')]:
            x=s*TAG
            type3(d,title,(x,5.866,.144),3.622,.741,W,cond=1.057)
            for j in [-1,1]:
                d.box((x+j*2.03,5.847,.146),(1.079,.066,.121),GOLD)
                d.cyl((x+j*2.684,5.852,.171),.084,.108,CAST,8,(pi/2,0,0))
        type3(d,teams['title'],(-16.152,7.485,.188),16.252,1.253,W,align=1,cond=.978,size=365)
        type3(d,teams['date'],(16.254,7.43,.191),15.369,.998,HONEY,align=-1,cond=.982,size=284)
        # Bottom-right is the legend for the two columns. It carries no color bar.
        d.box((8.551,-6.267,-.006),(16.71,4.111,.113),K)
        d.box((8.498,-4.225,.122),(16.592,.053,.12),GOLD)
        d.box((1.21,-6.046,.201),(.126,2.415,.09),GOLD)
        type3(d,teams['qualifier'],(1.732,-5.411,.207),14.59,.939,W,align=1,size=276)
        type3(d,'共用刻度  ·  万张 B300 等效',(1.763,-6.891,.207),14.174,.655,HONEY,align=1,size=249)
        for i in (0,1):
            for s in (-1,1):d.cyl((16.3-1.014*i,-6.092+s*.771,.277),.072,.093,GRAY,8,(pi/2,0,0))
def tag(d,s,i,r):
    color,dark,light=paints(s)
    with d.model(('register',r['name'])) as new:
        if not new:return
        d.box((0,0,-.178),(6.158,1.846,.329),(K,CAST,D))
        d.box((0,0,.001),(6.018,1.795,.048),K)
        d.box((0,-.903,.023),(6.073,.043,.048),CAST)
        # Identical neutral black and brass panels. Only the stocks carry quantity.
        d.box((-1.569,0,.043),(.049,1.285,.052),CAST)
        d.box((s*2.945,0,.026),(.061,1.698,.08),GOLD)
        label(d,r['mark'],(-2.258,.022,.094),1.475 if r['mark']=='spacexsi' else 1.011,1.089,W)
        type3(d,r['name'],(-1.286,.399,.096),4.003,.609,W,align=1,size=268,cond=.827)
        type3(d,format(r['median_B300e'],','),(-1.262,-.421,.108),3.919,.681,HONEY,face='bar',size=346,align=1)
def lift(t,a,b):
    u=ramp(a,b,t);impact=ramp(.843,1,u)
    return sm(0,.88,u)
def sleeve(d,s,i,r,q):
    # Keep the company stencil behind closed shutters while two carriers cross.
    show=sm(.745+.009*i,.917+.012*i,q)
    if show>.001:tag(d,s,i,r)
    if show>=1:return
    if show<.02:d.box((0,0,-.11),(6.143,1.838,.29),(K,D,CAST))
    for sign in (-1,1):
        h=.928*(1-show)
        y=sign*(.926-h/2)
        d.box((0,y,.167),(6.143,h,.087),(K,CAST,D))
        d.box((0,y-sign*h*.337,.236),(6.056,min(h*.113,.064),.061),GOLD)
        for j in range(7):
            d.box(((j-3)*.722,y,.232),(.41,h*.175,.037),CAST)
def exchange(d,t):
    """Only twelve carriers register on this face, the others retract into the train."""
    turn=ramp(START,24.608,t)
    if turn<1:
        import motor
        with d.group((0,0,-31.62*sm(.055,.447,turn))):motor.rack_edges(d,sm(.04,.713,turn))
        for rank in range(1,36):
            xyz=np.array(motor.card_xyz(rank))
            rr=DEST.get(rank)
            side=rr[0] if rr else (1 if rank%2 else -1)
            i=rr[1] if rr else rank
            delay=.003*rank
            q=ramp(delay,.914+delay*.658,turn)
            p=sm(.0,.81,q)
            a=ease(.004,.716,q)
            if a<.5:
                # Keep the forward edge out of the case while the name rolls away.
                with d.group(xyz+(side*p*13.3,0,-p*4.8),(0,side*pi*a,0)):
                    motor.cartridge(d,rank)
            elif rr:
                s,i,r=rr
                base=xyz+np.array((s*13.3*sm(0,.81,.36),0,-4.8*sm(0,.81,.36)))
                pos=lerp(base,(s*TAG,yrow(i),BED+.235),lift(q,.36,1.0))
                pos[2]+=1.6*sin(pi*ramp(.36,1.,q))
                with d.group(pos,(0,side*pi*(a-1),0)):sleeve(d,s,i,r,q)
            elif a<.996:
                # The back edge folds into the slot cut into the lower beam.
                with d.group(xyz+(side*p*13.3,0,-p*4.8-28*ease(.36,.69,q)),(0,side*pi*a,0)):
                    with d.model('return stop') as add:
                        if add:
                            d.box((0,0,-.116),(16.99,.963,.236),(K,D,CAST))
                            for sign in (-1,1):
                                d.box((0,sign*.363,-.262),(16.919,.067,.093),GOLD)
                                for j in range(12):
                                    d.box((sign*(j*.681+.513),0,-.283),(.277,.321,.11),K)
    for s,i,r in TAGS:
        if turn<1 and r['name'] in SOURCE:continue
        y=yrow(i)
        u=lift(turn,.364+.018*i,.858+.022*i)
        if u==0:continue
        with d.group((s*(TAG+3.12*(1-u)),y,BED+.235+.42*sin(pi*u)),(0,-s*(1-u)*1.57,0)):
            sleeve(d,s,i,r,turn)
def rack(d,s,i,r,t):
    width=stroke(t,r)
    if width<.0002:return
    color,dark,light=paints(s)
    y=yrow(i)
    with d.group((s*CENTRE,y,.0),scale=(s,1,1)):
        # All front vertices live in [0, width], including bevels and teeth.
        d.box((width*.5,-.097,.011),(width,1.323,.031),TINT)
        d.box((width*.5,0,.142),(width,1.284,.203),(K,dark,color))
        d.box((width*.5,.018,.251),(width,1.079,.033),color)
        d.box((width*.5,.594,.247),(width,.091,.022),light)
        d.box((width*.5,-.599,.247),(width,.082,.022),dark)
        edge=min(.058,width*.25)
        d.box((width-edge/2,.012,.268),(edge,1.238,.028),dark)
        if width>.462:
            tooth=SPAN/36
            count=floor((width-.128)/tooth)
            # Stamped teeth move with the growing stock, integral front and seam.
            with d.group((width,0,0)):
                with d.model(('cut teeth',s,count)) as new:
                    if new:
                        for j in range(count):
                            x=-.119-tooth*(j+.68)
                            d.box((x,-.662,.142),(.152,.149,.167),dark)
                            if j%6==5:d.box((x,.461,.278),(.022,.196,.013),light)
def rack_camera(d,t):
    u=sm(START,24.817,t)
    v=sm(24.70,26.611,t)
    e=(-5.48,-5.275,66.48);p=(-5.48,-5.275,0);f=34.8;roll=0.
    if t<24.817:
        import motor
        e,p,f,roll=motor.final_cam()
    eye=lerp(e,(-3.171,2.38,BED+25.671),u);aim=lerp(p,(-.821,.175,BED),u)
    eye=lerp(eye,(0,.0,BED+33.521),v);aim=lerp(aim,(0,.0,BED),v)
    # Stay square to the common scale during reading; a gentle truck does not change any ratio.
    eye[2]+=.486*sm(26.338,29.288,t)
    angle=mix(roll,-.0483,u)*(1-v)
    f+=u*(1-v)*8.733
    # Finish on a frontal dolly so the matched horizontal scale is exact on screen.
    # Cross the print plane of the first red nameplate. The next reel
    # leaves from the same four vertical strokes in the contributor magazine.
    if t>28.596:
        r=sm(28.596,29.12,t)
        home=np.array((-TAG-2.258,yrow(0)+.022,BED+.235+.094))
        dist=exp(mix(log(eye[2]-BED),log(1.081),r))
        aim=lerp(aim,home,sm(.0,.62,r))
        eye=aim+(0.,0.,dist)
    d.camera(eye,aim,f,angle,.07)
def machine(d,t):
    d.sky(W);d.sun(lerp((-.55,.7,.46),(-.574,.753,.816),sm(START,24.752,t)))
    rack_camera(d,t)
    turn=ramp(START,24.608,t)
    prog=lift(turn,.163,.922)
    if prog>.001:
        with d.group((0,0,BED)):
            paper(d)
            with d.group((0,0,-5.32*(1-prog)),(.33*(1-prog),0,0),(.325+.675*prog,.169+.831*prog,1)):
                bench(d)
            if prog>.992:
                for s,i,r in TAGS:rack(d,s,i,r,t)
                for s in (-1,1):
                    for i in range(2):
                        phase=s*(reach(t)*.81+.45*turn+.172*i+.764*(t-START))
                        gear(d,17.732*s,5.982-1.378*i,.173,.713,phase*(-1)**i,GOLD if i else CAST)
    exchange(d,t)


