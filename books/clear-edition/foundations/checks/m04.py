# Picture: trail drawn to scale, 0 to 7 1/2 miles, points at 0, 2 1/4, 5, 7 1/2.
from fractions import Fraction as F; from readpr import check
fl,mi=F(3,2),F(5,4)
check('missions/04',[fl-mi,5-F(9,4),(fl*F(6,4),mi*F(6,4)),9/fl,F(15,2)/F(3,4),60*F(3,4)*F(1,3),F(5,6)*F(2,5),F(15,2)/F(15,4),54/(F(3,5)*F(1,2))])
