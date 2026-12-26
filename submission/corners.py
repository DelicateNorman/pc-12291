"""Rational intervals for the eight logarithmic-mean iterates."""
from fractions import Fraction as Q
from math import floor,ceil

def chk(v):
    if not v: raise ArithmeticError
def atan_series(x):
    chk(abs(x)<1)
    a=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(48))
    d=abs(x)**97/97
    return a-d,a+d
p,q=atan_series(Q(1,5));u,v=atan_series(Q(1,239))
# Machin identity
pl,pu=16*p-4*v,16*q-4*u
chk(pl>Q(314,100) and pu<Q(22,7))
def atan(x):
    if x<=Q(1,2):return atan_series(x)
    a,b=atan_series((x-1)/(x+1))
    return pl/4+a,pu/4+b

def point(x,y):
    d=x*x+y*y
    a,b=1+x/d,y/d
    t=a*a+b*b
    u=(t-1)/(t+1)
    chk(0<=u<1)
    # 1/2 log(t) = atanh u
    l=sum(u**(2*i+1)/(2*i+1) for i in range(192))
    h=l+u**385/(385*(1-u*u))
    s,w=atan(b/a)
    chk(l>0 and s>0)
    return l/(h*h+w*w),h/(l*l+s*s),s/(h*h+w*w),w/(l*l+s*s)

def corner(x,y,A,B,t):
    # Fourth quadrant derivative. Real part increases with x and y.
    # Imaginary part decreases in x and increases in y.
    den=10**9
    xl=xh=x
    yl=yh=y
    for _ in range(8):
        xl,xh,yl,yh=(Q(floor(point(xl,yl)[0]*den),den),Q(ceil(point(xh,yh)[1]*den),den),
                     Q(floor(point(xh,yl)[2]*den),den),Q(ceil(point(xl,yh)[3]*den),den))
    chk(xl>A and yh<B)
    v=(Q(4,49)+Q(40,63))/12
    chk(1/(1-v)<Q(1064,1000))
    chk(B*Q(1064,1000)<Q(99,100)*t*pl)
    print((x,y),xl,yh,'tail upper',float(B/(1-v)), 'threshold',float(t*pl))
if __name__=='__main__':
    for row in [(Q(1,6),Q('.213'),Q('3.75'),Q('.322'),Q(1,9)),
                (Q(1,10),Q('.213'),Q('3.66'),Q('.348'),Q(1,8)),
                (Q(0),Q('.213'),Q('3.54'),Q('.402'),Q(5,36))]:
        corner(*row)
