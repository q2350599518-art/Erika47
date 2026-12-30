"""Relay of hands • cut-paper cutouts, articulated arm and wrist."""
from letterpress import *
from flight import patch
def washer(d,x,y,z,r,c,n=40,dep=.006):
    d.cyl((x,y,z-.5*dep),r,dep,c,n,(pi/2,0,0))
def hexhead(d,x,y,z,r):
    washer(d,x,y,z,r,(K,CAST,HONEY),6,.38*r)
    washer(d,x,y,z+r*.018,r*.527,K,6,.017*r)

def shell(d,points,z,c,depth=.0,edge=K):
    p=[(x,y,z) for x,y in points]
    if depth:
        for a,b in zip(p,p[1:]+p[:1]):
            d.quad((a[0],a[1],z-depth),(b[0],b[1],z-depth),b,a,edge)
    patch(d,p,c)
def coat(d,a,b,c,r,role):
    now=role==3
    # Faceted cloth with folds following a two-bone IK chain.
    a,b,c=map(np.asarray,(a,b,c))
    col=(TINT,W,CAST,ICE)[role]
    for j,(p,q) in enumerate(((a,b),(b,c))):
        d.rod(p,q,r*1.07,K,10,r*(1.04 if not j else .83))
        top=(0,r*.21,r*.382)
        d.rod(p+top,q+top,r*.733,(K,col,col),10,r*(.718 if not j else .577))
        d.rod(p+(0,r*.7,r*.54),q+(0,r*.59,r*.5),r*.149,col,6,r*.064)
        for k in range(3):
            s=.64+.094*k if not j else .19+.088*k
            d.rod(lerp(p,q,s),lerp(p,q,s+.024),r*(1.07 if not j else 1.012),K,10,r*.928)
    d.ball(b,r*1.065,K,12);d.ball(a,r*1.06,K,12)
    # Double seams follow the silhouette and the elbow crease.
    v=unit(c-b);e=unit(np.cross((0,0,1),v))
    for u in (.04,.21):
        p=lerp(b,c,u)+e*.29*r+np.array((0,0,r*.995))
        d.beam(p,p+v*.067-e*.51*r,.006,K)
    collar=c-.036*v
    d.rod(collar,c+.009*v,r*.92,K,12,.84*r)
    d.rod(collar+.006*v,collar+.017*v,r*.94,R if now else GOLD,12)
    d.rod(lerp(a,b,.19),lerp(a,b,.246),r*1.073,K,10)
    d.rod(lerp(a,b,.198),lerp(a,b,.229),r*1.082,L if now else A,10)
    for i,k in enumerate((.68,.76,.844)):
        d.rod(lerp(b,c,k),lerp(b,c,k+.08),r*.986,(K,col,K)[i],12,r*.897)



