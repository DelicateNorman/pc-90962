"""Exact initial coefficients of the cleared compact-range tests."""
from flint import fmpq, fmpq_poly
N=320
X=fmpq_poly([0,1])
def F(n):
    a=[fmpq(1)]
    for j in range(1,N+1):
        a.append(a[-1]/(j*(n+j)))
    return fmpq_poly(a)

def check(name,pol):
    vals=[(-1)**j*pol[2*j] for j in range(N//2+1)]
    if vals[0]<1 or min(vals)<=0:
        raise ArithmeticError(name)
    print(name, 'constant',vals[0], 'positive', len(vals))

a,b,c=map(F,range(3))
p=2*b*b*(a*c)(-X)
e=(p+p(-X))/2
o=p-e
check('real',e-a*c*(a*c)(-X)/2)
check('sector',e**2+4*o**2)
for n in range(2,24):
    f=F(n)
    u=2*b*((n-1)*b*f+2*X*(b*f.derivative()-f*b.derivative()))
    check(n,u*(a*c*f)(-X))
