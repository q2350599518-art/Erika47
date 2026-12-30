"""Movable type. Heavy OFL contours are rasterized once into high-resolution UV masks.
All plates are in scene space unless explicitly used as an optical matte.
"""
from forge import *
import json,hashlib
from PIL import ImageDraw,ImageFont
from functools import lru_cache
@lru_cache(None)
def dataset(name):return json.loads((BASE/'data'/(name+'.json')).read_text('utf-8-sig'))
arena=dataset('arena')
teams=dataset('teams')

@lru_cache(14)
def metal(face,size):
    font=ImageFont.truetype(str(ASSETS/'fonts'/('BarlowCondensed.ttf' if face=='bar' else 'NotoSansSC.ttf')),size)
    if face!='bar':font.set_variation_by_axes([int(face)])
    return font
@lru_cache(None)
def stamp(text,face='900',size=224):
    text=str(text)
    if face=='bar' and any(ord(c)>127 and c not in '×·' for c in text):face='900'
    q=hashlib.sha1(('press4:'+str(face)+':'+str(size)+':'+text).encode('utf8')).hexdigest()[:18]
    key='type/'+q
    file=BASE/'cache'/(key+'.png')
    if file.is_file():
        with Image.open(file) as a:w,h=a.size
        return key,w/h
    file.parent.mkdir(exist_ok=True,parents=True)
    font=metal(face,size)
    l,t,r,b=font.getbbox(text)
    im=Image.new('L',(r-l+16,b-t+16))
    ImageDraw.Draw(im).text((8-l,8-t),text,font=font,fill=255)
    if not im.getbbox():raise ValueError(text)
    im=im.crop(im.getbbox())
    if im.width>4512: im=im.resize((4512,max(1,round(4512*im.height/im.width))),Image.Resampling.LANCZOS)
    mask=Image.new('LA',im.size,(255,0));mask.putalpha(im)
    mask.save(file)
    return key,im.width/im.height
def facebox(text,w,h,face='900',size=224,cond=1):
    k,r=stamp(text,face,size)
    r*=cond
    return k,min(w,h*r),min(h,w/r)
def type3(d,text,p,w,h,c=K,rot=O,face='900',size=224,align=0,cond=1,uv=None):
    k,l,b=facebox(text,w,h,face,size,cond)
    with d.group(p,rot):
        x=.5*l*align
        if uv is None:d.decal(k,(x,0,0),l,b,c)
        else:
            u,v,s,t=uv
            if (s-u)*(t-v)>1.e-7:d.decal(k,(x+(u+s-1)*l*.5,(1-v-t)*b*.5,0),l*(s-u),b*(t-v),c,uv=uv)
    return l,b
def headline(d,text,p,w,h,c=K,rot=O,cond=.95,**kwargs):
    return type3(d,text,p,w,h,c,rot,size=1300 if len(text)<=3 else 920,cond=cond,**kwargs)
def label(d,key,p,w,h,c=W,rot=O):
    if not key:return
    tex=d.image('logos/'+key)
    r=tex.width/tex.height
    d.decal('logos/'+key,p,min(w,h*r),min(h,w/r),c,rot)
def panel(d,x,y,z,w,h,c,angle=0):
    d.decal('',(x,y,z),w,h,c,(0,0,angle))
def star(d,p,radius,c,angle=pi*.5):
    x,y,z=p
    pts=[(x+radius*k*cos(angle+i*pi/5),y+radius*k*sin(angle+i*pi/5),z) for i in range(10) for k in [1 if i%2==0 else .38196601125]]
    for i in range(10):d.tri(p,pts[i-1],pts[i],c)
def plateflag(d,side,width,usred=BLEED):
    """XY plane, upper-left origin. Unwarped construction in local coordinates."""
    if side<0:
        scale=width/30
        with d.group(scale=scale):
            d.box((15,-10,-.09),(30,20,.16),R)
            star(d,(5,-5,.008),3,CNSTAR)
            for x,y in [(10,2),(12,4),(12,7),(10,9)]:star(d,(x,-y,.008),1,CNSTAR,atan2(y-5,5-x))
    else:
        with d.group(scale=width/1.9):
            for i in range(13):d.box((.95,-(i+.5)/13,-.006),(1.9,1/13+.00001,.01),usred if not i%2 else W)
            d.box((.38,-3.5/13,.001),(.76,7/13,.003),NAVY)
            for j in range(9):
                for i in range(6-j%2):star(d,((i*2+1+j%2)*.76/12,-(j+1)*.7/13,.004),.0308,W)
def platecam(d,eye,aim,fov,roll=0,near=.05):
    d.camera(eye,aim,fov,roll,near)
    f=unit(np.array(aim)-np.asarray(eye));l=unit(np.cross(f,(0,1,0)));u=unit(np.cross(l,f))
    return np.stack((l,u,-f),axis=1)@rz(roll)
def background(d,eye,basis,angle,dist=150):
    """Create a distant, camera-aligned plane, height 10. The scene still writes depth in front."""
    return d.group(np.asarray(eye)-basis[:,2]*dist,basis,dist*tan(radians(angle/2))*.2)
def diag(d,p,q,r,c):
    a,b,e=np.array(p),np.array(q),np.array(r)
    d.quad(a,b,b+e,a+e,c)
def darken(d,t,a,b,c=K):d.overlay(c,ease(a,b,t))
def wipe(d,t,center,duration=.42,angle=.12,back=False):
    """A steel web crosses the optical axis. Useful at a generation match."""
    u=ramp(center-duration/2,center+duration/2,t)
    if not 0<u<1:return
    pos=mix(-1420,3340,1-u if back else u)
    for dx,w,c in [(0,2230,K),(1120,46,D),(1160,12,GOLD),(-1120,48,CAST),(-1160,8,W)]:
        x=pos+dx
        d.poly([(x-w/2+angle*540,0),(x+w/2+angle*540,0),(x+w/2-angle*540,1080),(x-w/2-angle*540,1080)],c)
