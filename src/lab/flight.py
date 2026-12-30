"""Smooth camera splines."""
from forge import *

def track(t, keys):
    """Time-parametric C1 curve through lens marks, with limited tangents."""
    keys=np.asarray(keys,dtype=float)
    if t<=keys[0,0]: return keys[0,1:]
    if t>=keys[-1,0]: return keys[-1,1:]
    j=np.searchsorted(keys[:,0],t)-1
    def vel(i):
        if i<=0 or i>=len(keys)-1:return np.zeros(keys.shape[1]-1)
        a,b,c=keys[i-1:i+2]
        l=(b[1:]-a[1:])/(b[0]-a[0]);r=(c[1:]-b[1:])/(c[0]-b[0])
        return np.where(l*r>0,2*l*r/np.where(l*r>0,l+r,1.),0.)
    a,b=keys[j:j+2];dt=b[0]-a[0];u=(t-a[0])/dt
    return a[1:]+(b[1:]-a[1:])*(u*u*(3-2*u))+dt*u*(1-u)*((1-u)*vel(j)-u*vel(j+1))
