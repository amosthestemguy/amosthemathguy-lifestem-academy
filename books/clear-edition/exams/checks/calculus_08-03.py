from _calc import *
I_=20+10*sin(t**2/10);O_=12+t**2/2
E(Int(12-2*t,(t,1,4)).doit()==21,Int(12-2*t,(t,0,3)).doit()==27,10+Int(8-2*t,(t,0,6)).doit()==22,near(NI(I_,0,6),147.417),near(30+NI(I_-O_,0,6),69.417),near(I_.subs(t,2),23.894),near(rt(I_-O_,5,t),5.110),near(30+NI(I_-O_,0,rt(I_-O_,5,t)),75.637),near(D(I_,t).subs(t,3),3.730),15+150-75==90)
P(r'Snow falls at $r(t)=3+t$ cm per hour. How much falls from $t=0$ to $t=4$?',F(20,'cm'));P(r'A pump moves $6\sqrt t$ liters per minute. How much from $t=0$ to $t=9$?',F(108,'liters'),Int(6*sqrt(t),(t,0,9)).doit())
q=r'A tank has 40 liters at $t=0$. Water enters at $10$ and leaves at $4+t$ liters per hour, $0\le t\le10$. ';A=40+6*t-t**2/2
P('Problems 3 to 7: '+q+r'\par Write $A^\prime(t)$.','6-t',D(A,t));P('Find $A(4)$.',A.subs(t,4));P('When is there the most water, and how much?','at $t=6$, 58 liters',A.subs(t,6)==58);P('Find the least amount on $[0,10]$.',F(40,'liters'),A.subs(t,0)) if 0 else P('How much water leaves in the 10 hours?',F(90,'liters'),Int(4+t,(t,0,10)).doit());P('Compare the amounts at $t=0$ and $t=10$. When is there the least?','40 and 50 liters; least at $t=0$',(A.subs(t,0),A.subs(t,10))==(40,50))
P(r'What does $\dint_2^5R(t)\,dt=80$ mean, if $R$ is in cars per hour?\tall','80 cars pass from hour 2 to hour 5','hand')
a=rt(9*exp(-t/5)-t,3,t)
P(r'\calc Problems 9 to 11: sand arrives at $9e^{-t/5}$ and is taken away at $t$ tons per hour, $0\le t\le6$. There are 5 tons at $t=0$.\par When is there the most sand? Three decimal places.',F(a,'hours',3));P(r'\calc How much sand is there then?',F(5+NI(9*exp(-t/5)-t,0,a),'tons',3));P(r'\calc How much sand is there at $t=6$?',F(5+NI(9*exp(-t/5)-t,0,6),'tons',3))
P(r'$A(0)=12$, $A^\prime(t)=e^{t}$. Find $A(2)$.','11+e^2',11+exp(2));P(r'$R_{\text{in}}(3)=7$ and $R_{\text{out}}(3)=9$. Is the amount growing or falling at $t=3$? How fast?','falling at 2 per unit of time','hand')
M(r'Water enters at $6t$ and leaves at 12 liters per minute. The amount is least at $t$ equal to',2,['0','6','72'],2)
M(r'A tank starts with 20 gallons. In: 5 per minute. Out: 3 per minute. After 8 minutes there are',F(36,'gallons'),['16 gallons','84 gallons','60 gallons'],20+16==36)
M(r'$A(t)$ is an amount. The total that \emph{enters} from 0 to 5 is',r'\dint_0^5R_{\text{in}}(t)\,dt',[r'\dint_0^5\big(R_{\text{in}}(t)-R_{\text{out}}(t)\big)dt',r'A(5)-A(0)',r'R_{\text{in}}(5)-R_{\text{in}}(0)'],'hand')
M(r'$R_{\text{in}}(t)=t^2$, $R_{\text{out}}(t)=2t$, $A(0)=8$. Then $A(3)$ is',8,['17','0','11'],8+9-9)
M(r'The amount has a relative maximum where $R_{\text{in}}-R_{\text{out}}$','changes from positive to negative',['changes from negative to positive','is greatest','is 0 and does not change sign'],'hand')
M(r'$R_{\text{in}}$ is always larger than $R_{\text{out}}$ on $[0,9]$. The greatest amount is at','t=9',['t=0','t=4.5','the $t$ where $R_{\\text{in}}$ is greatest'],'hand')
M(r'Ice melts at $r(t)=\dfrac{8}{t+1}$ kg per hour. From $t=0$ to $t=3$ the melted mass is',r'8\ln4',[r'\ln4','6',r'8\ln3'],Int(8/(t+1),(t,0,3)).doit())
M(r'\calc Cars arrive at $15+5\cos t$ per minute. The number that arrive from $t=0$ to $t=4$ is about',F(60+5*sin(4),'',0) if 0 else 56,['60','47','12'],near(60+5*sin(4),56,0))
finish('08-03')
