# Lines/planes: naming problems checked by hand from the pictures: Ex 1-10, Pr 1-12, 14.
from math import comb
from sympy import *
x=symbols('x')
assert comb(3,2)==3 and comb(4,2)==6 and comb(5,2)==10
# greatest number of crossings of 3 lines = pairs of lines
assert comb(3,2)==3
# Ex 1 picture: A,B,C on line l
assert Point(0.8,0.2).is_collinear(Point(2,0.5),Point(3.4,0.85))
