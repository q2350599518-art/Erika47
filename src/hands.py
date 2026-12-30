"""Four shoulders turn toward one contact. Same side, same scale, four different loads."""
from exchange import *
from gloveforms import mitten
from people import figure
from flight import track
from blocks import cabinet
from works import truss,furnace,chimney,mast,cable,arc
from power_contact import insulator
from sky_hulls import aircraft
from math import sin,cos

CUTS=[129/60,258/60,337/60,387/60]
T=129/60
PIVOT=np.array((.225,.802,.378))
L=.452
FRONT=(pi/2,0,0)
def press(time,role):
    end=[1.253,1.26,.979,1.369][role]
    u=ease(end-.881,end,time)
    # The wrist holds its end position after contact.
    return u
def hardware(d,t,role,p):
    # The push spans 380 mm. Its hinge stays in the same place in the three eras.
    phi=.432-.874*p
    ball=PIVOT+[-L*sin(phi),L*cos(phi),0]
    if role==0:
        with d.model('hand:rolling desk') as new:
            if new:
                d.box((.523,.767,.102),(1.368,.912,.326),(K,CAST,WINE))
                d.box((.523,.81,.25),(1.344,.781,.111),(D,K,K))
                d.box((.523,1.195,.29),(1.342,.061,.109),R)
                for j in range(5):
                    d.box((.748,.491+j*.041,.354),(.945,.019,.032),CAST)
                for x in (.66,.876,1.092):
                    for r,z,c in ((.105,.32,CAST),(.096,.337,K),(.089,.343,PAPER)):washer(d,x,1.062,z,r,c)
                    for m in range(13):
                        with d.group((x,1.062,.348),(0,0,m*pi/12)):
                            d.box((.076,0,0),(.012 if m%3 else .026,.004,.005),A if m<3 else K)
                d.box((.858,.819,.337),(.592,.152,.023),GOLD)
                d.box((.858,.819,.351),(.562,.134,.022),K)
                for j in range(7):d.box((.642+j*.068,.819,.365),(.043,.101,.011),GOLD,(0,0,-.186))
                for x in (-.087,.462):
                    for y in (.637,1.102):hexhead(d,x,y,.339,.019)
                for i in range(21):
                    a=1.022+.054*i
                    with d.group((PIVOT[0],PIVOT[1],.321),(0,0,a)):
                        d.box((.324,0,0),(.034 if i%5 else .061,.007,.019),GOLD if i in (0,20) else W)
                arc(d,(PIVOT[0],PIVOT[1],.321),.29,.008,GOLD,1.019,1.091,46)
        for j in range(3):
            with d.group((.66+j*.216,1.062,.353),(0,0,2.67-.152*j-p*2.18)):
                d.box((.036,0,.003),(.08,.005,.007),R)
                washer(d,0,0,.009,.013,K,12)
    if role==1:
        with d.model('hand:isolator') as new:
            if new:
                d.box((.535,.774,.056),(1.141,.591,.299),(K,CAST,D))
                d.box((.621,.876,.174),(.864,1.224,.149),K)
                d.box((.621,1.416,.251),(.863,.085,.049),A)
                for x in (.225,.451,.677):
                    insulator(d,x,.797,.305)
                    insulator(d,x+.207,1.235,.305)
                    d.box((x+.207,1.251,.323),(.051,.087,.121),GOLD)
                    d.cyl((x+.207,1.618,.125),.015,.719,(K,D,CAST),12)
                for x in (.477,.701,.931):washer(d,x,.592,.318,.048,CAST)
                tri=[(.876,.908,.308),(.796,.769,.308),(.956,.769,.308)]
                for j in range(3):d.beam(tri[j],tri[j-1],.011,HONEY)
                shell(d,[(.869,.874),(.902,.876),(.874,.845),(.897,.847),(.849,.789),(.862,.829),(.844,.829)],.318,HONEY)
        for j in range(3):
            x=.225+j*.226
            with d.group((x,.797,.328),(0,0,phi)):
                d.box((0,.232,0),(.043,.483,.041),GOLD)
                d.box((0,.209,.021),(.016,.42,.009),HONEY)
            washer(d,.477+.224*j,.592,.329,.036,CREAM if t>1.221+.106*j else WINE)
        d.box((ball[0]+.226,ball[1],.362),(.548,.021,.022),GOLD)
        for j in range(3):
            x=.225+j*.226
            for xx,yy in [(x,.797),(x+.207,1.235)]:
                washer(d,xx,yy,.377,.053,K,10,.007)
                hexhead(d,xx,yy,.411,.033)
    if role==2:
        with d.model('hand:cockpit') as new:
            if new:
                d.box((.558,.562,.085),(2.761,.778,.429),(K,NAVY,D))
                for y in (.83,.891):
                    d.box((.533,y,.298),(2.769,.033,.038),GRAY)
                for j in range(2):
                    arc(d,(.225,.802,.322+j*.01),.261+j*.061,.011,GRAY,1.,1.142,36)
                for i in range(23):
                    with d.group((.225,.802,.363),(0,0,1.+1.142*i/22)):
                        d.box((.297,0,0),(.026 if i%2==0 else .013,.005,.014),MELT if i<6 else ICE)
                d.box((.806,1.163,.061),(.743,.667,.241),(K,D,K))
                d.box((.82,1.203,.179),(.69,.463,.031),CAST)
                for x,y,r in ((.64,1.244,.137),(.921,1.261,.105),(1.017,1.06,.062),(.834,1.061,.062)):
                    washer(d,x,y,.204,r,D)
                    washer(d,x,y,.215,r*.93,GRAY)
                    washer(d,x,y,.224,r*.876,K)
                    washer(d,x,y,.227,r*.497,NAVY)
                    for k in range(20):
                        with d.group((x,y,.232),(0,0,k*pi/10)):d.box((r*.712,0,0),(r*.121,.003,.003),HONEY if k<3 else W)
                d.box((.591,.789,.356),(.238,.132,.038),K)
                for j in range(4):d.box((.52+.048*j,.809,.389),(.027,.066,.012),HONEY,(0,0,-.331))
        for j,(x,y,r) in enumerate(((.64,1.244,.137),(.921,1.261,.105),(1.017,1.06,.062),(.834,1.061,.062))):
            with d.group((x,y,.235),(0,0,3.74-p*(3.229-.193*j))):
                d.box((r*.281,0,.003),(r*.836,.009,.009),R)
                washer(d,0,0,.014,.011,HONEY)
        for j in range(6):
            d.box((.591+.053*j,.985,.253),(.039,.019,.011),MELT if p>j*.167 else D)
    with d.group(PIVOT,(0,0,phi)):
        shaft=.039 if role!=1 else .03
        d.cyl((0,.225,.002),shaft,.45,(K,CAST,D),12,r2=shaft*.668)
        d.box((-.012,.235,.021),(.01,.411,.009),HONEY if role!=2 else GRAY)
        if role==1:
            d.box((0,.215,.035),(.037,.429,.019),GOLD)
        elif role==2:
            d.box((-.061,.288,.036),(.027,.242,.061),CAST)
            d.beam((-.055,.385,.035),(0,.425,.037),.028,K)
        for j,(r,z,c) in enumerate([(.135,.05,K),(.117,.066,CAST),(.102,.073,D),(.076,.079,K)]):
            washer(d,0,0,z,r,c,36,.021)
        hexhead(d,0,0,.112,.041)
    with d.group(ball):
        if role==2:
            d.box((.016,.016,.049),(.199,.11,.116),(K,D,CAST))
            d.box((.084,.073,.053),(.033,.023,.071),FIRE)
            d.box((0,.048,.117),(.137,.019,.007),GOLD)
        else:
            for j in range(4):
                washer(d,0,0,.022*j,.077-j*.003,A if not role else GOLD,20,.024)
            for j in range(7):
                washer(d,0,0,.062+j*.016,.046+.004*(j%2),K if j%2 else D,20,.017)
            washer(d,0,0,.162,.059,K,28,.022)
            washer(d,0,0,.168,.047,R if not role else GOLD,28,.008)
    return ball+np.array((0,.012,.17))

def mask(d,role,t):
    if role==1:
        # Visor of the lineman's hard hat.
        with d.group((-.027,1.508,.04),(0,0,-.062)):
            shell(d,[(-.19,.198),(-.166,.301),(-.09,.384),(.018,.407),(.079,.396),(.152,.33),(.187,.257),(.224,.232),(.223,.213)],.082,K,.087)
            shell(d,[(-.165,.237),(-.145,.315),(-.079,.373),(.022,.389),(.091,.367),(.142,.31),(.162,.268),(.184,.246)],.088,HONEY)
            shell(d,[(-.113,.299),(-.086,.361),(-.031,.379),(.041,.381),(-.063,.346)],.094,CREAM)
            d.beam((-.152,.239,.096),(.209,.251,.096),.009,W)
    if role==2:
        with d.group((-.003,1.626,.109),(0,0,-.058)):
            shell(d,[(-.205,-.008),(-.213,.111),(-.139,.223),(-.037,.278),(.079,.258),(.148,.223),(.208,.147),(.219,.067),(.168,-.103),(.074,-.177),(-.056,-.131),(-.146,-.124)],.033,K,.19)
            shell(d,[(-.187,-.036),(-.201,.089),(-.124,.212),(-.053,.248),(.077,.233),(.129,.204),(.17,.154),(.022,.096),(-.038,.002),(-.04,-.079)],.042,W)
            shell(d,[(-.131,.104),(-.027,.223),(.033,.231),(-.077,.175)],.05,SLATE)
            shell(d,[(-.028,.122),(.078,.186),(.182,.153),(.209,.102),(.197,.013),(.098,-.044),(.032,-.003)],.053,K)
            shell(d,[(.032,.1),(.145,.163),(.183,.101),(.16,.066),(.06,.031)],.058,NAVY)
            shell(d,[(.056,.09),(.151,.144),(.172,.114),(.119,.109)],.06,ICE)
            shell(d,[(.096,-.016),(.167,.04),(.211,.019),(.226,-.042),(.176,-.104),(.127,-.138),(.041,-.103)],.085,CAST,.033)
            for j in range(4):d.beam((.122,-.04-.01*j,.092),(.191,-.034-.01*j,.092),.004,GRAY)
            for r,z,c in [(.088,.081,K),(.068,.087,SLATE),(.048,.09,CAST),(.03,.096,K)]:washer(d,-.067,.006,z,r,c,18)
            pts=[(.134-.208*k/14,-.093-.318*k/14-.047*sin(k*pi/14),.099+.028*sin(k*pi/14)) for k in range(15)]
            d.path(pts,.038,K,8)
            for i in range(13):
                d.rod(pts[i],lerp(pts[i],pts[i+1],.227),.039,CAST,8)
def operator(d,t,k,p,hand):
    actor=int(k==3)
    x=-.399+.143*p
    lean=-.023-.061*p
    with d.group((x,-.037,.021),(0,0,lean),1.036):
        figure(d,t,actor,-.121-.032*p,not k)
        mask(d,k,t)
        for q in [-1,1]:
            d.beam((q*.122,1.457,.09),(q*.077,1.113,.138),.046,K)
            d.beam((q*.119,1.454,.117),(q*.082,1.112,.158),.014,(A,GOLD,GRAY,R)[k])
        d.box((.077,1.301,.112),(.127,.048,.031),R if k!=1 else GOLD)
        for i in range(3):d.box((.082,1.237-i*.019,.131),(.083,.007,.014),W)
        if k==2:
            d.box((-.215,1.217,-.047),(.121,.546,.281),K,(0,0,.084))
    # Secondary hand at the lower rest. The shoulder and elbow have continuous travel.
    coat(d,(x+.163,1.301,.029),(x+.109,.833,.203),(-.109,.735,.261),.085,k)
    with d.group((.038,.731,.245),(0,0,-.214),.738):mitten(d,k,rest=True)
    angle=.117-.147*p if k!=3 else .037
    wrist=hand+rz(angle)@np.array((-.212,0,-.012))
    elbow=np.array((x-.021+.041*p,1.004+.017*sin(pi*p),.323))
    coat(d,(x-.087,1.294,.101),elbow,wrist,.099,k)
    with d.group(hand,(0,0,angle)):mitten(d,k)

def horizon(d,t,k,p):
    d.sky([W,NAVY,PAPER,ICE][k]);d.sun((-.38,.711,.642))
    if k<2:
        with d.model(('hand:sky',k)) as new:
            if new:
                d.box((0,1.5,-4),(12,9,.036),PAPER if k==0 else NAVY)
                if not k:
                    diag(d,(-6,1,-3.94),(6,4.52,-3.94),(0,-1.11,0),R)
                    diag(d,(-6,.365,-3.93),(6,3.48,-3.93),(0,-.185,0),K)
                    d.box((0,.539,-1.834),(9,1.643,.284),WINE)
                    truss(d,0,1.691,-1.14,6,.18,K,21,.019,.117)
                    for j in [-1,1]:
                        for i in range(2):chimney(d,j*(1.731+i*.416),-2,2.83+i*.393,K,R,.108)
                    furnace(d,-1.273,-1.01,.17,K,A)
                    d.box((.70,1.831,-.437),(1.237,.498,.191),PAPER,(0,0,.053))
                    headline(d,'1949',(.70,1.827,-.327),1.061,.343,K,(0,.0,.053),face='bar',cond=1.038)
                    for x in [-1,.084,1.716]:
                        d.box((x,1.133,-.526),(.041,1.131,.062),K)
                        d.beam((x,1.261,-.511),(x+.539,1.695,-.511),.024,K)
                else:
                    diag(d,(-5,1.171,-3.883),(5,2.95,-3.883),(0,.181,0),R)
                    washer(d,1.491,2.273,-3.811,.747,R,56)
                    for i in range(18):
                        x=.285*(i-7)
                        h=1.843+.148*((i*7)%9)
                        d.box((x,.424,-1.61),(.264,h,.417),K)
                        for j in range(6):
                            d.box((x,.281+.119*j,-1.356),(.222,.025,.051),SLATE)
                    for x in [-1.477,.363,1.522]:
                        mast(d,x,.34,-1.097,.183,K)
                    for a,b in [(-1.477,.363),(.363,1.522),(1.522,3.246)]:
                        for j in range(3):
                            cable(d,(a,1.6+.348*j,-1.061),(b,1.6+.348*j,-1.061),.19,.011,K)
                d.box((0,.319,-.718),(7,.931,.381),K)
                d.box((0,.757,-.477),(7,.066,.183),A)
        if not k:
            width=.23+.693*p
            d.box((.371,1.416,-.752),(width,.182,.102),A)
            d.box((.371,1.391,-.671),(width*.877,.134,.098),MELT)
            d.box((.371,1.391,-.58),(width*.753,.082,.094),CREAM)
            for j in range(31):
                a=((t-1.14)*1.743+.911*j)%1
                x=.173+sin(2.513*j)*.256*a+.358*a
                y=1.516+a*(1.43+.221*sin(j))-1.959*a*a
                if y>1.418 and t>1.107+a*.237:d.beam((x,y,-.152),(x-.026,y+.049*(a-.51),-.152),.008,CREAM if j%3 else MELT)
        if k==1:
            for i in range(18):
                x=.285*(i-7)
                h=1.843+.148*((i*7)%9)
                for j in range(6):
                    if t<1.352+.051*abs(i-8)+.044*j:continue
                    for a in range(3):
                        d.box((x+.069*(a-1),.408+.5*h-.097*j,-1.384),(.053,.061,.029),HONEY if (j+a)%4==0 else CREAM)
            for j in range(3):
                q=sm(1.224+j*.055,1.921+j*.055,t)
                if q>.001:
                    points=[(.337+1.23*k/11*q,1.6+j*.348-.76*k*q/11*(1-k*q/11),-1.014) for k in range(12)]
                    d.path(points,.008,HONEY,6)
                    for i in range(8):
                        d.box((.359+.071*i,1.339+.028*j,-.318),(.049,.021,.032),CREAM if i*.07<q else K)
    elif k==2:
        # The upper field of the canopy opens onto climbing cloud bands.
        d.box((0,1.088,-2.018),(12,8,.04),PAPER)
        for j in range(8):
            x=1.633-((t*(.84+j*.024)+p*.472+j*.349)%2.635)*1.245
            y=1.262+j*.19
            diag(d,(x-1,y-.371,-1.733),(x+.489,y+.174,-1.733),(0,.108,0),W if j%4 else TINT)
        with d.model('hand:canopy') as new:
            if new:
                d.box((0,.43,-.461),(4,1.26,.138),K)
                for a in [-1,1]:
                    d.beam((a*1.36,.51,-.439),(a*.704,2.144,-.439),.186,K)
                    d.beam((a*1.401,.51,-.333),(a*.745,2.144,-.333),.022,GRAY)
                    d.beam((a*.704,2.144,-.439),(a*.233,2.297,-.439),.142,K)
                d.box((0,1.171,-.417),(3.91,.06,.082),K)
                d.box((0,1.108,-.381),(3.91,.035,.048),SLATE)
def rise(d,t):
    # Once the throttle locks, follow the resultant movement up into the same sky.
    u=ramp(0,T-79/60,t)
    d.sky(PAPER);d.sun((-.341,.843,.712))
    d.camera((0,-2.533,21.511+3.289*u),(.09,.462,0),34.05,-.023)
    washer(d,9.14,4.871,-11.624,6.554,W,72)
    for i in range(9):
        x=26-((i*5.414+u*14.)%52)
        y=(i%6)*5.829-11.232-u*5.58
        diag(d,(x-29.29,y-8.821,-10.144),(x,y,-10.144),(0,.818,0),W if i%4 else TINT)
    for j in range(11):
        p=(j+u*5.177)%11
        x=-32+p*5.78
        y=-7.187+sin(j*4.448)*2.3-3.473*u
        d.tri((x-13,y-7,-4),(x,y,-4),(x+7,y-7,-4),[SLATE,CAST,NAVY][j%3])
    with d.group((-5.722+13.419*u,-2.199+6.927*u,-1.574*u),(0,0,.393+.105*u),.877):
        aircraft(d,('j20',np.zeros(3),rx(.433-.375*u)),12+u,'strain')
    for i in range(4):
        x=25.-u*41-6.311*i
        y=-6.189+i*5.38-u*4.732
        d.tri((x-11.,y-2.751,6.003),(x-4.81,y-.341,6.003),(x+6.116,y+2.188,6.003),W)
def scene(d,t):
    role=min(3,int((t+1.e-8)/T));s=t-role*T
    if role==2 and s>=79/60-1.e-9:
        rise(d,s-79/60);return
    if role==3:
        from contact_rack import scene as room
        return room(d,s,operator)
    p=press(s,role)
    horizon(d,s,role,p)
    hand=hardware(d,s,role,p)
    operator(d,s,role,p,hand)
    # Every throw cuts across the same point in frame. Settle on the actual load.
    start=(.103,1.238,2.145,.012,1.326,.104,36.881,-1.468)
    if role==1:start=(.126,1.224,2.254,.09,1.346,.116,36.92,-1.461)
    if role==2:start=(.119,1.189,2.16,.051,1.342,.122,36.29,-1.46)
    end=[(.349,1.191,1.398,.339,1.237,.425,33.27,1.236),(.363,1.644,2.779,.384,1.423,.202,37.25,.777),(.403,1.253,1.233,.38,1.238,.343,34.18,.442),(.163,1.246,2.361,.186,1.353,.131,35.964,1.329)][role]
    normal=[(0,*start),(.343,.087,1.206,2.101,.021,1.359,.192,36.67,-1.544),(.841,.137,1.209,1.297,.196,1.233,.477,34.349,-.33),
            (1.255,.29,1.233,1.249,.312,1.222,.477,33.839,.901),(T,*end)]
    if role==2:normal=[(0,*start),(.266,.131,1.181,1.857,.078,1.291,.261,36.77,-1.79),(.821,.208,1.209,1.278,.248,1.218,.438,34.411,.036),(1.309,*end)]
    eye=track(s,normal)
    d.camera(eye[:3],eye[3:6],eye[6],radians(eye[7]),near=.009)





