"""A pair of computer cities on one ground plan. Scale in metres."""
from .works import *
from .plateau import intake,heat_sink
CN=['ascend','thead','kunlun','deepseek','kimi','qwen','doubao','glm','minimax']
US=['nvidia','amd','tpu','chatgpt','claude','gemini','grok','llama','copilot']
def badge(d,key,pos,w,h,c=W,rot=O,relief=0):
    key={'ascend':'hwb','tpu':'gtpu','thead':'alihead'}.get(key,key)
    name='logos/'+key
    tx=d.image(name);s=min(w/tx.width,h/tx.height)
    with d.group(pos,rot):
        if relief:
            for j in [5,4,3,2,1]:d.decal(name,(-.06*j,0,-relief*j/5),s*tx.width,s*tx.height,K)
        d.decal(name,O,s*tx.width,s*tx.height,c)
def tread(d,shade):
    with d.model(('unitRack',shade)) as bake:
        if not bake:return
        d.box((0,1.27,0),(.83,2.54,1.02),(K,D,K))
        d.box((0,1.27,.516),(.77,2.44,.02),K)
        for i in [-1,1]:d.box((i*.39,1.26,.53),(.036,2.47,.02),shade)
        for j in range(12):
            d.box((-.11,.21+j*.19,.541),(.44,.032,.018),D if j%3 else shade)
            d.box((.258,.21+j*.19,.548),(.069,.044,.021),W if j%5==0 else shade)
        d.box((0,2.55,0),(.77,.035,.95),shade)
        for i in range(3):d.box((0,2.575,-.34+i*.32),(.71,.04,.18),K)
def silicon(d,clr):
    with d.model(('cpu',clr)) as bake:
        if not bake:return
        d.box(O,(3.6,.21,3.45),K)
        d.box((0,.14,0),(3.25,.2,3.12),clr)
        d.box((0,.26,0),(2.86,.11,2.84),K)
        for j in [-1,1]:
            d.box((0,.325,.59*j),(1.56,.19,1.12),W if clr!=D else D)
            for i in range(4):d.box((j*1.104,.38,.93-i*.62),(.38,.21,.48),W if clr!=D else K)
            for i in range(17):
                d.box((j*1.7,.12,i*.174-1.39),(.2,.06,.09),W if clr!=D else D)
                d.box((i*.174-1.39,.12,j*1.59),(.09,.06,.21),W if clr!=D else D)
def station(d,key,clr,active=True,raise_=1,show=True):
    face=clr if active else D
    with d.model(('station',clr,active)) as b:
        if b:
            d.box((0,.2,0),(7.45,.85,6.55),K)
            d.box((0,2.3,0),(7.05,3.85,5.92),(D,K,K))
            for j in [-1,1]:
                for k in range(9):
                    d.box((j*3.55,2.5,2.74-k*.59),(.22,3.6,.189),face)
                d.box((3.28*j,2.32,3.07),(.37,3.53,.39),K)
                d.box((3.32*j,2.54,3.29),(.13,3.12,.04),face)
                d.box((2.996*j,2.2,3.17),(.047,2.71,.02),W if active else K)
                for z in [-1.67,.35,2.27]:
                    d.cyl((2.67*j,4.42,z),.75,.28,face,24)
                    d.cyl((2.67*j,4.59,z),.68,.067,K,24)
                    d.cyl((2.67*j,4.65,z),.51,.06,D,24)
                    for i in range(5):d.box((2.67*j,4.7,z),(1.13,.03,.137),K,(0,i*pi/5,0))
                for i in range(3):
                    d.path([(j*3,2.54,0),(j*(3.76+.13*i),1.44,0),(j*(3.76+.13*i),.16,1.78)],.069,face)
                for k in range(7):
                    d.box((j*3.04,1.38+.253*k,3.175),(.122,.07,.065),face)
            for i in range(25):
                x=-2.83+i*.236;d.box((x,.82,3.136),(.133,.47,.19),D if i%6 else face)
            d.box((0,1.14,3.11),(5.8,.06,.04),face)
            d.box((0,2.443,3.012),(6.07,2.32,.15),K)
            d.box((0,3.91,3.086),(6.44,.087,.27),W if active else K)
            d.box((0,4.28,0),(7.25,.18,5.7),K)
            for i in range(8):
                d.box((0,4.39,-2.58+i*.74),(4.22,.065,.08),face)
    intake(d,key,clr,active,d.t)
    if show and active:badge(d,key,(0,2.43,3.136),5.71,1.99,W)
    with d.group((0,3.59+.93*raise_,.12)):silicon(d,face)
    if raise_<.998:
        for j in [-1,1]:d.box((j*(1.05+1.86*raise_),4.535,0),(2.1*(1-raise_),.34,4.3),K)
def hall(d,clr):
    with d.model(('shed',clr)) as make:
        if not make:return
        d.box((0,1.7,0),(8,3.4,6),K)
        for j in range(7):
            x=-3.55+1.18*j
            d.box((x,1.79,3.04),(.88,2.86,.2),D)
            for k in range(5):d.box((x,.7+.46*k,3.17),(.66,.089,.052),clr if j%2 or k%3 else W)
            d.box((x,3.5,0),(.86,.23,5.6),clr)
            for k in range(4):d.cyl((x,3.7,1.85-k*1.23),.422,.34,K,8)
def bridge(d,clr):
    with d.model(('bridgeFinal',clr)) as bake:
        if bake:
            truss(d,0,3.52,0,64,.85,K,52,.1,1.2)
            d.box((0,4.5,0),(64,.22,1.45),K)
            for i in range(-4,5):
                d.box((7.56*i,2,0),(.53,4,1.33),K)
                d.box((7.56*i-.26,1.32,.7),(.13,4,.125),clr)
                d.box((7.56*i,3.4,0),(1.6,.33,1.52),K)
                d.box((7.56*i,5.71,0),(.085,2.34,.12),K)
                d.box((7.56*i,6.8,0),(1.25,.11,.14),K)
                cable(d,(7.56*i,6.73,0),(7.56*i+7.56,6.73,0),.32,.037)
def vista(d,clr,side):
    rng=random.Random(49 if side<0 else 26)
    with d.model(('scape',side)) as bake:
        if bake:
            for i in range(85):
                x=rng.uniform(8.,88);z=rng.uniform(-108,-68);h=rng.uniform(3,9.5);w=rng.uniform(1.,5.)
                d.box((x,.5*h-1.8,z),(w,h+3,w),K)
                if i%4==1:
                    d.box((x,h-1.8,z),(w*.69,h*.3,w*.73),K)
                    d.box((x,h*1.17-1.8,z),(.15,3.2,.17),K)
                for j in range(i%5):
                    d.box((x,h-2.21-j*.52,z+w*.508),(w*.78,.145,.04),clr)
            furnace(d,44,-53,1.08,K,clr);gantry(d,21,-52,1.14);gantry(d,12,-47,.92)
            for j in range(5):chimney(d,30+2.76*j,-61,15+j%3*1.7,K,clr,.61)
            for i in range(4):
                mast(d,8+15*i,0,-35,.9+i*.108)
                if i:
                    for j in range(3):cable(d,(8+15*(i-1),7+1.7*i+1.67*j,-35),(8+15*i,8.7+1.7*i+1.67*j,-35),1.6,.045)
            for k in range(5 if side==1 else 3):
                for j in range(5): 
                    with d.group((7+9*j,0,-22-7*k)):hall(d,clr)
            with d.group((35,1.46,-12)):bridge(d,clr)
            for i in [0,1,2,3]:
                x=7.62+i*8.6
                truss(d,x,5.43,-11.99,7.75,.5,clr,11,.065,1.54)
                mast(d,x,-.15,-8.8,.6+i*.092,clr)
                if i:
                    for j in range(3):cable(d,(x-8.6,6.39+i+j*.7,-8.82),(x,7.39+i+j*.7,-8.82),.92,.035,clr)
            for x in [11,27]:
                if side==1 and x==11:
                    for j in range(2):
                        with d.group((9.48+5.69*j,0,-15-5.63*j),scale=.99-.12*j):heat_sink(d,clr)
                else:
                    with d.group((x,0,-14),scale=.69):furnace(d,0,0,1,clr,K)
            for i in range(9):
                d.box((3.32+i*.21,.14,-24),(.09,.28,64),clr)
