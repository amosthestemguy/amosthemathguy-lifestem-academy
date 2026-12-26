from _cm import *
from statistics import mean,median,pstdev
P(1,12/48);P(2,2+4+6+5+3);P(3,3);P(4,r(100*25/70,1));P(5,108);P(6,900*72//360);P(7,(64-40)//4);P(8,9+7);P(9,mean([6,8,11,15]));P(10,median([12,5,9,20,7,10]));P(11,70-53);P(12,'mean');P(13,15);D=[[7,8,8,9],[1,8,8,15],[4,6,10,12],[0,0,16,16]];yes(14,min(map(pstdev,D))==pstdev(D[0]),'7,8,8,9');P(15,'does not change');P(16,68,92);P(17,'16%');P(18,1.6);P(19,'strong, negative');P(20,2.5*12+10)
done(exam=True)
