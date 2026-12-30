"""Scale-independent ironwork shared between the foundry and computing city."""
from forge import *
def arc(d,center,r,tube,c,start=0,span=tau,n=48):
    x,y,z=center
    d.path([(x+r*cos(start+i*span/n),y+r*sin(start+i*span/n),z) for i in range(n+1)],tube,c,7)
def cable(d,a,b,sag,r,c=K,n=16):
    d.path([lerp(a,b,i/n)-np.array((0,4*sag*i*(n-i)/n**2,0)) for i in range(n+1)],r,c,5)
def truss(d,x,y,z,length,h,c=K,n=10,w=.063,depth=.27):
    with d.group((x,y,z)):
        with d.model(('tg',length,h,c,n,w,depth)) as yes:
            if yes:
                for i in [0,h]:d.box((0,i,0),(length,w*1.5,depth),c)
                for i in range(n):
                    xx=length*(i/n-.5)
                    d.box((xx,h*.5,0),(w,h,w),c)
                    d.beam((xx,0 if i%2 else h,0),(xx+length/n,h if i%2 else 0,0),w,c)
                d.box((length/2,h*.5,0),(w,h,w),c)
def mast(d,x,y,z,s=1,c=K):
    with d.group((x,y,z),scale=s):
        with d.model(('hv',c)) as yes:
            if not yes:return
            for j in [-1,1]:
                for i in [-1,1]:
                    d.beam((j*1.55,0,i*1.45),(j*.32,10,i*.32),.135,c)
                    for k in range(7):
                        a=k*1.42;b=a+1.42;w=1.55-a*.123;ww=w-.175
                        d.beam((w*j,a,w*i),(-ww*j,b,ww*i),.071,c)
                        d.beam((w*j,a,w*i),(ww*j,b,-ww*i),.059,c)
                        d.beam((w*j,a,w*i),(-w*j,a,w*i),.063,c)
                d.beam((.24*j,10,0),(.07*j,12,0),.103,c)
                for i in range(3):
                    h=7+i*1.9;w=(3.9-i*.56)*j
                    d.box((w/2,h,0),(abs(w),.09,.17),c)
                    d.beam((0,h+1.06,0),(w,h,0),.078,c)
                    d.rod((w,h,0),(w,h-.8,0),.066,c)
                    for n in range(4):d.cyl((w,h-.15-n*.11,0),.144,.058,c,6)
def chimney(d,x,z,h,col=K,edge=R,r=.56):
    with d.group((x,0,z),scale=(r,h,r)):
        with d.model(('chim',col,edge)) as yes:
            if yes:
                d.cyl((0,.5,0),1.24,1,col,16,r2=.58)
                for j in [.57,.88,.96,.994]:
                    d.cyl((0,j,0),1.39-j*.67,.012,col,16)
                for j in [.89,.935]:d.cyl((0,j,0),1.27-j*.66,.018,edge,16)
                d.beam((-.9,0,0),(-.43,.992,0),.065,edge)
def furnace(d,x,z,s=1,col=K,edge=R):
    with d.group((x,0,z),scale=s):
        with d.model(('furn',col,edge)) as yes:
            if not yes:return
            d.cyl((0,3,0),2,6,col,24,r2=2.56);d.cyl((0,8.6,0),2.56,5.25,col,24,r2=1.12)
            d.cyl((0,12,0),1.12,1.62,col,20)
            for h,r in [(1,2.5),(3,2.8),(5,3.1),(6.2,3.25),(8,2.6),(10,2.1),(11,1.82),(13,1.8)]:
                d.cyl((0,h,0),r,.21,col,20)
                d.cyl((0,h+.145,0),r*.98,.063,edge,20)
                for j in range(16):
                    a=j*pi/8;d.rod((r*cos(a),h,r*sin(a)),(r*cos(a),h+.48,r*sin(a)),.032,col,4)
                d.path([(r*cos(j*pi/8),h+.47,r*sin(j*pi/8)) for j in range(17)],.043,col,4)
            for i in [-1,1]:
                for j in [-1,1]:d.box((i*2.36,6,j*1.98),(.17,12,.17),col)
                d.path([(i*.82,12,0),(i*1.25,14.4,0),(i*2.3,14.8,0),(i*3.3,13.7,0),(i*4.26,2.6,0)],.38,col,10)
                d.box((i*.62,13.6,0),(.16,5.7,.28),col)
            truss(d,0,15.6,0,6,.96,col,8)
            with d.group((-6.77,6,0),(0,0,.78)):truss(d,0,0,0,18,1.18,col,14,.105,.65)
            for k in range(3):
                x=5.6+1.72*k;d.cyl((x,5,0),.77,10,col,14);d.ball((x,10,0),.77,col,12)
                d.rod((x-.5,1,.6),(x-.5,9.8,.6),.048,edge)
            truss(d,5.5,9,0,8,.5,col,12,.07)
def gantry(d,x,z,s=1,c=K):
    with d.group((x,0,z),scale=s):
        with d.model(('dock',c)) as yes:
            if not yes:return
            for i in [-1,1]:
                d.beam((i*4,0,0),(i*2.5,7,0),.42,c)
                d.beam((i*2.2,0,0),(i*2.5,7,0),.3,c)
                d.box((i*3,1,0),(3,.35,1),c)
            truss(d,1,7,0,17,.82,c,20,.085,.42)
            d.box((0,9,0),(.21,6,.42),c)
            for x in [-7,-3,6,9]:d.rod((0,12,0),(x,7.8,0),.064,c,5)
            for x in [5.2,5.55]:d.rod((x,7,0),(x,4,0),.046,c,5)
            d.box((5.4,3.6,0),(1.35,.8,1),c)
def train(d,x,y,z,size=1,c=W,band=K,n=5):
    with d.group((x,y,z),scale=size):
        with d.model(('express',c,band,n)) as yes:
            if yes:
                for i in range(n):
                    p=-i*6.
                    d.box((p,.46,0),(5.88,.87,1.22),c)
                    d.box((p,.52,0),(5.9,.29,1.24),band)
                    d.box((p,.05,0),(5.91,.1,1.26),band)
                    for m in range(8):d.box((p-2.3+m*.6,.52,0),(.113,.3,1.25),c)
                d.mesh([(2.93,.05,-.61),(2.93,.88,-.61),(4.96,.15,-.61),(2.93,.05,.61),(2.93,.88,.61),(4.96,.15,.61)],[(0,1,2),(3,5,4),(1,4,5,2),(0,2,5,3)],c)
                d.tri((2.94,.55,.615),(2.94,.77,.615),(3.48,.55,.615),band)
def smog(d,x,y,z,s,t,clr=K,k=1):
    # graphic plumes with an ascending ribbon under an irregular crown
    with d.group((x,y,z),scale=s):
        for j in range(13):
            q=j/12
            d.ball((k*q*(7+t*.2),.12+q*2.7+.14*sin(t*2+j),0),(.27+q**.6,.37+q*.25+.13*sin(j*2.67+t),.28),clr,12)
def mill(d,shade,old=True):
    with d.model(('mills',shade,old)) as make:
        if not make:return
        for x in [-12,12]:
            furnace(d,x,-27,1.2,K,shade)
            for j in range(3):chimney(d,x+j*2-3,-33,16+j*3,K,shade)
            gantry(d,x-8,-20,1.25)
        mast(d,5,0,-18,1.2)
        truss(d,0,4,-15,60,1.3,K,48,.104,.54)
        for i in range(-8,9):
            x=i*3.5
            d.box((x,1.4,-13),(3.6,3.45,5.5),K)
            d.tri((x-1.8,3.11,-10.3),(x+1.8,3.11,-10.3),(x+1.8,4.04,-10.3),K)
            for j in range(5):d.box((x-1+j*.46,2.14,-10.21),(.38,.51,.035),shade if j<4 else W)
        for i in range(4):cable(d,(-25,10+i*.28,-18),(6,9+i*.28,-18),3,.036)

