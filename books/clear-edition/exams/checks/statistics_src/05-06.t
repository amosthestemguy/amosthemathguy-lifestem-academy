\input{exams/statistics/stat}
\topic{5.6}{Finding Values from Normal Areas}

\begin{definitions}
\defn{Percentile}{The value with a given percent of the distribution at or below it.}{}
\defn{Critical value}{The $z$-score that marks a given area. It is used in confidence intervals and tests.}{}
\defn{Inverse normal}{A calculator command that starts with the area to the left and gives the value.}{}
\end{definitions}

\key{To go from an area to a value: \textbf{1.}~Find the area to the \textbf{left}. \textbf{2.}~Find $z$ in the table. \textbf{3.}~Use $x=\mu+z\sigma$.}

\skill{From an area to a z-score}
\extfig{Find $z$ with area 0.90 to the left.}{
Look for 0.9000 \textbf{inside} the table. & The areas are inside. The $z$-scores are on the edges.\\
The closest is <<Phi(1.28)|4>>. & Row 1.2, column .08\\
$z\approx 1.28$ & }{{\footnotesize\begin{tabular}{|c|c|c|c|}\hline\rowcolor{tint}$z$&.07&.08&.09\\\hline 1.1&<<Phi(1.17)|4>>&<<Phi(1.18)|4>>&<<Phi(1.19)|4>>\\\hline 1.2&<<Phi(1.27)|4>>&\textbf{<<Phi(1.28)|4>>}&<<Phi(1.29)|4>>\\\hline 1.3&<<Phi(1.37)|4>>&<<Phi(1.38)|4>>&<<Phi(1.39)|4>>\\\hline\end{tabular}}}
\ext{Find $z$ with area 0.04 to the \textbf{right}.}{
Left area: $1-0.04=<<.96|2>>$ & The table uses left areas.\\
$z\approx <<invnorm(.96)|2>>$ & The closest area is <<Phi(1.75)|4>>.}
\extfig{The middle 80\% of a standard normal distribution is between $-z$ and $z$. Find $z$.}{
Outside: 20\%, so 10\% on each side & \\
Left area for $z$: $0.80+0.10=0.90$ & Middle plus the left tail\\
$z\approx 1.28$ & }{<<norm(0,1,((-1.2816,1.2816),),'$z$',[-1.28,0,1.28],w=5,h=1.6,text='(2.5,.6) {0.80}')>>}

\skill{From an area to a value}
\extfig{The time to finish a race is normal with mean 52 minutes and standard deviation 6 minutes. Find the 75th percentile.}{
Left area: 0.75 & A percentile is a left area.\\
$z\approx <<invnorm(.75)|2>>$ & From the table: <<Phi(.67)|4>> is closest.\\
$x=52+0.67(6)=<<52+.67*6|1>>$ minutes & $x=\mu+z\sigma$}{<<norm(52,6,((0,56.05),),'Minutes',[34,40,46,52,58,64,70],w=5,h=1.6,text='(2.4,.6) {0.75}')>>}
\ext{Interpret the answer to Example 4.}{
About 75\% of the runners finish in 56 minutes or less. & Percent, at or below, context}
\ext{Use Example 4. The fastest 10\% of the runners get a prize. What time wins a prize?}{
Fastest means a short time: left area 0.10 & Think about the context. A fast time is small.\\
$z\approx <<invnorm(.1)|2>>$ & The $z$-score is negative, because the time is below the mean.\\
$x=52-1.28(6)\approx <<52-1.28*6|1>>$ minutes or less & }
\ext{Do Example 6 with a calculator.}{
\ky{invNorm(0.10,52,6)} & \ky{invNorm(left area,}$\mu,\sigma$\ky{)}\\
$\approx <<invnorm(.1,52,6)|1>>$ & }

\skill{Find the mean or the standard deviation}
\ext{A machine fills bags with a standard deviation of 4 g. Only 2\% of the bags should have less than 500 g. What mean should be set?}{
$z\approx <<invnorm(.02)|2>>$ for left area 0.02 & \\
$-2.05=\frac{500-\mu}{4}$ & Put in what you know.\\
$\mu=500+2.05(4)=<<500+2.05*4|1>>$ g & Solve.}
\ext{Lengths are normal with mean 30 cm. 5\% are longer than 33 cm. Find the standard deviation.}{
Left area 0.95: \; $z\approx <<invnorm(.95)|3>>$ & \\
$1.645=\frac{33-30}{\sigma}$ & \\
$\sigma=\frac{3}{1.645}\approx <<3/1.645|2>>$ cm & }

\skill{Critical values}
\ext{Find the critical value $z^*$ for the middle 95\%.}{
2.5\% on each side, left area 0.975 & \\
$z^*=<<zs(.95)|2>>$ & The empirical rule uses about 2. The exact value is 1.96.}
\ext{Fill in: the middle 90\%, 95\%, and 99\% have $z^*=$ \_\_, \_\_, \_\_.}{
<<zs(.9)|3>>, \; <<zs(.95)|3>>, \; <<zs(.99)|3>> & You will use these in Chapters 6 and 7. A larger middle area needs a larger $z^*$.}

\calc{\ky{2nd} \ky{VARS}, \ky{3:invNorm(}. Type the area, $\mu$, $\sigma$. Some calculators ask for the tail: LEFT, CENTER, or RIGHT. If yours does not, always type the area to the left.}
\world{Shoe sizes, Portugal}{running-shoe}{Foot lengths of the men in a city are normal with mean 26.4 cm and standard deviation 1.3 cm. A shop wants to have shoes for the middle 90\% of the men. Which foot lengths must it serve?}{$z^*=1.645$. $26.4\pm 1.645(1.3)$ gives $26.4\pm <<1.645*1.3|1>>$: from about <<26.4-1.645*1.3|1>> cm to <<26.4+1.645*1.3|1>> cm.}
\storynote{In the 1800s, astronomers measured the place of a star many times and got slightly different numbers each time. Carl Friedrich Gauss used the normal curve in 1809 to describe such errors. The curve is still often called the Gaussian curve.}{Designers of cars and chairs use percentiles of body lengths so that a product fits most people.}

\begin{practice}
>> Find $z$ with area 0.80 to the left. || <<invnorm(.8)|2>>
>> Find $z$ with area 0.30 to the left. || $<<invnorm(.3)|2>>$
>> Find $z$ with area 0.15 to the right. || <<invnorm(.85)|2>>
>> Find $z^*$ for the middle 98\%. || <<zs(.98)|2>>
\pr{\needstable{}For problems 5 to 8, $X$ is normal with $\mu=120$ and $\sigma=20$. Find the 90th percentile.}{$120+1.28(20)=<<120+1.28*20|1>>$}
>> \needstable{}Find the 25th percentile. || $120-0.67(20)=<<120-.67*20|1>>$
>> Find the value with 5\% of the values above it. || $120+1.645(20)=<<120+1.645*20|1>>$
>> \needstable{}Find the IQR. || $Q_3-Q_1\approx 2(0.67)(20)=<<2*.67*20|1>>$
>> $\sigma=5$, and 10\% of the values are above 60. Find $\mu$. || $60-1.28(5)=<<60-1.28*5|1>>$
>> $\mu=40$, and 20\% of the values are below 34. Find $\sigma$. || $\frac{6}{0.84}\approx <<6/.84|2>>$
>> What do you type for the 35th percentile if $\mu=8$ and $\sigma=1.5$? || \ky{invNorm(0.35,8,1.5)}, which is <<invnorm(.35,8,1.5)|2>>
?? Which $z$-score has area 0.025 to its left?
= $-1.96$
- 1.96
- $-1.645$
- $-0.49$
! 2.5\% is in the left tail.
?? The weights of eggs are normal with mean 58 g and standard deviation 5 g. The heaviest 10\% are sold as ``extra large''. What is the smallest weight of an extra large egg?
= <<58+1.28*5|1>> g
- <<58-1.28*5|1>> g
- <<58+.1*5|1>> g
- <<58+1.645*5|1>> g
! Left area 0.90, $z\approx 1.28$
?? A student types \ky{invNorm(0.8,50,4)}. What does the answer mean?
= 80\% of the values are below it.
- 80\% of the values are above it.
- The value has a $z$-score of 0.8.
- The value has probability 0.8.
! The command uses the left area.
?? Scores are normal with mean 72. The 84th percentile is 81. What is the standard deviation, about?
= 9
- 4.5
- 18
- 12
! The 84th percentile is about 1 standard deviation above the mean.
?? For a normal distribution, how far apart are the 5th and the 95th percentiles?
= about 3.29 standard deviations
- about 1.645 standard deviations
- about 3.92 standard deviations
- about 2 standard deviations
! $2(1.645)$
?? A hospital wants the waiting time to be more than 30 minutes for only 5\% of the patients. Times are normal with standard deviation 6 minutes. What mean time is needed?
= about <<30-1.645*6|1>> minutes
- about <<30+1.645*6|1>> minutes
- about <<30-1.96*6|1>> minutes
- about 30 minutes
! $1.645=\frac{30-\mu}{6}$
?? What is the 50th percentile of a normal distribution with mean 14 and standard deviation 3?
= 14
- 17
- 7
- 50
! Half of the area is below the mean.
?? What is $z^*$ for the middle 92\%?
= <<zs(.92)|2>>
- <<invnorm(.92)|2>>
- <<zs(.96)|2>>
- 0.92
! Left area: $0.92+0.04=0.96$
>> $X$ is normal with $\mu=100$ and $\sigma=15$. Find the 80th percentile. || 112.6
>> Find $z$ with area 0.95 to the left. || 1.645
>> $X$ is normal with $\mu=60$ and $\sigma=5$. Find $Q_1$. || 56.6
>> A college takes the top 15\% of the scores on a test. The scores are normal with mean 610 and standard deviation 80. (a) Find the lowest score that is taken. (b) A student has 700. Is this score taken? (c) Find the percentile of 700. || (a) left area 0.85, $z\approx 1.04$; $610+1.04(80)\approx <<610+1.04*80|0>>$. (b) Yes, 700 is greater than 693. (c) $z=\frac{90}{80}\approx 1.13$; area <<Phi(1.13)|4>>, about the 87th percentile
\end{practice}
