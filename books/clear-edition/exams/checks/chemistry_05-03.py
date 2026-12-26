from chem import *
use('05-03')
ck(6000*RJ,'4.99e4');ck(6*RJ,'49.9');d=1/298-1/308;ck(d,'1.090e-4');ck(math.log(2)*RJ/d,'5.29e4');ck(math.log(2)*RJ/d/1000,'52.9')
ck(60,'60');ck(125,'125');ck(9*RJ,'74.8');ck(50000/RJ,'6.01e3');ck(math.log(3)*RJ/(1/300-1/320)/1000,'43.8');ck(70,'70')
done()
