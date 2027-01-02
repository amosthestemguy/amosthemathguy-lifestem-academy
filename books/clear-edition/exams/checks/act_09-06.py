# made by exams/act/make.py from exams/act/src/09-06.txt: every check recomputes the answer from the question
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _act import *
# Find the area. All corners are square. Lengths are in feet.
T(None,lambda A:(4*9+6*3==54),[])
# Find the perimeter of the same shape.
T(None,lambda A:(10+3+6+6+4+9==38),[])
# A square of side 10 cm has a circle cut out of it. The circle touches all four sides. Find the area that is left.
T(None,lambda A:(abs(100-25*pi.evalf()-21.46)<.01),[])
# A path 2 m wide goes around a garden of 12 m by 8 m. Find the area of the path.
T(None,lambda A:(16*12-96==96),[])
# Find the volume and the surface area of a box 5 in.\ by 4 in.\ by 3 in.
T(None,lambda A:(2*(20+15+12)==94),[])
# A silo is a cylinder with half a sphere on top. The radius is 6 ft and the cylinder is 20 ft high. Find the volume.
T(None,lambda A:(Rational(1,2)*Rational(4,3)*216==144 and abs(864*pi.evalf()-2714.3)<.1),[])
# Water in a tank 50 cm by 30 cm is 20 cm deep. A stone goes under, and the water rises 2 cm. Find the volume of the stone.
T(None,lambda A:(50*30*2==3000),[])
# A room is 15 ft by 12 ft. Carpet is sold by the square \emph{yard} at \$24. What does the carpet cost?\par A~~\$480\quad B~~\$1,440\quad C~~\$1,920\qu
T(None,lambda A:(15/3*12/3*24==480),[])
# A triangle has base 14 and height 9. Find its area. 
T('63',lambda A:(14*9/2),[])
# A trapezoid has parallel sides 8 and 12 and height 5. Find its area. 
T('50',lambda A:((8+12)*5/2),[])
# A circle has diameter 18. Find its area. 
T('$81\\pi$',lambda A:(81*pi),[])
# A square has area 49. Find its perimeter. 
T('28',lambda A:(4*sqrt(49)),[])
# A box is 7 by 5 by 2. Find its volume. 
T('70',lambda A:(70),[])
# A box is 7 by 5 by 2. Find its surface area. 
T('118',lambda A:(2*(35+14+10)),[])
# A cylinder has radius 4 and height 5. Find its volume. 
T('$80\\pi$',lambda A:(pi*16*5),[])
# A sphere has radius 3. Find its volume. 
T('$36\\pi$',lambda A:(Rational(4,3)*pi*27),[])
# A pyramid has a square base of side 6 and height 7. Find its volume. 
T('84',lambda A:(Rational(1,3)*36*7),[])
# A cube has volume 125. Find its surface area. 
T('150',lambda A:(6*25),[])
# A rectangle of 10 by 6 has a right triangle with legs 4 and 3 cut from a corner. What area is left? 
T('54',lambda A:(60-6),[])
# Every edge of a cube is multiplied by 3. The volume is multiplied by what number? 
T('27',lambda A:(3**3),[])
# A window is a rectangle 4 ft wide and 5 ft high with half a circle on top. What is its area, in square feet?
T('$20+2\\pi$',lambda A:(20+pi*4/2),['$20+4\\pi$', '$20+8\\pi$', '$20+16\\pi$'])
# A yard is 30 m by 20 m. A path 1 m wide goes around the outside. What is the area of the path, in square meters?
T('104',lambda A:(32*22-600),['51', '50', '100'])
# A cylinder holds 48 liters. A cone has the same base and the same height. How many liters does the cone hold?
T('16',lambda A:(48/3),['24', '12', '144'])
# The radius of a circle is made 50\% longer. By what percent does the area grow?
T('125\\%',lambda A:((1.5**2-1)*100),['50\\%', '100\\%', '225\\%'])
# A cube has edges of 6 cm. It is cut into cubes with edges of 2 cm. How many small cubes are there?
T('27',lambda A:((6//2)**3),['9', '3', '108'])
# The perimeter of a rectangle is 34 and its length is 12. What is its area?
T('60',lambda A:(12*(17-12)),['264', '144', '120'])
# A rectangular tank is 60 cm by 40 cm. How deep is 72 liters of water in it? ($1\text{ L}=1{,}000\text{ cm}^3$)
T('30 cm',lambda A:(72000/(60*40)),['3 cm', '18 cm', '33 cm'])
# Two similar triangles have sides in the ratio $3:5$. The small one has area 18. What is the area of the large one?
T('50',lambda A:(18*Rational(25,9)),['30', '20', '45'])
# A paper cup is a cone with radius 3 cm and height 8 cm. About how many cm$^3$ does it hold?
T('75',lambda A:(round((24*pi).evalf())),['226', '25', '151'])
# A square of side 8 is inside a circle, and its four corners are on the circle. What is the area of the circle?
T('$32\\pi$',lambda A:(pi*(4*sqrt(2))**2),['$16\\pi$', '$64\\pi$', '$128\\pi$'])
print('ok',N[0])
