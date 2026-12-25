from vol1_ch5_ch6_helper import *
# Words and place values re-read by hand: examples 1-7, practice 1-5. The numbers behind them are checked here.
assert F('2.45')==2+Fr(45,100) and F('0.106')==Fr(106,1000) and F('0.0375')==Fr(375,10000) and F('6.04')==6+Fr(4,100)
dig=lambda x,p:int(F(x)*10**p)%10
assert [dig('2.146',3),dig('0.53',2),dig('14.807',1),dig('7.0125',4),dig('40.25',1)]==[6,3,8,5,2]
def order(*a): return tuple(sorted(a,key=F))
def seq(s,*a):
    o=order(*a); return s.join(o)
lt=lambda a,b:'$<$' if F(a)<F(b) else '$>$'
assert F('3.09')<F('3.1')
E=['two and forty-five hundredths','seven tenths','one hundred six thousandths',13+Fr(9,100),'thousandths','hundredths','tenths',
 F('.25'),F('.6'),F('.08'),F('.125'),'0.5>0.45' if F('.5')>F('.45') else '!','<',seq('<','0.3','0.13','0.03'),seq('<','0.7','0.07','0.707','0.77'),
 rnd('3.486','.01'),rnd('14.6285','.1'),rnd('27.35','1'),rnd('9.996','.01')]
assert Fr(4,10)<F('.405')<F('.41')
P=['three hundred seventy-five ten-thousandths','six and four hundredths',20+Fr(15,1000),'ten-thousandths','tenths',F('.35'),F('.8'),F('.375'),
 lt('.62','.602'),lt('5.008','5.08'),seq(', ','12.08','12.8','12.18'),seq(', ','0.4','0.044','0.404','0.44'),
 rnd('14.6285','.01'),rnd('.4549','.001'),rnd('6.97','.1'),F('.405')]
check('05-01',E,P)
