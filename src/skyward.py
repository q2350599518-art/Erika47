"""Generational flight. Time is local to the 26 second reel."""
from sky_apron import runway
from sky_track import *
from sky_atmosphere import sky,passing,ledge

def scene(d,t):
    if t<SINGLE:return runway(d,t)
    marks,planes=arrange(t)
    cam=camera_for(d,t,marks)
    sky(d,t,cam,marks)
    passing(d,t,cam)
    if ENTER<=t<16.32:ledge(d,t)
    for p in planes:
        aircraft(d,p,t,'strain' if p[0]=='j10' else 'calm')

