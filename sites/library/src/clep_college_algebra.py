# Original CLEP College Algebra practice exam: 60 questions, 25/25/30/20 like the real exam.
# Every question carries a test. The script stops unless exactly one choice passes it.
# Run: python3 clep_college_algebra.py   (needs sympy) -> ../data/exam-college-algebra.json
import json,random,os
from sympy import *
x,y,a,b,t,n,k=symbols('x y a b t n k',real=True)
z=Symbol('z')
Q=[]
def q(topic,study,text,choices,test,why):
    c=[(s.split('|')[0].strip(),s.split('|')[1].strip() if '|' in s else s.strip()) for s in choices]
    ok=[bool(test(sympify(e,locals=dict(x=x,y=y,a=a,b=b,t=t,n=n,k=k,I=I),evaluate=True) if isinstance(e,str) and not e.startswith('@') else e)) for _,e in c]
    assert ok[0] and sum(ok)==1,(text,ok); assert len(set(d for d,_ in c))==5,text
    Q.append((topic,study,text,[d for d,_ in c],why))
same=lambda e:lambda c:simplify(c-e)==0
eq=lambda v:lambda c:simplify(sympify(c)-sympify(v))==0
X=lambda s:sympify(s,locals=dict(x=x,y=y,a=a,b=b,t=t,n=n,k=k,I=I))
pos=lambda e:lambda c:all(abs(N((c-e).subs({x:u,y:v,a:u,b:v})))<1e-9 for u,v in[(2,3),(5,1.7),(1.3,4)])
st=lambda tag:lambda c:c==tag
S=lambda *r:Union(*r) if len(r)>1 else r[0]

# ---------- 0. Algebraic operations (15) ----------
q(0,[9,2],"Simplify (2x³y<sup>−2</sup>)³.",["8x⁹/y⁶|8*x**9/y**6","6x⁹/y⁶|6*x**9/y**6","8x⁶/y⁶|8*x**6/y**6","8x⁹y⁶|8*x**9*y**6","2x⁹/y⁶|2*x**9/y**6"],pos((2*x**3*y**-2)**3),"Cube every factor: 2³ = 8, x³ becomes x⁹, and y<sup>−2</sup> becomes y<sup>−6</sup> = 1/y⁶.")
q(0,[9,4],"What is 27<sup>2/3</sup> · 16<sup>−1/2</sup>?",["9/4","36","−9/4|-9/4","9/2","18"],eq(Rational(9,4)),"27<sup>2/3</sup> = (∛27)² = 9 and 16<sup>−1/2</sup> = 1/√16 = 1/4. The product is 9/4.")
q(0,[9,9],"Simplify √72 − √8 + √18.",["7√2|7*sqrt(2)","√82|sqrt(82)","5√2|5*sqrt(2)","11√2|11*sqrt(2)","6√2|6*sqrt(2)"],eq(sqrt(72)-sqrt(8)+sqrt(18)),"√72 = 6√2, √8 = 2√2 and √18 = 3√2. So 6√2 − 2√2 + 3√2 = 7√2.")
q(0,[9,13],"Rationalize the denominator: 6 / (3 − √5).",["(9 + 3√5)/2|(9+3*sqrt(5))/2","(9 − 3√5)/2|(9-3*sqrt(5))/2","2 − 6√5/5|2-6*sqrt(5)/5","9 + 3√5|9+3*sqrt(5)","(18 + √5)/4|(18+sqrt(5))/4"],eq(6/(3-sqrt(5))),"Multiply top and bottom by 3 + √5. The bottom becomes 9 − 5 = 4, so the value is 6(3 + √5)/4 = (9 + 3√5)/2.")
q(0,[13,3],"Expand (2x − 3)(x² + 4x − 5).",["2x³ + 5x² − 22x + 15|2*x**3+5*x**2-22*x+15","2x³ + 11x² − 22x + 15|2*x**3+11*x**2-22*x+15","2x³ + 5x² + 2x + 15|2*x**3+5*x**2+2*x+15","2x³ + 5x² − 22x − 15|2*x**3+5*x**2-22*x-15","2x³ − 12x + 15|2*x**3-12*x+15"],same((2*x-3)*(x**2+4*x-5)),"2x times the second factor gives 2x³ + 8x² − 10x. −3 times it gives −3x² − 12x + 15. Add them.")
q(0,[13,6],"Which is a factor of 6x² + 7x − 20?",["3x − 4|3*x-4","3x + 4|3*x+4","2x − 5|2*x-5","6x − 5|6*x-5","x + 4|x+4"],lambda c:rem(6*x**2+7*x-20,c,x)==0,"6x² + 7x − 20 = (3x − 4)(2x + 5). Check the middle term: 15x − 8x = 7x.")
q(0,[13,10],"Factor 8x³ − 27 completely over the integers.",["(2x − 3)(4x² + 6x + 9)|(2*x-3)*(4*x**2+6*x+9)","(2x − 3)(4x² − 6x + 9)|(2*x-3)*(4*x**2-6*x+9)","(2x − 3)³|(2*x-3)**3","(2x + 3)(4x² − 6x + 9)|(2*x+3)*(4*x**2-6*x+9)","(2x − 3)(4x² + 12x + 9)|(2*x-3)*(4*x**2+12*x+9)"],same(8*x**3-27),"A difference of cubes: a³ − b³ = (a − b)(a² + ab + b²) with a = 2x and b = 3.")
q(0,[13,7],"Factor x³ − 2x² − 9x + 18 completely.",["(x − 2)(x − 3)(x + 3)|(x-2)*(x-3)*(x+3)","(x + 2)(x − 3)(x + 3)|(x+2)*(x-3)*(x+3)","(x − 2)(x − 9)(x + 1)|(x-2)*(x-9)*(x+1)","(x − 2)(x − 3)²|(x-2)*(x-3)**2","(x − 1)(x − 3)(x + 6)|(x-1)*(x-3)*(x+6)"],same(x**3-2*x**2-9*x+18),"Group: x²(x − 2) − 9(x − 2) = (x − 2)(x² − 9), and x² − 9 is a difference of squares.")
q(0,[14,2],"Simplify (x² − 9)/(x² − x − 6), where it is defined.",["(x + 3)/(x + 2)|(x+3)/(x+2)","(x − 3)/(x + 2)|(x-3)/(x+2)","(x + 3)/(x − 2)|(x+3)/(x-2)","3/2","9/(x + 6)|9/(x+6)"],same((x**2-9)/(x**2-x-6)),"(x − 3)(x + 3) over (x − 3)(x + 2). The factor x − 3 cancels, with x ≠ 3.")
q(0,[14,5],"Write 2/(x − 1) − 3/(x + 2) as a single fraction.",["(7 − x)/((x − 1)(x + 2))|(7-x)/((x-1)*(x+2))","(1 − x)/((x − 1)(x + 2))|(1-x)/((x-1)*(x+2))","−1/(2x + 1)|-1/(2*x+1)","(−x + 1)/(x² + 2)|(1-x)/(x**2+2)","(5x + 1)/((x − 1)(x + 2))|(5*x+1)/((x-1)*(x+2))"],same(2/(x-1)-3/(x+2)),"The top is 2(x + 2) − 3(x − 1) = 2x + 4 − 3x + 3 = 7 − x. Watch the sign on −3 · −1.")
q(0,[14,7],"Simplify (1/x − 1/3) ÷ (x − 3).",["−1/(3x)|-1/(3*x)","1/(3x)|1/(3*x)","−3x|-3*x","(3 − x)/(3x)|(3-x)/(3*x)","−1/(x − 3)|-1/(x-3)"],same((1/x-Rational(1,3))/(x-3)),"1/x − 1/3 = (3 − x)/(3x). Dividing by x − 3 leaves −1/(3x), because 3 − x = −(x − 3).")
q(0,[11,16],"If x < 2, which expression equals |x − 2| + |2 − x|?",["4 − 2x|4-2*x","2x − 4|2*x-4","0","4","2x + 4|2*x+4"],lambda c:all((c-(Abs(x-2)+Abs(2-x))).subs(x,v)==0 for v in(-3,0,1)),"When x < 2, x − 2 is negative, so |x − 2| = 2 − x. Both terms are 2 − x, and the sum is 4 − 2x.")
q(0,[16,2],"What is log₂ 48 − log₂ 3?",["4","log₂ 45|log(45,2)","16","8","45"],eq(4),"Subtracting logs divides: log₂(48/3) = log₂ 16 = 4.")
q(0,[16,2],"If log a = 2 and log b = 5 (base 10), what is log(a³/√b)?",["3.5|7/2","5.5|11/2","1","8.5|17/2","−4|-4"],eq(3*2-Rational(5,2)),"log(a³/√b) = 3 log a − ½ log b = 6 − 2.5 = 3.5. Logs turn powers into multiplication, which is why Napier's tables saved astronomers years of work.")
q(0,[13,16],"What is the remainder when 2x³ − 5x + 1 is divided by x + 2?",["−5|-5","7","−25|-25","5","27"],eq(rem(2*x**3-5*x+1,x+2,x)),"The Remainder Theorem: put x = −2. 2(−8) + 10 + 1 = −5.")

# ---------- 1. Equations and inequalities (15) ----------
q(1,[10,4],"Solve 3(x − 4) − 2(5 − x) = 8.",["6","30","2","−6|-6","26/5"],lambda c:simplify((3*(x-4)-2*(5-x)-8).subs(x,c))==0,"3x − 12 − 10 + 2x = 8, so 5x = 30 and x = 6.")
q(1,[10,10],"The formula A = ½h(p + q) gives the area of a trapezoid. Which is p?",["2A/h − q|@y","(2A − q)/h|@1","2(A − q)/h|@2","A/(2h) − q|@3","2Ah − q|@4"],st('@y'),"Multiply by 2 and divide by h: 2A/h = p + q. Then subtract q.")
q(1,[15,4],"What are the solutions of 2x² − 5x = 12?",["x = 4 or x = −3/2|{4,-3/2}","x = −4 or x = 3/2|{-4,3/2}","x = 4 or x = 3/2|{4,3/2}","x = 6 or x = −1|{6,-1}","x = 3 or x = −2|{3,-2}"],lambda c:set(c)==set(solve(2*x**2-5*x-12,x)),"2x² − 5x − 12 = (2x + 3)(x − 4) = 0. Move everything to one side before factoring.")
q(1,[15,8],"In the 800s, al-Khwarizmi solved x² + 10x = 39 by completing a square. What is his positive solution?",["3","8","13","4","√39|sqrt(39)"],lambda c:simplify((x**2+10*x-39).subs(x,c))==0,"Add 25 to both sides: (x + 5)² = 64, so x + 5 = 8 and x = 3. Al-Khwarizmi's book gave algebra its name.")
q(1,[15,11],"For which values of k does x² + kx + 9 = 0 have exactly one real solution?",["k = 6 or k = −6|{6,-6}","k = 6 only|{6}","k = 3 or k = −3|{3,-3}","k = 36 only|{36}","k = 9 or k = −9|{9,-9}"],lambda c:set(c)==set(solve(k**2-36,k)),"One solution means the discriminant is 0: k² − 36 = 0, so k = ±6.")
q(1,[15,7],"What are the solutions of x² − 6x + 4 = 0?",["3 ± √5|{3+sqrt(5),3-sqrt(5)}","6 ± √20|{6+sqrt(20),6-sqrt(20)}","−3 ± √5|{-3+sqrt(5),-3-sqrt(5)}","3 ± √13|{3+sqrt(13),3-sqrt(13)}","3 ± 2√5|{3+2*sqrt(5),3-2*sqrt(5)}"],lambda c:set(c)==set(solve(x**2-6*x+4,x)),"x = (6 ± √(36 − 16))/2 = (6 ± 2√5)/2 = 3 ± √5.")
q(1,[11,17],"Solve |2x − 5| = 9.",["x = 7 or x = −2|{7,-2}","x = 7 only|{7}","x = −7 or x = 2|{-7,2}","x = 7 or x = 2|{7,2}","x = 14 or x = −4|{14,-4}"],lambda c:set(c)==set(solve(Abs(2*x-5)-9,x)),"Either 2x − 5 = 9, giving 7, or 2x − 5 = −9, giving −2.")
q(1,[11,18],"Which values of x satisfy |x + 1| < 4?",["−5 < x < 3|Interval.open(-5,3)","−3 < x < 5|Interval.open(-3,5)","x < 3|Interval.open(-oo,3)","x < −5 or x > 3|Union(Interval.open(-oo,-5),Interval.open(3,oo))","−5 ≤ x ≤ 3|Interval(-5,3)"],lambda c:c==solve_univariate_inequality(Abs(x+1)<4,x,relational=False),"The distance from −1 is less than 4: −4 < x + 1 < 4, so −5 < x < 3.")
q(1,[15,14],"Solve x² − x − 6 > 0.",["x < −2 or x > 3|Union(Interval.open(-oo,-2),Interval.open(3,oo))","−2 < x < 3|Interval.open(-2,3)","x < −3 or x > 2|Union(Interval.open(-oo,-3),Interval.open(2,oo))","x > 3|Interval.open(3,oo)","−3 < x < 2|Interval.open(-3,2)"],lambda c:c==solve_univariate_inequality(x**2-x-6>0,x,relational=False),"(x − 3)(x + 2) opens upward, so it is positive outside its zeros, −2 and 3.")
q(1,[11,8],"Solve 7 − 2x ≤ 15.",["x ≥ −4|Interval(-4,oo)","x ≤ −4|Interval(-oo,-4)","x ≥ 4|Interval(4,oo)","x ≤ 4|Interval(-oo,4)","x ≥ −11|Interval(-11,oo)"],lambda c:c==solve_univariate_inequality(7-2*x<=15,x,relational=False),"−2x ≤ 8. Dividing by −2 turns the sign around: x ≥ −4.")
q(1,[10,11],"At a school fair in Jos, 2 books and 3 pens cost ₦2,100. At the same prices, 4 books and 1 pen cost ₦3,200. What does one book cost?",["₦750|750","₦200|200","₦700|700","₦525|525","₦800|800"],eq(solve([2*x+3*y-2100,4*x+y-3200],[x,y])[x]),"From the second, p = 3200 − 4b. Then 2b + 9600 − 12b = 2100, so 10b = 7500 and b = 750. A pen is ₦200.")
q(1,[10,14],"The line y = x + 1 meets the parabola y = x² − 1 at two points. What is the sum of their y-coordinates?",["3","1","−1|-1","4","2"],eq(sum(s+1 for s in solve(x**2-1-x-1,x))),"x² − x − 2 = 0 gives x = 2 and x = −1. The points are (2, 3) and (−1, 0), and 3 + 0 = 3.")
q(1,[16,6],"Solve 3<sup>2x − 1</sup> = 27.",["2","1","5","3/2","14"],lambda c:simplify(3**(2*c-1)-27)==0,"27 = 3³, so 2x − 1 = 3 and x = 2.")
q(1,[16,8],"Solve log₂ x + log₂(x − 2) = 3.",["x = 4 only|{4}","x = 4 or x = −2|{4,-2}","x = 5 only|{5}","x = 8 only|{8}","x = 10 only|{10}"],lambda c:set(c)=={s for s in solve(x*(x-2)-8,x) if s>2},"x(x − 2) = 8 gives x = 4 or x = −2. The log of a negative number isn't real, so only 4 works.")
q(1,[9,14],"Solve √(x + 7) = x − 5.",["x = 9 only|{9}","x = 2 only|{2}","x = 9 or x = 2|{9,2}","x = 18 only|{18}","There is no real solution|EmptySet"],lambda c:set(c)=={s for s in solve(x+7-(x-5)**2,x) if s>=5},"Squaring gives x² − 11x + 18 = 0, so x = 9 or 2. Check both: √9 = −3 is false, so 2 is extraneous.")

# ---------- 2. Functions and their properties (18) ----------
f1=2*x**2-3*x+1
q(2,[12,9],"If f(x) = 2x² − 3x + 1, what is f(−2)?",["15","3","−1|-1","−13|-13","11"],eq(f1.subs(x,-2)),"2(4) + 6 + 1 = 15. The square makes 4, and −3 times −2 is +6.")
q(2,[12,9],"If f(x) = x² + 3x, which is f(x + 1) − f(x)?",["2x + 4|2*x+4","2x + 1|2*x+1","4","x² + 5x + 4|x**2+5*x+4","2x + 3|2*x+3"],same(((x+1)**2+3*(x+1))-(x**2+3*x)),"f(x + 1) = x² + 2x + 1 + 3x + 3 = x² + 5x + 4. Subtract x² + 3x to leave 2x + 4.")
q(2,[12,8],"What is the domain of f(x) = √(6 − 2x)?",["x ≤ 3|Interval(-oo,3)","x ≥ 3|Interval(3,oo)","x < 3|Interval.open(-oo,3)","x ≤ −3|Interval(-oo,-3)","All real numbers|Interval(-oo,oo)"],lambda c:c==solve_univariate_inequality(6-2*x>=0,x,relational=False),"The inside of a square root can't be negative: 6 − 2x ≥ 0, so x ≤ 3.")
q(2,[14,2],"Which numbers are not in the domain of f(x) = (x + 1)/(x² − 4x)?",["0 and 4|{0,4}","−1, 0 and 4|{-1,0,4}","−1 only|{-1}","4 only|{4}","2 and −2|{2,-2}"],lambda c:set(c)==set(solve(x**2-4*x,x)),"The denominator x(x − 4) is 0 at 0 and 4. At x = −1 the function is simply 0, which is allowed.")
q(2,[15,3],"What is the range of f(x) = −(x − 1)² + 5?",["y ≤ 5|Interval(-oo,5)","y ≥ 5|Interval(5,oo)","y ≤ 1|Interval(-oo,1)","y ≥ 1|Interval(1,oo)","All real numbers|Interval(-oo,oo)"],lambda c:c==Interval(-oo,maximum(-(x-1)**2+5,x)),"The parabola opens down from its vertex (1, 5), so 5 is the greatest output.")
q(2,[12,11],"If f(x) = 3x − 2 and g(x) = x² + 1, what is f(g(x))?",["3x² + 1|3*x**2+1","9x² − 12x + 5|9*x**2-12*x+5","3x² − 1|3*x**2-1","3x³ − 2x² + 3x − 2|3*x**3-2*x**2+3*x-2","x² + 3x − 1|x**2+3*x-1"],same(3*(x**2+1)-2),"Put g into f: 3(x² + 1) − 2 = 3x² + 1. The second choice is g(f(x)), the other order.")
q(2,[12,12],"If f(x) = (2x − 1)/3, what is f<sup>−1</sup>(x)?",["(3x + 1)/2|(3*x+1)/2","3/(2x − 1)|3/(2*x-1)","(3x − 1)/2|(3*x-1)/2","(x + 3)/2|(x+3)/2","3x/2 + 1|3*x/2+1"],lambda c:simplify((2*c-1)/3-x)==0,"Swap x and y: x = (2y − 1)/3, so 3x + 1 = 2y. An inverse is not a reciprocal.")
q(2,[12,12],"A one-to-one function f has f(2) = 7 and f(7) = 4. What is f<sup>−1</sup>(7)?",["2","4","1/7","7","1/4"],eq(2),"The inverse runs the function backward. Since f sends 2 to 7, f<sup>−1</sup> sends 7 to 2.")
q(2,[12,32],"How is the graph of y = (x + 3)² − 4 made from y = x²?",["Left 3, down 4|(x+3)**2-4","Right 3, down 4|(x-3)**2-4","Left 3, up 4|(x+3)**2+4","Right 3, up 4|(x-3)**2+4","Left 4, down 3|(x+4)**2-3"],same((x+3)**2-4),"Adding inside the parentheses moves left, and subtracting outside moves down. The vertex goes to (−3, −4).")
q(2,[12,14],"Which function is odd, so that its graph is symmetric about the origin?",["f(x) = x³ − 4x|x**3-4*x","f(x) = x² − 4|x**2-4","f(x) = x³ + 1|x**3+1","f(x) = √(x²)|sqrt(x**2)","f(x) = x² + x|x**2+x"],lambda c:simplify(c.subs(x,-x)+c)==0,"Odd means f(−x) = −f(x). For x³ − 4x, changing the sign of x changes the sign of every term.")
q(2,[15,3],"What is the vertex of y = 2x² − 8x + 3?",["(2, −5)|(2,-5)","(−2, 27)|(-2,27)","(2, 3)|(2,3)","(4, 3)|(4,3)","(2, −13)|(2,-13)"],lambda c:tuple(c)==(2,(2*x**2-8*x+3).subs(x,2)) and diff(2*x**2-8*x+3,x).subs(x,c[0])==0,"x = −b/(2a) = 8/4 = 2, and 2(4) − 16 + 3 = −5.")
q(2,[13,12],"Which describes the ends of the graph of y = −2x³ + 5x?",["Up on the left, down on the right|@y","Down on the left, up on the right|@1","Up on both sides|@2","Down on both sides|@3","Level on both sides|@4"],st('@y'),"The leading term −2x³ decides. An odd power goes opposite ways, and the negative sign makes it fall to the right.")
q(2,[13,14],"How many times does the graph of y = x(x − 2)²(x + 5) touch or cross the x-axis?",["3","4","2","5","1"],eq(len(set(solve(x*(x-2)**2*(x+5),x)))),"The zeros are 0, 2 and −5: three points. The squared factor makes the graph touch at 2 without crossing.")
q(2,[14,11],"What are the asymptotes of y = (3x + 1)/(x − 2)?",["x = 2 and y = 3|(2,3)","x = −2 and y = 3|(-2,3)","x = 2 and y = 0|(2,0)","x = 3 and y = 2|(3,2)","x = 2 and y = −1/2|(2,-1/2)"],lambda c:c[0]==solve(x-2,x)[0] and c[1]==limit((3*x+1)/(x-2),x,oo),"The denominator is 0 at x = 2. The top and bottom have the same degree, so y approaches 3/1 = 3.")
q(2,[16,5],"Which point is on the graph of y = log₃(x + 1) − 2?",["(8, 0)|(8,0)","(9, 0)|(9,0)","(0, 0)|(0,0)","(2, 1)|(2,1)","(−1, −2)|(-1,-2)"],lambda c:c[0]>-1 and simplify(log(c[0]+1,3)-2-c[1])==0,"At x = 8, log₃ 9 − 2 = 2 − 2 = 0. At x = 0 the value is log₃ 1 − 2 = −2.")
q(2,[12,34],"f(x) = 2x + 1 when x < 3, and f(x) = x² − 4 when x ≥ 3. What is f(3) + f(0)?",["6","8","−4|-4","12","5"],eq(Piecewise((2*x+1,x<3),(x**2-4,True)).subs(x,3)+Piecewise((2*x+1,x<3),(x**2-4,True)).subs(x,0)),"At 3 use the second rule: 9 − 4 = 5. At 0 use the first: 1. The total is 6.")
q(2,[12,5],"Which line goes through (2, −1) and is perpendicular to y = ½x + 4?",["y = −2x + 3|-2*x+3","y = 2x − 5|2*x-5","y = −2x − 1|-2*x-1","y = ½x − 2|x/2-2","y = −½x|-x/2"],lambda c:diff(c,x)*Rational(1,2)==-1 and c.subs(x,2)==-1,"A perpendicular slope is the negative reciprocal, −2. Then −1 = −2(2) + b gives b = 3.")
q(2,[16,7],"A bacteria colony starts at 500 and doubles every 3 hours. Which function gives the number after t hours?",["500 · 2<sup>t/3</sup>|500*2**(t/3)","500 · 2<sup>3t</sup>|500*2**(3*t)","500 + 2t/3|500+2*t/3","1000 · t/3|1000*t/3","500 · 3<sup>t/2</sup>|500*3**(t/2)"],lambda c:c.subs(t,0)==500 and c.subs(t,3)==1000 and c.subs(t,6)==2000,"In t hours there are t/3 doublings. Check: at t = 3 the colony is 1,000, and at t = 6 it is 2,000.")

# ---------- 3. Number systems and operations (12) ----------
q(3,[19,1],"Write (3 + 2i)(1 − 4i) in the form a + bi.",["11 − 10i|11-10*I","−5 − 10i|-5-10*I","3 − 8i|3-8*I","11 + 10i|11+10*I","3 − 10i|3-10*I"],lambda c:expand(c-(3+2*I)*(1-4*I))==0,"3 − 12i + 2i − 8i² = 3 − 10i + 8 = 11 − 10i, because i² = −1.")
q(3,[19,1],"What is i<sup>27</sup>?",["−i|-I","i|I","1","−1|-1","27i|27*I"],lambda c:simplify(c-I**27)==0,"Powers of i repeat every 4. 27 leaves remainder 3, and i³ = −i.")
q(3,[19,2],"Write 5/(2 − i) in the form a + bi.",["2 + i|2+I","2 − i|2-I","10 + 5i|10+5*I","5/2 − 5i|5/2-5*I","1 + 2i|1+2*I"],lambda c:simplify(c-5/(2-I))==0,"Multiply top and bottom by 2 + i. The bottom is 4 + 1 = 5, so 5(2 + i)/5 = 2 + i.")
q(3,[19,3],"What are the solutions of x² − 4x + 13 = 0?",["2 ± 3i|{2+3*I,2-3*I}","−2 ± 3i|{-2+3*I,-2-3*I}","2 ± 9i|{2+9*I,2-9*I}","4 ± 6i|{4+6*I,4-6*I}","2 ± √17|{2+sqrt(17),2-sqrt(17)}"],lambda c:all(expand(w**2-4*w+13)==0 for w in c),"Complete the square: (x − 2)² = −9, so x − 2 = ±3i.")
q(3,[24,1],"What is 9!/(7! · 2!)?",["36","72","9","81","4.5|9/2"],eq(factorial(9)/factorial(7)/2),"9!/7! = 9 · 8 = 72, and 72/2 = 36. This is also the number of ways to choose 2 things from 9.")
q(3,[18,1],"What is the coefficient of x² in (x + 3)⁵?",["270","90","27","405","10"],eq(Poly((x+3)**5,x).coeff_monomial(x**2)),"The term is C(5, 2) · x² · 3³ = 10 · 27 = 270.")
q(3,[18,1],"Which is the expansion of (2x − 1)³?",["8x³ − 12x² + 6x − 1|8*x**3-12*x**2+6*x-1","8x³ − 1|8*x**3-1","8x³ − 6x² + 6x − 1|8*x**3-6*x**2+6*x-1","2x³ − 6x² + 6x − 1|2*x**3-6*x**2+6*x-1","8x³ + 12x² + 6x + 1|8*x**3+12*x**2+6*x+1"],same((2*x-1)**3),"Use the row 1, 3, 3, 1: (2x)³ − 3(2x)² + 3(2x) − 1. Pascal's triangle was known in Persia and China centuries before Pascal.")
q(3,[1,1],"Which number is irrational?",["√50|sqrt(50)","√49|sqrt(49)","0.121212…|12/99","−17/4|-17/4","∛64|4"],lambda c:sympify(c).is_rational is False,"√50 = 5√2 never ends or repeats. A repeating decimal is a fraction: 0.121212… = 4/33.")
q(3,[1,1],"Let a and b be nonzero integers. Which must be a rational number but not always an integer?",["a/b|@y","ab|@1","a + b|@2","√(a² + b²)|@3","a² − b²|@4"],st('@y'),"A ratio of integers is rational by definition, but 1/2 isn't an integer. Sums, products and squares of integers are integers, and √(1² + 1²) is irrational.")
q(3,[18,7],"The first term of an arithmetic sequence is 7 and the fifth term is 23. What is the 20th term?",["83","87","79","140","467"],eq(7+19*4),"Four steps add 16, so each step is 4. The 20th term is 7 + 19 · 4 = 83.")
q(3,[18,9],"What is the sum of the infinite series 12 + 4 + 4/3 + …?",["18","16","24","36","There is no sum|oo"],eq(summation(12*Rational(1,3)**n,(n,0,oo))),"The ratio is 1/3, less than 1, so the sum is 12/(1 − 1/3) = 18.")
q(3,[18,7],"What is the sum of the whole numbers from 1 to 100?",["5,050|5050","5,000|5000","10,100|10100","4,950|4950","10,000|10000"],eq(summation(n,(n,1,100))),"Pair the ends: 1 + 100, 2 + 99, and so on make 50 pairs of 101. The story goes that Gauss saw this as a schoolboy.")

from collections import Counter
assert Counter(w[0] for w in Q)=={0:15,1:15,2:18,3:12}
rnd=random.Random(7);order=list(range(60));rnd.shuffle(order);out=[]
for j in order:
    tp,study,text,ch,why=Q[j];idx=list(range(5));rnd.shuffle(idx)
    out.append(dict(t=tp,s=study,q=text,c=[ch[i] for i in idx],a=idx.index(0),w=why))
print(Counter(o['a'] for o in out))
D=dict(id='college-algebra',title='CLEP College Algebra practice exam',minutes=90,by='original',topics=['Algebraic operations','Equations and inequalities','Functions and their properties','Number systems and operations'],qs=out)
json.dump(D,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/exam-college-algebra.json'),'w'),ensure_ascii=False,separators=(',',':'))
print('60 questions verified')
