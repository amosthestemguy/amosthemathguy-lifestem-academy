# Original SAT Math practice exam: Module 1, then an easier (e) or harder (h) Module 2. 22 questions each.
# Every answer is recomputed here. The script stops unless exactly one choice passes its test.
# Run: python3 sat_math.py   (needs sympy) -> ../data/exam-sat.json
import json,random,os
from collections import Counter
from sympy import *
x,y,t,k,h,c,r=symbols('x y t k h c r',real=True)
L=dict(x=x,y=y,t=t,k=k,h=h,c=c,r=r)
M={'a':[],'e':[],'h':[]};cur='a'
def mc(tp,study,text,choices,test,why,fig=''):
    p=[(s.split('|')[0].strip(),s.split('|')[1].strip() if '|' in s else s.strip().replace('−','-')) for s in choices]
    ok=[bool(test(e if e.startswith('@') else sympify(e,locals=L))) for _,e in p]
    assert len(p)==4 and ok[0] and sum(ok)==1,(text,ok);assert len({d for d,_ in p})==4,text
    M[cur].append(dict(t=tp,s=study,q=text,c=[d for d,_ in p],a=0,w=why,**({'f':fig} if fig else {})))
def gr(tp,study,text,show,value,why,fig=''):
    v=nsimplify(sympify(show.replace('−','-')));assert simplify(v-value)==0,(text,value)
    M[cur].append(dict(t=tp,s=study,q=text,n=str(v),a=show,w=why,**({'f':fig} if fig else {})))
eq=lambda v:lambda e:simplify(e-v)==0
at=lambda f,pts:lambda e:all(abs(N(e.subs(p)-f.subs(p)))<1e-9 for p in pts)
xs=[{x:2,y:3},{x:5,y:1.7},{x:7.3,y:4}]
tag=lambda s:lambda e:e==s
one=lambda S:(lambda L:L[0] if len(L)==1 else 1/0)(list(S))

# ---- figures: small SVGs that take the page's own text color ----
def svg(w,h,label,body):return f'<svg class="fig" viewBox="0 0 {w} {h}" style="max-width:{w}px" role="img" aria-label="{label}"><g fill="none" stroke="currentColor" stroke-width="2">{body}</g></svg>'
T=lambda X,Y,s,a='middle':f'<text x="{X}" y="{Y}" text-anchor="{a}" fill="currentColor" stroke="none" font-size="16">{s}</text>'
def axes(x0,x1,y0,y1,sx,sy,stepx,stepy,label,plot,xl='x',yl='y'):
    m=34;W=(x1-x0)*sx+2*m+14;H=(y1-y0)*sy+2*m;px=lambda u:round(m+(u-x0)*sx,1);py=lambda v:round(m+(y1-v)*sy,1);b=''
    u=x0
    while u<=x1:b+=f'<path d="M{px(u)} {py(y0)}V{py(y1)}" opacity=".18"/>'+(T(px(u),py(0)+18,str(u).replace('-','−')) if u else '');u+=stepx
    v=y0
    while v<=y1:b+=f'<path d="M{px(x0)} {py(v)}H{px(x1)}" opacity=".18"/>'+(T(px(0)-6,py(v)+5,str(v).replace('-','−'),'end') if v else '');v+=stepy
    b+=f'<path d="M{px(x0)} {py(0)}H{px(x1)}M{px(0)} {py(y0)}V{py(y1)}"/>'+T(px(x1)+8,py(0)-8,xl,'start')+T(px(0),py(y1)-10,yl)
    return svg(W,H,label,b+plot(px,py))
def curve(f,a,b,n=60):return lambda px,py:'<path stroke-width="3" d="M'+'L'.join(f'{px(a+(b-a)*i/n)} {py(f(a+(b-a)*i/n))}' for i in range(n+1))+'"/>'
def table(rows,cap):return f'<table class="tb"><caption class="vh">{cap}</caption>'+''.join('<tr>'+''.join(f'<{"th" if i==0 or j==0 else "td"}>{v}</{"th" if i==0 or j==0 else "td"}>' for j,v in enumerate(row))+'</tr>' for i,row in enumerate(rows))+'</table>'

# ================= MODULE 1 =================
mc(0,[10,3],"If 3x + 7 = 28, what is the value of 6x − 1?",["41","42","13","7"],eq((6*x-1).subs(x,one(solve(3*x+7-28,x)))),"Subtract 7 and divide by 3: x = 7. Then 6(7) − 1 = 41. Read to the end: the question doesn’t ask for x.")
mc(2,[2,20],"A school has 240 students, and 35% of them walk to school. How many students do <b>not</b> walk to school?",["156","84","205","165"],eq(240*Rational(65,100)),"If 35% walk, 65% don’t. 0.65 × 240 = 156.")
mc(1,[13,2],"Which expression is equivalent to (4x² − 3x + 5) − (x² + 2x − 1)?",["3x² − 5x + 6|3*x**2-5*x+6","3x² − x + 4|3*x**2-x+4","3x² − 5x + 4|3*x**2-5*x+4","5x² − x + 4|5*x**2-x+4"],eq((4*x**2-3*x+5)-(x**2+2*x-1)),"The minus sign changes every term in the second group: 4x² − 3x + 5 − x² − 2x + 1 = 3x² − 5x + 6.")
mc(0,[12,25],"A plumber charges a $45 visit fee plus $60 for each hour of work. Which function gives the total charge C, in dollars, for h hours of work?",["C(h) = 60h + 45|60*h+45","C(h) = 45h + 60|45*h+60","C(h) = 105h|105*h","C(h) = 60h − 45|60*h-45"],lambda e:e.subs(h,0)==45 and e.subs(h,1)-e.subs(h,0)==60,"The fee is paid once, so it’s the constant, 45. The hourly rate multiplies h.")
mc(3,[33,4],"In triangle ABC, angle A measures 48° and angle B measures 67°. Side AC is extended past C to point D. What is the measure of angle BCD?",["115°|115","65°|65","132°|132","113°|113"],eq(180-(180-48-67)),"An exterior angle equals the sum of the two far interior angles: 48° + 67° = 115°.",svg(330,190,"Triangle ABC with angle A 48 degrees, angle B 67 degrees, and side AC extended to D",'<path d="M30 160H300M30 160L140 38L212 160"/>'+T(20,178,'A')+T(140,28,'B')+T(212,180,'C')+T(308,178,'D')+T(66,152,'48°')+T(142,72,'67°')))
sl=Rational(17-5,6-2)
gr(0,[12,5],"The function f is linear, f(2) = 5 and f(6) = 17. What is the value of f(0)?","−1",5-2*sl,"The slope is (17 − 5)/(6 − 2) = 3. Going back 2 steps from f(2): 5 − 2(3) = −1.")
gr(1,[15,4],"What is the greater solution to the equation x² − 10x + 21 = 0?","7",max(solve(x**2-10*x+21,x)),"Two numbers that multiply to 21 and add to −10 are −3 and −7, so (x − 3)(x − 7) = 0. The solutions are 3 and 7.")
mc(2,[26,6],"The table shows what 70 students in a robotics club like best. One of the students who prefers <b>building</b> is chosen at random. What is the probability that this student is in Grade 10?",["13/19","13/35","13/20","6/19"],eq(Rational(26,12+26)),"Only the building column counts: 12 + 26 = 38 students, and 26 of them are in Grade 10. 26/38 = 13/19.",table([['','Coding','Building','Total'],['Grade 9',18,12,30],['Grade 10',14,26,40],['Total',32,38,70]],'Favorite activity by grade'))
so=solve([x+y-14,3*x+2*y-34],[x,y])
mc(0,[10,11],"A choir sold 14 tickets for a total of $34. Adult tickets cost $3 each and student tickets cost $2 each. How many adult tickets were sold?",["6","8","7","10"],eq(so[x]),"If all 14 were student tickets, the total would be $28. The extra $6 comes from 6 adult tickets at $1 more each. Check: 6(3) + 8(2) = 34.")
mc(1,[16,7],"A sample starts with 1,200 bacteria, and the number doubles every 3 hours. Which function gives the number of bacteria t hours after the start?",["P(t) = 1,200(2)<sup>t/3</sup>|1200*2**(t/3)","P(t) = 1,200(2)<sup>3t</sup>|1200*2**(3*t)","P(t) = 1,200(3)<sup>t/2</sup>|1200*3**(t/2)","P(t) = 1,200(2/3)<sup>t</sup>|1200*(2/3)**t"],lambda e:abs(N(e.subs(t,3))-2400)<1e-6 and abs(N(e.subs(t,6))-4800)<1e-6,"Test t = 3: the count must be 2,400. Only 2<sup>t/3</sup> gives exactly one doubling after 3 hours.")
mc(0,[12,7],"Ada is reading a book. The equation y = 84 − 6x gives the number of pages y she has left after x days. What is the best interpretation of 84 in this equation?",["The number of pages she had left when she started counting|@s","The number of pages she reads each day|@r","The number of days she needs to finish|@d","The number of pages she has read after x days|@p"],tag('@s'),"When x = 0, y = 84. So 84 is the starting number of pages. She reads 6 each day, and finishes in 84/6 = 14 days.")
gr(3,[28,1],"A ladder 6.5 meters long leans against a vertical wall. Its foot is 2.5 meters from the wall on level ground. How high up the wall, in meters, does the ladder reach?","6",sqrt(Rational(13,2)**2-Rational(5,2)**2),"6.5² − 2.5² = 42.25 − 6.25 = 36, and √36 = 6. This is the 5-12-13 triangle cut in half. A Babylonian tablet about 3,700 years old lists triangles like these.")
mc(1,[15,5],"The graph of y = f(x) is shown. Which equation could define f?",["f(x) = (x + 1)(x − 5)|(x+1)*(x-5)","f(x) = (x − 1)(x + 5)|(x-1)*(x+5)","f(x) = (x + 1)(x + 5)|(x+1)*(x+5)","f(x) = (x − 2)² + 9|(x-2)**2+9"],lambda e:e.subs(x,-1)==0 and e.subs(x,5)==0 and e.subs(x,2)==-9,"The graph crosses the x-axis at −1 and 5, so the factors are (x + 1) and (x − 5). Check the lowest point: (3)(−3) = −9 at x = 2.",axes(-3,7,-10,8,24,14,1,2,'A parabola opening upward that crosses the x-axis at negative 1 and 5, with lowest point (2, negative 9)',curve(lambda u:(u+1)*(u-5),-2,6)))
gr(2,[25,7],"The mean of Tunde’s first 5 test scores is 82. After a 6th test, the mean of all 6 scores is 84. What was the 6th score?","94",6*84-5*82,"Work with totals. Six scores total 6 × 84 = 504, and the first five total 5 × 82 = 410. 504 − 410 = 94.")
gr(0,[12,31],"Line k has equation 2x + 5y = 10. Line m is perpendicular to line k. What is the slope of line m?","5/2",-1/Rational(-2,5),"Solve for y: y = −(2/5)x + 2. The slope of k is −2/5, so the slope of m is 5/2. You may type 5/2 or 2.5.")
mc(1,[14,2],"For x &gt; 3, which expression is equivalent to (x² − 9)/(x² − x − 6)?",["(x + 3)/(x + 2)|(x+3)/(x+2)","(x − 3)/(x + 2)|(x-3)/(x+2)","(x + 3)/(x − 2)|(x+3)/(x-2)","9/(x + 6)|9/(x+6)"],eq((x**2-9)/(x**2-x-6)),"Factor: (x − 3)(x + 3) over (x − 3)(x + 2). Cancel the shared factor x − 3.")
mc(0,[11,14],"A teacher will buy n notebooks at $4 each and c calculators at $15 each. She can spend at most $120 and needs at least 10 items in total. Which system shows this?",["4n + 15c ≤ 120 and n + c ≥ 10|@ok","4n + 15c ≥ 120 and n + c ≤ 10|@1","15n + 4c ≤ 120 and n + c ≥ 10|@2","4n + 15c ≤ 10 and n + c ≥ 120|@3"],tag('@ok'),"“At most” means ≤ and goes with the money. “At least” means ≥ and goes with the count of items.")
mc(2,[25,22],"From a random sample of 400 voters in one city, researchers estimate that 62% of the city’s voters support a new library, with a margin of error of 4 percentage points. Which conclusion is best supported?",["It is plausible that between 58% and 66% of the city’s voters support the library|@ok","Exactly 62% of the city’s voters support the library|@1","Between 58% and 66% of all voters in the country support the library|@2","The library is supported by 62 of the 400 voters in the sample|@3"],tag('@ok'),"62% − 4% = 58% and 62% + 4% = 66%. The result reaches only the group that was sampled at random: voters in this city.")
rt=[s for s in solve(x**2-2*x-15,x) if sqrt(2*s+15)==s]
gr(1,[9,14],"What value of x satisfies √(2x + 15) = x?","5",one(rt),"Square both sides: x² − 2x − 15 = 0, so x = 5 or x = −3. Check both: √25 = 5 works, but √9 = 3, not −3.")
mc(3,[32,7],"In the xy-plane, the graph of x² + y² − 6x + 8y = 11 is a circle. What is the radius of the circle?",["6","√11|sqrt(11)","36","11"],eq(sqrt(11+9+16)),"Complete both squares: (x − 3)² + (y + 4)² = 11 + 9 + 16 = 36. The radius is √36 = 6.")
mc(0,[12,26],"The system 3x − 4y = 10 and 6x + ky = 15 has no solution. What is the value of the constant k?",["−8","8","−4","4"],lambda e:linsolve([3*x-4*y-10,6*x+e*y-15],[x,y])==EmptySet,"No solution means parallel lines. Doubling the first equation gives 6x − 8y = 20, so k = −8. Since 20 ≠ 15, the lines never meet.")
mc(1,[15,11],"The graph of y = 2x² − 12x + c, where c is a constant, touches the x-axis at exactly one point. What is the value of c?",["18","36","9","6"],lambda e:discriminant(2*x**2-12*x+e,x)==0,"One point means the discriminant is 0: (−12)² − 4(2)c = 0, so 144 = 8c and c = 18. In factored form, y = 2(x − 3)².")

# ================= MODULE 2, EASIER =================
cur='e'
mc(0,[10,4],"What value of x satisfies 5(x − 2) = 3x + 8?",["9","5","−1","3"],eq(one(solve(5*(x-2)-3*x-8,x))),"Multiply out: 5x − 10 = 3x + 8. Then 2x = 18, so x = 9.")
mc(2,[5,6],"A printer prints 24 pages in 90 seconds. At this rate, how many pages does it print in 5 minutes?",["80","120","16","72"],eq(Rational(24,90)*300),"5 minutes is 300 seconds. 24/90 × 300 = 80. Another way: 24 pages in 1.5 minutes is 16 pages a minute.")
mc(1,[13,5],"Which expression is equivalent to x² + 5x − 24?",["(x + 8)(x − 3)|(x+8)*(x-3)","(x − 8)(x + 3)|(x-8)*(x+3)","(x + 6)(x − 4)|(x+6)*(x-4)","(x + 12)(x − 2)|(x+12)*(x-2)"],eq(x**2+5*x-24),"Find two numbers that multiply to −24 and add to 5: 8 and −3.")
mc(3,[31,22],"A rectangular box is 8 inches long, 5 inches wide and 3.5 inches high. What is its volume, in cubic inches?",["140","16.5","171","40"],eq(8*5*Rational(7,2)),"Volume is length × width × height: 8 × 5 × 3.5 = 140. The choice 171 is the surface area.")
gr(0,[12,6],"In the xy-plane, the graph of 4x − 3y = 24 crosses the x-axis at the point (a, 0). What is the value of a?","6",one(solve((4*x-3*y-24).subs(y,0),x)),"On the x-axis, y = 0. So 4a = 24 and a = 6.")
mc(1,[12,9],"If f(x) = x² − 3x + 2, what is f(−4)?",["30","6","−2","−26"],eq((x**2-3*x+2).subs(x,-4)),"Use parentheses: (−4)² − 3(−4) + 2 = 16 + 12 + 2 = 30.")
R=S.Reals
mc(0,[11,8],"Which inequality gives all solutions to 7 − 2x ≤ 15?",["x ≥ −4|Interval(-4,oo)","x ≤ −4|Interval(-oo,-4)","x ≥ 4|Interval(4,oo)","x ≤ −11|Interval(-oo,-11)"],lambda e:e==solveset(7-2*x<=15,x,R),"Subtract 7: −2x ≤ 8. Dividing by −2 turns the sign around: x ≥ −4. Test x = 0: 7 ≤ 15 is true.")
pts=[(0,5),(1,6),(2,11),(3,12),(4,17),(5,18),(6,23)]
mc(2,[25,18],"The scatterplot shows the height of a plant, in centimeters, over 6 weeks, with a line of best fit. If the pattern continues, which height does the line predict for week 10?",["34 cm|34","30 cm|30","40 cm|40","28 cm|28"],eq(4+3*10),"The line passes through (0, 4) and (4, 16), so it rises 12/4 = 3 cm a week. 4 + 3(10) = 34.",axes(0,7,0,26,44,9,1,4,'Scatterplot of height against week with a line of best fit through (0, 4) and (4, 16)',lambda px,py:''.join(f'<circle cx="{px(u)}" cy="{py(v)}" r="4.5" fill="currentColor"/>' for u,v in pts)+f'<path stroke-width="3" d="M{px(0)} {py(4)}L{px(7)} {py(25)}"/>','week','cm'))
gr(1,[15,8],"About 1,200 years ago in Baghdad, al-Khwarizmi solved this equation: x² + 10x = 39. What is its positive solution?","3",max(solve(x**2+10*x-39,x)),"He completed the square: x² + 10x + 25 = 64, so (x + 5)² = 8² and x = 3. Our word “algebra” comes from the title of his book.")
mc(3,[31,13],"The Greek thinker Thales is said to have measured a pyramid by its shadow. Suppose a vertical stick 1.5 meters tall casts a shadow 2 meters long. At the same time, a tower casts a shadow 36 meters long. How tall is the tower, in meters?",["27","48","24","35.5"],eq(Rational(3,2)/2*36),"The Sun makes similar triangles, so height ÷ shadow is the same for both: 1.5/2 = 0.75. Then 0.75 × 36 = 27.")
mc(0,[12,4],"The table shows four values of the linear function f. Which equation defines f?",["f(x) = 11 − 1.5x|11-3*x/2","f(x) = 11 − 3x|11-3*x","f(x) = 11 + 1.5x|11+3*x/2","f(x) = 8 − 1.5x|8-3*x/2"],lambda e:all(e.subs(x,u)==v for u,v in[(0,11),(2,8),(4,5),(6,2)]),"At x = 0 the value is 11. Each time x goes up 2, f(x) goes down 3, so the slope is −3/2 = −1.5.",table([['x',0,2,4,6],['f(x)',11,8,5,2]],'Values of f'))
mc(1,[9,2],"Which expression is equivalent to (3x²y)²(2xy³)?",["18x⁵y⁵|18*x**5*y**5","6x⁵y⁵|6*x**5*y**5","18x⁴y⁵|18*x**4*y**5","36x⁶y⁸|36*x**6*y**8"],eq((3*x**2*y)**2*(2*x*y**3)),"Square first: 9x⁴y². Then multiply by 2xy³ and add the exponents: 18x⁵y⁵.")
gr(2,[2,29],"A jacket is on sale for 20% off. The sale price is $68. What was the original price, in dollars?","85",Rational(68)/Rational(8,10),"The sale price is 80% of the original: 0.8p = 68, so p = 85. Adding 20% to 68 gives 81.60, which is a common mistake.")
s2=solve([y-2*x-1,x+y-13],[x,y])
gr(0,[10,11],"The solution to the system y = 2x + 1 and x + y = 13 is (x, y). What is the value of xy?","36",s2[x]*s2[y],"Put 2x + 1 in place of y: x + 2x + 1 = 13, so x = 4 and y = 9. Then xy = 36.")
mc(1,[16,7],"A car is bought for $24,000 and loses 15% of its value each year. Which function gives its value, in dollars, after t years?",["V(t) = 24,000(0.85)<sup>t</sup>|24000*(85/100)**t","V(t) = 24,000(0.15)<sup>t</sup>|24000*(15/100)**t","V(t) = 24,000(1.15)<sup>t</sup>|24000*(115/100)**t","V(t) = 24,000 − 0.15t|24000-15*t/100"],lambda e:abs(N(e.subs(t,1))-20400)<1e-6 and abs(N(e.subs(t,2))-17340)<1e-6,"Losing 15% leaves 85%, so multiply by 0.85 each year.")
gr(3,[28,6],"In right triangle ABC, angle C is the right angle, AB = 26 and BC = 10. What is the value of cos A?","12/13",sqrt(26**2-10**2)/26,"AC = √(676 − 100) = 24. Cosine is the side next to the angle over the longest side: 24/26 = 12/13. The decimal .9231 is also accepted.",svg(320,170,"Right triangle ABC with the right angle at C, AB 26 and BC 10",'<path d="M30 140H270V40Z M254 140V124H270"/>'+T(18,146,'A')+T(284,38,'B')+T(284,150,'C')+T(140,78,'26')+T(288,96,'10')))
mc(0,[12,31],"Which equation defines the line that passes through (0, −3) and is parallel to the graph of 2x − y = 5?",["y = 2x − 3|2*x-3","y = −2x − 3|-2*x-3","y = 2x − 5|2*x-5","y = −(1/2)x − 3|-x/2-3"],lambda e:e.subs(x,0)==-3 and diff(e,x)==2,"Rewrite the line as y = 2x − 5. Parallel lines share the slope 2, and the new line crosses the y-axis at −3.")
mc(1,[15,16],"A ball is thrown upward. Its height, in feet, after t seconds is h(t) = −16t² + 64t + 5. What is the greatest height the ball reaches, in feet?",["69","64","5","53"],eq((-16*t**2+64*t+5).subs(t,2)),"The top comes at t = −64/(2 × −16) = 2 seconds. h(2) = −64 + 128 + 5 = 69.")
mc(1,[11,17],"What is the sum of the solutions to |2x − 5| = 11?",["5","11","8","−3"],eq(sum(solveset(Abs(2*x-5)-11,x,R))),"Either 2x − 5 = 11, so x = 8, or 2x − 5 = −11, so x = −3. The sum is 5.")
mc(3,[32,3],"A circle has a radius of 9. What is the length of an arc with a central angle of 80°?",["4π|4*pi","8π|8*pi","18π|18*pi","2π|2*pi"],eq(Rational(80,360)*2*pi*9),"The arc is 80/360 = 2/9 of the circle. The whole circumference is 18π, so the arc is 4π. The choice 18π is the area of the sector.")
mc(1,[15,13],"At which point (x, y) do the graphs of y = x² − 4x + 7 and y = 2x − 2 meet?",["(3, 4)|@3,4","(−3, −8)|@-3,-8","(1, 0)|@1,0","(2, 3)|@2,3"],lambda e:(lambda u,v:v==u*u-4*u+7 and v==2*u-2)(*map(int,e[1:].split(','))),"Set them equal: x² − 6x + 9 = 0, so (x − 3)² = 0 and x = 3. Then y = 2(3) − 2 = 4.")
mc(0,[10,10],"The equation 3(2x + a) = 6x + 12 is true for every value of x. What is the value of the constant a?",["4","12","2","36"],lambda e:expand(3*(2*x+e)-6*x-12)==0,"Multiply out: 6x + 3a = 6x + 12. For this to hold for every x, 3a = 12, so a = 4.")

# ================= MODULE 2, HARDER =================
cur='h'
mc(0,[10,4],"What value of x satisfies (2/3)(x − 6) = x/2 + 1?",["30","42","18","10"],eq(one(solve(Rational(2,3)*(x-6)-x/2-1,x))),"Multiply by 6: 4(x − 6) = 3x + 6, so 4x − 24 = 3x + 6 and x = 30.")
mc(1,[9,4],"For x &gt; 0, which expression is equivalent to ∛(x²) · √x?",["x<sup>7/6</sup>|x**(7/6)","x<sup>1/3</sup>|x**(1/3)","x<sup>3/5</sup>|x**(3/5)","x<sup>5/6</sup>|x**(5/6)"],at(x**Rational(2,3)*sqrt(x),xs),"Write the roots as powers and add: 2/3 + 1/2 = 7/6.")
mc(2,[2,30],"The price of a phone rises 30%, and then the new price falls 20%. How does the final price compare with the original price?",["It is 4% higher|104","It is 10% higher|110","It is 6% lower|94","It is 4% lower|96"],eq(100*Rational(13,10)*Rational(8,10)),"Multiply: 1.30 × 0.80 = 1.04. The 20% is taken from a larger number, so you can’t just subtract 20 from 30.")
g=lambda u:-2+Rational(12,4)*(u-3)
gr(0,[12,9],"The function f is linear, with f(3) = −2, f(7) = 10 and f(k) = 25. What is the value of k?","12",one(solve(g(k)-25,k)),"The slope is 12/4 = 3. From 10 up to 25 is 15 more, which takes 15/3 = 5 steps past 7. So k = 12.")
mc(3,[31,23],"Cylinder B has twice the radius of cylinder A and half its height. The volume of cylinder B is how many times the volume of cylinder A?",["2","1","4","1/2"],eq(simplify((pi*(2*r)**2*(h/2))/(pi*r**2*h))),"Radius is squared, so doubling it multiplies the volume by 4. Halving the height brings that to 2.")
mc(1,[13,3],"The equation (2x + a)(x − 5) = 2x² + bx − 35 is true for all x, where a and b are constants. What is the value of b?",["−3","17","−17","3"],lambda e:expand((2*x+7)*(x-5)-(2*x**2+e*x-35))==0,"The constants give −5a = −35, so a = 7. The x-terms give b = −10 + 7 = −3.")
s3=solve([5*x+2*y-17,3*x-4*y-5],[x,y])
mc(0,[10,11],"If 5x + 2y = 17 and 3x − 4y = 5, what is the value of 8x − 2y?",["22","12","85","2"],eq(8*s3[x]-2*s3[y]),"Look before you solve: adding the two equations gives 8x − 2y = 22 at once.")
rr=solve(2*x**2-8*x+3,x)
gr(1,[15,7],"The solutions to 2x² − 8x + 3 = 0 are r and s. What is the value of r² + s²?","13",simplify(rr[0]**2+rr[1]**2),"The sum of the solutions is 8/2 = 4 and the product is 3/2. Then r² + s² = (r + s)² − 2rs = 16 − 3 = 13.")
from statistics import mean,pstdev
A,B=[4,5,5,5,6],[1,3,5,7,9]
stt={'@ok':mean(A)==mean(B) and pstdev(A)<pstdev(B),'@1':mean(A)==mean(B) and pstdev(A)==pstdev(B),'@2':mean(A)<mean(B) and pstdev(A)<pstdev(B),'@3':mean(A)==mean(B) and pstdev(A)>pstdev(B)}
mc(2,[25,9],"Data set A is 4, 5, 5, 5, 6. Data set B is 1, 3, 5, 7, 9. Which statement is true?",["The means are equal, and B has the greater standard deviation|@ok","The means are equal, and the standard deviations are equal|@1","B has the greater mean and the greater standard deviation|@2","The means are equal, and A has the greater standard deviation|@3"],lambda e:stt[e],"Both sets total 25, so both means are 5. The values in B lie further from 5, so its standard deviation is greater. No calculation is needed.")
gr(3,[28,21],"The angles (2k + 14)° and (3k − 9)° are both acute, and sin (2k + 14)° = cos (3k − 9)°. What is the value of k?","17",one(solve(2*k+14+3*k-9-90,k)),"The sine of an acute angle equals the cosine of the angle that completes 90°. So 2k + 14 + 3k − 9 = 90, 5k = 85 and k = 17. The angles are 48° and 42°.")
val={'@ok':Rational(1,4),'@1':4,'@2':Rational(1,3)}
mc(1,[16,9],"The function A(t) = 500(1.08)<sup>4t</sup> gives the value of an investment, in dollars, after t years. Which statement is the best interpretation of the model?",["The value increases by 8% every 3 months|@ok","The value increases by 8% every 4 years|@1","The value increases by 8% every 4 months|@2","The value increases by 32% every year|@3"],lambda e:abs(1.08**(4*float(val[e]))-1.08)<1e-9 if e in val else abs(1.08**4-1.32)<1e-9,"The exponent 4t goes up by 1 when t goes up by 1/4 of a year, which is 3 months. Over a whole year the growth is 1.08⁴ ≈ 1.36, or about 36%.")
mc(0,[11,14],"Which point (x, y) is a solution to the system y &gt; 2x − 3 and x + 2y ≤ 8?",["(1, 2)|@1,2","(4, 1)|@4,1","(2, 4)|@2,4","(3, 3)|@3,3"],lambda e:(lambda u,v:v>2*u-3 and u+2*v<=8)(*map(int,e[1:].split(','))),"For (1, 2): 2 &gt; −1 and 1 + 4 = 5 ≤ 8. The point (3, 3) fails because 3 is not greater than 3.")
mc(1,[15,9],"The graph of the quadratic function f has its vertex at (4, −18) and passes through (1, 0). What is f(0)?",["14","32","−18","7"],eq((lambda q:q*16-18)(Rational(18,9))),"Write f(x) = a(x − 4)² − 18. From f(1) = 0, 9a = 18 and a = 2. Then f(0) = 2(16) − 18 = 14.")
gr(0,[10,16],"A chemist mixes a 20% salt solution with a 50% salt solution to make 12 liters of a 30% salt solution. How many liters of the 50% solution are used?","4",one(solve(Rational(2,10)*(12-x)+Rational(5,10)*x-Rational(3,10)*12,x)),"With x liters of the 50% solution: 0.2(12 − x) + 0.5x = 3.6. So 0.3x = 1.2 and x = 4.")
gr(2,[5,8],"A solid aluminum block measures 4 cm by 5 cm by 10 cm. Aluminum has a density of 2.7 grams per cubic centimeter. What is the mass of the block, in <b>kilograms</b>?","0.54",Rational(27,10)*200/1000,"The volume is 200 cm³, so the mass is 200 × 2.7 = 540 grams. Divide by 1,000 to get 0.54 kilograms.")
good=FiniteSet(*[s for s in solve(x**2-16,x) if s!=4])
mc(1,[14,3],"What are all the solutions to x²/(x − 4) = 16/(x − 4)?",["−4 only|{-4}","4 only|{4}","−4 and 4|{-4,4}","There are no solutions|EmptySet"],lambda e:(FiniteSet(*e) if isinstance(e,(set,frozenset)) else e)==good,"x² = 16 gives 4 and −4. But x = 4 makes the bottom 0, so it must be thrown out.")
R9=one(solve(Rational(120,360)*2*pi*r-6*pi,r))
mc(3,[32,3],"In a circle, a central angle of 120° cuts off an arc of length 6π. What is the area of the sector formed by this angle?",["27π|27*pi","81π|81*pi","54π|54*pi","18π|18*pi"],eq(Rational(1,3)*pi*R9**2),"The arc is 1/3 of the circle, so the circumference is 18π and the radius is 9. The sector is 1/3 of 81π, which is 27π.",svg(230,230,"Circle with a 120 degree central angle and an arc of length 6 pi",'<circle cx="115" cy="115" r="85"/><path d="M200 115H115L72.5 41.4"/>'+T(136,104,'120°')+T(186,44,'6π')))
mc(1,[13,18],"The polynomial p(x) = x³ − 2x² − 5x + k is divisible by x − 3. What is the value of the constant k?",["6","−6","24","30"],lambda e:(x**3-2*x**2-5*x+e).subs(x,3)==0,"If x − 3 is a factor, p(3) = 0. So 27 − 18 − 15 + k = 0, which gives k = 6.")
mc(0,[12,26],"The system 4x + 3y = 7 and ax + 6y = b has infinitely many solutions, where a and b are constants. What is a + b?",["22","11","14","15"],eq(4*2+7*2),"The two equations must be the same line. The y-terms show that everything is doubled: a = 8 and b = 14, so a + b = 22.")
mc(1,[15,11],"The line y = 2x + c, where c is a constant, meets the graph of y = x² − 6x + 20 at exactly one point. What is the value of c?",["4","20","−4","16"],lambda e:discriminant(x**2-6*x+20-2*x-e,x)==0,"Set them equal: x² − 8x + (20 − c) = 0. One solution means 64 − 4(20 − c) = 0, so c = 4.")
mc(3,[31,4],"A regular hexagon has a perimeter of 48. What is its area?",["96√3|96*sqrt(3)","16√3|16*sqrt(3)","64√3|64*sqrt(3)","192"],eq(6*sqrt(3)/4*8**2),"Each side is 8, and the hexagon splits into 6 equilateral triangles. Each has area (√3/4)(8²) = 16√3, so the total is 96√3. Bees build with this shape.")
mc(0,[12,3],"In the xy-plane, a line with a slope of 2 passes through the points (k, 7) and (3, k). What is the value of k?",["13/3","−1","13","3/13"],eq(one(solve((k-7)-2*(3-k),k))),"The slope formula gives (k − 7)/(3 − k) = 2. So k − 7 = 6 − 2k, 3k = 13 and k = 13/3.")

top=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../topics.json')));top=top if isinstance(top,list) else list(top.values())[0];sk={l['n']:len(l['skills']) for l in top}
want={'a':({0:8,1:7,2:4,3:3},6),'e':({0:7,1:8,2:3,3:4},5),'h':({0:7,1:8,2:3,3:4},5)}
rnd=random.Random(11)
for m,Q in M.items():
    assert len(Q)==22 and Counter(q['t'] for q in Q)==want[m][0],(m,Counter(q['t'] for q in Q));assert sum('n' in q for q in Q)==want[m][1],m
    slots=[0,1,2,3]*5;rnd.shuffle(slots)
    for q in Q:
        assert 1<=q['s'][1]<=sk[q['s'][0]],q['s']
        if 'c' in q:
            good_,rest=q['c'][0],q['c'][1:];rnd.shuffle(rest);p=slots.pop();rest.insert(p,good_);q['c']=rest;q['a']=p
    print(m,Counter(q['a'] for q in Q if 'c' in q))
D=dict(id='sat',minutes=35,by='original',route=14,topics=['Algebra','Advanced Math','Problem-Solving and Data Analysis','Geometry and Trigonometry'],mods=M)
json.dump(D,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/exam-sat.json'),'w'),ensure_ascii=False,separators=(',',':'))
print('66 questions verified')
