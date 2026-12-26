"""Certify one simple chromatic root in each supplied disk. Requires python-flint."""
from flint import acb, arb, ctx
from pathlib import Path
ctx.prec=256

def test(cond,msg):
    if not cond:
        raise ArithmeticError(msg)

def orbit(r,m,p):
    y=acb(0)
    dy=acb(0)
    for _ in range(m):
        den=r*p+1-y
        test(not den.contains(0),"pole not excluded")
        y=(r*p/den)**r
        dy=r*y*(1/p-(r-dy)/den)
    return y-r*p,dy-r

def verify(r,m,re,im):
    rad=arb("1e-32")
    center=acb(arb(re),arb(im))
    box=acb(arb(re,"1e-32"),arb(im,"1e-32"))
    v,slope=orbit(r,m,center)
    _,derivative=orbit(r,m,box)
    test(abs(v)+rad*abs(derivative-slope)<rad*abs(slope),"Rouche failure")
    test(abs(box)<1,"disk not strictly inside")
    s=box.log()
    test(s.imag>0,"wrong half-plane")
    test(m*abs(s)<4*arb.pi()-1,"outside first window")
    return m*abs(box-1),m*m*s.real,s.real/s.imag**2

if __name__=='__main__':
    cases=Path(__file__).with_name('centers.txt').read_text().strip().splitlines()
    test(len(cases)==12,"wrong case count")
    for line in cases:
        r,m,re,im=line.split()
        r,m=int(r),int(m)
        values=verify(r,m,re,im)
        print(r,m,*(x.str(10) for x in values))
    r,m,re,im=cases[0].split()
    for args in [(int(r),int(m)+1,re,im),(int(r)+1,int(m),re,im),
                 (int(r),int(m),'1.00',im),(int(r),int(m),re,'0')]:
        try:
            verify(*args)
        except ArithmeticError:
            continue
        raise RuntimeError("changed input accepted")
    print('certified twelve simple roots and rejected four changes')
