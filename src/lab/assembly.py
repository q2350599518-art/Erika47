"""Rigid assembly of mechanically articulated, extruded vector marks.
Coordinates use the unscaled emblem centre, +Y up, +Z towards the lens.
The mesh cache is built with mech_forge.py, independently of the camera.
"""
from forge import *
import json
from collections import ChainMap
from . import twin_motion
DIR=ASSETS/'emblems'
DIES=json.loads((DIR/'dies.json').read_text('utf-8'))
DIES.update(json.loads((DIR/'twin_dies.json').read_text('utf-8')))
MESH=ChainMap(np.load(DIR/'dies.npz',allow_pickle=False),np.load(DIR/'twin_dies.npz',allow_pickle=False))
CN=('deepseek','kimi','qwen','glm','doubao','minimax','hunyuan')
KEYS=tuple(DIES)
def solid(d,name,depth=.083):
    """Front, back and machined vertical walls are separate triangle sets."""
    with d.model(('die3',name,depth)) as first:
        if first:
            cap,wall=MESH[name+'_F'],MESH[name+'_S']
            v=cap.reshape(-1,2);f=np.arange(len(v)).reshape(-1,3)
            point=np.column_stack([v,np.zeros(len(v))])
            d.mesh(point,f,W if DIES['hunyuan'].get('lettering') else twin_motion.ETCH.get(name,W))
            point[:,2]=-depth
            d.mesh(point,f[:,::-1],K)
            strip=wall[:,[0,0,1,1],:].reshape(-1,2)
            side=np.column_stack([strip,np.tile([0,-depth,-depth,0],len(wall))])
            d.mesh(side,np.arange(len(side)).reshape(-1,4),(K,D,CAST))
def press(u,a,b):
    """Monotonic actuator; hold the mechanical stop."""
    return sm(0,.805,ramp(a,b,u))
def draw_part(d,key,j,rot=O,offset=O,pivot=None,depth=.083):
    x,y=DIES[key]['parts'][j] if pivot is None else pivot
    z=-depth*.5
    with d.group((x+offset[0],y+offset[1],z+offset[2]),rot):
        with d.group((-x,-y,-z)):solid(d,key+'_'+str(j),depth)
# Twin telescoping columns land on solid regions of the original vector outline.
# The feet coincide with the jaws of the steel yoke built by reveal.support.
SEATS={
 'deepseek':((-.145,-.33737),(.119,-.26379)), 'kimi':((-.422,-.45128),(.209,-.44172)),
 'qwen':((-.22,-.32392),(.113,-.471)),         'glm':((-.25,-.47479),(.227,-.45757)),
 'doubao':((-.192,-.47491),(.21,-.4432)),     'minimax':((-.176,-.30977),(.064,-.38759)),
 'chatgpt':((-.215,-.40266),(.057,-.47084)),   'claude':((-.03,-.46796),(.218,-.39068)),
 'gemini':((-.031,-.42227),(.031,-.42227)),   'grok':((-.137,-.31965),(.136,-.33204)),
 'llama_icon':((-.28,-.29969),(.3,-.30156)),  'copilot':((-.11,-.42628),(.135,-.45091))}
SEATS.update(twin_motion.SEATS)
def pivot_cap(d,pos,r=.027):
    with d.group(pos,scale=r):
        with d.model('emblem fastener') as grow:
            if grow:
                d.cyl(O,1,.72,K,14,(pi/2,0,0))
                d.cyl((0,0,.397),.66,.18,GOLD,12,(pi/2,0,0))
                d.cyl((0,0,.535),.358,.20,K,6,(pi/2,0,0))
def forks(d,k,u):
    foot=-.5*min(1,1/DIES[k]['ratio'])-.06
    for i,(x,y) in enumerate(SEATS[k]):
        s=(-1,1)[i]
        q=sm(.37+i*.044,.715+i*.037,u)
        a=(s*.157,foot+.043,-.134)
        b=lerp(a,(x,y,-.088),q)
        if q>.035:
            d.beam(a,b,.034,(K,D,K),.045)
            d.beam(a,lerp(a,b,.51),.051,K,.063)
            d.beam(a+(np.array((0,0,.038))),lerp(a,b,.466)+(0,0,.038),.009,GOLD,.006)
            pivot_cap(d,b,.024)
            if k in twin_motion.TWINS:
                d.rod(b,b+(0,0,(.088-twin_motion.DEPTH)*q),.014,GOLD,10)
def spin(a):return (cos(a),sin(a))
def jet(d,u):
    a=press(u,.13,.976);q=1-a
    with d.group((q*.227,-q*.761+.263*sin(a*pi),.14*q+.249*sin(a*pi)+.61*(1-sm(.146,.486,u))),(.17*q,-.8*q,-.68*q-.20*sin(a*pi))):
        for j,(x,y) in enumerate(DIES['deepseek']['parts']):
            b=press(u,.012+j*.013,.58+j*.022);w=1-b
            draw_part(d,'deepseek',j,quat((.31,1,0),w*1.59),(.06*w*x,-.35*w-.29*w*x,-.26*w),depth=.074)
    # Ivory shavings shed just behind the tail, following ballistic arcs.
    for j in range(7):
        f=ramp(.437+j*.016,.724+j*.016,u)
        if 0<f<1:
            x=.442+.068*(1-f)+.131*f+.058*sin(j*16)
            y=-.084+.148*sin(j*11)+1.52*f-2.26*f*f
            z=.073-.092*j
            d.box((x,y,z),(.014,.072+.01*(j%3),.014),(K,PAPER,W),(f*pi*3,j*1.69,f*3.7+j))
def knot(d,u):
    for j,(x,y) in enumerate(DIES['chatgpt']['parts']):
        sign=1 if j%2 else -1
        a=press(u,.024*(j%3)+.052*(j%2),.922+.015*j)
        q=1-a;theta=atan2(y,x)-1.52*q
        dx,dy=spin(theta)
        radius=.342*q+.055*sin(a*pi)
        rot=rz(-2.28*q+.307*sign*sin(a*pi))@quat((dx,dy,0),sign*(1.02*q+.295*sin(a*pi)))
        draw_part(d,'chatgpt',j,rot,(dx*radius-mix(.153,.199,sm(.056,.17,u))*q,dy*radius-mix(.139,.176,sm(.056,.17,u))*q,-.36*q+sign*(.32*q+.179*sin(a*pi))))
def qwen(d,u):
    for j,(x,y) in enumerate(DIES['qwen']['parts']):
        a=press(u,.033*j,.966+j*.013);q=1-a
        theta=atan2(y,x)-q*(1.47+.34*j);dx,dy=spin(theta)
        rad=q*(.296+.061*j)+.022*sin(a*pi)
        rot=rz(-2.63*q)@quat((dx,dy,0),(1.38-1.16*j)*q)
        draw_part(d,'qwen',j,rot,(dx*rad,dy*rad,(-.73+.305*j)*q))
def turbine(d,u):
    for j in range(12):
        x,y=DIES['claude']['parts'][j]
        q=1-press(u,.017*j,.69+.025*j)
        a=atan2(y+.027,x-.023)
        axis=(sin(a),-cos(a),0)
        rot=rz(-1.31*q)@quat(axis,-q*1.505)
        draw_part(d,'claude',j,rot,(.01*q,-.037*q,-.195*q),(.023,-.027),.072)
def star(d,u):
    for j,(x,y) in enumerate(DIES['gemini']['parts']):
        q=1-press(u,.027*(j%2),.956+.024*(j%2))
        a=j*pi*.5
        dx,dy=spin(a)
        rot=quat((-dy,dx,0),-1.26*q)
        draw_part(d,'gemini',j,rot,(dx*.526*q,dy*.526*q,(.412 if j==3 else -.39)*q))
def kimi(d,u):
    m=1-press(u,.0,.641)
    draw_part(d,'kimi',0,(.74*m,.28*m,-.25*m),(-.068*m,-.55*m,-.21*m),(-.43,-.45))
    for i,piv in enumerate([(-.353,-.168),(-.168,-.141)]):
        q=1-press(u,.084+i*.071,.733+i*.078);sg=(-1)**i
        dx,dy,dz=-sg*.117*q,-.248*q,(.321 if i==0 else .979)*q
        anchor=(piv[0]+dx,piv[1]+dy,-.128+dz)
        foot=(-.395+i*.36,-.494,-.143)
        v=1.-sm(.54+i*.06,.724+i*.052,u)
        if v>.002:
            p=lerp(foot,anchor,v)
            d.beam(foot,p,.034,K,.032)
            pivot_cap(d,p,.036)
        draw_part(d,'kimi',i+1,(-sg*1.54*q,.69*q,sg*.871*q),(dx,dy,dz),piv)
    # A rail rises behind the K. The separate, asymmetric circular node climbs
    # along it, rolls into its stop and stays clear of the two folding arms.
    reach=sm(.077,.493,u)*(1-sm(.707,.843,u))
    if reach>.001:
        a=(.139+.317*sm(.04,.216,u)*(1-sm(.756,.851,u)),-.52,-.245);target=(.412,.434,-.245);b=lerp(a,target,reach)
        d.beam((.139,-.544,-.176),a,.028,K)
        d.beam(a,b,.033,K)
        d.beam(np.array(a)+(0,0,.019),b+(0,0,.019),.006,GOLD,.007)
        pivot_cap(d,b,.026)
    q=1-press(u,.334,.963)
    draw_part(d,'kimi',3,(.52*q,-1.27*q,-5.07*q),(.047*q,-.887*q,-.117*q))
def rails(d,u):
    a=sm(.015,.273,u)*(1-sm(.455,.679,u))
    if a>0:
        for s,y in [(-1,.45),(1,-.11)]:
            x=.148*s
            p=(x,-.50,-.315)
            f=(x,mix(-.50,y,a),-.315)
            d.beam(p,f,.024,K)
            d.beam((x-.401*a,f[1],-.288),(x+.401*a,f[1],-.288),.024,K)
            d.beam((x-.399*a,f[1],-.269),(x+.399*a,f[1],-.269),.004,GOLD)
            pivot_cap(d,f,.022)
    for j in range(6):
        q=1-press(u,.064*j,.731+j*.046)
        if j<=2:off=[(-.613,0,-.211),(0,-.719,.246),(.42,0,-.144)][j]
        else:off=(0,.084,-.446)
        draw_part(d,'glm',j,((1.48*q if j>2 else 0),0,0),tuple(k*q for k in off))
def fan(d,u):
    for j in range(9):
        q=1-press(u,.031*j,.626+j*.046)
        if j<4:
            rot=ry((1 if j%2 else -1)*1.43*q)@rz(-1.08*q)
            draw_part(d,'doubao',j,rot,(0,-.31*q,-.19*q*(j+1)),(0,.16))
        else:draw_part(d,'doubao',j,(q*1.72,0,0),(0,.073*q,-.33*q))
def wave(d,u):
    for j in range(9):
        q=1-press(u,.056*j,.548+j*.056)
        s=(-1)**j
        draw_part(d,'minimax',j,(s*1.53*q,.36*q,.026*q),(.0,-q*.14,-.476*q))
def blade(d,u):
    q=1-press(u,.014,.879)
    for j in (0,1):
        draw_part(d,'grok',j,(1.28*q,.19*q,-6.96*q),(0,-.08*q,-.41*q),(.014,-.003))
    q=1-press(u,.302,.961)
    for j in (2,3):
        length=.725 if j==2 else .284
        draw_part(d,'grok',j,(-.08*q,.2*q,0),(-length*q,-length*q,.051*q))
def hinge(origin,rotation):
    p=np.asarray(origin)
    return mat(p-rotation@p,rotation)
def braid(d,u):
    # Each band is a continuous chain. Every joint inherits all previous
    # rotations. Ten radial hinge pins per lobe follow the two developed loops.
    h=1./DIES['llama_icon']['ratio']
    for i,s in enumerate((-1,1)):
        q=1-press(u,.025,.759)
        M=mat((s*.023*q,-.143*q,.022*q),(1.24*q,-s*.108*q,0))
        center=(s*.265,-.05*h,-.0415)
        for j in range(10):
            a=.742-j*tau/10
            axis=(-s*cos(a),h*sin(a),0)
            f=1-press(u,.04+j*.038,.572+j*.039)
            M=M@hinge(center,quat(axis,-s*f*(.54 if j%2 else .305)))
            with d.group(M[:3,3],M[:3,:3]):solid(d,'llama_icon_'+str(i*10+j))
def fold(d,u):
    # Two buckle mechanisms. The upper and lower faces rotate around an edge
    # shared with the driven centre segment, never around their own centroids.
    h=1/DIES['copilot']['ratio']
    for i,s in enumerate((1,-1)):
        q=1-press(u,.074*i,.683+i*.042)
        middle=(-s*.198,s*.113,-.0415)
        base=mat((-s*.14*q,-.066*q,-.347*q))@hinge(middle,ry(-s*1.59*q)@rz(-s*.16*q))
        for j in range(3):
            M=base
            if j!=1:
                f=1-press(u,.099+j*.063,.804+.061*j)
                ax=(0,s*h*(.25 if j==0 else -.01),-.0415)
                M=M@hinge(ax,rx(s*(-1 if j==0 else 1)*f*2.31))
            with d.group(M[:3,3],M[:3,:3]):solid(d,'copilot_'+str(i*3+j))
MOVES=dict(deepseek=jet,kimi=kimi,qwen=qwen,glm=rails,doubao=fan,minimax=wave,chatgpt=knot,claude=turbine,gemini=star,grok=blade,llama_icon=braid,copilot=fold)
def emblem(d,key,u,w,h):
    if u<=0 and key not in twin_motion.TWINS:return
    r=DIES[key]['ratio']
    scale=min(w/min(r,1.),h/min(1.,1/r))
    with d.group(scale=scale):
        forks(d,key,u)
        if key in twin_motion.TWINS:
            twin_motion.pair(d,key,u,DIES[key]['parts'],solid,pivot_cap)
            return
        # Fuse the cap at the mechanical stop, avoiding sub-pixel hairlines
        # between contacting pieces during the held shot.
        locked={'claude':.831,'gemini':.822,'glm':.861,'qwen':.835,
                'grok':.814,'chatgpt':.851,'deepseek':.864,
                'kimi':.862,'doubao':.842,'minimax':.906}.get(key,.881)
        if u>=locked:solid(d,key,{'deepseek':.074,'claude':.072}.get(key,.083))
        else:
            # When leaving the yoke, the leading pieces travel on the front
            # track. The fold crosses the silhouetted support without entering it.
            lift={'chatgpt':.351,'qwen':.401,'gemini':.135,'grok':.116}.get(key,0)
            level={'qwen':.046,'chatgpt':.094,'kimi':.106,'gemini':.056}.get(key,0)
            with d.group((0,level*(1-sm(.527,.756,u)),lift*(1-sm(.454,.737,u)))):
                MOVES[key](d,u)
