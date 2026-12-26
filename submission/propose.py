import mpmath as mp
mp.mp.dps=55
def ps(r):
 a=mp.mpf(r+1)/(2*r); c=mp.mpf(r-1)/(3*(r+1))
 return a,c
def iterate(x,r):
 a,c=ps(r)
 return 1/(a*(1-(1+1/(a*r*x))**(-r)))
def root(m,r):
 a,c=ps(r)
 def error(delta):
  p=mp.exp((mp.j*2*mp.pi+delta/m)/m)
  x=1/a
  y=r*p
  for _ in range(m//2):
   x=iterate(p*x,r)
  for _ in range(m-m//2):
   y=1+r*p*(1-y**(-1/mp.mpf(r)))
  return x-1/(a*(1-y))
 center=-2*mp.pi**2*c
 d=mp.findroot(error,center,solver='secant')
 p=mp.exp((mp.j*2*mp.pi+d/m)/m);print(r,m,mp.nstr(p.real,45),mp.nstr(p.imag,45),flush=True)
if __name__=='__main__':
 for r in (2,3,5,20):
  for m in [100,400,1600]:root(m,r)
