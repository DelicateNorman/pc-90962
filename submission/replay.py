"""Integer replay using coefficients multiplied by (j!)^2 and the radial integral."""
from math import comb,lcm
N=320
idx=range(N+1)
table=[[comb(j,i)**2 for i in range(j+1)] for j in idx]
def series(n):
    den=[comb(n+j,n) for j in idx]
    unit=lcm(*den)
    return [unit//d for d in den]
def product(a,b):
    return [sum(c*a[i]*b[j-i] for i,c in enumerate(row)) for j,row in enumerate(table)]
def reflect(a):
    return [v*(-1)**i for i,v in enumerate(a)]
def signed(a):
    return [a[2*j]*(-1)**j for j in range(N//2+1)]
def check(name,a):
    v=signed(a)
    if min(v)<=0:raise ArithmeticError(name)
    print(name,'positive',len(v))
a,b,c=map(series,range(3))
# Arrays a,b,c have positive scales a[0],b[0],c[0].  The array p below
# represents P/2 with scale b[0]^2*a[0]*c[0].
ac=product(a,c)
p=product(product(b,b),reflect(ac))
den=product(ac,reflect(ac))
check('real',[4*x*a[0]*c[0]-y*b[0]**2 for x,y in zip(p,den)])
check('sector',[5*x-3*y for x,y in zip(product(p,p),product(p,reflect(p)))])
for n in range(2,24):
    f=series(n)
    h=product(b,f)
    common=lcm(*(n+1+2*j for j in idx))
    integral=[v*(common//(n+1+2*j)) for j,v in enumerate(h)]
    q=product(ac,f)
    check(n,product(product(b,integral),reflect(q)))
