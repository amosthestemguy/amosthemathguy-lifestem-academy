# Each system is set up here from the words of the problem.
from vol2_04_common import *
ex,pr=load('04-999'); assert (len(ex)-1,len(pr)-1)==(3,11)
def s2(a,b): s=sp.solve([a,b],[x,y]); return [s[x],s[y]]
nums=lambda t:[R(n) for n in re.findall(r'\d+(?:\.\d+)?',t.replace(',',''))]
assert s2(x+y-200,9*x+5*y-1480)==[120,80] and '120 adult tickets, 80 child' in ex[1][1]
assert s2(x+y-14,x-y-10)==[12,2] and 'canoe: 12 km/h, current: 2' in ex[2][1]
assert s2(3*x+20-y,6*x+5-y)==[5,35] and r'5 classes, \$35' in ex[3][1] and 5+6*4<20+3*4 and 5+6*6>20+3*6; picture([(3*x+20-y,'='),(6*x+5-y,'=')],ex[3][2])
A=lambda k:nums(pr[k][1])
assert A(1)==s2(x+y-15,x-y-7); assert A(2)==s2(x+y-52,y-3*x-4); assert A(3)==s2(x+y-200,12*x+7*y-1900)
assert A(4)==s2(x-y-3,2*x+2*y-38); assert A(5)==s2(3*x+2*y-16,2*x+5*y-18); assert A(6)==s2(x+y-550,x-y-450)
assert A(7)==s2(x+y-30,5*x+10*y-210); assert A(8)==s2(40+x/2-y,25+3*x/4-y)
assert rels(pr[9][1])==[(4*x+2*y-40,'<=')] and 4*6+2*9==42>40 and 'no' in pr[9][1] and '42' in pr[9][1]
assert corners(rels(pr[10][1]))==set(pts(pr[10][1])) and rels(pr[10][1])==[(x+y-50,'<='),(x-10,'>='),(y,'>=')]
b,q=value([(x+y-40,'<='),(2*x+y-60,'<='),(x,'>='),(y,'>=')],50*x+30*y,'max'); assert A(11)==[b,*list(q)[0]]
print('ok')
