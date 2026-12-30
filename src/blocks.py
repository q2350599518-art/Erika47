"""One die, one pitch, one unit. Both scale comparisons use the same ground lens."""
from letterpress import *
def chip(d,side,detail=1):
    """Unit in [−.48,.48] in X and Z. Bodies pivot at the centre of the underside."""
    clr,dark,lit=(R,WINE,FIRE) if side<0 else (B,NAVY,COBALT)
    edge=(HONEY if side<0 else ICE)
    with d.model(('IC2',side,detail)) as new:
        if not new:return
        d.box((0,.093,0),(.944,.179,.944),(K,K,dark))
        d.box((0,.190,0),(.942,.04,.942),(K,GRAY,edge))
        d.box((0,.235,0),(.926,.062,.926),(K,dark,clr))
        d.box((0,.297,0),(.687,.06,.657),(K,dark,K))
        d.box((-.021,.353,0),(.505,.078,.495),(K,dark,lit))
        d.box((-.049,.393,-.043),(.39,.008,.36),clr)
        for s in [-1,1]:
            d.box((0,.315,s*.386),(.817,.102,.065),(K,dark,lit))
            for j in range(-1,2):
                d.box((s*.351,.364,j*.202),(.116,.115,.159),(K,CAST,GOLD if j==0 else edge))
        d.tri((-.22,.41,-.212),(.08,.41,-.212),(-.22,.41,.082),edge)
        if detail<1:return
        for j in range(7):
            for s in [-1,1]:
                d.box((s*.46,.113,(j-3)*.123),(.031,.111,.067),K)
                d.box(((j-3)*.123,.13,s*.477),(.075,.084,.025),GRAY if j%2 else GOLD)
                d.box(((j-3)*.123,.334,s*.38),(.021,.086,.092),dark)
        for i in (-1,1):
            for j in (-1,1):
                d.cyl((.417*i,.29,.413*j),.03,.062,edge,8)
                d.cyl((.417*i,.329,.413*j),.012,.026,K,6)
        if detail<2:return
        for i in range(8):
            d.box((.194,.401,(i-3.5)*.055),(.026,.01,.038),edge)
            d.box(((i-3.5)*.052,.401,.19),(.037,.012,.018),K)
            for j in range(3):
                d.box((-.103+(j-1)*.082,.399,(i-3.5)*.047),(.071,.005,.033),dark if (i+j)%3 else lit)
        for s in [-1,1]:
            for j in range(3):
                for i in range(5):
                    d.box((s*.355,.326+i*.018,(j-1)*.202),(.13,.008,.165),CAST if i<3 else K)
                d.box((s*.351,.428,(j-1)*.202),(.083,.012,.103),dark)
            for j in range(19):
                d.box((.045*(j-9),.242,.469*s),(.025,.053,.031),GOLD)
def cabinet(d,side=1,level=1,detail=True):
    """19 inch rack with switchgear, a horizontal bus and interchangeable server drawers."""
    c,b,e,g=(R,WINE,FIRE,HONEY) if side<0 else (B,NAVY,COBALT,ICE)
    with d.model(('cab2',side,level,detail)) as new:
        if not new:return
        d.box(O,(1.19,4.47,1.36),(K,K,b))
        d.box((0,0,.676),(1.14,4.31,.09),D)
        for s in (-1,1):
            d.box((s*.56,0,.72),(.072,4.49,.155),(K,CAST,GRAY))
            d.box((s*.518,0,.76),(.025,4.34,.085),e)
            d.box((0,2.161*s,-.08),(1.26,.154,1.56),(K,b,c))
        if not detail:
            for i in range(6):
                d.box((0,(i-2.5)*.675,.741),(.985,.53,.08),K)
                d.box((0,(i-2.5)*.675+.15,.79),(.89,.043,.033),e if level else CAST)
            return
        for i in range(16):
            y=(i-7.5)*.24;power=bool(level and i%6!=4)
            d.box((0,y,.759),(.99,.204,.13),(K,D,CAST))
            d.box((0,y,.837),(.96,.173,.041),K)
            d.box((-.011,y+.063,.857),(.915,.016,.014),GRAY if power else CAST)
            d.box((-.385,y,.865),(.119,.074,.023),e if power else b)
            d.box((-.237,y,.865),(.038,.074,.023),g if power else CAST)
            for j in range(5):d.box((-.094+j*.106,y,.866),(.068,.063,.018),b if power else D)
            d.cyl((.419,y,.869),.022,.021,GOLD if power else CAST,8,(pi/2,0,0))
        for i in range(5):d.box((0,2.245,-.5+.25*i),(.84,.09,.132),K)
def weight_camera(d,t,anchor,lift,dist,alpha,roll=-.106,yaw=.072,fov=34):
    """The steel ingots and equivalent compute use the very same pitch, angle and lens at full reveal."""
    forward=ry(yaw)@np.array((0.,sin(alpha),cos(alpha)))
    target=np.asarray(anchor)+np.array((0,lift,0))
    eye=target+dist*forward
    basis=platecam(d,eye,target,fov,roll,.02 if dist<6 else .08)
    return eye,basis
def floorword(d,str_,x,z,w,h,c,**kwargs):
    return type3(d,str_,(x,.018,z),w,h,c,(-pi/2,0,0),**kwargs)
def die_shadow(d,x,y,z,w,h):
    d.quad((x-w/2,y,z+h/2),(x+w/2,y,z+h/2),(x+w/2+.42,y,z+h/2+.31),(x-w/2+.42,y,z+h/2+.31),TINT)
    d.quad((x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x+w/2+.42,y,z+h/2+.31),(x+w/2+.42,y,z-h/2+.31),TINT)

