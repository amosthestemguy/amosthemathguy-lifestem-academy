from sympy import symbols,solve,sqrt
x=symbols('x'); q=lambda a,b:solve(a-b,x)[0]; base=lambda v:(180-v)/2; vert=lambda b:180-2*b
h=lambda leg,b:sqrt(leg**2-(b/2)**2) if b%2 else sqrt(leg**2-(b//2)**2)
assert base(40)==70 and vert(65)==50 and q(5*x-10,3*x+20)==15 and 5*15-10==65 and q(4*x,180)==45
assert q(2*x+5,4*x-7)==6 and 2*6+5==17 and q(4*x-3,2*x+9)==6 and 3*21==63 and (50-14)/2==18 and h(18,14)==5*sqrt(11)
assert base(80)==50 and vert(72)==36 and base(110)==35 and q(4*x+10,6*x-10)==10 and vert(50)==80
assert q(2*(3*x+4)+4*x+12,180)==16 and 4*16+12==76 and q(9*x,180)==20 and q(5*x-2,3*x+12)==7 and 5*7-2==33
assert q(3*x+4,5*x-8)==6 and 3*(3*6+4)==66 and 45/3==15 and q(5*x+10,60)==10 and (32-12)/2==10 and h(10,12)==8 and h(9,10)==2*sqrt(14) and 180-50-80==50
# By hand: proofs Ex 8-10, Pr 14; Pr 13: angle A = angle C, opposite sides BC and AB.
# Added examples (numbers above are from before they were added):
assert q(2*(2*x+6)+5*x-12,180)==20 and 2*20+6==46 and 5*20-12==88 and base(50)==65 and 180-70-40==70
