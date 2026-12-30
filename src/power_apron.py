"""Lit cells, the UHV portal and two banks of edge lights sharing one flight path."""
from letterpress import *
from works import cable,truss
from power_country import PORTAL_X,PORTAL_Z,SPAN,SCALE
import iron_plate as plate

PITCH=31.
RISE=22.
ACROSS=25
UNIT=dataset("power")['unit_per_lamp']

def cell(d,side):
    dim,ink,hot,light=(WINE,R,FIRE,CREAM) if side<0 else (NAVY,B,COBALT,ICE)
    with d.model(('pwr.cell',side)) as new:
        if not new:return
        d.box((0,0,0),(PITCH,RISE,2.4),K)
        d.box((0,0,1.36),(PITCH-1.7,RISE-1.6,.6),dim)
        d.box((0,.39,1.79),(PITCH-4.,RISE-3.,.57),ink)
        d.box((0,.24,2.16),(PITCH-7.,RISE-6.,.42),hot)
        d.box((0,-.17,2.54),(16.3,8.72,.42),light)
        d.box((0,-.07,2.83),(2.11,9.18,.29),ink)
        d.box((0,8.64,2.22),(PITCH-3.6,1.13,.22),light)

def bank(d,side,amount):
    # Facing the projection plane, equal pitch and scale. The last cell is filled to scale.
    # Negative X sends the left wave from the common bus to the left edge.
    for row in range(ceil(amount/ACROSS)):
        cells=clamp(amount/ACROSS-row)*ACROSS
        with d.group((0,row*RISE,0)):
            if cells>=ACROSS-1e-7:
                with d.model(('pwr.full_row',side)) as new:
                    if new:
                        for i in range(ACROSS):
                            with d.group((i*side*PITCH,0,0)):cell(d,side)
            else:
                for i in range(ceil(cells)):
                    fill=clamp(cells-i)
                    if fill<.0001:continue
                    with d.group(((i-(1-fill)*.5)*side*PITCH,0,0),scale=(fill,1,1)):
                        cell(d,side)

def busbar(d,side):
    ink,light=(R,HONEY) if side<0 else (COBALT,ICE)
    with d.model(('pwr.copper',side)) as new:
        if not new:return
        d.box((0,-18,-2),(833,73,7),K)
        d.box((0,-19,2),(819,57,4),D)
        for y,c,w in [(8,CAST,6),(12,ink,5),(-32,CAST,8),(-31,ink,1.7)]:
            d.box((0,y,4),(817,w,2),c)
        for y,c,w in [(-5,ink,7),(-14,ink,4),(-22,ink,3)]:
            d.box((0,y,4),(809,w,2),c)
            d.box((0,y+1,5),(796,1.,1),light)
        for i in range(-6,7):
            x=i*64.7
            d.box((x,-9,6),(12,44,2),K)
            for y in (-22,2):
                d.cyl((x,y,7),3.8,2.2,GRAY,6,(pi*.5,0,0))
        for j in (-1,1):
            d.box((j*417,-25,.4),(24,96,3.2),K)
            for i in range(7):
                d.box((j*418,6-i*10,3),(32,5,2),CAST if i%2 else GRAY)

def lamps(d,t,vals):
    from powerline import lens
    k=sm(5.60,6.028,t)
    lift=ease(15.45,15.956,t)
    if k<.001 or lift>.999:return
    m=lens(t)
    # This local screen plate has the same spacing on both sides and remains rigid as
    # the camera cranes up above the generators beyond it.
    basis=platecam(d,m[:3],m[3:6],m[6],radians(m[7]),.132)
    dy=262*(1-k)+lift*626.
    with background(d,m[:3],basis,m[6],dist=9.3):
        with d.group((0,(-487.-dy)/108,0),scale=1/108):
            for side,val in zip((-1,1),vals):
                with d.group((side*472.,0,0)):
                    busbar(d,side)
                with d.group((side*100.,26.4,0)):
                    bank(d,side,val/UNIT)
    if 1049+dy<1098:
        d.sprite('',960,1049+dy,361,57,K)
        d.sprite('',960,1049+dy,345,51,CAST)
        d.sprite('',960,1049+dy,341,45,K)
        plate.legend(d,'每格 20 太瓦时',960,1049+dy,276,31,PAPER)
        for j in (-1,1):d.disk(960+j*156,1049+dy,4,GOLD,n=6)

WIRE=12.916
BEAM_Y=63.
WIRE_Y=54.24

def portal(d):
    """Common gantry with paired suspension strings and lattice members on four faces."""
    with d.model('pwr.portal') as new:
        if not new:return
        for s in (-1,1):
            x=20.26*s
            d.box((x,1.13,0),(7.8,2.26,7.8),CAST)
            d.box((x,2.21,0),(7.46,.27,7.46),R)
            for j in range(9):
                a,b=j*6.85,(j+1)*6.85
                r,q=3.41-.037*a,3.41-.037*b
                for i in (-1,1):
                    for k in (-1,1):
                        p=(x+r*i,a,r*k)
                        d.beam(p,(x+q*i,b,q*k),.43,K)
                        d.beam(p,(x-q*i,b,q*k),.19,FIRE if i*s<0 and k>0 else K)
                        d.beam(p,(x+q*i,b,-q*k),.217,A)
                        if k==1:d.beam((x+i*r,a,r+.21),(x+i*q,b,q+.21),.119,R)
                    d.beam((x-r,a,r*i),(x+r,a,r*i),.28,K)
                    d.beam((x+r*i,a,-r),(x+r*i,a,r),.28,K)
            for k in (-1,1):
                d.beam((x,47.95,k*1.43),(x-s*8.,61.37,k*1.41),.69,K)
                d.beam((x,54.36,k*1.42),(x+s*8.53,61.37,k*1.43),.61,K)
                d.beam((x,61.53,k*1.42),(x+s*6.47,72.68,k*.35),.46,K)
                d.beam((x+s*8.46,62.94,k*1.42),(x+s*6.47,72.68,k*.35),.38,K)
                d.beam((x,62.31,k*1.53),(0,65.8,k*1.58),.33,R)
            d.box((x+s*6.47,72.87,0),(.84,1.024,.83),FIRE)
            d.box((x+s*6.47,73.22,0),(.57,.39,.63),HONEY)
            # Ivory porcelain skirts and a suspended red conductor.
            xx=s*WIRE
            d.rod((xx,61.7,0),(xx,WIRE_Y,0),.27,K,7)
            for j in range(10):d.cyl((xx,60.87-.58*j,0),.624,.29,PAPER if j%2 else GRAY,8,r2=.43)
            d.box((xx,WIRE_Y+.3,0),(1.48,.38,1.18),GOLD)
            d.box((xx,WIRE_Y,0),(.836,.588,1.74),FIRE)
            d.box((xx,WIRE_Y,.417),(.428,.45,1.23),CREAM)
        for k in (-1,1):
            truss(d,0,61.54,k*1.56,58.6,3.75,K,22,.363,.77)
            d.box((0,61.5,k*1.56),(59.,.41,.94),A)
            d.box((0,61.32,k*1.56),(58.,.122,.94),R)
        d.box((0,62.08,0),(58.73,.94,3.42),K)
        d.box((0,65.45,0),(58.73,.48,3.42),K)
        for j in range(-10,11):
            d.box((j*2.75,62.2,0),(.376,.76,4.026),CAST)
        d.box((0,63.64,1.968),(7.1,4.68,.54),D)
        d.box((0,63.73,2.24),(6.59,4.1,.13),K)
        for j in (-1,1):
            d.box((j*2.99,63.65,2.32),(.169,3.97,.11),GOLD)
            d.cyl((j*2.387,64.934,2.35),.245,.18,GRAY,6,(pi*.5,0,0))
        for j in range(4):
            d.box((-1.5+j,63.66,2.34),(.461,2.13,.144),R,(0,0,-.49))

def lines(d,t,year):
    for j in range(5,-1,-1):
        z=PORTAL_Z-j*SPAN
        start=2008.6+(5-j)*.665
        if year<start:continue
        s=sm(start,start+.97,year)
        with d.group((PORTAL_X,-32*(1-s),z),scale=SCALE):
            portal(d)
        if j==5 or s<=.05:continue
        for k in (-1,1):
            x=PORTAL_X+k*WIRE*SCALE
            v=np.linspace(0,s,21)
            arc=[(x,WIRE_Y*SCALE-6.91*a*(1-a),z-SPAN*(1-a)) for a in v]
            d.path(arc,.106,FIRE,6)
            d.path([(xx,yy+.084,zz) for xx,yy,zz in arc],.049,CREAM,6)
            for m in range(8):
                a=m/8.
                if a>=s:continue
                y=WIRE_Y*SCALE-6.91*a*(1-a)
                d.box((x,y,z-SPAN*(1-a)),(.316,.33,.47),HONEY)
            a=(t*1.31)%1
            d.box((x,WIRE_Y*SCALE-6.91*a*(1-a),z-SPAN*(1-a)),(.227,.416,1.31),CREAM)

def merge(d,t):
    """The two wires descend into the original runway. Lamps share a common 10.2 pitch."""
    with d.model('pwr.descending') as new:
        if new:
            for k in (-1,1):
                x=k*WIRE
                for m in range(10):
                    z=-21.4+m*10.2
                    def row(u):
                        w=z+10.2*u
                        y=.284+.27*(w+21.4)-.51*u*(1-u)
                        return (x,y,w)
                    pts=[row(i*.125) for i in range(9)]
                    radius=.046+.021*m
                    d.path(pts,radius,FIRE if m>=2 else HONEY,6)
                    d.path([(x,h+radius*.73,w) for x,h,w in pts],radius*.451,CREAM if m<4 else HONEY,5)
                    x0,h,z0=row(0)
                    d.box((x0,h,z0),(.681,.332,.699),FIRE if m>=2 else HONEY)
                    d.box((x0,h+.118,z0+.062),(.479,.261,.626),CREAM)
                    if m not in (5,8):continue
                    with d.group((k*19.73,0,z),scale=(k,1,1)):
                        n=8
                        for j in range(n):
                            a,b=(h+4.37)*j/n,(h+4.37)*(j+1)/n
                            r,q=1.87-1.47*j/n,1.87-1.47*(j+1)/n
                            for s in (-1,1):
                                for p in (-1,1):
                                    d.beam((s*r,a,r*p),(s*q,b,p*q),.18,K)
                                    d.beam((s*r,a,r*p),(-s*q,b,p*q),.08,R if p==1 else K)
                                    d.beam((s*r,a,r*p),(s*q,b,-p*q),.086,A)
                        d.beam((0,h+2.8,0),(-7.46,h+2.8,0),.33,K)
                        d.beam((0,h+4.67,0),(-7.46,h+2.8,0),.253,A)
                        d.beam((0,h-1.11,0),(-5.92,h+2.8,0),.23,K)
                        for j in range(7):d.cyl((-6.814,h+.32+.32*j,0),.373,.176,PAPER if j%2 else CAST,7)
                        d.rod((-6.814,h,0),(-6.814,h+2.8,0),.119,GOLD,7)
    if t<16.605:sweep(d,t)

def sweep(d,t):
    # The reverse side of the last web occludes the join for less than one frame.
    if not 16.4888<=t<16.602:return
    v=ramp(16.50,16.598,t)
    y=1180-1370*v
    d.poly([(-10,-5),(1930,-5),(1930,y-28),(-10,y+26)],K)
    if y>-38:
        for dy,w,c in [(-157,62,D),(-171,7,CAST),(-26,8,A),(-8,13,K)]:
            d.line((-10,y+25+dy),(1930,y-29+dy),w,c)
