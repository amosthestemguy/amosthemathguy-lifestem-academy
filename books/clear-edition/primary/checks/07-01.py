from fractions import Fraction as F
# pictures: squares 35, 47, 80, 25, 63; bar 3 of 5; 1.5/5 = 30%; practice bar 7/10, pie 3/4
p=lambda a,b=1:F(a)/F(b)*100
assert 100-80==20 and p(35,100)==35 and F(72,100)==F('0.72') and F(5,100)==F('0.05') and F(25,100)==F(1,4) and F(35,100)==F(7,20)
assert p('0.08')==8 and p(3,5)==60 and F(3,8)==F('0.375') and p(3,8)==F('37.5') and p(12,40)==30==p('1.5',5) and F('0.58')<F(3,5)<F('0.62') and p(21,25)==84
assert p(7,10)==70 and p(3,4)==75 and F(45,100)==F(9,20) and p('0.09')==9 and p('0.65')==65 and p('0.6')==60 and p('0.07')==7 and p(1,2)==50 and p(7,20)==35 and F(5,8)==F('0.625') and p(5,8)==F('62.5')
assert p(18,50)==36 and p(150,1000)==15 and F('0.38')<F(2,5)<F('0.45') and p(34,40)==85 and p(42,50)==84
