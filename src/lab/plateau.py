"""The two banks of the gorge, district cooling plants and power runs."""
from .works import *

def intake(d,key,accent,live,phase):
    # Three cooling designs share a cantilevered steel frame.
    pattern=(['ascend','thead','kunlun'].index(key) if key in ['ascend','thead','kunlun'] else ['nvidia','amd','tpu'].index(key))
    glow=accent if live else D
    with d.model(('air',pattern,glow)) as b:
        if b:
            for s in [-1,1]:
                if pattern==0:
                    for x in range(3):
                        r=3.68+x*.107
                        d.path([(s*3.12,3.66,1.74),(s*r,3.66,1.74),(s*r,.66,2.32),(s*3.25,.66,2.59)],.052,glow,8)
                        d.rod((s*r,.66,2.24),(s*r,.66,2.42),.076,D,8)
                elif pattern==1:
                    d.box((s*3.69,2.39,-.26),(.49,3.47,4.74),K)
                    for i in range(12):
                        yy=.858+i*.262
                        d.box((s*3.841,yy,-.26),(.231,.085,4.47),glow)
                        d.box((s*3.65,yy,2.16),(.43,.085,.096),glow)
                else:
                    for z in [2.,0.,-2.]:
                        d.cyl((3.61*s,1.95,z),.394,3.71,K,10)
                        for yy in (.49,3.37,3.76):
                            d.cyl((3.61*s,yy,z),.41,.068,glow,10)
                        d.path([(3.61*s,3.76,z),(3.61*s,4.04,z),(3.42*s,4.21,z),(2.36*s,4.21,z)],.132,K,10)
                        d.box((3.61*s,1.95,z+.397),(.08,2.74,.074),glow)
                for i in range(6):
                    d.rod((s*3.162,.93+i*.54,3.265),(s*3.162,.93+i*.54,3.292),.038,L if live else K,6)
            # Individual fibre ports set into a black rail.
            for x in range(14):
                xx=(x-6.5)*.374
                d.box((xx,.497,3.199),(.263,.094,.114),K)
                d.box((xx,.497,3.266),(.163,.048,.041),glow if x%5 or not live else L)
            d.box((0,.187,3.3),(7.58,.061,.059),glow)
    if live:
        for s in [-1,1]:
            for z in [-1.67,.35,2.27]:
                with d.group((s*2.67,4.748,z),(0,s*(phase*3.41+z),0)):
                    with d.model(('spinner',glow)) as go:
                        if go:
                            d.cyl(O,.535,.038,K,24)
                            for j in range(6):
                                with d.group(rot=(0,tau*j/6,0)):
                                    d.tri((.116,.029,-.063),(.447,.029,-.107),(.49,.029,.15),glow)
                            d.cyl((0,.032,0),.113,.03,glow,18)

def heat_sink(d,clr):
    """Hyperboloid plume tower, steel girdle and inclined support legs."""
    with d.model(('cooling tower',clr)) as yes:
        if not yes:return
        bands=[(0.,3.07),(1.02,3.19),(1.8,3.04),(3.03,2.71),(4.32,2.38),(5.4,2.15),(6.7,1.95),(7.93,1.89),(9.04,1.91),(10.18,2.06)]
        for i in range(36):
            a=tau*i/36;b=tau*(i+1)/36
            def at(h,r,u):return (r*cos(u),h,r*sin(u))
            d.beam(at(0,3.08,a),at(1.05,3.18,b),.145,clr)
            d.beam(at(0,3.08,b),at(1.05,3.18,a),.145,clr)
            for j in range(1,len(bands)-1):
                h,x=bands[j];hh,y=bands[j+1]
                d.quad(at(h,x,a),at(h,x,b),at(hh,y,b),at(hh,y,a),clr if i in [0,1,3,4,6,7,8,9,10,11,12,13] else K)
                if i%4==1:d.beam(at(h,x+.029,a),at(hh,y+.029,a),.039,D)
        for h,w,c in [(1.01,3.23,L),(1.3,3.16,K),(9.77,2.02,K),(10.186,2.131,L),(10.23,2.092,K)]:
            d.cyl((0,h,0),w,.078,c,48)
