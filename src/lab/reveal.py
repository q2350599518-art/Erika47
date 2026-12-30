"""Single clock for the closing reel. The main plant, model carriers and rostrum
camera have separate namespaces; brand masters are read in plate coordinates."""
from .stage import *
from letterpress import type3,headline
from . import assembly,lens,powercity,cores,crossing

def support(d,k,w,h,u,side):
    r=assembly.DIES[k]['ratio']
    w,h=min(w,r*h),min(w/r,h)
    m=max(w,h)
    tone=R if side<0 else B
    high=FIRE if side<0 else COBALT
    foot=-.5*h-.06*m
    with d.group((0,foot,-.15*m),scale=m):
        with d.model(('carrier',side)) as make:
            if make:
                # A travelling yoke sits on a two-leg tower. Diagonals stay clear
                # of the white face. The drive extends DOWN out of the crown.
                d.box((0,-.036,-.01),(.525,.069,.251),(K,D,K))
                d.box((0,-.032,.118),(.421,.013,.016),tone)
                d.box((0,-.162,-.056),(.344,.212,.192),K)
                d.box((0,-.09,.056),(.221,.019,.039),GOLD)
                for s in [-1,1]:
                    d.beam((s*.117,-.054,-.05),(s*.225,-1.99,-.05),.051,K,.136)
                    d.beam((s*.087,-.092,-.03),(s*.176,-1.99,-.03),.011,tone,.021)
                    for j in range(6):
                        w=.125+.017*j;y=-.188-.281*j
                        d.beam((-w,y,-.05),(w,y,-.05),.025,K)
                        d.beam((s*w,y,-.05),(-s*(w+.011),y-.277,-.05),.016,K)
                    d.cyl((s*.186,-.047,.134),.028,.025,GOLD,8,(pi/2,0,0))
                    d.cyl((s*.186,-.047,.153),.014,.022,K,6,(pi/2,0,0))
                    d.box((s*.196,-.076,-.06),(.082,.111,.22),K)
        a=ease(.02,.75,u)
        for s in [-1,1]:
            ang=s*(1-a)*.924
            with d.group((s*.157,.004,0),(0,0,-ang)):
                d.box((0,.024,0),(.051,.116,.075),K)
                d.box((s*.004,.062,.028),(.074,.032,.081),(K,tone,K))
                d.box((s*.004,.044,.067),(.04,.012,.011),HONEY if u>.803 else tone)
        if u>0:
            d.box((0,-.031,.128),(.299*max(.001,a),.012,.013),high)
def double_press(d,t):
    # Matched drive timing and equal camera distance. Both meshes are built in
    # the scene, with the same extruded components and forks as the wide shot.
    with d.group((0,21,-17)):
        for side,k in zip((-1,1),PAIR):
            u=ramp(PAIR_START,PAIR_STOP,t)
            with d.group((side*4.55,0,0),(0,-side*.17,0)):
                support(d,k,4.875,4.875,u,side)
                assembly.emblem(d,k,u,4.875,4.875)
        with d.model('pair seam') as new:
            if new:
                d.box((0,0,2.15),(.25,15,.24),(K,D,K))
                for side in (-1,1):
                    d.box((side*.093,0,2.287),(.016,15,.021),GOLD)
                for k in range(-6,7):
                    d.cyl((0,k*.71,2.277),.041,.038,GOLD,6,(pi/2,0,0))
                    d.cyl((0,k*.71,2.299),.021,.021,K,6,(pi/2,0,0))

def crown(d,t):
    if PAIR_IN<=t<PAIR_OUT:return double_press(d,t)
    slots=DECK_SLOTS if t<lens.CUTS[-1][0] else SLOTS
    for k,(x,y,z,w,h,a,b) in slots.items():
        u=ramp(a,b,t)
        with d.group((x,y,z)):
            support(d,k,w,h,u,1 if x>0 else -1)
            if k in PAIR or (u and (k!="deepseek" or t>=11.85)):assembly.emblem(d,k,u,w,h)
def inscription(d,t):
    if t<13.318:return
    u=ease(13.318,14.066,t)
    with d.group((0,2.68-(1-u)*5.1,18.17),(-.376,0,0)):
        with d.model('front tie') as new:
            if new:
                d.box((0,0,-.29),(23.84,2.668,.566),(D,CAST,K))
                for s in (-1,1):
                    d.box((0,s*1.204,.022),(23.7,.066,.098),CAST)
                    d.box((0,s*1.135,.022),(22.91,.034,.107),GOLD)
                    d.box((s*11.585,0,.027),(.343,2.441,.086),D)
                    for j in (-1,1):
                        d.cyl((s*11.585,j*.823,.108),.117,.094,GOLD,8,(pi/2,0,0))
                        d.cyl((s*11.585,j*.823,.172),.062,.054,K,6,(pi/2,0,0))
                    for j in range(3):
                        d.box((s*(9.822+j*.46),0,.05),(.204,1.437,.124),R if s==-1 else COBALT,(0,0,-s*.35))
                    for j in range(4):d.box((s*(9.99+j*.61),-1.37,-.409),(.14,.52,.51),K)
        for i,c in enumerate('一代人有一代人的长征'):
            v=ease(13.536+i*.018,13.896+i*.018,t)
            x=(i-4.5)*1.845
            if v>0:
                with d.group((x,0,.113),(pi*.498*(1-v),0,0)):
                    d.box((0,0,-.058),(1.835,1.995,.099),K)
                    type3(d,c,(0,0,.009),1.58,1.61,W if i<8 else HONEY,size=486)
def world(d,t):
    lens.camera(d,t)
    # Draw both halves during a passage. No geometry mirrors a wordmark.
    for side in (-1,1):
        powercity.draw(d,t,side)
        cores.draw(d,t,side)
    crossing.draw(d,t)
    crown(d,t)
    inscription(d,t)
    if 2.93<t<5.84:
        d.overlay(K,.20*sm(2.93,3.45,t)*(1-sm(4.23,5.79,t)))
