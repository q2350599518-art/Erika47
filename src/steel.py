from works import *
def man(d,t,mod=0,hand=(.67,1.20,.26),pose=0,look=0,goggles=False):
    """Gloved hand remains registered with the control as worker changes role."""
    h,b='head'+str(mod),'body'+str(mod)
    d.decal(b,(0,.79,0),.876,1.58)
    tilt=look+.018*sin(3.7*t)
    with d.group((-.027,1.495,.026),(0,0,tilt)):
        d.decal(h,(.007,.161,.01),.43,.487)
        if goggles:
            d.box((-.024,.151,.036),(.332,.051,.026),K,(0,0,-.09))
            d.box((.108,.133,.047),(.169,.077,.045),K,(0,0,-.107))
            d.box((.121,.14,.078),(.124,.044,.012),GOLD,(0,0,-.107))
            d.box((.143,.144,.093),(.052,.037,.011),CREAM,(0,0,.397))
            d.box((-.011,.267,.026),(.337,.036,.034),A,(0,0,.087))
    shoulder=(-.25,1.34,.11);elbow=(.005,1+.13*pose,.21)
    hx,hy,hz=hand
    # Two cel-shaded sleeves and the hand silhouette.
    wrist=(hx-.18,hy+.003,hz)
    for a,b_ in [(shoulder,elbow),(elbow,wrist)]:
        d.rod(a,b_,.119,K,10,.085)
        d.rod(np.array(a)+(0,.038,.036),np.array(b_)+(0,.03,.042),.081,(K,K,W),10,.06)
    d.ball(elbow,.102,K,12)
    for k in [.27,.75,.81]:
        d.rod(lerp(elbow,wrist,k),lerp(elbow,wrist,k+.052),.091,W if k==.75 else K)
    d.decal('glove',(hx-.055,hy,hz+.103),.349,.173,W,(0,0,-.093-.15*pose))
    with d.group((.337,1.106,.08),(0,0,.46+pose*.12)):
        d.decal('glove',(.083,.01,.058),.295,.145)
def ingot(d,accent=R):
    with d.model(('ingot',accent)) as m:
        if not m:return
        # drafted ingot body and stepped chamfered top rim
        def pts(w,h,b):
            return [(-w+b,h),(-w,h-b),(-w,-h+b),(-w+b,-h),(w-b,-h),(w,-h+b),(w,h-b),(w-b,h)]
        top=None
        for ht,hh,ww,bev,cs in [(0,.456,1.158,.078,K),(.067,.491,1.222,.085,(K,D,K)),(.548,.533,1.28,.09,(K,K,W)),(.593,.532,1.28,.093,K),(.671,.49,1.235,.084,W)]:
            q=[(x,ht,z) for x,z in pts(ww,hh,bev)]
            if top:
                for j in range(8):d.quad(top[j-1],top[j],q[j],q[j-1],cs if ht!=.548 or j not in (0,4) else (W,L,W))
            top=q
        d.mesh(top,[tuple(range(8))],W)
        for j in [-1,1]:
            d.box((j*1.064,.675,0),(.029,.009,.972),K)
            d.box((j*1.104,.675,0),(.011,.009,.972),K)
            d.box((j*1.091,.308,.52),(.045,.497,.025),K,(-.084,0,0))
def grip(d,t,ct=K,shade=R):
    # pivot pins, parallelogram jaws, pulley cheeks
    with d.model(('tongs',ct,shade)) as yes:
        if not yes:return
        for a in [-1,1]:
            x=.57*a
            d.beam((x,-.1,0),(.31*a,-1.011,0),.111,ct,.29)
            d.beam((-.21*a,.79,0),(x,-.11,0),.132,ct,.25)
            d.beam((.26*a,-1.016,0),(.135*a,-.875,0),.136,ct,.3)
            d.beam((.49*a,-.15,.147),(.29*a,-.872,.147),.016,shade)
            for y,xx in [(-.085,x),(.79,-a*.206)]:
                d.rod((xx,y,-.212),(xx,y,.218),.127,ct,16)
                d.rod((xx,y,.224),(xx,y,.236),.065,W,16)
                d.rod((xx,y,.24),(xx,y,.26),.046,K,6)
        d.box((0,.802,0),(.66,.115,.27),ct)
        d.rod((0,.865,0),(0,1.26,0),.086,ct)
        arc(d,(0,1.34,0),.205,.075,ct,-pi*.44,pi*1.68,24)
        d.rod((.169,1.24,0),(.15,1.87,0),.079,ct)
        d.box((.169,1.999,0),(.61,.45,.34),ct)
        for i in range(4):d.box((-.025+i*.124,2.,.178),(.047,.351,.014),shade,(0,0,-.4))
        for i in [-1,1]:d.rod((.16+.199*i,2.,0),(.16+.38*i,11.,0),.029,ct)

