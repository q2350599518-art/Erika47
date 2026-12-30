"""Chase. Instanced, flat-shaded scene graph and deterministic film renderer."""
from pathlib import Path
import math,os,sys,random,time,functools,contextlib
from math import *
import numpy as np
import moderngl as gl
from PIL import Image
BASE=Path(__file__).resolve().parents[1];ASSETS=BASE/'assets'
from pigment import *
palette=np.array([list(bytes.fromhex(c)) for c in colors],dtype='f4')/255
def clamp(t):return min(1.,max(0.,t))
def ramp(a,b,t):return clamp((t-a)/(b-a))
def sm(a,b,t):
    t=ramp(a,b,t);return t*t*(3-2*t)
def ease(a,b,t):
    t=ramp(a,b,t);return t*t*t*(t*(t*6-15)+10)
def out(a,b,t,p=3):return 1-(1-ramp(a,b,t))**p
def mix(a,b,t):return a+(b-a)*t
def lerp(a,b,t):return np.array(a)*(1-t)+np.array(b)*t
def cat(points,u):
    n=len(points)-1;q=clamp(u)*n;i=min(n-1,int(q));x=q-i
    a,b,c,d=[np.array(points[min(n,max(0,j))]) for j in [i-1,i,i+1,i+2]]
    return b+.5*x*(c-a+x*(2*a-5*b+4*c-d+x*(3*(b-c)+d-a)))
def bez(a,b,c,d,u):
    h=1-u;return np.array(a)*h**3+3*np.array(b)*h*h*u+3*np.array(c)*h*u*u+np.array(d)*u**3
def unit(v):
    v=np.asarray(v,dtype=float);return v/max(1e-12,np.linalg.norm(v))
def rx(a):
    s,c=sin(a),cos(a);return np.array(((1,0,0),(0,c,-s),(0,s,c)))
def ry(a):
    s,c=sin(a),cos(a);return np.array(((c,0,s),(0,1,0),(-s,0,c)))
def rz(a):
    s,c=sin(a),cos(a);return np.array(((c,-s,0),(s,c,0),(0,0,1)))
def quat(axis,a):
    x,y,z=unit(axis)*sin(.5*a);w=cos(.5*a)
    return np.array(((1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)),(2*(x*y+z*w),1-2*(z*z+x*x),2*(y*z-x*w)),(2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y))))
def spring(t):
    t=max(t,0);return 1-exp(-8*t)*(cos(12*t)+.66666*sin(12*t))
O=(0,0,0);I=np.eye(4)
def mat(pos=O,rot=O,scale=1):
    m=I.copy()
    if rot is not O:
        if isinstance(rot,np.ndarray) and rot.shape==(3,3):m[:3,:3]=rot
        else:
            x,y,z=rot
            sx,cx=sin(x),cos(x);sy,cy=sin(y),cos(y);sz,cz=sin(z),cos(z)
            m[:3,:3]=((cz*cy,cz*sy*sx-sz*cx,cz*sy*cx+sz*sx),(sz*cy,sz*sy*sx+cz*cx,sz*sy*cx-cz*sx),(-sy,cy*sx,cy*cx))
    m[:3,:3]*=scale;m[:3,3]=pos
    return m
def camera(eye,aim,fov=45,roll=0,near=.025,far=20000):
    f=unit(np.asarray(aim)-eye);ref=(0,1,0) if abs(f[1])<.999999999 else (0,0,-1 if f[1]<0 else 1)
    r=unit(np.cross(f,ref));u=unit(np.cross(r,f))
    v=I.copy();v[:3,:3]=rz(-roll)@np.array((r,u,-f));v[:3,3]=-v[:3,:3]@np.array(eye)
    sc=1/tan(radians(fov)/2)
    p=np.array([[sc*9/16,0,0,0],[0,sc,0,0],[0,0,-(far+near)/(far-near),-2*near*far/(far-near)],[0,0,-1,0]])
    return p@v
def mtl(c):
    if isinstance(c,(int,np.integer)):return (c,c,c)
    return (c[0],c[0],c[1]) if len(c)==2 else c
def surface(points,faces,c=(-1,-1,-1)):
    pts=np.array(points,dtype='f4')
    ii=[(f[0],f[i],f[i+1]) for f in faces for i in range(1,len(f)-1)]
    if not ii:return np.empty((0,9),'f4')
    q=pts[np.array(ii)]
    n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);n/=np.maximum(1e-10,np.linalg.norm(n,axis=1,keepdims=True))
    v=np.empty((len(q),3,9),'f4');v[:,:,:3]=q;v[:,:,3:6]=n[:,None,:];v[:,:,6:]=mtl(c)
    return v.reshape(-1,9)
def primitive(key):
    if key=='box':
        v=np.array([(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)])*.5
        return surface(v,[(0,3,2,1),(4,5,6,7),(0,4,7,3),(1,2,6,5),(3,7,6,2),(0,1,5,4)])
    kind,n,r=key
    if kind=='cyl':
        v=[(s*cos(tau*i/n),y,s*sin(tau*i/n)) for y,s in [(-.5,1),(.5,r)] for i in range(n)]
        fs=[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    else:
        lat=max(4,n//2)
        v=[(cos(tau*i/n)*sin(j*pi/lat),cos(j*pi/lat),sin(tau*i/n)*sin(j*pi/lat)) for j in range(lat+1) for i in range(n)]
        fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(lat) for i in range(n)]
    return surface(v,fs)
VS="""#version 330
uniform mat4 vp;
uniform vec3 sun;
uniform vec3 colors[26];
in vec3 p,n,c; in vec4 r0,r1,r2;in vec3 material;
flat out vec3 col;
void main(){
 mat4 obj=transpose(mat4(r0,r1,r2,vec4(0,0,0,1)));
 gl_Position=vp*obj*vec4(p,1);
 vec3 v=(c.x<0.)?material:c;
 vec3 nn=normalize(transpose(inverse(mat3(obj)))*n);
 float k=dot(nn,sun);
 vec3 dark=colors[int(v.x+.5)],mid=colors[int(v.y+.5)],lit=colors[int(v.z+.5)];
 col=mix(mix(dark,mid,smoothstep(-.108,-.052,k)),lit,smoothstep(.402,.458,k));
}"""
FS="""#version 330
flat in vec3 col;
out vec4 o;
void main(){o=vec4(col,1);}"""
DECV="""#version 330
uniform mat4 vp;
in vec3 p;in vec2 st;in vec4 c;
out vec2 v;out vec4 col;
void main(){gl_Position=vp*vec4(p,1);v=st;col=c;}"""
DECF="""#version 330
in vec2 v;in vec4 col;uniform sampler2D image;uniform bool mask;
out vec4 o;
void main(){vec4 p=texture(image,v)*col;if(mask && col.a>=.99999 && p.a<.018) discard;o=p;}"""
FLAT="""#version 330
in vec2 p;out vec2 st;
void main(){gl_Position=vec4(p,0,1);st=p*.5+.5;}"""
POST="""#version 330
in vec2 st;uniform sampler2D image;uniform float grain;uniform float frame;uniform float k;
out vec4 o;
float hash(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){
 vec3 c=texture(image,st).rgb;
 if(grain>.001){
  vec2 a=st*vec2(1920,1080);
  vec2 delta=vec2(.53,.18)/vec2(1920,1080);
  // Two ink passes, slightly out of register only near edges.
  c.r=mix(c.r,texture(image,st+delta).r,.145);
  c.b=mix(c.b,texture(image,st-delta).b,.12);
  float z=hash(gl_FragCoord.xy+vec2(63.39,12.32)*mod(frame,79.))-.5;
  float p=hash(floor(a*.82))-.5;
  float fibre=hash(floor(vec2(a.x*.145,a.y*.87+a.x*.046)))-.5;
  float dots=sin(1.198*a.x+.47*a.y)*sin(1.198*a.y-.47*a.x);
  float d=dot(st-.5,st-.5);
  float tooth=smoothstep(.96,1.,hash(floor(a*.59)))*smoothstep(.26,.5,fibre);
  c+=grain*(.62+.38*c.r)*(.57*z+.98*p+.53*fibre+.20*dots);
  c+=tooth*.077*(1.-c.r);
  c*=1.005-.092*d-.065*d*d;
 }
 o=vec4(c*k,1);
}"""
def batch():return [{},[],[],[]]
class Forge:
    def __init__(self,w=1280,samples=4):
        self.w=w;self.h=w*9//16
        self.ctx=c=gl.create_standalone_context(require=330)
        c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        self.s=c.program(vertex_shader=VS,fragment_shader=FS);self.s['colors'].write(palette.tobytes())
        self.dec=c.program(vertex_shader=DECV,fragment_shader=DECF)
        self.post=c.program(vertex_shader=FLAT,fragment_shader=POST)
        self.flat=c.vertex_array(self.post,[(c.buffer(np.array([-1,-1,1,-1,-1,1,1,1],'f4')),'2f','p')])
        self.inst=c.buffer(reserve=128*1024*60,dynamic=True)
        self.dynamic=c.buffer(reserve=4*1024*1024,dynamic=True)
        self.dyn=self.vao(self.dynamic)
        self.tbuf=c.buffer(reserve=3*1024*1024,dynamic=True)
        self.tva=c.vertex_array(self.dec,[(self.tbuf,'3f 2f 4f','p','st','c')])
        size=(w,self.h)
        self.ms=c.framebuffer([c.renderbuffer(size,components=4,samples=samples)],c.depth_renderbuffer(size,samples=samples))
        self.frame=c.framebuffer([c.texture(size,4)]);self.sum=c.framebuffer([c.texture(size,4,dtype='f2')])
        self.final=c.framebuffer([c.texture(size,4)])
        self.models={};self.objs={};self.images={};self.meshes={}
        self.beatmap=np.load(ASSETS/'beat.npy')
        self.begin(0)
    def vao(self,buf):
        return self.ctx.vertex_array(self.s,[(buf,'3f 3f 3f','p','n','c'),(self.inst,'4f 4f 4f 3f /i','r0','r1','r2','material')])
    def begin(self,t):
        self.t=t;self.beat=self.beatmap[min(len(self.beatmap)-1,max(0,round(t*60)))]
        self.mat=I;self.bucket=batch();self.tiles=[];self.sky(K);self.camera((0,0,5),O);self.sun((-.55,.7,.46))
    def sky(self,color):self.bg=color
    def camera(self,*a,**kw):self.vp=camera(*a,**kw)
    def sun(self,v):self.light=unit(v)
    def project(self,pt):
        p=self.vp@self.mat@np.array((*pt,1));return (960+960*p[0]/p[3],540-540*p[1]/p[3],p[3])
    @contextlib.contextmanager
    def group(self,pos=O,rot=O,scale=1):
        prev=self.mat;self.mat=prev@mat(pos,rot,scale)
        try:yield
        finally:self.mat=prev
    @contextlib.contextmanager
    def model(self,key):
        k=('model',key)
        if k not in self.models:
            m,b=self.mat,self.bucket;self.mat=I;self.bucket=batch()
            try:
                yield True
                self.models[k]=self.bake()
            finally:self.mat=m;self.bucket=b
        else:yield False
        data,dec=self.models[k]
        if len(data):self.add(k,self.mat,K)
        for key,mm,c,uv in dec:self.bucket[3].append((key,self.mat@mm,c,uv))
    def data(self,key):
        if key in self.models:return self.models[key][0]
        if key not in self.meshes:self.meshes[key]=primitive(key)
        return self.meshes[key]
    def bake(self):
        data=[]
        for key,ls in self.bucket[0].items():
            src=self.data(key)
            if not len(src):continue
            for j in range(0,len(ls),max(1,500000//len(src))):
                group=ls[j:j+max(1,500000//len(src))]
                mm=np.asarray([x[0] for x in group],'f4');cc=np.array([x[1] for x in group])
                r=mm[:,:3,:3];a=np.empty((len(group),len(src),9),'f4')
                a[:,:,:3]=src[None,:,:3]@r.transpose(0,2,1)+mm[:,None,:3,3]
                try:inv=np.linalg.inv(r)
                except np.linalg.LinAlgError:inv=np.linalg.pinv(r)
                a[:,:,3:6]=src[None,:,3:6]@inv
                a[:,:,6:]=src[None,:,6:] if src[0,6]>=0 else cc[:,None,:]
                data.append(a.reshape(-1,9))
        if self.bucket[1]:data.extend(self.bucket[1])
        if self.bucket[2]:data.append(self.facets())
        return (np.concatenate(data) if data else np.empty((0,9),'f4'),self.bucket[3])
    def add(self,k,m,c):self.bucket[0].setdefault(k,[]).append((m,mtl(c)))
    def box(self,pos,size,c,rot=O):self.add('box',self.mat@mat(pos,rot,size),c)
    def cyl(self,pos,r,h,c,n=24,rot=O,r2=None):
        if abs(r)<1e-9 or abs(h)<1e-9:return
        self.add(('cyl',n,1. if r2 is None else round(r2/r,4)),self.mat@mat(pos,rot,(r,h,r)),c)
    def ball(self,pos,r,c,n=16):self.add(('ball',n,1),self.mat@mat(pos,O,r),c)
    def segment(self,a,b,w,h,c,k):
        x=b[0]-a[0];y=b[1]-a[1];z=b[2]-a[2]
        length=sqrt(x*x+y*y+z*z)
        if length<1e-8 or w*h==0:return
        p=hypot(x,z)
        if p<1e-7:dx=1;dz=0
        else:dx=z/p;dz=-x/p
        m=np.array(((dx*w,x,-dz*y/length*h,a[0]+x*.5),(0,y,(dz*x-dx*z)/length*h,a[1]+y*.5),(dz*w,z,dx*y/length*h,a[2]+z*.5),(0,0,0,1)))
        self.add(k,self.mat@m,c)
    def beam(self,a,b,w,c,h=None):self.segment(a,b,w,h if h is not None else w,c,'box')
    def rod(self,a,b,r,c,n=10,r2=None):
        if abs(r)<1e-9:return
        self.segment(a,b,r,r,c,('cyl',n,1 if r2==None else round(r2/r,4)))
    def path(self,points,r,c,n=6):
        for a,b in zip(points,points[1:]):self.rod(a,b,r,c,n)
    def mesh(self,vertices,faces,c):
        pts=np.asarray(vertices)@self.mat[:3,:3].T+self.mat[:3,3]
        self.bucket[1].append(surface(pts,faces,c))
    def tri(self,a,b,e,c):self.bucket[2].append(((a,b,e),mtl(c),self.mat))
    def quad(self,a,b,e,f,c):self.tri(a,b,e,c);self.tri(a,e,f,c)
    def facets(self):
        q,cc,mm=zip(*self.bucket[2]);mm=np.array(mm)
        p=np.array(q)@mm[:,:3,:3].transpose((0,2,1))+mm[:,None,:3,3]
        n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
        a=np.empty((len(cc),3,9),'f4');a[:,:,:3]=p;a[:,:,3:6]=n[:,None,:];a[:,:,6:]=np.array(cc)[:,None,:];return a.reshape(-1,9)

    def image(self,key):
        if key not in self.images:
            im=Image.new('RGBA',(1,1),'white') if key=='' else Image.open((BASE/'cache' if key.startswith('type/') else ASSETS)/(key+'.png')).convert('RGBA')
            tx=self.ctx.texture(im.size,4,im.tobytes());tx.repeat_x=tx.repeat_y=False
            tx.build_mipmaps();tx.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
            self.images[key]=tx
        return self.images[key]
    def decal(self,key,pos,w,h,c=W,rot=O,uv=(0,0,1,1)):
        self.bucket[3].append((key,self.mat@mat(pos,rot,(w,h,1)),c,uv))
    def poly(self,points,c,alpha=1):
        if alpha<=.0001:return
        col=(*palette[c],alpha);v=[(x,y,0,.5,.5,*col) for x,y in points]
        self.tiles.append(('',[p for j in range(1,len(v)-1) for p in (v[0],v[j],v[j+1])]))
    def overlay(self,c,alpha=1):self.poly([(0,0),(1920,0),(1920,1080),(0,1080)],c,alpha)
    def disk(self,x,y,r,c,alpha=1,n=72):
        self.poly([(x+r*cos(tau*i/n),y+r*sin(tau*i/n)) for i in range(n)],c,alpha)
    def line(self,a,b,w,c,alpha=1):
        dx=b[0]-a[0];dy=b[1]-a[1];v=w*.5/max(1e-10,hypot(dx,dy));dx,dy=dy*v,-dx*v
        self.poly([(a[0]+dx,a[1]+dy),(b[0]+dx,b[1]+dy),(b[0]-dx,b[1]-dy),(a[0]-dx,a[1]-dy)],c,alpha)
    def sprite(self,key,x,y,w,h,c=W,alpha=1,angle=0,uv=(0,0,1,1)):
        co=(*palette[c],alpha)
        u,v,U,V=uv;vv=[]
        for a,b,i,j in [(-.5,-.5,u,v),(.5,-.5,U,v),(.5,.5,U,V),(-.5,.5,u,V)]:
            vv.append((x+w*a*cos(angle)-h*b*sin(angle),y+w*a*sin(angle)+h*b*cos(angle),0,i,j,*co))
        self.tiles.append((key,[vv[i] for i in [0,1,2,2,3,0]]))
    def upload(self,verts,va,ls):
        m=np.empty((len(ls),15),'f4')
        m[:,:12]=np.array([z[0] for z in ls])[:,:3,:].reshape(-1,12)
        m[:,12:]=np.array([z[1] for z in ls])
        if m.nbytes>self.inst.size:self.inst.orphan(m.nbytes)
        self.inst.write(m);va.render(gl.TRIANGLES,vertices=verts,instances=len(ls))
    def drawtiles(self,q,screen):
        if not q:return
        c=self.ctx
        if screen:
            c.disable(gl.DEPTH_TEST)
            self.dec['vp'].write(np.array([[1/960,0,0,-1],[0,-1/540,0,1],[0,0,1,0],[0,0,0,1]],'f4').T.tobytes())
        else:self.dec['vp'].write(self.vp.T.astype('f4').tobytes())
        self.dec['mask'].value=not screen;c.enable(gl.BLEND)
        key=None;data=[]
        def submit():
            if not data:return
            a=np.asarray(data,'f4')
            if a.nbytes>self.tbuf.size:self.tbuf.orphan(a.nbytes)
            self.image(key).use(0);self.tbuf.write(a);self.tva.render(gl.TRIANGLES,vertices=len(data));data.clear()
        for tx,verts in q:
            if key!=tx:submit();key=tx
            data.extend(verts)
        submit()
    def render(self):
        c=self.ctx;self.ms.use();self.ms.clear(*palette[self.bg],1,depth=1)
        c.enable_only(gl.DEPTH_TEST);c.depth_func='<='
        self.s['sun'].value=tuple(self.light);self.s['vp'].write(self.vp.T.astype('f4').tobytes())
        for k,ls in self.bucket[0].items():
            if not ls:continue
            if k not in self.objs:
                v=self.data(k);buf=c.buffer(v.tobytes())
                self.objs[k]=(self.vao(buf),len(v),buf)
            va,n,_=self.objs[k];self.upload(n,va,ls)
        dyn=self.bucket[1]
        if self.bucket[2]:dyn.append(self.facets())
        if dyn:
            a=np.ascontiguousarray(np.concatenate(dyn))
            if a.nbytes>self.dynamic.size:self.dynamic.orphan(a.nbytes)
            self.dynamic.write(a);self.upload(len(a),self.dyn,[(I,(0,0,0))])
        dec=[]
        for key,m,idx,(u,v,U,V) in self.bucket[3]:
            cols=(*palette[idx[0]],idx[1]) if isinstance(idx,tuple) else (*palette[idx],1.)
            dy=m[:3,1]*.5;dx=m[:3,0]*.5;p=m[:3,3];ps=[p-dx+dy,p+dx+dy,p+dx-dy,p-dx-dy]
            uv=[(u,v),(U,v),(U,V),(u,V)]
            dec.append((key,[(*ps[j],*uv[j],*cols) for j in [0,1,2,2,3,0]]))
        self.drawtiles(dec,False);self.drawtiles(self.tiles,True)
        c.disable(gl.DEPTH_TEST|gl.BLEND)
        c.copy_framebuffer(self.frame,self.ms)
    def accum(self,i,k):
        if k==1:return
        self.sum.use()
        if i==0:self.sum.clear(0,0,0,0)
        self.ctx.enable(gl.BLEND);self.ctx.blend_func=gl.ONE,gl.ONE
        self.frame.color_attachments[0].use(0);self.post['k'].value=1/k;self.post['grain'].value=0
        self.flat.render(gl.TRIANGLE_STRIP);self.ctx.disable(gl.BLEND);self.ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
    def read(self,k,frame,grain=.028):
        self.final.use();(self.sum if k>1 else self.frame).color_attachments[0].use(0)
        self.post['k'].value=1;self.post['grain'].value=grain;self.post['frame'].value=0  # fixed paper grain throughout
        self.flat.render(gl.TRIANGLE_STRIP)
        return self.final.read(components=3,alignment=1)
