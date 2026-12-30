"""Near-field structural members at the three industrial edits.
Use the coordinates of the original 1920-unit rostrum, independent of render size.
"""
from letterpress import *
def web(d,t,cut,speed,shear,style):
    x=960-(t-cut)*speed
    if x<-1300 or x>3180:return
    def point(h,y):return x+h+shear*(540-y),y
    def rod(a,b,w,k):d.line(point(*a),point(*b),w,k)
    def strip(p,w,k):
        d.poly([point(p-w/2,-1),point(p+w/2,-1),point(p+w/2,1081),point(p-w/2,1081)],k)
    def stud(p,y):
        u,v=point(p,y)
        d.disk(u,v,43,K,n=8)
        d.disk(u,v,30,CAST,n=6)
        d.disk(u,v,13,GOLD,n=6)
    strip(0,2220,K)
    for s in (-1,1):
        strip(s*1073,87,CAST)
        strip(s*1043,12,GOLD)
        strip(s*1015,19,D)
        strip(s*998,8,GRAY)
    if style==0:
        # The hook assembly visibly rides across the near side of the overhead crane.
        for s in (-1,1):
            strip(s*649,498,D)
            rod((s*362,10),(s*894,1090),77,CAST)
            rod((s*462,5),(s*994,1082),18,GOLD)
            strip(s*496,110,K)
            strip(s*446,19,A)
            for j in range(4):stud(494*s,112+j*282)
        strip(0,856,CAST)
        strip(0,619,D)
    elif style==1:
        # A laminated bridge gusset at the boundary between the two power districts.
        strip(0,1801,D)
        for k in (-1,1):
            rod((k*830,-104),(-k*830,1229),208,K)
            rod((k*777,-109),(-k*875,1222),16,CAST)
            strip(k*823,161,K)
            strip(k*754,12,GOLD)
            for j in range(5):stud(823*k,70+j*234)
        d.disk(x,540,156,K,n=28)
        d.disk(x,540,119,CAST,n=28)
        d.disk(x,540,91,K,n=24)
        d.disk(x,540,68,GOLD,n=6)
        d.disk(x,540,36,K,n=6)
    else:
        # Counterbored drive shaft carried past the lens by the fixture.
        d.disk(x,538,907,D,n=64)
        for r,c in [(724,CAST),(713,K),(559,D),(471,GOLD),(456,K),(356,CAST),(328,K)]:
            d.disk(x,538,r,c,n=72)
        for i in range(20):
            a=pi*i*.1+t*6
            u=x+624*cos(a);v=538+624*sin(a)
            d.disk(u,v,33,CAST,n=8)
            d.disk(u,v,20,K,n=6)
        d.disk(x,538,216,D,n=6)
        d.disk(x,538,157,K,n=6)
        d.disk(x,538,48,GOLD,n=6)

