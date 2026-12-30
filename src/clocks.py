"""Clocked sensors. The score runs continuously and each rig receives its own local time."""
from bisect import bisect_right
from functools import lru_cache
@lru_cache(None)
def curve(points):
    times=[p[0] for p in points];steps=[p[1] for p in points]
    gradient=[(b-d)/(a-c) for (a,b),(c,d) in zip(points,points[1:])]
    assert min(gradient)>0
    speeds=[gradient[0]]+[2*a*b/(a+b) for a,b in zip(gradient,gradient[1:])]+[gradient[-1]]
    return times,steps,speeds
def local(shot,t,fps):
    s=t-shot['start']/fps
    m=shot.get('retime')
    if not m:return max(0.,s)
    if isinstance(m[0],(float,int)):return m[0]+(m[1]-m[0])*max(0.,s)*fps/(shot['end']-shot['start'])
    times,steps,speeds=curve(tuple(map(tuple,m)))
    if s>=times[-1]:return steps[-1]
    if s<=0:return steps[0]
    i=bisect_right(times,s)-1
    dt=times[i+1]-times[i];u=(s-times[i])/dt
    return steps[i]+(steps[i+1]-steps[i])*(u*u*(3-2*u))+dt*u*(1-u)*((1-u)*speeds[i]-u*speeds[i+1])

