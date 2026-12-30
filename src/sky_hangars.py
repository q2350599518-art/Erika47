"""The production's original airfield buildings, isolated from the old edit."""
from letterpress import *
def hangar(d):
    with d.model('sky:hangar') as make:
        if not make:return
        d.box((0,3.826,-8),(31,7.64,16),K)
        d.box((0,3.812,.024),(29,7.615,.066),D)
        for sg in (-1,1):
            a=(0,11,.01);b=(16*sg,7.728,.01)
            d.tri(a,b,(0,7.728,.01),CAST)
            d.quad(a,b,(16*sg,7.728,-16),(0,11,-16),GRAY)
            d.beam(a,b,.316,K)
            d.beam((0,11.235,.271),(16*sg,7.969,.271),.167,PAPER)
            d.beam((0,7.558,.129),(16*sg,7.558,.129),.314,K)
            d.box((14*sg,3.662,.223),(4.21,7.324,.312),CAST)
            for j in range(8):
                x=j*2*sg;y=10.971-j*.396
                d.beam((x,y,.196),(x,7.478,.196),.127,K)
                d.beam((x,y,.191),(x+sg*2,7.478,.191),.159,K)
                d.beam((x,6.601,.225),(x+sg*1.812,6.601,.225),.632,GRAY if j%3 else L)
            for j in range(10):
                x=(12+j*.402)*sg
                d.box((x,3.692,.431),(.316,7.271,.115),D if j%3 else GRAY)
            d.box((11.771*sg,3.639,.484),(.272,7.278,.211),R)
            d.box((9.362*sg,.607,-.41),(4.144,1.214,1.192),CAST)
            for j in range(5):
                d.box((12.431*sg,.315+j*.572,.564),(.348,.277,.029),GOLD,(0,0,-.151*sg))
def tower(d):
    with d.model('sky:tower') as make:
        if not make:return
        d.box((0,6.3,0),(3.1,12.6,3.68),(K,CAST,GRAY))
        for i in range(5):
            d.box((0,2+i*1.716,.416),(3.16,.858,3.061),K)
            d.box((0,2+i*1.716,0),(3.122,.325,3.699),PAPER)
        for h,w,k,c in [(12,3.1,.377,K),(12.52,2.711,.713,CAST),(12.96,3.456,.273,K),(13.97,2.775,1.832,GRAY),
                        (14.884,3.36,.281,R),(15.13,3.531,.213,K),(15.46,1.773,.478,CAST)]:
            d.cyl((0,h,0),w,k,c,12,r2=w*(1.151 if h==13.97 else 1))
        for i in range(12):
            a=tau*i/12
            d.rod((2.775*cos(a),13,2.775*sin(a)),(3.186*cos(a),14.981,3.186*sin(a)),.069,K,7)
            d.rod((3.428*cos(a),12.94,3.428*sin(a)),(3.428*cos(a),13.68,3.428*sin(a)),.039,K,6)
            b=a+tau/12
            d.rod((3.428*cos(a),13.68,3.428*sin(a)),(3.428*cos(b),13.68,3.428*sin(b)),.049,K,6)
        for i in [-1,0,1]:
            d.cyl((i,16.147,0),.062,6-abs(i)*2,K,8)
        d.ball((0,19.16,0),.153,R)
