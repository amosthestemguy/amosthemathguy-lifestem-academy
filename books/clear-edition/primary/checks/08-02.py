from fractions import Fraction as F
S=lambda n,*r:[F(n)*x/sum(r) for x in r]
# pictures: boxes = parts, coloured as in each ratio (3:2, 5:4, 2:3:4, 3:5, old 4 new 5, old 4 new 3, 4:3, 4 of 6)
assert S(10,2,3)==[4,6] and S(2000,3,2)==[1200,800] and S(72,5,4)==[40,32] and S(18000,2,3,4)==[4000,6000,8000] and S(120,1,2,3)[1]==40 and S(56,5,3)==[35,21]
assert 900/3*5==1500 and 6/(7-4)*11==22 and 40*5/4==50 and 6000*2/3==4000 and F(1000,800)==F(5,4) and 48*3/4==36
assert S(35,4,3)==[20,15] and 48/4==12 and 12*6==72 and S(600,1,2)==[200,400] and S(45,4,5)==[20,25] and S(84,5,7)==[35,49] and S(24000,1,2,5)==[3000,6000,15000] and S(60,3,4,5)==[15,20,25]
assert 200/4*9==450 and 60*4/3==80 and 90*5/6==75 and F(900,1200)==F(3,4) and 100*7/5==140 and 2500/5*9==4500 and S(180,2,3,4)[2]==80
