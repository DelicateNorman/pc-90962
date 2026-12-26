"""Conformal alternative test, using area-normalized f(z)=lambda*z*(1+t*z**n)."""
import numpy as np
from scipy.special import ive, roots_legendre
R,W=roots_legendre(350)
R=(R+1)/2
W=W*R/2
errs=[]
bad=[]
for k in (0,0.3,1,8,24,76,240,500):
    z=np.exp(.25j*np.pi)*k
    def mode(n):
        return R**n if k==0 else ive(n,z*R)/ive(n,z)*np.exp(z.real*(R-1))
    def D(n):
        return n if k==0 else n+z*ive(n+1,z)/ive(n,z)
    H=mode(0)
    U=(1-R**2)/4 if k==0 else (1-H)/z**2
    phi=-.5 if k==0 else -ive(1,z)/(z*ive(0,z))
    Q=np.pi/8 if k==0 else np.pi*ive(2,z)/(z**2*ive(0,z))
    d=np.pi*phi**2/Q
    for n in (1,2,3,7,13,24,48,80):
        b=2*(n+1)*R**n
        c=(n+1)**2*R**(2*n)-(n+1)
        w=phi*(R**(n+1)*mode(1)-mode(n))
        value=2*np.pi*np.dot(W,c*U*(1+H)+.5*b*H*w)/Q
        claim=d*(D(1)-D(n))
        err=abs(value-claim)/max(1,abs(claim))
        errs.append(err)
        if n>=2: bad.append(abs(value-claim*.5)/abs(claim))
        assert err<1e-8,(k,n,err,value,claim)
assert min(bad)>.49
print(len(errs),'comparisons, max scaled error',max(errs),'min half-factor negative-control error',min(bad))
