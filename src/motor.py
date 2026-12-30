"""The register. Units shared with the compute board; origin on the plane of the type.
All screen rows rise or sink as physical cassettes on the same pair of rails.
The rotating half-leaves contain separate recto and verso prints, never mirrored text.
"""
from letterpress import *
from flight import track
from flip import ratchet,flap
from bisect import bisect_right

HISTORY=arena['snapshots']
FINAL=dataset('aa')
PITCH=1.055
TOP=11.52
WIDTH=17.
HEAD=2.79
RANK=(-7.54,1.53)
NAME=(-.607,12.286)
SCORE=(6.932,2.742)
INK={'US':B,'CN':R,'FR':CAST,'CA':CAST,'OTHER':CAST}
LOW={B:NAVY,R:A,CAST:D,K:K,D:K}
BARREL=(0,0,pi/2)
BOLT=(pi/2,0,0)
BLANK={'rank':0,'model':'','brand':'','score':'','country':''}

def final_cam():
    return (-5.48,-5.275,66.48),(-5.48,-5.275,0),34.8,0.

def card_xyz(rank):
    return (0,TOP-(rank-1)*PITCH,0)

def face(d,k,x,w,h,ink,up):
    d.decal(k,(x,up*h*.25,.009),w,h*.5,ink,uv=(0,0,1,.5) if up==1 else (0,.5,1,1))

def imprint(d,slot,word,mark,fill,up):
    x,w=slot
    with d.model(('M type',slot,word,mark,fill,up)) as make:
        if not make:return
        d.box((x,up*.2492,-.042),(w,.490,.079),(K,LOW[fill],fill))
        d.decal('',(x,up*.247,.001),w-.009,.482,fill)
        # Narrow baked relief above the shaft, cleared at the hinge.
        if up==1:d.box((x,.492,.002),(w,.011,.005),LOW[fill])
        elif up==-1:d.box((x,-.488,.001),(w,.021,.004),LOW[fill])
        if slot==NAME and mark:
            tex=d.image('logos/'+mark)
            aspect=tex.width/tex.height
            face(d,'logos/'+mark,-6.125,min(1.027,.782*aspect),min(.782,1.027/aspect),W,up)
            # No evaluation badges, only the actual version and the mark.
            k,l,h=facebox(word,10.794,.694,'900',154,.895)
            face(d,k,-5.44+l/2,l,h,W,up)
        elif slot==RANK and word:
            k,l,h=facebox(word,1.16,.758,'bar',203)
            face(d,k,x+.008,l,h,HONEY if word=='01' else W,up)
        elif slot==SCORE and word:
            k,l,h=facebox(word,2.25,.693,'bar',203)
            face(d,k,7.993-l/2,l,h,W,up)

def readout(row,slot):
    if slot==NAME:return row['model'],row['brand'],INK.get(row['country'],D)
    if slot==RANK:return (f"{row['rank']:02d}" if row['rank'] else ''),'',K
    n=row.get('score')
    return ('—' if n is None else f'{n:.1f}' if isinstance(n,float) else str(n)),'',INK.get(row['country'],D)

def stationary(d,slot,state):
    with d.model(('M pair',slot,state)) as make:
        if make:
            for side in (1,-1):imprint(d,slot,*state,side)

def blades(d,slot,old,new,phase):
    if old==new or phase>=.99999:return stationary(d,slot,new)
    if phase<=.00001:return stationary(d,slot,old)
    x,w=slot
    imprint(d,slot,*new,1)
    imprint(d,slot,*old,-1)
    # As the leaf clears the shaft the upper face is already locked.
    # Its shadow recedes over the preceding lower half. No texture fades.
    theta=pi*(.63*sm(0,1,phase)+.37*phase*phase)
    back=theta>=pi/2
    length=.458*sin(theta)
    if length>.009:
        d.box((x,-length*.5,.011),(w-.012,length,.003),LOW[old[-1]])
    with d.group((0,0,.105),(theta-(pi if back else 0.),0,0)):
        imprint(d,slot,*(new if back else old),-1 if back else 1)
        d.box((x,-.487 if back else .487,-.05),(w,.028,.075),(K,D,CAST))

def carriage(d):
    with d.model('M slider') as make:
        if not make:return
        d.box((0,0,-.189),(16.974,1.016,.195),(K,CAST,D))
        d.box((0,0,-.105),(16.972,.993,.02),K)
        for side in (-1,1):
            d.box((8.396*side,0,-.093),(.196,.935,.222),(K,D,CAST))
            d.box((8.469*side,0,.019),(.042,.936,.028),GOLD)
            ratchet(d,8.331*side,0,.014,.91,side)
        for x in [-6.765,5.548]:
            d.box((x,0,-.003),(.033,.985,.03),D)
            d.cyl((x,0,.056),.04,.142,GOLD,10,BARREL)
            d.cyl((x,0,.058),.043,.049,K,10,BARREL)
        # Hairline at the hinge leaves the counterforms of 3, 8 and 9 intact.
        d.box((0,.002,.015),(16.615,.011,.006),K)

def cassette(d,old,new,phase=1.,rank_phase=1.,score_phase=1.):
    carriage(d)
    blades(d,NAME,readout(old,NAME),readout(new,NAME),phase)
    blades(d,SCORE,readout(old,SCORE),readout(new,SCORE),score_phase)
    a,b=readout(old,RANK),readout(new,RANK)
    if a!=b and 0<rank_phase<1:
        # No invented intermediate rank is ever printed on the rotating wheel.
        q=rank_phase*3
        seq=(a,('','',CAST),('','',D),b)
        i=min(2,int(q))
        blades(d,RANK,seq[i],seq[i+1],q-i)
    else:blades(d,RANK,a,b,rank_phase)

def cartridge(d,rank):
    """One of the locked 35 cassettes. X spans 17, Y spans 1.016, front Z .16."""
    r=FINAL['rows'][rank-1]
    cassette(d,r,r)

def wheel(d,pos,r,angle,finish=GOLD,light=HONEY,arm=D,teeth=28):
    """Bevelled rim, six pierced spokes, a bronze axle and keyed nut."""
    with d.group(pos,(0,0,angle),r):
        with d.model(('M wheel',finish,light,arm,teeth)) as make:
            if not make:return
            detail=(K,finish,light)
            for i in range(teeth):
                with d.group(rot=(0,0,tau*i/teeth)):
                    d.box((.97,0,0),(.092,3.2/teeth,.151),detail)
                    d.box((.874,0,0),(.135,5.75/teeth,.178),(K,arm,finish))
                    d.box((.85,0,.089),(.023,5.56/teeth,.014),arm)
            for i in range(6):
                with d.group(rot=(0,0,tau*i/6)):
                    d.box((.537,0,-.008),(.603,.145,.111),(K,arm,finish))
                    d.box((.525,0,.049),(.453,.068,.04),arm)
                    d.cyl((.719,0,.064),.023,.03,light,8,BOLT)
            d.cyl(O,.309,.205,(K,arm,finish),36,BOLT)
            d.cyl((0,0,.123),.24,.064,arm,24,BOLT)
            d.cyl((0,0,.184),.179,.123,detail,8,BOLT)
            d.cyl((0,0,.254),.086,.03,K,18,BOLT)
            d.box((.08,0,.269),(.054,.049,.032),K)

def roller(d,pos,angle,r=.715):
    with d.group(pos,(0,0,angle),r):
        with d.model('M clutch') as make:
            if not make:return
            d.cyl(O,.94,.224,(K,CAST,K),24,BOLT)
            for i in range(18):
                with d.group(rot=(0,0,i*pi/9)):
                    d.box((.94,0,0),(.163,.16,.22),(K,CAST,D))
                    if not i%3:d.cyl((.671,0,.12),.117,.018,GOLD,10,BOLT)
            d.cyl((0,0,.128),.383,.091,GOLD,22,BOLT)
            d.cyl((0,0,.176),.236,.113,D,6,BOLT)
            d.cyl((0,0,.25),.12,.034,HONEY,10,BOLT)

def corner(d,x,y,s):
    with d.group((x,y,-.278),scale=(s,1,1)):
        with d.model('M corners') as make:
            if not make:return
            d.box((0,0,0),(.697,.422,.927),(K,D,CAST))
            d.box((.081,0,.484),(.449,.33,.056),K)
            d.cyl((.11,0,.538),.107,.07,HONEY,8,BOLT)
            d.cyl((.11,0,.594),.064,.051,CAST,6,BOLT)
            for j in range(4):
                d.box((-.52-j*.207,0,.457),(.089,.155,.039),W,(0,0,-.29))

def scenery(d,clock,sweep,final):
    """Counterweight room. The title is printed on the paper wall far behind the rack."""
    if sweep>=1:return
    distance=65*ease(0,1,sweep)
    with d.group((-distance,0,-6.46)):
        with d.model('M stock') as make:
            if make:
                diag(d,(-68,10,0),(56,31,0),(0,42,0),PAPER)
                diag(d,(-62,-28,.01),(70,.7,.01),(0,-20,0),TINT)
                diag(d,(-68,-31,.02),(48,-3.9,.02),(0,-2.05,0),K)
                for i in (-1,1):
                    diag(d,(-68,-31+(i*1.41-1),.04),(48,-3.9+(i*1.41-1),.04),(0,-.19,0),GOLD)
                for j in range(4):
                    diag(d,(-48,11.06+.25*j,.01),(46,29.37+.25*j,.01),(0,.081,0),TINT)
        if final>.001:
            with d.group((-25.91-32.*(1-final),-4.82,.092),(0,0,.094),(1.265,1.265,1)):
                with d.model('M roundel') as make:
                    if make:
                        # Registered overprint. The two short rails pick up the lower diagonal.
                        panel(d,0,10.81,0,12.31,.122,K)
                        panel(d,0,10.49,0,12.31,.071,K)
                        headline(d,'TOP',(-6.13,8.23,.062),8.,3.46,K,face='bar',align=1,cond=1.23)
                        for j in range(5):
                            d.box((2.768+j*.722,8.26,.029),(.351,3.32,.039),GOLD,(0,0,-.178))
                        headline(d,'35',(.148,.24,.027),12.32,11.79,HONEY,face='bar',cond=1.05)
                        headline(d,'35',(-.123,.451,.05),12.32,11.79,K,face='bar',cond=1.05)
                        panel(d,0,-6.939,.024,12.31,2.131,K)
                        type3(d,'Artificial Analysis',(0,-6.94,.064),11.472,1.45,W,cond=.965)
                        type3(d,FINAL['date'],(-6.10,-9.442,.048),10.7,1.93,K,face='bar',align=1,cond=1.075)
                        panel(d,0,-11.10,.01,12.31,.166,K)
    with d.group((distance,0,-5.44)):
        with d.model('M counterweight') as make:
            if make:
                diag(d,(7.28,15.14,0),(7.28,-13.62,0),(34,-30,0),TINT)
                diag(d,(-8.77,14.65,.015),(8.86,14.65,.015),(24,-24,0),TINT)
                for x,w in ((13.06,.18),(13.5,.18),(20.7,1.04),(23,.425)):
                    d.box((x,0,.061),(w,74,.12),CAST if x>20 else K)
                for y in range(-18,17,9):
                    d.beam((8.89,y-1,.008),(20.96,y+9,.008),.232,CAST)
                for j in range(16):
                    d.box((20.7,-18+j*2.58,.172),(.82,1.754,.121),GOLD)
        wheel(d,(17.08,4.88,1.03),8.014,-.162*clock+.165,D,CAST,K,40)
        wheel(d,(12.32,-4.87,1.),3.19,.405*clock+.192,GOLD,HONEY,K,16)
        roller(d,(18.05,-9.08,1.4),-.316*clock,4.16)
        d.beam((17.08,4.88,2.53),(21.233,-18.,2.53),.96,K)
        d.cyl((17.08,4.88,2.947),.84,.94,(K,CAST,GOLD),8,BOLT)
        d.cyl((17.08,4.88,3.464),.42,.194,D,6,BOLT)
    # Chains on the left, outside the board, in front of the typographic wall.
    with d.group((-distance,0,-1.96)):
        with d.model('M left chain') as make:
            if make:
                for x in (-10.78,-11.15,-11.416):
                    d.box((x,0,.011),(.124,52,.188),D)
                d.box((-10.87,14.638,-.114),(3.61,.526,.49),(K,CAST,D))
                for y in (-14.28,14.25):
                    d.box((-10.62,y,-.28),(2.214,1.38,.569),(K,CAST,D))
        roller(d,(-10.94,13.71,.334),-.884*clock,1.505)
        roller(d,(-10.94,-13.548,.334),-.884*clock,1.505)

def housing(d,top,count,clock,sweep=0.,width=WIDTH,upper=HEAD,lower=.724):
    if sweep>=1:return
    hi=top+upper
    lo=top-(count-1)*PITCH-lower
    mid,h=(hi+lo)/2,hi-lo
    for s in (-1,1):
        with d.group((s*ease(0,1,sweep)*26.,0,-sweep*7.)):
            edge=s*(width*.5+.214)
            d.box((s*(width*.25+.052),mid,-1.137),(width*.5+.12,h+.283,.455),K)
            d.box((edge,mid,-.421),(.36,h+.225,1.091),(K,D,K))
            d.box((edge-s*.094,mid,.137),(.077,h+.012,.06),GOLD)
            d.box((edge+s*.294,mid,-.692),(.19,h+.148,.679),(K,CAST,D))
            d.box((edge+s*.404,mid,-.475),(.061,h+.104,.103),HONEY)
            # Runners live behind the cassette fronts.
            for x in (.299,1.784,2.988):
                d.box((edge-s*x,mid,-.66),(.188,h,.329),CAST)
                d.box((edge-s*x,mid,-.482),(.038,h,.05),GOLD)
            for y,v in [(hi,1),(lo,-1)]:
                x=(width*.25+.15)*s
                d.box((x,y,-.341),(width*.5+.347,.318,1.042),(K,D,K))
                d.box((x,y+v*.229,-.502),(width*.5+.844,.099,.899),D)
                d.box((x,y+v*.035,.194),(width*.5+.331,.051,.043),GOLD)
                corner(d,edge,y,s)
                if h>6.6:roller(d,(edge+s*.555,y-v*.757,-.645),s*v*clock,.632)
            if h>7.9:
                roller(d,(edge+s*.513,lo+1.922,-.629),s*clock*1.15,.565)
                roller(d,(edge+s*.515,hi-1.926,-.629),-s*clock*1.15,.565)


def titles(page):
    if page is FINAL:
        return (page['label'],page['subtitle'])
    return page['label'],page['source_tag']

def datewheel(d,a,b,u):
    for i,(old,new) in enumerate(zip(a,b)):
        x=3.417+i*.526
        if i in (4,7):
            d.cyl((x,-.274,.058),.071,.106,HONEY,12,BOLT)
        else:
            # Distinct delay for every drum. One blank revolution for unchanged digits.
            q=sm(.037*i,.625+.037*i,u)
            if .001<q<.999:
                flap(d,(x,0,.012),.494,.987,old,new,q,D,HONEY,sz=171)
            else:
                with d.group((x,0,.012)):
                    key=old if q<.5 else new
                    with d.model(('M date',key)) as make:
                        if make:flap(d,O,.494,.987,key,key,1.,D,HONEY,sz=171)

def heading_leaf(d,text,j,up):
    with d.model(('M heading cut',j,text,up)) as make:
        if not make:return
        h,w=(.547,11.041) if not j else (.339,16.449)
        d.box((0,up*h*.5,-.041),(w,h-.006,.083),(K,D,K))
        type3(d,text,(-5.50 if not j else -8.206,0,.021),10.885 if not j else 16.401,
              .811 if not j else .493,W if not j else HONEY,face='900',size=145,align=1,
              uv=(0,0,1,.5) if up>0 else (0,.5,1,1))

def header(d,top,old,new,u,sweep=0.):
    if sweep>=1:return
    with d.group((0,top+1.561+ease(0,1,sweep)*9,-7.*sweep),(pi*.5*sweep,0,0)):
        d.box((0,0,-.227),(16.985,2.103,.343),(K,D,K))
        d.box((0,-.929,.015),(16.647,.041,.035),GOLD)
        a,b=titles(old),titles(new)
        for j in range(2):
            q=sm(.18*j,.78+.167*j,u)
            with d.group(( -2.707 if not j else .012, .385 if not j else -.511, .035)):
                if .001<q<.999 and a[j]!=b[j]:
                    heading_leaf(d,b[j],j,1)
                    heading_leaf(d,a[j],j,-1)
                    with d.group((0,0,.124),(pi*(q-(q>.5)),0,0)):
                        heading_leaf(d,b[j] if q>.5 else a[j],j,-1 if q>.5 else 1)
                else:
                    value=a[j] if q<.5 else b[j]
                    with d.model(('M heading',j,value)) as make:
                        if make:
                            type3(d,value,(-5.50 if not j else -8.206,0,.021),10.885 if not j else 16.401,.811 if not j else .493,W if not j else HONEY,face='900',size=145,align=1)
        with d.group((0,.395,.009)):
            datewheel(d,old['date'],new['date'],u)

STOP=33.1

def rack_edges(d,turn=0.):
    """Mechanical surround only, no sky or camera changes. Splits clear for the passage."""
    if turn>=1:return
    clock=STOP+turn*5.12
    scenery(d,clock,turn,1.)
    housing(d,TOP,35,clock,turn)
    header(d,TOP,FINAL,FINAL,1.,turn)

def locked(d,t=22.9,turn=0.,camera=True):
    if camera:
        d.sky(W)
        d.camera(*final_cam())
    rack_edges(d,turn)
    for rank in range(1,36):
        x,y,z=card_xyz(rank)
        s=1 if rank%2 else -1
        u=ease((rank-1)*.011,.729+(rank-1)*.011,turn)
        with d.group((x+s*u*10.5,y,-1.52*u),(0,s*u*pi/2,0)):
            cartridge(d,rank)


# ------------------------ one label becomes four ---------------------------
BIRTH_CENTER=8.87
EARLY_TOP=TOP-2*PITCH

def changeover(d,t):
    """The shutters lift into the same lintel that later feeds the date drum."""
    a,b=arena['events']
    two=sm(1.059,1.518,t)
    deploy=ease(2.289,3.008,t)
    top=EARLY_TOP
    width=mix(12.80,WIDTH,deploy)
    upper=top+HEAD
    lower=top-3*PITCH-.724
    mid=(upper+lower)*.5
    # A pair of telescopic columns carry the machine, including the retracted state.
    lower-=2*PITCH*ease(3.771,4.429,t)+4.536*ease(3.75,4.523,t)
    for side in [-1,1]:
        x=side*(width*.5-.817)
        d.box((x,lower-7,-.895),(.559,14,1.079),(K,D,CAST))
        d.box((x+side*.208,lower-7,-.325),(.052,14,.081),GOLD)
        d.beam((x,lower-1.38,-.938),(x*1.719,lower-7.235,-1.29),.172,K)
        d.box((x,lower-.627,-.994),(.886,1.137,1.286),K)
        for j in range(3):
            d.box((x+side*(j*.232-1.054),lower-6.419,-1.469),(.117,13.482,.297),K)
    if t>=3.06:return
    turn=ease(2.29,2.845,t)
    z=.273-.895*sm(2.699,2.842,t)
    if turn<.999:
        with d.group((0,mid+1.627+1.422*turn,z),(-pi*.5*turn,0,0)):
            d.box((0,0,-.19),(12.734,2.936,.366),K)
            for side in [-1,1]:
                x=side*(5.077+.844*two)
                with d.group((x,0,.033),scale=1.-.61*two):
                    direction=side*(2.12*t-.75*sm(0,.45,t)+1.514*two+1.13*deploy)
                    # The exposed winding axle is also the very first camera target.
                    wheel(d,(0,0,.145),.972,direction,GOLD,HONEY,D,24)
                    wheel(d,(-side*.709,-.919,.156),.418,-direction*2.4-.1,CAST,GOLD,K,10)
                    d.box((0,-.537,.385),(.159,1.10,.125),K)
                    d.cyl((0,.003,.478),.131,.132,GOLD,8,BOLT)
                    d.box((0,.006,.558),(.172,.037,.029),K,(0,0,direction))
                    d.cyl((0,-1.026,.484),.092,.106,CAST,6,BOLT)
            for i in range(4):
                x=(i-1.5)*(1.682-.578*two)-3.18*two
                y=a['date'][i]
                width=(1.611-.557*two)
                high=2.467-.348*two
                if t<1.0:
                    q=.179+.043*i
                    flap(d,(x,0,.074),width,high,'',y,sm(q,q+.241,t),D,W,sz=444)
                else:
                    q=clamp((t-1.044-i*.041)/.463)*2
                    seq=(y,'',b['date'][i])
                    j=min(1,int(q))
                    flap(d,(x,0,.074),width,high,seq[j],seq[j+1],sm(0,1,q-j),D,W,sz=444)
            if two>.008:
                for i,digit in enumerate(b['date'][4:]):
                    u=sm(1.125+.043*i,1.482+.043*i,t)
                    if u<=0.:continue
                    with d.group((-.699+.979*i,0,mix(-.543,.061,u)),(0,(1-u)*1.551,0)):
                        if digit=='.':d.cyl((0,-.626,.067),.134,.098,HONEY,24,BOLT)
                        else:flap(d,O,.895,2.119,'',digit,sm(.145,.96,u),D,HONEY,sz=356)
    y=mid-1.489
    if t<2.308:
        with d.group((0,y,.287)):
            if t<1.:flap(d,O,12.633,3.111,'',a['text'],sm(.227,.557,t),B,W,'900',.847,629)
            else:flap(d,O,12.633,3.111,a['text'],b['text'],sm(1.233,1.702,t),B,W,'900',.847,629)
        return
    k,l,h=facebox(b['text'],12.633*.847,3.111*.746,'900',629)
    cols,rows=9,4
    w,g=12.633/cols,3.111/rows
    for j in range(rows):
        for i in range(cols):
            u=sm(2.308+j*.041+i*.021,2.707+j*.041+i*.021,t)
            if u>=.9999:continue
            x=(i-(cols-1)*.5)*w
            v=(.5*(rows-1)-j)*g
            with d.group((x*(1+.317*u),y+v+u*(.552-.137*j),.296-.915*u*u),(pi*.91*u,0,0)):
                d.box((0,0,-.054),(w-.016,g-.016,.105),(K,D,B))
                sx=max(-l*.5,x-w*.5)
                sy=max(-h*.5,v-g*.5)
                ex=min(l*.5,x+w*.5)
                ey=min(h*.5,v+g*.5)
                if ex>sx and ey>sy:
                    d.decal(k,((sx+ex)*.5-x,(sy+ey)*.5-v,.012),ex-sx,ey-sy,W,
                            uv=(sx/l+.5,.5-ey/h,ex/l+.5,.5-sy/h))


# -------- The gear train. Quantities below are in seconds, not frame numbers. --------
LOG=dataset('rank_motion')
PASSES=LOG['history']
KEYS=[q['start'] for q in PASSES]
DIVIDE=LOG['aa']

def takeup(u):
    """The spring absorbs the last millimetres of a throw."""
    return sm(.02,.857,u)

def travel(u):
    return sm(.018,.285,u)*(1-sm(.695,.998,u))

def runner(d,y,z,throw,lean,axis):
    # Height matched linear piston at each end. The locking fork is on the front face.
    for s in (-1,1):
        x=8.168*s
        tip=z-lean*x-.101
        if tip>-.418:
            d.rod((x,y,-.516),(x,y,tip),.069,GOLD,8)
            d.rod((x,y,-.692),(x,y,(tip-.426)*.55),.135,D,8)
        d.box((x,y,-.536),(.554,.319,.253),(K,CAST,GOLD))
        if throw>.065:
            with d.group((s*8.849,y,-.04),(0,0,s*axis)):
                with d.model('M sprocket') as make:
                    if make:
                        d.cyl(O,.218,.246,(K,D,CAST),16,BOLT)
                        d.cyl((0,0,.155),.153,.109,GOLD,12,BOLT)
                        d.cyl((0,0,.212),.102,.054,D,6,BOLT)
                        d.box((0,.123,.219),(.05,.181,.041),HONEY)

def transfer(d,i,page,earlier,top,count,cmd,t):
    """Independent drive for each changing register; exact model IDs are matched first."""
    begin=PASSES[i]['start']+cmd['delay']
    u=ramp(0.,PASSES[i]['seconds'],t-begin)
    j,k=cmd['src'],cmd['dst']
    src=earlier['rows'][j] if j is not None else BLANK
    dst=page['rows'][k] if k is not None else BLANK
    start=src.get('slot',j)
    end=dst.get('slot',k)
    mode=cmd['mode']
    p=travel(u)
    slide=takeup(u)
    yaw,tilt=0.,0.
    if u>=1.:
        if end is None:return
        with d.group((0,top-end*PITCH,0)):cassette(d,dst,dst)
        return
    if i==0 or (i==1 and mode=='on'):
        # The original machine first extrudes four trays, then telescopes to eight.
        if i==0 and u<.371:return
        q=sm(.364,.974,u)
        if i==0:
            z=-.604*(1-q)
            tilt=-1.441*(1-q)
            item=end
        else:
            step=clamp(count-end)
            if step<.045:return
            item=end+.19*(1-q)
            z=-.543*(1-q)
            tilt=-1.53*(1-min(step,q))
        state=sm(.312,.988,u)
        score=sm(.418,.986,u)
        rank=sm(.231,.983,u)
    elif mode=='off':
        # The reverse pocket runs behind the front rail, discharging below the last tray.
        item=mix(start,9.193+start*.278,sm(.215,.971,u))
        if item>count-.108:return
        z=-.51*sm(.0,.215,u)
        tilt=-1.375*sm(.19,.963,u)
        state=sm(.207,.759,u)
        rank=sm(.153,.627,u)
        score=sm(.122,.63,u)
    elif mode=='on':
        # No rank is assigned in the loading pocket under the eighth place.
        # The new name is readable before the destination number locks.
        item=mix(8.21+.226*end,end,sm(.019,.837,u))
        if item>count-.296:return
        open_=sm(max(.05,end/52.),.409+end/83.,u)
        z=cmd['plane']*p-.14*(1-open_)
        tilt=-1.289*(1-open_)
        yaw=.0081*p
        state=sm(.037,.332,u)
        rank=sm(.154,.953,u)
        score=sm(.377,.881,u)
    else:
        # A leading carriage advances in Z, crosses over the falling entries, then reseats.
        item=mix(start,end,sm(.135,.841,u))
        if mode=='hold':
            z=.044*p
        else:
            z=cmd['plane']*p
            yaw=(.008 if mode=='chase' else -.004)*p
            tilt=(-.079 if mode=='chase' else .041)*p
        rank=sm(.075,.946,u)
        state=sm(.115,.728,u)
        score=sm(.217,.834,u)
    y=top-PITCH*item
    if i>0:runner(d,y,z,p,yaw,item*2.7)
    with d.group((-.058*p if i>1 else 0.,y,z),(tilt,yaw,0)):
        cassette(d,src,dst,state,rank,score)

def board_header(d,top,i,u,t):
    if i:
        header(d,top,HISTORY[i-1],HISTORY[i],u)
    elif t>2.729:
        p=sm(2.729,3.059,t)
        with d.group((0,top+1.581,-.735*(1-p)),(1.468*(1-p),0,0)):
            header(d,-1.581,HISTORY[0],HISTORY[0],1.)

def dates(d,t,top,count):
    i=bisect_right(KEYS,t)-1
    if i<0:return
    cur,previous=HISTORY[i],HISTORY[max(0,i-1)]
    q=PASSES[i]
    board_header(d,top,i,ramp(q['start'],q['start']+q['seconds'],t),t)
    for cmd in q['commands']:
        transfer(d,i,cur,previous,top,count,cmd,t)

def archive(d,t,count):
    """Close Arena against an unprinted interleaf before installing AA.
    At no instant can the two different metrics occupy different slots together.
    """
    ts=t-DIVIDE
    old=HISTORY[-1]
    header(d,TOP,old,FINAL,ramp(.043,.585,ts))
    for i,r in enumerate(FINAL['rows'][:35]):
        x,y,z=card_xyz(i+1)
        if i<8:
            closing=ts<.364
            if closing:
                q=sm(.012*i,.248+.012*i,ts)
                prior,after=old['rows'][i],BLANK
            else:
                q=sm(.37+i*.029,.679+i*.029,ts)
                prior,after=BLANK,r
            # Two half-turns, separated by a bare, brass-edged shutter.
            with d.group((x,y,.142*travel(q))):
                cassette(d,prior,after,q,q,q)
                groove=sm(.175,.31,ts)*(1-sm(.389+i*.028,.47+i*.028,ts))
                if groove>.0001:
                    d.box((0,0,.147),(15.94*groove,.038,.071),GOLD)
                    for side in (-1,1):
                        d.box((side*7.9*groove,0,.168),(.134,.651,.037),GOLD)
        else:
            q=sm(i-.18,i+.993,count)
            if q<.0001:continue
            with d.group((0,y+.447*(1-q),-.555*(1-q)),(-1.478*(1-q),0,0)):
                cassette(d,BLANK,r,sm(.028,.927,q),sm(.013,.869,q),sm(.13,.952,q))

def drive(t):
    # Each change in the tables loads the pinion, then cam lift tapers to a standstill.
    angle=t*.699
    for q in PASSES:angle+=.7*sm(q['start'],q['start']+q['seconds'],t)
    angle+=5.35*sm(15.31,18.65,t)+1.511*sm(1.036,1.64,t)
    return angle+(STOP-angle)*sm(18.08,18.993,t)

def mechanism(d,t):
    if t>=21.38:
        locked(d,t,camera=False)
        return
    deploying=ease(2.289,3.008,t)
    extend=ease(3.771,4.429,t)
    row0=mix(EARLY_TOP,TOP,extend)
    count=4+4*extend+27*ease(DIVIDE,17.82,t)
    clock=drive(t)
    scenery(d,clock,0.,ease(15.538,17.89,t))
    housing(d,row0,count,clock,width=mix(12.80,WIDTH,deploying))
    if t<=4.58:changeover(d,t)
    if t<DIVIDE:
        with d.group(scale=(mix(12.8,WIDTH,deploying)/WIDTH,1.,1.)):
            dates(d,t,row0,count)
    else:archive(d,t,count)


# Lens marks in seconds. The board is never rebuilt in camera space.
# The fifth-second rise follows the Opus carriage, then the April and May reversals.
LENS=[
    (0.00,-6.181,10.084,1.781,-5.112,10.423,.51,35.4,-13.6),
    (0.12,-6.011,10.097,1.839,-5.043,10.48,.51,35.4,-12.6),
    (0.34,-4.173,9.843,4.812,-3.737,10.064,.364,36.1,-7.5),
    (0.71,-1.599,8.373,13.775,-.089,8.847,.00,34.73,-2.4),
    (1.05,-1.281,8.133,13.688,0.,8.837,.00,34.64,-2.1),
    (1.78,.482,7.877,13.266,0.,8.872,.00,34.78,-1.3),
    (2.29,1.716,7.951,13.367,0.,8.89,.00,34.79,-1.4),
    (2.77,1.41,8.09,15.60,.04,8.90,0,34.91,-1.30),
    (3.25,.72,8.31,17.14,.02,8.94,0,34.95,-1.14),
    (4.32,-1.54,8.48,18.57,-.06,9.05,0,35.22,-1.10),
    (5.35,-2.24,8.73,18.61,-.10,9.35,0,35.27,-1.14),
    (6.27,-2.20,9.09,18.64,-.10,9.57,0,35.27,-1.14),
    (7.62,-.12,8.65,18.84,-.02,9.17,0,35.31,-.92),
    (9.95,.00,8.61,18.84,.00,9.15,0,35.31,-.90),
    (12.06,.00,8.61,18.84,.00,9.15,0,35.31,-.90),
    (14.01,-.84,9.09,18.55,-.09,9.58,0,35.26,-.89),
    (15.85,-.65,10.85,17.79,-.06,10.24,0,34.74,-.68),
    (16.67,-.65,10.85,17.79,-.06,10.24,0,34.74,-.68),
    (17.25,-.65,8.02,17.79,-.06,7.41,0,34.74,-.68),
    (18.19,-.65,-1.12,17.79,-.06,-1.73,0,34.74,-.68),
    (18.58,-.65,-3.16,17.79,-.06,-3.77,0,34.74,-.68),
    (19.82,-.65,-16.66,17.79,-.06,-17.27,0,34.74,-.68),
    (20.248,-.65,-19.54,17.79,-.06,-20.15,0,34.74,-.68),
    (20.433,-.65,-19.54,17.79,-.06,-20.15,0,34.74,-.68),
    (20.738,-2.89,-13.949,32.308,-2.155,-14.001,0,34.779,-.916),
    (20.961,-4.873,-7.135,56.431,-4.796,-7.185,0,34.801,-.637),
    (21.38,-5.48,-5.275,66.48,-5.48,-5.275,0,34.8,0)
]

def scene(d,t):
    if t>=21.38:return locked(d,t)
    v=track(t,LENS)
    d.sky(W)
    d.camera(v[:3],v[3:6],v[6],radians(v[7]))
    mechanism(d,t)
    if t<.16:d.overlay(K,1-sm(.018,.16,t))

RECOVERY=[
    (.0,-5.556,-9.0525,2.883,-5.556,-9.0525,.0,34.8,-degrees(atan(376/1920))),
    (.21,-5.411,-9.141,3.286,-5.406,-9.123,.0,34.8,-10.85),
    (.41,-4.886,-9.586,6.719,-4.269,-9.631,.0,35.2,-7.58),
    (.705,-3.054,-10.246,15.795,-1.186,-10.255,.0,35.17,-3.135),
    (1.,-1.185,-10.237,17.219,-.184,-10.413,.0,34.8,-1.027)
]
def recall(d,u):
    """The pale dividing rule in the preceding shot becomes the seam at the first Chinese AA entry."""
    d.sky(W)
    c=list(track(u,RECOVERY))
    slot=next(i for i,r in enumerate(FINAL['rows']) if r['country']=='CN')
    seam=TOP-slot*PITCH+.5*PITCH
    delta=seam-RECOVERY[0][2]-.64*sm(.6,1,u)
    c[1]+=delta;c[4]+=delta
    d.camera(c[:3],c[3:6],c[6],radians(c[7]))
    locked(d,camera=False)
    if u<.445:
        spread=800*sm(.024,.445,u)
        d.poly([(-130,-180),(2050,-180),(2050,326.5417-spread),(-130,753.4583-spread)],K)
        d.poly([(-130,753.4583+spread),(2050,326.5417+spread),(2050,1200),(-130,1200)],K)
    if u<.451:
        width=26*(1-ease(.146,.451,u))
        p,q=d.project((-10,seam,.151)),d.project((10,seam,.151))
        d.line(p[:2],q[:2],width,W)




