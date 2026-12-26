from sympy import symbols,solve
x=symbols('x'); T=lambda *a:(lambda s:[s]+[e.subs(x,s) for e in a])(solve(sum(a)-180,x)[0])
E=lambda ext,*r:solve(sum(r)-ext,x)[0]
assert 5*5+5*5<8*8 and 3*3+4*4==25 and 180-50-60==70 and 90-35==55
assert T(2*x,3*x+10,x+20)==[25,50,85,45] and solve(5*x-90,x)==[18] and T(x,2*x,3*x)==[30,30,60,90]
assert 48+70==118 and 110-45==65 and E(125,2*x+9,3*x-4)==24 and (57+68)==125 and solve(5*x-3*x-50,x)==[25]
assert 180-42-73==65 and 90-28==62 and T(2*x+5,3*x-10,x+5)==[30,65,80,35] and T(4*x,5*x,6*x)==[12,48,60,72]
assert solve(3*x-90,x)==[30] and solve(5*x-90,x)==[18] and 39+84==123 and 131-77==54 and E(115,3*x+1,4*x+2)==16 and 6*E(6*x,2*x+15,3*x+5)==120
# By hand: names (Ex 1-3, Pr 1, 2), proofs Ex 13-15, Pr 13, 14.
# Added examples (numbers above are from before they were added):
assert max(30,70,80)<90 and 30+70+80==180 and 180-90-68==22 and 180-50-60==70 and 50+70==120==180-60
