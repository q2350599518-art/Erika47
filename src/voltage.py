"""An incandescent work light and the plan of an aircraft."""
from letterpress import *
def drawing(d):
    """A child's plan view, pencil construction lines and incomplete hatching on ivory paper."""
    with d.group((-.121,.775,-.795),(0,.161,0)):
        d.box(O,(.348,.002,.25),W)
        with d.model('airplane sketch') as new:
            if not new:return
            for x in [-.103,.009,.122]:d.box((x,.0017,0),(.00064,.0004,.21),L)
            d.box((0,.0017,0),(.312,.0004,.00068),GRAY)
            for s in [-1,1]:
                line=[(.124,.004),(.103,.014),(.048,.015),(-.021,.1),(-.046,.102),(-.003,.014),(-.074,.008),(-.107,.038),(-.124,.037),(-.106,.004),(-.121,0)]
                d.path([(x,.0024,z*s) for x,z in line],.00111,K)
                d.path([(-.015,.0026,.017*s),(-.033,.0027,.086*s)],.00063,GRAY)
                for j in range(5):
                    d.rod((-.009-.005*j,.0027,s*(.018+.013*j)),(.018-.0091*j,.0027,s*(.017+.013*j)),.00047,K)
            d.rod((.121,.0024,0),(.101,.0024,0),.004,K,12,r2=.013)
            d.path([(.013,.0029,0),(.081,.0029,.002)],.0029,K)
            for i in range(3):d.box((-.13,.0029,.092-.006*i),(.034-i*.007,.001,.002),R)
            for x in (-.121,.124):d.rod((x,.0023,-.081),(x,.0023,-.066),.000731,K)
            d.rod((-.121,.0024,-.073),(.124,.0024,-.073),.000601,GRAY)
def bulb(d,on):
    with d.model(('worker.light',on)) as fresh:
        if not fresh:return
        # Tinned reflector, ceramic socket, glass envelope, coiled filament.
        d.rod((0,2.91,0),(0,.574,0),.031,K)
        for s in (-1,1):
            d.beam((0,.712,0),(s*.63,.216,0),.034,K)
        d.cyl((0,.263,0),.691,.312,K,30,r2=.217)
        d.cyl((0,.208,.0),.693,.062,R,30,r2=.659)
        d.cyl((0,.423,0),.159,.403,D,14)
        for i in range(4):d.cyl((0,.298+i*.086,0),.183,.041,HONEY,14)
        d.cyl((0,.106,0),.121,.252,K,13)
        for i in range(4):d.cyl((0,.065+i*.042,0),.132,.017,HONEY,16)
        d.ball((0,-.163,0),(.259,.294,.263),K,20)
        d.ball((0,-.163,.048),(.232,.263,.256),CREAM if on else CAST,20)
        filament=[(-.104,.022,.275),(-.106,-.189,.285),(-.056,-.162,.286),(-.012,-.234,.31),(.064,-.137,.289),(.107,-.169,.286),(.093,.014,.274)]
        d.path(filament,.014,FIRE if on else GOLD)
        if on:
            for i in range(7):
                a=-.386-i*.386
                d.beam((.406*cos(a),-.209+.389*sin(a),.031),(.612*cos(a),-.209+.589*sin(a),.031),.032,HONEY)

