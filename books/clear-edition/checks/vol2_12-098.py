from fractions import Fraction as F
def A(a,d,k): return [a+d*i for i in range(k)]
df=lambda l:{y-x for x,y in zip(l,l[1:])}
assert df([4,9,14,19])=={5} and df([20,16,12,8])=={-4} and len(df([1,4,9,16]))>1 and df([6,13,20,27])=={7} and len(df([3,6,12,24]))>1
assert A(4,5,20)[-1]==99 and A(7,-3,20)[-1]==-50 and A(2,F(1,2),15)[-1]==9 and [7*n-2 for n in(1,2,3,4)]==[5,12,19,26]
s=A(5,7,60); assert s.index(96)==13 and 100 not in s
def two(p,x,q,y): d=F(y-x,q-p); return d,x-(p-1)*d
assert two(4,17,10,41)==(4,5) and 4*4+1==17 and two(5,19,12,47)==(4,3) and A(3,4,20)[-1]==79 and two(5,3,12,-18)==(-3,15) and 18-3*5==3 and 18-3*12==-18
assert sum(range(1,11))==55 and sum(A(5,4,30))==1890 and sum(A(40,-3,12))==282
assert 5*2-2-(5-2)==5 and A(2,3,10)[-1]==29 and A(20,-4,6)[-1]==0 and A(100,-7,25)[-1]==-68 and A(1,F(1,2),21)[-1]==11
assert [3*n+5 for n in(1,2,3,4)]==[8,11,14,17] and [36-6*n for n in(1,2,3,4)]==[30,24,18,12] and A(3,4,50).index(83)==20 and 150 not in A(4,9,60)
assert sum(range(101))==5050 and sum(A(4,6,20))==1220 and sum(A(50,-4,15))==330
# added examples
assert df([1.5,2,2.5,3])=={.5} and A(6,4,10)[-1]==42 and A(20,3,12)[-1]==53 and sum(A(20,3,12))==438
