# Equations are set up here from the words of each problem; the results must be in the printed text.
from vol2_04_common import *
F=R
ex,pr=load('04-031'); new=[ex.pop(i) for i in (17, 14, 11, 4)][::-1]; assert (len(ex)-1,len(pr)-1)==(13,13)
def two(r1,r2,total,mix): # amounts at rates r1, r2 with a given total and total value
    s=sp.solve([x+y-total,F(str(r1))*x+F(str(r2))*y-F(str(mix))],[x,y]); return s[x],s[y]
def add(r1,a1,r2,r): return sp.solve(F(str(r1))*a1+F(str(r2))*x-F(str(r))*(a1+x),x)[0]   # add x at rate r2
def drain(V,r0,r): return sp.solve(F(str(r0))*(V-x)-F(str(r))*V,x)[0]
def has(t,*w):
    for u in w: assert u in t.replace(r'\%','%').replace(r'\$','$'),(u,t)
fm=lambda v:('%g'%float(v)) if v<1000 else format(int(v),',')
def E1(k,*w): has(ex[k][1],*w)
def P1(k,*w): has(pr[k][1],*w)
E1(1,f"={fm(F('.3')*20)} "); E1(2,f"={fm(F('.1')*50)} "); E1(3,f"={fm(100*(F('.2')*10+F('.4')*10)/20)}%")
a,b=two(.2,.5,30,.3*30); E1(4,f'{a} L of 20%',f'{b} L of 50%'); a,b=two(.3,.8,50,.6*50); E1(5,f'{a} L of 30%',f'{b} L of 80%')
E1(6,f"x={add(.4,6,.1,.2)} ".strip()); E1(7,f'x={add(.25,6,1,.5)}'); E1(8,f'w={add(.15,40,0,.06)}'); E1(9,f'x={drain(8,.4,.25)}')
a,b=two(8,12,20,'190'); assert F('9.5')*20==190; E1(10,f'{fm(a)} lb at $8',f'{fm(b)} lb at $12'); E1(11,f'x={fm(add(6,8,10,7.5))}')
a,b=two(.04,.07,10000,520); E1(12,f'${fm(a)} at 4%',f'${fm(b)} at 7%'); a,b=two(.03,.05,8000,310); E1(13,f'${fm(a)} at 3%',f'${fm(b)} at 5%')
P1(1,f"{fm(F('.25')*40)} L"); P1(2,f"{fm(F('.15')*200)} g"); P1(3,f"{fm(100*(3+15)/F(40))}%")
a,b=two(.1,.3,20,5); P1(4,f'{a} L of 10%',f'{b} L of 30%'); a,b=two(.4,.7,60,30); P1(5,f'{a} L of 40%',f'{b} L of 70%')
for k,v in ((6,add(.4,5,.1,.2)),(7,add(.5,20,0,.25)),(8,add(.2,12,1,.4)),(9,drain(10,.5,.3)),(11,add(7,20,4,6))): assert pr[k][1].split()[0]==str(v),(k,v)
a,b=two(5,9,12,72); P1(10,f'{a} lb at $5',f'{b} lb at $9'); a,b=two(.04,.07,6000,330); P1(12,f'${fm(a)} at 4%',f'${fm(b)} at 7%'); a,b=two(.03,.06,5000,210); P1(13,f'${fm(a)} at 3%',f'${fm(b)} at 6%')
print('ok')
# added examples: 4, 11, 14, 17
assert (F('.1')*10+F('.5')*30)/40==F(2,5) and '=40\\%' in new[0][1] and add(.3,10,1,.5)==4 and 'x=4 ' in new[1][1]
assert two(6,3,15,60)==(5,10) and two(.05,.08,9000,540)==(6000,3000)
