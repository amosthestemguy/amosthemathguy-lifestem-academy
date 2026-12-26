# Constants and comparison for the physics checks. Angles in degrees: sind, cosd, tand, asind, acosd, atand.
from math import sqrt,pi,exp,log,log10,hypot,radians,degrees,sin,cos,tan,asin,acos,atan
sind=lambda x:sin(radians(x));cosd=lambda x:cos(radians(x));tand=lambda x:tan(radians(x))
asind=lambda x:degrees(asin(x));acosd=lambda x:degrees(acos(x));atand=lambda x:degrees(atan(x))
G=6.67e-11;kB=1.38e-23;Rg=8.31;k=9.0e9;e=1.6e-19;h=6.63e-34;hc=1240.;cc=3.0e8;me=9.11e-31;mp=1.67e-27;mu0=4*pi*1e-7;eps0=8.85e-12;sigma=5.67e-8;NA=6.02e23;MeV=931.5;ME=5.97e24;RE=6.37e6;atm=1.0e5;wien=2.9e-3
def c(got,want,txt):
    s=txt.lstrip('#').lower();m=s.split('e')[0] if s.replace('.','').replace('-','').replace('e','').isdigit() else s
    if m.replace('.','').replace('-','').isdigit():
        d=len(m.split('.')[1]) if '.' in m else 0;x=int(s.split('e')[1]) if 'e' in s else 0
        tol=0.51*10.0**(x-d)
        if d==0 and x==0:                      # whole numbers such as 1200 may be rounded to 2 or 3 figures
            z=len(m)-len(m.rstrip('0'));tol=max(.51 if abs(got-round(got))>1e-9 else 1e-6,0.0) if z==0 else .51*10**max(0,z-1) if z>2 else .51
    else:tol=1e-6*max(1,abs(want))
    assert abs(got-want)<=tol*1.0001+1e-12*abs(want),(got,want,txt)
from numpy import polyfit
