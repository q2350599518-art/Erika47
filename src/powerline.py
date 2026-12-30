"""Power, 18 s. Fixed unit of 20 TWh in each lit module, both industrial districts."""
from letterpress import *
from power_country import *
import power_contact as contact
import iron_plate as plate

CUTS=[1.6,2.9,16.5]

SERIES=dataset("power")
VALUES={int(y):(cn,us) for y,cn,us in SERIES['rows']}
UNIT=SERIES['unit_per_lamp']
FIRST,LAST=min(VALUES),max(VALUES)
assert len(VALUES)==LAST-FIRST+1 and min(y for y,(cn,us) in VALUES.items() if cn>us)==2011

# Each mark is the instant by which the corresponding split flap has come to rest.
# The two long detents either side of the meeting are 2010 and 2011.
MARKS=[(4.71,1949),(5.43,1969),(6.06,1985),(7.35,1995),(8.10,2000),
       (8.98,2005),(9.825,2008),(10.235,2009),(10.90,2010),(12.27,2011),
       (12.97,2012),(13.60,2016),(14.276,2021),(14.874,2025)]

def dates(t):
    if t<=MARKS[0][0]:return 1949,1949,0.
    for (a,y),(b,z) in zip(MARKS,MARKS[1:]):
        if t<b:
            span=(b-a)/(z-y)
            v=(t-a)/span
            now=int(v)
            fade=min(.147,span*.68)
            if y==2010:fade=.71
            if y==2009:fade=.36
            return y+now,y+now+1,sm(1-fade/span,1,v-now)
    return LAST,LAST,0.

def load(t):
    year,after,p=dates(t)
    if year<FIRST:return year,after,p,None
    vals=lerp(VALUES[year],VALUES[after],p)
    return year,after,p,tuple(vals)

def lens(t):
    if t<1.6:
        return F.track(t,[(0,0,19,110,0,16,0,40,0),(1.97,0,17,104,0,15,0,39,0)])
    eye=WINDOW
    if t<=4.49:
        v=F.track(t,[
            (2.9,-.062,1.221,-.414,-.142,.786,-.847,38,-4.32),
            (3.176,-.041,1.211,-.353,-.185,.843,-.85,40,-3.42),
            (3.564,.027,1.028,-.192,-.182,1.01,-.841,43,-2.66),
            (3.942,.034,1.017,-.116,-.151,1.113,-.852,43,-2.19),
            (4.369,.036,1.089,.081,-.162,1.114,-.887,43,-1.64),
            (4.49,.041,1.20,.712,-.12,1.11,-.81,43,-.86),
            (4.67,.15,1.61,4.429,0,1.16,-.38,43,-.16)])
        v[:3]+=eye;v[3:6]+=eye
        return v
    h=WINDOW[0];z=WINDOW[2]
    return F.track(t,[
        (4.369,h+.036,1.089,z+.081,h-.162,1.114,z-.887,43,-1.64),
        (4.49,h+.041,1.20,z+.712,h-.12,1.11,z-.81,43,-.86),
        (4.67,h+.15,1.61,z+4.429,h,1.16,z-.38,43,-.16),
        (4.97,h+1.63,4.76,z+19.6,h+1.04,1.19,z-.28,43,.7),
        (5.38,h+15.26,12.43,67,h+11.82,4.65,0,42.1,.34),
        (5.84,-4.12,18.86,103,-4.12,12.61,0,40.1,0),
        (6.15,0,19.21,110,0,13.26,0,40,0),
        (8.86,0,22.14,112,0,12.5,0,40,0),
        (10.8,0,24.6,114,0,11.71,0,39.87,0),
        (12.32,0,25.02,114.3,0,11.65,0,39.87,0),
        (13.1,0,25.9,116.1,0,11.5,0,40,0),
        (14.86,0,39.8,130.,0,4.66,0,40,0),
        (15.46,0,40.4,130.8,0,4.43,0,40,0),
        (15.84,-4.2,38.67,110.,-6.9,8.43,0,40.12,1.44),
        (16.224,PORTAL_X+.52,28.2,61.31,PORTAL_X+.21,16.87,-1.8,44,3.15),
        (16.50,PORTAL_X,24.58,PORTAL_Z,PORTAL_X,18.,4.,47,0),
        (16.7,PORTAL_X,23.18,13.42,PORTAL_X,13.,-12.,47,0)])

def district(d,t,year):
    m=lens(t)
    near=.0017 if t<4.54 and t>2 else .021 if 4.54<=t<5.12 else .138
    d.camera(m[:3],m[3:6],m[6],radians(m[7]),near,1200)
    d.sky(K)
    d.sun((-.54,.77,.31))
    if t>=2.9 and t<4.483:
        with d.group(WINDOW):interior(d,t)
        return
    village(d,t)
    if 4.48<=t<4.715:return
    harbour(d,t)
    china(d,t,year)
    # The dividing pylon remains present on both sides of the generational cutaway.
    with d.group((0,0,31),scale=.312):
        with d.model('flight.pylon') as yes:
            if yes:F.pylon(d)
    with d.model('pwr.separator') as yes:
        if yes:
            for j in (-1,1):
                for y,x in [(59,14),(72,10),(86,14)]:
                    cable(d,(j*x*.312,y*.312,31),(j*66.,y*.312-7.5,36),6.53,.071,K,23)
    if year>=2008:
        from power_apron import lines
        lines(d,t,year)

def scene(d,t):
    if 1.6<=t<2.9:
        return contact.breaker(d,t)
    if t>=16.5:
        from skyward import runway
        runway(d,t-18)
        if t<17.475:
            from power_apron import merge
            merge(d,t)
        return
    y,n,p,vals=load(t)
    district(d,t,float(F.track(t,MARKS)[0]))
    if t<.265:
        dusk=1-sm(0,.26,t)
        d.overlay(K,dusk)
        d.disk(440,734,13,FIRE,dusk*.12,n=12)
        d.disk(440,734,6,HONEY,dusk*.33,n=10)
        d.disk(440,734,2.8,CREAM,dusk,n=8)
    lift=sm(1.225,1.64,t) if t<2 else 1-sm(4.82,5.236,t)+sm(15.51,15.987,t)
    if t>5.6 and t<16.075:
        from power_apron import lamps
        lamps(d,t,vals if vals is not None else (0,0))
    if vals is not None:
        shown=VALUES[n if p>=.4475 else y]
        cn,us=map(lambda x:format(x,',.0f'),shown)
        plate.header(d,y,n,p,cn,us,'年发电量 · 太瓦时',lift)
    else:
        plate.header(d,y,n,p,'','','年发电量',lift)
    if t>=16.29:
        from power_apron import sweep
        sweep(d,t)
