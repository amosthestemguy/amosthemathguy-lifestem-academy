# Pictures: the 6 cm line and the 3 cm x 2.5 cm room are drawn in true centimeters.
# In answers 7 and 8 the second number is the exponent in m^2, km^2.
from fractions import Fraction as F; from readpr import check
K=100000
assert F(6*50000,K)==3 and F('7.2')*5==36 and F('4.5')*K/25000==18 and F(K,2)==50000 and F(45*K,9)==500000 and F(3*200,100)*F('2.5')*200/100==30 and 6*F(50000,K)**2==F('1.5')
assert 40*1500==60000 and F(93000-3000,1500)==60 and 300000*F(98,100)/1500==196 and F(25,5)*8==40 and 10*F('2.54')==F('25.4') and 100-296/F('3.7')==20
check('topics/06-09',[7,4*200,F(8*K,50000),F(26,4),(1,K//4),(1,60*K//12),(4*F('3.5'),2),(5*F(200000,K)**2,2),25*1500,120000//1500,25*2000,F(56,8)*5,15*F('2.2'),(F(10500,1000),F(6800,1000)),52-48,200*F(95,100)*F(9,10)])
