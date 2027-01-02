from fractions import Fraction as F
R=lambda a,b:(F(a)/F(b)).as_integer_ratio()
# pictures: 2 groups of 3 red, 2 blue; 5 mangoes 3 pineapples; bars 2:3, 1:5, 2/4 and 3/4, 5:2; practice 4 suns 7 stars, 3 yellow 4 blue
for a,b,r in [(6,4,(3,2)),(12,18,(2,3)),(24,36,(2,3)),(40,200,(1,5)),(1500,500,(3,1)),(F(1,2),F(3,4),(2,3)),(15,20,(3,4)),(10,15,(2,3)),(28,21,(4,3)),(45,60,(3,4)),(50,300,(1,6)),(45,120,(3,8)),(F(1,3),F(1,2),(2,3)),(20,24,(5,6)),(35,10,(7,2)),(9,15,(3,5)),(10,15,(2,3)),(8,20,(2,5)),(20,8,(5,2)),(18,450,(1,25))]:assert R(a,b)==r,(a,b)
assert 20-8==12 and 2+3==5 and 3+4==7 and 15//(7-4)*4==20
