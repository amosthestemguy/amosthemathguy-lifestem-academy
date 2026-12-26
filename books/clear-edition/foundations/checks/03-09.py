from readpr import check
def t(rule,pairs,q):
    for i,o in pairs: assert rule(*(i if isinstance(i,tuple) else (i,)))==o,(i,o)
    return rule(*(q if isinstance(q,tuple) else (q,)))
S=lambda s:[tuple(map(int,p.split('>'))) for p in s.split()]
assert t(lambda x:2*x+1,S('2>5 4>9 7>15'),10)==21 and t(lambda x:3*x,S('3>9 5>15 8>24'),11)==33 and t(lambda x:x/2-1,S('10>4 16>7 20>9'),30)==14 and t(lambda x:x*x+2,S('1>3 2>6 3>11 4>18'),5)==27 and 2*15+1==31
assert t(lambda a,b:2*(a+b),[((3,4),14),((5,2),14),((6,3),18)],(7,5))==24 and t(lambda a,b:a/b,[((9,3),3),((20,4),5),((42,6),7)],(56,8))==7 and t(lambda a,b,c:a*b+c,[((2,3,4),10),((5,1,2),7),((3,3,3),12)],(4,2,5))==13
assert t(lambda a,b:a*a+b,[((3,2),11),((4,5),21)],(5,6))==31 and t(lambda a,b:2*a+b,[((3,4),10)],(6,5))==17 and (4+6)*4==40 and t(lambda x:3*x+1,S('3>10 5>16 8>25'),12)==37 and sum(range(1,101))==5050==50*101
check('topics/03-09',[t(lambda x:x+5,S('2>7 5>10 9>14'),20),t(lambda x:x//2,S('12>6 20>10 36>18'),50),t(lambda x:2*x+1,S('4>9 6>13 10>21'),7),t(lambda x:x*x,S('2>4 3>9 5>25'),9),t(lambda x:3*x-1,S('1>2 3>8 5>14'),8),t(lambda a,b:a*b,[((2,3),6),((4,5),20)],(6,7)),t(lambda a,b:a-b,[((8,2),6),((12,5),7)],(20,4)),t(lambda a,b:2*a+b,[((2,5),9),((4,1),9),((5,3),13)],(6,4)),3*7-4,t(lambda a,b:a*a+b*b,[((3,2),13),((4,5),41)],(5,6)),t(lambda x:x*x+1,S('3>10 5>26 6>37'),8),t(lambda x:x**3,S('1>1 2>8 3>27 4>64'),6),t(lambda x:x*x+3,S('2>7 3>12 4>19 5>28'),10),t(lambda a,b:a*a-b*b,[((6,2),32),((5,3),16),((4,1),15)],(7,4)),(25+3)//4,t(lambda x:2*x+6,S('2>10 4>14 7>20'),10)])
