"""The escapement, time index and split-flap model ledger. Lengths are common scene units."""
from letterpress import *
def ratchet(d,x,y,z,h,side=1):
    with d.group((x,y,z),scale=(side*h,h,h)):
        with d.model('brass latch') as init:
            if init:
                d.box((.075,0,-.148),(.22,.85,.29),(K,D,CAST))
                d.box((.124,0,.006),(.045,.74,.04),GRAY)
                d.cyl((0,0,.068),.072,.27,(CAST,GOLD,HONEY),10,(0,0,pi/2))
                for j in range(3):d.cyl((-.084+j*.083,0,.068),.079,.012,K,12,(0,0,pi/2))
                for j in (-1,1):
                    d.box((-.064,.113*j,.067),(.09,.134,.074),(K,D,GOLD))
                    d.cyl((.09,.283*j,.057),.047,.056,K,8,(pi/2,0,0))
                    d.cyl((.09,.283*j,.094),.028,.045,HONEY,6,(pi/2,0,0))
def leaf(d,y,w,h,pig,text,uv,c=W,gap=.008):
    d.box((0,y,-.034),(w-.018,h-.006,.065),(K,pig,pig))
    # Uniform print plates and a cut precisely through the text.
    d.decal('',(0,y,.001),w-.024,h-.008,pig)
    if text:
        k,l,b=text;u,v,U,V=uv
        d.decal(k,(0,b*(1-v-V)*.5,.008),l*(U-u),b*(V-v),c,uv=uv)
def flap(d,p,w,h,old,new,u,tone=K,ink=W,face='bar',mx=.81,sz=460):
    """The falling leaf carries the outgoing top and incoming bottom. The new face is never mirrored."""
    with d.group(p):
        a=facebox(old,w*mx,h*.746,face,sz) if old.strip() else None
        b=facebox(new,w*mx,h*.746,face,sz) if new.strip() else None
        upper=(0,0,1,.5);lower=(0,.5,1,1)
        d.box((0,0,-.115),(w+.016,h+.014,.072),K)
        leaf(d,h*.25,w,h/2,tone,b,upper,ink)
        leaf(d,-h*.25,w,h/2,tone,a,lower,ink)
        if .0001<u<.9999:
            with d.group((0,0,.057),(pi*u,0,0)):
                if u<=.5:leaf(d,h*.25,w,h/2,tone,a,upper,ink)
                else:
                    with d.group(rot=(-pi,0,0)):leaf(d,-h*.25,w,h/2,tone,b,lower,ink)
        elif u<=.0001:
            with d.group((0,0,.024)):leaf(d,h*.25,w,h/2,tone,a,upper,ink)
        else:
            with d.group((0,0,.024)):leaf(d,-h*.25,w,h/2,tone,b,lower,ink)
        d.box((0,0,.068),(w,h*.012,.024),K)
        if h>1.2:
            for i in [-1,1]:ratchet(d,w*.494*i,0,.088,h*.4,i)

