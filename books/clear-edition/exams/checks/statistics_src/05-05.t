\input{exams/statistics/stat}
\topic{5.5}{Normal Probabilities}

\begin{definitions}
\defn{Standard normal distribution}{The normal distribution with mean 0 and standard deviation 1. Its values are $z$-scores.}{}
\defn{Standardize}{Change a value to a $z$-score: $z=\dfrac{x-\mu}{\sigma}$}{}
\defn{Table of $z$-scores}{A table that gives the area to the \textbf{left} of a $z$-score.}{}
\end{definitions}

\key{Left area: read the table. Right area: 1 minus the table value. Between two values: larger left area minus smaller left area. Draw and shade the curve first.}

\skill{Use the table}
\extfig{Find $P(Z<1.25)$.}{
Row 1.2, column .05 & $1.25=1.2+0.05$\\
$<<Phi(1.25)|4>>$ & The table gives the area to the left.}{{\footnotesize\begin{tabular}{|c|c|c|c|}\hline\rowcolor{tint}$z$&.04&.05&.06\\\hline 1.1&<<Phi(1.14)|4>>&<<Phi(1.15)|4>>&<<Phi(1.16)|4>>\\\hline 1.2&<<Phi(1.24)|4>>&\textbf{<<Phi(1.25)|4>>}&<<Phi(1.26)|4>>\\\hline 1.3&<<Phi(1.34)|4>>&<<Phi(1.35)|4>>&<<Phi(1.36)|4>>\\\hline\end{tabular}}}
\extfig{Find $P(Z>1.25)$.}{
$1-<<Phi(1.25)|4>>$ & Right area is 1 minus left area.\\
$=<<1-Phi(1.25)|4>>$ & }{<<norm(0,1,((1.25,4),),'$z$',[-3,-2,-1,0,1.25,3],w=5,h=1.6)>>}
\extfig{Find $P(-0.80<Z<1.25)$.}{
$P(Z<1.25)-P(Z<-0.80)$ & Larger left area minus smaller left area\\
$=<<Phi(1.25)|4>>-<<Phi(-.8)|4>>$ & \\
$=<<Phi(1.25)-Phi(-.8)|4>>$ & }{<<norm(0,1,((-.8,1.25),),'$z$',[-3,-2,-.8,0,1.25,3],w=5,h=1.6)>>}

\skill{Standardize first}
\extfig{The time to fix a flat tire is normal with mean 24 minutes and standard deviation 5 minutes. Find the probability that a repair takes less than 18 minutes.}{
Normal, $\mu=24$, $\sigma=5$ & Name the distribution.\\
$z=\frac{18-24}{5}=<<-1.2|2>>$ & Standardize.\\
$P(X<18)=P(Z<-1.20)$ & Left area\\
$=<<Phi(-1.2)|4>>$ & }{<<norm(24,5,((0,18),),'Minutes',[9,14,18,24,29,34,39],w=5,h=1.6)>>}
\ext{Use Example 4. Find the probability that a repair takes more than 30 minutes.}{
$z=\frac{30-24}{5}=<<1.2|2>>$ & \\
$1-<<Phi(1.2)|4>>=<<1-Phi(1.2)|4>>$ & It is equal to the answer of Example 4, because the curve is symmetric.}
\ext{Use Example 4. Find the probability that a repair takes from 20 to 32 minutes.}{
$z=\frac{20-24}{5}=<<-.8|2>>$, \; $z=\frac{32-24}{5}=<<1.6|2>>$ & Standardize both.\\
$<<Phi(1.6)|4>>-<<Phi(-.8)|4>>=<<Phi(1.6)-Phi(-.8)|4>>$ & About 73\% of the repairs}

\skill{With a calculator}
@@
c=normalcdf(20,32,24,5)
@@
\ext{Do Example 6 with a calculator.}{
\ky{normalcdf(20,32,24,5)} & \ky{normalcdf(lower,upper,}$\mu,\sigma$\ky{)}\\
$\approx <<c|4>>$ & }
\ext{What do you type for $P(X>30)$ in Example 5?}{
\ky{normalcdf(30,1E99,24,5)} & There is no upper end, so use a very large number.\\
$\approx <<normalcdf(30,INF,24,5)|4>>$ & For $P(X<18)$, the lower number is \ky{-1E99}.}

\skill{Longer problems}
@@
q=normalcdf(-INF,18,24,5)
@@
\ext{Three repairs from Example 4 are chosen at random. Find the probability that all three take less than 18 minutes.}{
$(<<q|4>>)^3\approx <<q**3|4>>$ & The repairs are independent, so multiply.}
@@
r=normalcdf(496,INF,500,2.5);t=normalcdf(503,INF,500,2.5)
@@
\ext{Bags of rice have normal weights with mean 500 g and standard deviation 2.5 g. A bag is accepted if it weighs from 496 to 503 g. What proportion is not accepted?}{
$z=\frac{496-500}{2.5}=<<-1.6|2>>$, \; $z=\frac{503-500}{2.5}=<<1.2|2>>$ & \\
Accepted: $<<Phi(1.2)|4>>-<<Phi(-1.6)|4>>=<<Phi(1.2)-Phi(-1.6)|4>>$ & \\
Not accepted: $1-<<Phi(1.2)-Phi(-1.6)|4>>=<<1-Phi(1.2)+Phi(-1.6)|4>>$ & The complement}
@@
n=1-Phi(1.2);b=1-(1-n)**4
@@
\ext{Use Example 5. Four repairs are chosen at random. Find the probability that at least one takes more than 30 minutes.}{
$1-(1-<<n|4>>)^4$ & ``At least one'': 1 minus ``none''\\
$\approx <<b|3>>$ & A normal probability is used as $p$ in a binomial setting.}

\calc{\ky{2nd} \ky{VARS}, \ky{2:normalcdf(}. Type lower, upper, $\mu$, $\sigma$. In a written answer, do not write only the calculator line. Write: normal with $\mu=24$ and $\sigma=5$, the boundary 18, the direction ($X<18$), and the probability.}
@@
w=normalcdf(-INF,35,42,6)
@@
\world{Trains, Japan}{bullet-train}{The time to clean a train between trips is normal with mean 7 minutes and standard deviation 0.6 minutes. The train must leave after 8 minutes. Find the probability that the cleaning is not done in time.}{$z=\frac{8-7}{0.6}\approx <<1/.6|2>>$. $P(X>8)\approx 1-<<Phi(1.67)|4>>=<<1-Phi(1.67)|4>>$. A calculator gives <<normalcdf(8,INF,7,.6)|4>>. About 5\% of the cleanings are late.}
\storynote{Before calculators, people used printed tables for normal areas. In 1799 Christian Kramp, a scientist from Strasbourg, printed one of the first tables of this kind.}{Airlines use normal probabilities to plan how much time to leave between two flights.}

\begin{practice}
>> Find $P(Z<0.75)$. || <<Phi(.75)|4>>
>> Find $P(Z<-1.32)$. || <<Phi(-1.32)|4>>
>> Find $P(Z>2.10)$. || <<1-Phi(2.1)|4>>
>> Find $P(Z>-0.50)$. || <<1-Phi(-.5)|4>>
>> Find $P(-1<Z<2)$. || $<<Phi(2)|4>>-<<Phi(-1)|4>>=<<round(Phi(2),4)-round(Phi(-1),4)|4>>$
\pr{\needstable{}For problems 6 to 9, $X$ is normal with $\mu=80$ and $\sigma=10$. Find $P(X<93)$.}{$z=1.3$; <<Phi(1.3)|4>>}
>> \needstable{}Find $P(X>65)$. || $z=-1.5$; <<1-Phi(-1.5)|4>>
>> \needstable{}Find $P(70<X<85)$. || $<<Phi(.5)|4>>-<<Phi(-1)|4>>=<<Phi(.5)-Phi(-1)|4>>$
>> \needstable{}Find the probability that two independent values are both greater than 85. || $(<<1-Phi(.5)|4>>)^2\approx <<(1-Phi(.5))**2|4>>$
>> What do you type for $P(X>12)$ if $\mu=10$ and $\sigma=1.5$? || \ky{normalcdf(12,1E99,10,1.5)}, which is <<normalcdf(12,INF,10,1.5)|4>>
>> $P(Z<a)=0.3$. Find $P(Z>a)$ and $P(Z>-a)$. || 0.7; $P(Z>-a)=P(Z<a)=0.3$
?? Lengths of pencils are normal with mean 19 cm and standard deviation 0.2 cm. What is the probability that a pencil is longer than 19.3 cm?
= <<1-Phi(1.5)|4>>
- <<Phi(1.5)|4>>
- <<1-Phi(.3)|4>>
- <<Phi(-.2)|4>>
! $z=1.5$; $1-0.9332$
?? What is the shaded area? \par\smallskip{\centering<<norm(0,1,((-1.4,.6),),'$z$',[-3,-1.4,0,.6,2,3],w=4.6,h=1.6)>>\par}
= <<Phi(.6)-Phi(-1.4)|4>>
- <<Phi(.6)|4>>
- <<Phi(.6)+Phi(-1.4)|4>>
- <<Phi(1.4)-Phi(.6)|4>>
! $<<Phi(.6)|4>>-<<Phi(-1.4)|4>>$
?? $X$ is normal with mean 50 and standard deviation 8. Which probability is the largest?
= $P(X>40)$
- $P(X<55)$
- $P(42<X<58)$
- $P(X>62)$
! The values are about <<1-Phi(-1.25)|2>>, <<Phi(.625)|2>>, 0.68, and <<1-Phi(1.5)|2>>.
?? The scores of a test are normal with mean 500 and standard deviation 100. What proportion of the scores are from 450 to 600?
= <<Phi(1)-Phi(-.5)|4>>
- <<Phi(1)|4>>
- <<Phi(1)-Phi(.5)|4>>
- <<1-Phi(1)+Phi(-.5)|4>>
! $<<Phi(1)|4>>-<<Phi(-.5)|4>>$
?? $P(X<30)=0.90$ for a normal variable with mean 20. Which is true about $P(X<10)$?
= It is 0.10.
- It is 0.90.
- It is 0.45.
- It cannot be found without $\sigma$.
! 10 and 30 are equally far from the mean.
?? The life of a battery is normal with mean 40 hours and standard deviation 4 hours. Two batteries work independently. What is the probability that both last more than 36 hours?
= <<(1-Phi(-1))**2|3>>
- <<(1-Phi(-1))|3>>
- <<Phi(-1)**2|3>>
- <<1-Phi(-1)**2|3>>
! $0.8413^2$
?? Which calculator entry gives $P(X<75)$ for a normal variable with mean 70 and standard deviation 4?
= \ky{normalcdf(-1E99,75,70,4)}
- \ky{normalcdf(75,1E99,70,4)}
- \ky{normalcdf(-1E99,70,75,4)}
- \ky{normalcdf(-1E99,75,4,70)}
! lower, upper, mean, standard deviation
?? $X$ is normal with mean 12 and standard deviation 2. The probability $P(X>c)$ is less than 0.5. What must be true?
= $c>12$
- $c<12$
- $c=12$
- $c>14$
! More than half of the area is to the left of $c$.
>> $X$ is normal with $\mu=70$ and $\sigma=8$. Find $P(X<82)$. || $z=1.5$; 0.9332
>> $X$ is normal with $\mu=15$ and $\sigma=2$. Find $P(X>17)$. || $z=1$; 0.1587
>> Find $P(0<Z<1.25)$. || 0.3944
@@
u=normalcdf(60,INF,52,5);
@@
>> The time that a customer spends in a store is normal with mean 52 minutes and standard deviation 5 minutes. (a) Find the probability that a customer spends more than 60 minutes. (b) Find the probability that a customer spends from 45 to 55 minutes. (c) Six customers are chosen at random. Find the probability that at least one spends more than 60 minutes. || (a) $z=1.6$; <<u|4>>. (b) $z=-1.4$ and $z=0.6$; $<<Phi(.6)|4>>-<<Phi(-1.4)|4>>=<<Phi(.6)-Phi(-1.4)|4>>$. (c) $1-(1-<<u|4>>)^6\approx <<1-(1-u)**6|3>>$
\end{practice}
