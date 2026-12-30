"""The comparator. Dimensions of the two lift cylinders are derived from dense FP8 alone."""
from blocks import *
from motor import wheel
from flight import track
from flip import flap
from functools import lru_cache

SPEC=dataset('chips')
CN=SPEC['ascend']['value'];US=SPEC['b300']['value']
PART=CN/US
N=ceil(US/CN)
LAST=(US-(N-1)*CN)/CN
LABEL=format(1/round(PART,3),'.2f')
LO=-4.275;HI=7.82;SPAN=HI-LO
BOLT=(pi/2,0,0)
SIDE=(-1,1)
JETS=(2.115,3.34,3.949,4.427,5.052)

def load(t):
    c=[sm(j,j+(.612 if i==0 else .413),t) for i,j in enumerate(JETS)]
    f=c.copy();f[-1]*=LAST
    return f,c
def paint(s):
    return (WINE,R,FIRE,HONEY) if s<0 else (NAVY,B,COBALT,ICE)

def screw(d,x,y,z,r=.096):
    d.cyl((x,y,z),r,.11,(K,CAST,GOLD),6,BOLT)
    d.cyl((x,y,z+.061),r*.556,.015,K,6,BOLT)
def package(d,s):
    """The two cartridges use the same retaining frame and same machined guides."""
    a,c,h,g=paint(s)
    with d.model(('cal:socket',s)) as new:
        if not new:return
        d.box((0,0,-2.9),(13.26,11.86,3.78),(K,D,CAST))
        d.box((0,0,-1.06),(13.36,11.82,.626),(K,a,c))
        d.box((0,0,-.72),(12.76,11.147,.617),(K,a,h))
        d.box((0,0,-.321),(12.18,10.514,.326),(K,a,K))
        for side in SIDE:
            d.box((0,side*5.393,-.213),(12.272,.276,.558),a)
            d.box((side*5.948,0,-.173),(.169,10.458,.131),c)
            d.box((0,side*5.078,-.119),(11.749,.068,.076),GOLD)
            for j in range(35):
                x=(j-17)*.332
                d.box((x,side*5.631,-.452),(.131,1.173,.302),(K,D,GOLD))
                d.box((x,side*5.627,-.29),(.092,.481,.061),g if j%6==2 else GOLD)
                d.box((x,side*4.931,-.131),(.078,.336,.074),CAST)
            for j in range(27):
                y=(j-13)*.377
                d.box((side*6.46,y,-.346),(1.115,.238,.673),(K,a,c))
                d.box((side*6.433,y,-.017),(.672,.086,.091),K)
                d.box((side*6.58,y,.038),(.254,.065,.035),GOLD if j%3 else g)
            for i in SIDE:
                d.box((side*6.1,i*5.279,.023),(.617,.694,.212),K)
                screw(d,side*6.1,i*5.279,.172,.213)
        # A removable nameplate is screwed into the die.
        d.box((0,.227,-.091),(11.462,9.229,.145),K)
        label(d,'hwb' if s<0 else 'nvidia',(0,2.979,.003),10.27,2.722,W)
        d.box((0,.087,.013),(11.282,2.15,.12),c)
        type3(d,SPEC['ascend' if s<0 else 'b300']['device'],(0,.122,.099),9.817,1.486,W,size=396,cond=1.14)
        type3(d,'TFLOPS',(5.049,-3.151,.044),3.69,1.057,g,face='bar',align=-1,cond=1.02,size=296)
        d.box((0,-4.52,.018),(10.726,.066,.052),CAST)
        for j in range(8):
            d.box(((-4.92+j*.404),-4.524,.06),(.288,.085,.061),h)

def deploy(d,s,t,age):
    a,c,h,g=paint(s)
    u=sm(.54 if s>0 else .788,1.75 if s>0 else 1.967,t)
    z=-(1-u)*15.175+.249*sin(pi*sm(.27,1.,u))
    x=s*(12.83+(1-u)*5.07)
    with d.group((x,1.737,z),((1-u)*.176,-s*(1-u)*.644,s*(1-u)*.142)):
        package(d,s)
        num=str(CN if s<0 else US)
        for j,char in enumerate(num):
            k=j+(4-len(num))*.5
            q=sm(1.736+j*.058,2.13+j*.058,t)
            flap(d,(-4.447+k*1.465,-2.758,.123),1.459,2.897,' ',char,q,K,W,'bar',.779,497)
        for j in SIDE:
            for k in range(4):
                d.box((j*5.489,-3.703+k*.357,.038),(.117,.201,.043),g if t>1.943+k*.08 and (int(age*3.8+k+j)%7!=0) else CAST)
        # Lock bars part to either side of the engraved plate.
        q=ease(.796+s*.014,1.611+s*.047,t)
        if q<1.:
            for j in SIDE:
                with d.group((j*(2.885+2.917*q),0,.435+j*.087),(0,j*q*1.571,0)):
                    with d.model(('cal:lid',s,j)) as new:
                        if new:
                            d.box(O,(5.768,10.171,.311),(K,CAST,a))
                            for i in range(15):
                                d.box((0,(i-7)*.653,.269),(5.542,.385,.231),(K,D,c))
                                d.box((0,(i-7)*.653+.116,.399),(5.462,.072,.031),h)
                            d.box((j*2.413,0,.349),(.43,10.14,.36),K)
                            for y in range(-3,4):screw(d,j*2.413,1.368*y,.534,.123)
    for j in SIDE:
        d.cyl((x+j*5.936,1.721,z-11.51),.411,18.48,(D,CAST,GRAY),16,BOLT)
        d.cyl((x+j*5.936,1.721,z-5.362),.675,2.077,(K,a,h),16,BOLT)

def backdrop(d):
    with d.model('cal:retest') as new:
        if not new:return
        d.box((0,0,-21.65),(129,78,1.374),W)
        for s in SIDE:
            a,c,h,g=paint(s)
            diag(d,(s*3.34,-6.9,-20.931),(s*52.721,19.144,-20.931),(0,6.94,0),TINT)
            diag(d,(s*1.57,-15.201,-20.414),(s*45.441,8.55,-20.414),(0,7.8,0),c)
            diag(d,(s*1.57,-16.201,-20.383),(s*45.441,7.55,-20.383),(0,.537,0),c)
            for i in range(15):
                x=s*(14.24+i*.51)
                d.box((x,-4.917,-8.01),(.218,9.415,.462),D)
                d.box((x,-4.923,-7.729),(.072,8.391,.099),GOLD if i%3==0 else CAST)
            for i in range(5):
                d.box((s*(13.3+i*1.068),-1.04,-18.62),(.323,18.049,1.255),K)
        for k in range(2):
            for a in SIDE:
                d.box((a*17.92,4.6-k*3.837,-6.154),(20,.372,.44),D)
                d.box((a*17.92,4.53-k*3.837,-5.885),(20,.116,.126),GOLD)
        for s in SIDE:
            d.box((0,10.673+s*.193,-4.68),(64,.173,.461),K)
            d.box((0,10.673+s*.193,-4.429),(64,.065,.076),GOLD)
        d.box((0,10.571,-3.176),(22.159,2.378,.753),(K,CAST,K))
        type3(d,'FP8 非稀疏理论峰值',(0,10.572,-2.772),19.82,1.432,W,size=422,cond=1.145)
        for s in SIDE:
            for j in range(3):
                d.box((s*(10.27-.447*j),10.561,-2.748),(.217,1.513,.161),R if s<0 else COBALT,(0,0,-.201))
        # The lower belt is recessed so the miniature cards can travel over it.
        d.box((0,-8.727,-2.394),(52.7,6.646,1.381),(K,CAST,D))
        for s in SIDE:
            d.box((s*14.431,-7.871,-.873),(15.472,3.654,1.443),K)
            for j in range(24):
                x=s*(7.331+j*.608)
                d.cyl((x,-7.816,-.11),.258,3.255,(K,D,CAST),12)
            for j in SIDE:
                d.box((s*14.233,-7.822+j*1.717,.187),(14.187,.147,.139),GOLD)
                for k in range(15):
                    d.box((s*(7.557+k*.944),-7.82+j*1.943,.098),(.618,.206,.164),CAST)
        d.box((0,-10.922,-.37),(52.7,.194,.477),GOLD)

def aisle(d,t):
    if t>1.78:return
    q=sm(.352,1.763,t)
    with d.group((0,35.48*sm(.32,1.048,t),-19.27)):
        with d.model('cal:entrance') as new:
            if new:
                d.box(O,(56,34,.41),D)
                for r in range(3):
                    d.box((0,0,.454*r+.35),(3.68+r*.994,8+r,.168),[K,CAST,K][r])
                for s in SIDE:
                    for k in range(7):
                        d.box((s*(1.226+k*.477),0,1.511),(.141,7.084,.331),GOLD if k%3==2 else CAST)
                    d.box((s*.803,0,1.47),(.182,7.813,.41),GOLD)
                d.box((0,0,1.512),(.228,7.911,.402),W)
    for s in SIDE:
        with d.group((0,s*(4.83+q*17.54),-9.828)):
            with d.model(('cal:channel',s)) as new:
                if new:
                    d.box((0,0,0),(32,1.44,31),D)
                    for j in range(-7,8):
                        d.box((j*.545,-s*.812,0),(.213,.19,30),GOLD if not j%3 else CAST)
                    for j in range(13):
                        d.box((0,-s*.944,j*2.151-13.131),(9.31,.246,.624),K)
                        d.box((0,-s*1.107,j*2.151-13.131),(5.72,.104,.103),HONEY)
def machinery(d,t):
    backdrop(d);aisle(d,t)
    for s in SIDE:
        wheel(d,(s*19.71,5.291,-5.005),4.185,s*(.347*t+.61),K,GOLD,CAST)
        wheel(d,(s*20.531,-1.211,-5.039),2.251,-s*.637*t,CAST,GOLD,K)
        wheel(d,(s*7.094,4.749,-8.184),5.151,s*(.149*t-.931),CAST,K,D,36)
        for i in range(9):
            x=s*(5.63+18.713*sm(.136,1.39,t))
            with d.group((x,1.931,3.89-2.67*i),(0,-s*pi/2,0),3.85):
                cabinet(d,s,1,i<4)

def guide(d):
    with d.model('cal:common') as new:
        if not new:return
        d.box((0,1.856,-.576),(9.983,13.614,.849),(K,CAST,K))
        d.box((0,1.787,-.138),(2.413,12.919,.117),PAPER)
        for s in SIDE:
            a,c,h,g=paint(s)
            d.box((s*3.022,1.76,-.09),(3.055,12.466,.271),D)
            d.box((s*3.006,1.76,.072),(2.718,12.216,.081),K)
            d.box((s*4.821,1.729,.162),(.193,12.745,.288),(K,CAST,GRAY))
            for y in [LO-.281,HI+.294]:
                d.box((s*3.064,y,.283),(3.483,.277,.581),CAST)
                for u in SIDE:screw(d,s*3.064+u*1.378,y,.616,.084)
            for i in range(46):
                y=LO+SPAN*i/45
                w=.247 if i%5==0 else .115
                d.box((s*(1.213-.5*w),y,-.049),(w,.062,.072),K)
                if i%5==0:d.box((s*3.088,y,.179),(3.082,.058,.089),CAST)
            for j in range(25):
                d.box((s*4.81,LO+.5*j,.329),(.328,.143,.167),(K,D,GOLD))
        for j in range(10):
            type3(d,str(j*500),(0,LO+SPAN*j/9,-.05),1.716,.716,K,face='bar',size=214,cond=1.058)
def stem(d,s,values):
    a,c,h,g=paint(s)
    x=s*3.021
    y=LO
    for index,delta in enumerate(values):
        length=SPAN*delta
        if length>.001:
            d.box((x,y+length*.5,.387),(2.817,length,.361),(K,a,c))
            d.box((x-.949,y+length*.5,.604),(.126,length,.112),h)
            d.box((x+1.237,y+length*.5,.613),(.246,length,.111),a)
            if length>.134:
                d.box((x,y+.06,.628),(2.815,.12,.147),K)
                for j in range(1,int(length/.277)):
                    d.box((x+.737,y+.239+j*.277,.597),(.521,.041,.057),h)
            if length>.949 and s<0:
                type3(d,str(index+1),(x,y+length/2,.627),1.383,min(1.13,length*.66),W,face='bar',cond=1.181)
            y+=length
    d.box((x,y-.068,.723),(2.862,.136,.231),g)
    d.tri((s*1.351,y,.933),(s*1.607,y-.202,.933),(s*1.607,y+.202,.933),g)

def tiny(d,s,t,gauge):
    """A carrier is counted once it locks. Only the needed portion of the last slot is live."""
    a,c,h,g=paint(s)
    for j in range(N if s<0 else 1):
        q=sm(JETS[j]-.538,JETS[j]-.026,t)
        if q==0:continue
        part=gauge[j] if s<0 else sm(JETS[0],JETS[0]+.612,t)
        x=(-18.449+2.373*j if s<0 else 13.22)
        z=.363
        with d.group((x,-7.927-(1-q)*6.74,z+1.217*(1-q)),(-1.024*(1-q),0,.046*(1-q))):
            d.box((0,0,-.074),(2.335,2.785,.223),K)
            with d.group((0,.162,.019),BOLT,2.218):chip(d,s,1)
            d.box((0,-1.108,.209),(2.096,.268,.37),CAST)
            if part>0:
                l=2.096*part
                d.box((-1.048+l*.5,-1.108,.462),(l,.268,.174),g if j!=4 else CNSTAR)
            if s<0 and j==N-1:
                d.box((2.096*(LAST-.5),-1.108,.579),(.068,.386,.089),W)
    if s>0:
        for k in SIDE:
            for j in range(4):
                x=13.22+k*(1.963+j*.812)
                d.beam((x,-6.961,.534),(x-.47*k,-7.798,.534),.273,COBALT)
                d.beam((x,-8.635,.534),(x-.47*k,-7.798,.534),.273,COBALT)
def countlock(d,t):
    # The inverse of the displayed 0.216 is the display ratio. The lift runs on 973 / 4500.
    with d.group((0,-7.864,1.18)):
        d.box((0,0,-.587),(14.683,5.634,1.067),(K,CAST,K))
        for s in SIDE:
            d.box((0,s*2.606,-.037),(14.242,.047,.057),GOLD)
            for j in SIDE:screw(d,s*7.02,j*2.231,.008,.125)
        r=sm(5.094,5.506,t)
        if r<1.:
            with d.group((0,.619,.152+1.055*sin(r*pi)),(r*pi,0,0)):
                if r<=.5:
                    d.box((0,0,-.063),(13.344,3.01,.119),K)
                    text=('1' if t<2.15 else format(PART*sm(2.115,2.727,t),'.3f')) if t>2.115 else ''
                    if t>=2.115:type3(d,text+'   :   1',(0,0,.047),12.69,2.313,W,face='bar',size=581,cond=1.227)
        if r>.5:
            with d.group((0,.519,.152+1.064*sin(r*pi)),((r-1)*pi,0,0)):
                d.box((0,0,-.063),(13.414,3.172,.123),K)
                type3(d,LABEL,(-2.244,0,.041),7.192,2.87,W,face='bar',size=712,cond=1.246)
                for y in (-.532,.532):d.box((2.237,y,.059),(.375,.424,.084),GOLD)
                type3(d,'1',(4.336,0,.041),1.82,2.87,W,face='bar',size=701,cond=1.252)
        if r<.5:type3(d,'单卡 FP8 理论峰值',(0,-1.61,.13),11.077,.838,HONEY,size=246)
        else:type3(d,'FP8 理论峰值等效',(0,-1.621,.13),11.088,.879,HONEY,size=246)
def total(d,t,age=None):
    if age is None:age=t
    d.sky(PAPER);d.sun((-.536,.701,.766))
    machinery(d,age)
    f,c=load(t)
    for s in SIDE:deploy(d,s,t,age)
    q=sm(.782,1.979,t)
    with d.group((0,19.22*(1-q),-6*(1-q)),((1-q)*.616,0,0)):
        guide(d);stem(d,-1,[v*PART for v in f]);stem(d,1,[sm(2.115,2.727,t)])
    for s in SIDE:tiny(d,s,t,f)
    with d.group((0,-8*(1-q),.126*(1-q))):countlock(d,t)
ROSTRUM=[
 (0,-1.49,-.302,-8.311,-.349,.451,-17.641,42.71,-.079),
 (.361,-1.733,-.525,1.733,.947,1.021,-9.48,46.89,-.062),
 (.875,.879,-2.447,14.267,3.519,1.176,-5.688,42.084,.0351),
 (1.338,2.711,-2.115,24.829,1.93,1.512,-2.084,38.109,.0467),
 (1.958,0,0,37.385,0,0,0,36.617,0),
 (5.741,0,0,36.988,0,0,0,36.617,0)]
def scene(d,t):
    total(d,t)
    v=track(t,ROSTRUM)
    d.camera(v[:3],v[3:6],v[6],v[7])
    if t<.164:d.overlay(K,1.-sm(.01,.164,t))
def recall(d,u):
    total(d,7.+u)
    z=mix(37.26,36.842,sm(0,1,u))
    d.camera((0,0,z),O,36.617)

def turning(d,s,t,age):
    from steel import ingot
    u=sm(2.468+.028*s,3.136+.028*s,t)
    with d.group((s*12.83,1.737-2.371*u,-2.37),(pi*u,0,0)):
        with d.group((-s*12.83,-1.737,2.37)):
            package_global(d,s,age)
        if u>.075:
            with d.group((0,0,-2.464),(-pi,0,0)):
                d.box(O,(13.124,11.758,.214),K)
                for j in range(4):
                    with d.group((0,3.987-2.651*j,.181),(1.384,0,0),(4.799,2.183,2.141)):
                        ingot(d)
                        d.box((0,.684,.351),(2.124,.032,.089),FIRE)
                        d.box((0,.684,-.239),(2.124,.03,.081),MELT)
                for a in SIDE:
                    d.box((6.273*a,0,.724),(.371,11.644,1.293),D)
                    d.box((6.271*a,0,1.39),(.131,11.596,.069),GOLD)
def package_global(d,s,t):
    with d.group((s*12.83,1.737,0)):
        package(d,s)
        num=str(CN if s<0 else US)
        for j,char in enumerate(num):
            k=j+(4-len(num))*.5
            flap(d,(-4.447+k*1.465,-2.758,.123),1.459,2.897,char,char,1,K,W,'bar',.779,497)
def billets(d,t):
    # With the same carrier and pitch, the reverse side of a die is a red-hot ingot.
    from steel import ingot
    u=sm(2.354,3.284,t)
    for s in SIDE:
        for j in range(5 if s<0 else 1):
            turn=sm(2.343+j*.043,2.93+j*.043,t)
            x=-18.449+2.373*j if s<0 else 13.22
            x=mix(x,(j-2)*3.764 if s<0 else 11.635,u)
            with d.group((x,-7.74+.988*u,.316-3.834*u),(pi*turn,0,0)):
                d.box((0,0,-.074),(2.344+1.335*turn,2.772,.293),K)
                with d.group((0,0,.089),BOLT,2.218):chip(d,s,1)
                with d.group((0,0,-.263),(-pi/2-.317,0,0),(1.411,1.662,1.997)):
                    ingot(d);d.box((0,.704,.351),(1.984,.044,.094),MELT)
        for sign in SIDE:
            y=sign*1.78-7.836+u*.933
            d.box((s*11.496,y,.209-u*4.161),(22, .189,.266),D)
            d.box((s*11.496,y,.367-u*4.161),(22,.071,.096),GOLD)
    for j in range(-11,12):
        x=j*1.823
        d.cyl((x,-7.809+u*.949,-.274-u*4.084),.424,3.524,(K,D,CAST),12)

