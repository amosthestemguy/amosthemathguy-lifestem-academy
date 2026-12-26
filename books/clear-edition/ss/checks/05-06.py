from _c567 import *
def meet(p,q): return [(v,q.subs(x,v)) if isinstance(q,Expr) else (v,q) for v in solve(p-q)]
def need(curve,eq): # the line that must be drawn: curve - eq
    d=expand(curve-eq); return line(d.coeff(x,1),d.coeff(x,0)) if d.coeff(x,1)!=0 else f'y={d}'
q=x**2-2*x-3
E(1,*meet(q,x+1),'x^2-3x-4=0');assert expand(q-x-1)==x**2-3*x-4;E(2,*meet(x**2,x+2));E(3,*meet(4-x**2,x-2))
E(4,need(q,x**2-3*x-1));E(5,need(q,x**2-4*x-3));E(6,need(q,x**2-2*x-8));E(7,need(x**2+x-2,x**2-x-4));r=solve(x**2-3*x-1);E(8,*[rd(v,1) if v>0 else f'{float(v):.1f}' for v in r])
E(9,*meet(x**2+1,2*x));assert discriminant(x**2-x+3,x)==-11;E(10,-11,'norealsolutions');E(11,solve(discriminant(x**2-x-c,x),c)[0]);E(12,need(x**2-4*x+3,x**2-5*x+4),*[f'x={v}' for v in solve(x**2-5*x+4)],*meet(x**2-4*x+3,x-1))
W(*[f'x={v}' for v in solve(12*x-x**2-2*x-16)])
P(1,need(x**2,x**2-2*x-3));P(2,*[f'x={v}' for v in solve(x**2-2*x-3)]);P(3,(-3,9),(3,9));P(4,*meet(x**2,x));P(5,*meet(x**2-1,x+1));P(6,*meet(x**2-4*x+5,Integer(2)));P(7,need(q,x**2-2*x-7));P(8,need(q,x**2-5*x-3));P(9,need(q,x**2-3*x+1));P(10,need(x**2+x-2,x**2+3*x-1));P(11,need(2*x**2-5*x,2*x**2-6*x+1))
assert discriminant(x**2-3*x+5,x)<0;P(12,'none');P(13,*meet(x**2,4*x-4));P(14,f'c={solve(discriminant(x**2-2*x-c,x),c)[0]}');P(15,*[f'x={v}' for v in solve(x**2-4*x-5)]);assert need(x**2-3*x-2,x**2-4*x-1)=='y=x-1';P(16,'-0.2','4.2');assert [round(float(v),1) for v in solve(x**2-4*x-1)]==[-.2,4.2]
done()
