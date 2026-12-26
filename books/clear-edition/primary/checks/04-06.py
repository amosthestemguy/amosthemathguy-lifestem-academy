from _c14 import *
from math import gcd,lcm
t=T('04-06');E,P=t.E,t.P
# pictures: 4 bags of 2 red 3 blue; jumps of 10 and 15; bars 4x6=3x8; 5 jumps; 2x12, 3x12; 5x4 tiles; primes of 48, 60
assert gcd(8,12)==4 and 2*2*2*2*3==48 and 2*2*3*5==60
E(1,lcm(10,15),'8{:}30');n=lcm(6,8);E(2,n,n//6,n//8);n=lcm(4,6,10);E(3,n,f'{300//n} more times');g=gcd(24,36);E(4,g,24//g+36//g);E(5,g,24//g,36//g);g=gcd(300,240);E(6,g,(300//g)*(240//g))
S=[n for n in range(7,100) if n%4==n%5==n%6==3];assert S==[63];E(7,63);n=max(k for k in range(3,63) if 50%k==2==62%k);E(8,n,50//n,62//n);E(9,lcm(12,18));g=gcd(42,56);E(10,g,42//g+56//g);n=lcm(40,16);t.W(n,n//16,n//40)
P(1,gcd(16,24));P(2,gcd(180,120));P(3,lcm(6,9));P(4,gcd(20,30));P(5,lcm(10,12));g=gcd(45,75);P(6,120//g,g);P(7,lcm(3,4));assert lcm(10,15,20)==60;P(8,'8:00');P(9,gcd(36,48));g=gcd(420,360);P(10,420*360//g**2);S=[n for n in range(40,61) if n%6==n%8==1];assert S==[49];P(11,49);P(12,max(k for k in range(6,88) if 65%k==5 and 87%k==3));t.done()
