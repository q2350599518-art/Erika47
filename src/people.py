"""Two jointed sleeves and separate palms. Targets can be shared by tools, handles and trays."""
from letterpress import *
def figure(d,t,kind=0,tilt=0,goggles=True):
    d.decal('body'+str(kind),(0,.79,0),.876,1.58)
    with d.group((-.027,1.495,.026),(0,0,tilt+.013*sin(3.7*t))):
        d.decal('head'+str(kind),(.007,.161,.01),.43,.487)
        if goggles:
            d.box((-.024,.151,.036),(.332,.051,.026),K,(0,0,-.09))
            d.box((.108,.133,.047),(.169,.077,.045),K,(0,0,-.107))
            d.box((.121,.14,.078),(.124,.044,.012),GOLD if not kind else GRAY,(0,0,-.107))
            d.box((.143,.144,.093),(.052,.037,.011),CREAM,(0,0,.397))
            d.box((-.011,.267,.026),(.337,.036,.034),A if not kind else L,(0,0,.087))
def sleeve(d,a,elbow,target,w=.108,side=1,light=W,hold=0,tilt=0):
    """Forearm terminates at the cuff. Each hand has an independently animated wrist angle."""
    target=np.array(target);elbow=np.array(elbow);a=np.array(a)
    wrist=target+np.array([-1.41*side*w,.048*w,-.23*w])
    for p,q,k in [(a,elbow,1),(elbow,wrist,.844)]:
        d.rod(p,q,w*1.021,w and K,12,w*k)
        d.rod(p+np.array([0,.41*w,.357*w]),q+np.array([0,.418*w,.352*w]),.577*w,(K,K,light),10,k*.55*w)
    d.ball(a,w*1.014,K,14);d.ball(elbow,w*1.026,K,14)
    for i,color in [(.652,K),(.734,light),(.842,K)]:
        d.rod(lerp(elbow,wrist,i),lerp(elbow,wrist,i+.077),w*.935,color,12)
    with d.group(target,rot=(0,0,tilt)):
        d.decal('glove',(-.281*w*side,0,w*.624),w*3.21*side,w*1.6,W)
        if hold>0:
            # Dark thumb and four articulated finger ridges close over the rim.
            for k in range(4):
                v=.41-k*.243;a=.27+.143*sin(pi*k/3)
                p=(w*.56*side,w*v,w*.646)
                q=(w*(.66+a)*side,w*(v-.272*hold),w*.695)
                d.rod(p,q,w*.111,K,8)
                d.rod(np.asarray(p)+(0,.014*w,.056*w),np.asarray(q)+(0,.029*w,.074*w),w*.074,light,8)
                d.rod(q,(q[0]-hold*w*.12*side,q[1]-.113*w,w*.48),w*.075,K,6)

