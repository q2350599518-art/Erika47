"""Shared gantry and mechanical split-flap year for the two industrial comparisons.
Coordinates are screen units (1920 x 1080); no extra files or pre-built type are needed.
"""
from letterpress import *


def glyph(d,s,face='900',size=240):
    """Keep the small alphabet on this renderer. Parallel renders don't write type files."""
    key='hot-metal/{}/{}/{}'.format(face,size,s)
    if key not in d.images:
        font=metal(face,size)
        l,t,r,b=font.getbbox(s)
        im=Image.new('L',(r-l+16,b-t+16))
        ImageDraw.Draw(im).text((8-l,8-t),s,font=font,fill=255)
        im=im.crop(im.getbbox())
        tex=Image.new('RGBA',im.size,(255,255,255,0))
        tex.putalpha(im)
        tx=d.ctx.texture(tex.size,4,tex.tobytes())
        tx.repeat_x=tx.repeat_y=False
        tx.build_mipmaps()
        tx.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
        d.images[key]=tx
    tx=d.images[key]
    return key,tx.width/tx.height


def legend(d,s,x,y,w,h,c,face='900',a=1):
    if not s:return
    k,r=glyph(d,s,face)
    d.sprite(k,x,y,min(w,h*r),min(h,w/r),c,a)


def figures(d,s,x,y,w,h,c):
    # Fixed pitch across years. A decimal point stays on the baseline.
    if not s:return
    pitch={'.':.265,',':.265,' ':.25,' ':.22,'−':.5,'≈':.61}
    span=sum(pitch.get(ch,.66) for ch in s)
    size=min(h,w/max(4.475,span))
    pen=x-.5*span*size
    for ch in s:
        advance=pitch.get(ch,.66)*size
        if not ch.isspace():
            face='bar' if ch.isascii() else '900'
            k,r=glyph(d,ch,face)
            hh=(.174 if ch=='.' else .30 if ch==',' else .45 if ch in '≈−' else 1.)*size
            off=(.5*size-hh*.5 if ch=='.' else .5*size-hh*.15 if ch==',' else 0)
            d.sprite(k,pen+.5*advance,y+off,min(advance*.92,hh*r),hh,c)
        pen+=advance


def drum(d,x,y,old,new,f):
    def half(digit,side,extend,shadow):
        if extend<.005:return
        v=.5 if side>0 else 0.
        k,r=glyph(d,digit,'bar')
        yy=y+side*27.5*extend
        d.sprite('',x,yy,69,55*extend,CAST if side<0 else D)
        d.sprite(k,x,y+side*23*extend,min(54,92*r),46*extend,CREAM,uv=(0,v,1,v+.5))
        if shadow>0:d.sprite('',x,yy,69,55*extend,K,shadow)
    if old==new or f<=0:
        half(old,-1,1,0)
        half(old,1,1,0)
    elif f>=1:
        half(new,-1,1,0)
        half(new,1,1,0)
    else:
        half(new,-1,1,.32*(1-f))
        half(old,1,1,.36*f)
        angle=pi*f
        half(old if f<.5 else new,-1 if f<.5 else 1,abs(cos(angle)),.46*sin(angle))
    d.sprite('',x,y,70,2,K)
    for side in (-1,1):
        d.sprite('',x+33*side,y,5,11,K)
        d.sprite('',x+33*side,y-1,3,6,GOLD)


def header(d,year,nextyear,progress,cn,us,caption,lift=0):
    """Four-digit numerals. Empty value strings leave two country nameplates."""
    if lift>=.9999:return
    y=93-227*clamp(lift)
    # A common open-web truss is visible between the riveted end plates.
    for sy in (-1,1):
        d.sprite('',960,y+sy*29,1924,10,K)
        d.sprite('',960,y+sy*26,1924,2,GRAY)
    for s in (-1,1):
        def x(u):return 960+s*u
        def strip(i,j,h,c,slant=0,offset=0):
            d.poly([(x(i),y+offset-h),(x(j),y+offset-h),
                    (x(j-slant),y+offset+h),(x(i),y+offset+h)],c)
        for j in range(6):
            u=680+52*j
            d.line((x(u),y-29),(x(u+52),y+29),7,K)
            d.line((x(u+52),y-29),(x(u+52),y+29),5,K)
        for u in (185,194,663):
            d.sprite('',x(u),y-72,7,121,K)
        col,shadow=(R,A) if s<0 else (B,NAVY)
        value=cn if s<0 else us
        country='中国' if s<0 else '美国'
        # Nameplate against a folded steel web, enamelled value plate inside.
        strip(157,783,54,K,40,5)
        strip(163,773,49,shadow,37)
        strip(164,768,44,col,34,-3)
        if value:
            strip(541,762,44,W,32,-3)
            d.poly([(x(539),y-47),(x(571),y-47),(x(539),y+41),(x(507),y+41)],W)
            d.line((x(551),y-47),(x(517),y+41),6,K)
            legend(d,country,x(639),y-3,145,57,col)
            figures(d,str(value),x(351),y-3,284,69,CREAM)
        else:
            legend(d,country,x(461),y-3,180,62,CREAM)
            for p in (232,244,678,690):
                d.line((x(p),y+21),(x(p+15),y-25),6,W,.72)
        for n in (0,1):
            u=750-25*n
            d.disk(x(u),y-31+56*n,6,K,n=8)
            d.disk(x(u),y-32+56*n,3,GOLD,n=6)
    # Number drums share a single rigid case. The title is a brass-edged apron.
    for c,w,h,dy in [(K,365,143,0),(GRAY,351,130,0),(K,343,124,0),
                     (K,365,56,92),(W,352,44,90)]:
        d.sprite('',960,y+dy,w,h,c)
    for s in (-1,1):
        d.sprite('',960+s*179,y,11,153,K)
        for sy in (-1,1):d.disk(960+s*177,y+sy*55,4,GOLD,n=6)
        d.sprite('',960+s*166,y+90,5,15,GOLD)
    old=str(int(year)).zfill(4)
    new=str(int(nextyear)).zfill(4)
    for j,(a,b) in enumerate(zip(old,new)):
        drum(d,960+(j-1.5)*78,y,a,b,clamp((progress-.035*(3-j))/.895))
    legend(d,caption,960,y+89.5,305,32,K)
