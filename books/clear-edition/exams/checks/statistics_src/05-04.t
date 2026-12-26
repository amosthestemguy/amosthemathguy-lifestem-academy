\input{exams/statistics/stat}
\topic{5.4}{The Normal Distribution and the Empirical Rule}

\begin{definitions}
\defn{Continuous random variable}{A variable that can take any value in an interval. Its probabilities are \textbf{areas} under a curve.}{}
\defn{Normal distribution}{A symmetric curve with one peak, shaped like a bell. It is given by its mean $\mu$ and its standard deviation $\sigma$.}{}
\defn{Empirical rule}{In a normal distribution, about 68\% of the values are within $1\sigma$ of the mean, about 95\% within $2\sigma$, and about 99.7\% within $3\sigma$.}{}
\end{definitions}

\key{The total area under the curve is 1. The area above an interval is the probability of that interval. The mean is at the peak, and the median is there too.}

\skill{The curve}
\extfig{Heights of a kind of plant are normal with mean 50 cm and standard deviation 4 cm. Draw the curve and mark the axis.}{
Peak at 50 & The mean\\
Marks at 46 and 54, 42 and 58, 38 and 62 & Go 4 cm each time: 1, 2, and 3 standard deviations.}{<<norm(50,4,(),'Height (cm)',[38,42,46,50,54,58,62],w=5)>>}
\extfig{Two normal curves have the same mean. Curve P has $\sigma=1$ and curve Q has $\sigma=2$. How do they differ?}{
P is taller and narrower. & Its values are closer to the mean.\\
Q is lower and wider. & Both areas are 1.}{<<curves([('n',(0,1),'navy','P','(3.05,1.6)'),('n',(0,2),'orange','Q','(3.75,.75)')],-5,5,w=4.8,h=2)>>}
\ext{For a continuous variable, find $P(X=50)$.}{
0 & There is no area above one single point.\\
So $P(X\le 50)$ and $P(X<50)$ are equal. & This is different from a discrete variable.}

\skill{The empirical rule}
\extfig{Use Example 1. What percent of the plants are from 42 to 58 cm tall?}{
$42=50-2(4)$, \; $58=50+2(4)$ & Count the standard deviations from the mean.\\
About 95\% & Within 2 standard deviations}{<<norm(50,4,((42,58),),'Height (cm)',[38,42,46,50,54,58,62],w=5,text='(2.5,.75) {95\\%}')>>}
\extfig{What percent are taller than 54 cm?}{
$54=50+1(4)$ & 1 standard deviation above\\
$100\%-68\%=32\%$ & Outside of 46 to 54\\
$32\%\div 2=<<16>>\%$ & Half of it is on the right, because the curve is symmetric.}{<<norm(50,4,((54,70),),'Height (cm)',[38,42,46,50,54,58,62],w=5)>>}
\ext{What percent are shorter than 58 cm?}{
Above 58: $\frac{100-95}{2}=<<2.5|1>>\%$ & 58 is 2 standard deviations above.\\
$100-2.5=<<97.5|1>>\%$ & }
\extfig{What percent are from 46 to 58 cm tall?}{
46 to 50: $\frac{68}{2}=34\%$ & Split at the mean.\\
50 to 58: $\frac{95}{2}=47.5\%$ & \\
$34+47.5=<<81.5|1>>\%$ & Add the two parts.}{<<norm(50,4,((46,58),),'Height (cm)',[38,42,46,50,54,58,62],w=5)>>}

\skill{Work backward}
\ext{In a normal distribution, 95\% of the values are from 18 to 42. Find the mean and the standard deviation.}{
$\mu=\frac{18+42}{2}=<<30>>$ & The middle\\
$\sigma=\frac{42-18}{4}=<<6>>$ & From 18 to 42 is 4 standard deviations.}
\ext{Test scores are normal with mean 70 and standard deviation 8. About what score is at the 84th percentile?}{
84\% below means 16\% above. & $50+34=84$\\
1 standard deviation above: $70+8=<<78>>$ & }

\skill{Is a normal model right?}
\ext{Data have mean 12 and standard deviation 9, and no value can be less than 0. Is a normal model right?}{
No. & $12-2(9)=-6$\\
The model would put many values below 0. The data are likely skewed right. & }
\ext{Of 400 values, 271 are within 1 standard deviation of the mean, 382 within 2, and 399 within 3. Is a normal model reasonable?}{
$\frac{271}{400}\approx <<271/400|1%>>$, \; $\frac{382}{400}=<<382/400|1%>>$, \; $\frac{399}{400}\approx <<399/400|1%>>$ & Compare with 68\%, 95\%, and 99.7\%.\\
Yes. The percents are close to the rule. & Also look at a graph: it should have one peak and be symmetric.}

\world{Milk bottles, Netherlands}{cow}{A machine fills bottles with a mean of 1,000 mL and a standard deviation of 3 mL. The amounts are normal. About what percent of the bottles have less than 994 mL?}{994 is 2 standard deviations below the mean. About $\frac{100-95}{2}=2.5\%$ of the bottles have less than 994 mL.}
\storynote{Abraham de Moivre, who was born in France and lived in London, found the normal curve in 1733. He was looking for a faster way to find binomial probabilities when the number of trials is large.}{Factories use the normal curve to decide how many parts will be too long or too short.}

\begin{practice}
>> What is the total area under a normal curve? || 1
>> Where is the median of a normal distribution? || at the mean
>> About what percent of values are within 3 standard deviations of the mean? || 99.7\%
\pr{For problems 4 to 9, a normal distribution has mean 200 and standard deviation 15. What percent is from 185 to 215? \par\smallskip{\centering<<norm(200,15,(),'',[155,170,185,200,215,230,245],w=4.7,h=1.5)>>\par}}{68\%}
>> \needstable{}What percent is greater than 230? || 2.5\%
>> \needstable{}What percent is less than 185? || 16\%
>> \needstable{}What percent is from 200 to 230? || 47.5\%
>> \needstable{}What percent is from 170 to 215? || $47.5+34=<<81.5|1>>\%$
>> \needstable{}What percent is greater than 245? || $\frac{0.3}{2}=<<.15|2>>\%$
>> 68\% of the values of a normal distribution are from 31 to 39. Find $\mu$ and $\sigma$. || 35; 4
>> $X$ is continuous. Which is larger, $P(X<8)$ or $P(X\le 8)$? || They are equal.
?? Masses of apples are normal with mean 150 g and standard deviation 12 g. About what percent have a mass greater than 162 g?
= 16\%
- 32\%
- 34\%
- 2.5\%
! 1 standard deviation above the mean
?? Which value is at about the 97.5th percentile of a normal distribution with mean 80 and standard deviation 5?
= 90
- 85
- 95
- 97.5
! 2 standard deviations above
?? Normal curve A is lower and wider than normal curve B. Which is true?
= A has a larger standard deviation.
- A has a larger mean.
- A has a smaller area.
- A has a smaller standard deviation.
! Both areas are 1.
?? In a normal distribution, 16\% of the values are below 40, and the mean is 47. What is the standard deviation?
= 7
- 3.5
- 14
- 16
! 40 is 1 standard deviation below the mean.
?? The shaded area is about which value? \par\smallskip{\centering<<norm(0,1,((-2,-1),),'$z$',[-3,-2,-1,0,1,2,3],w=4.6,h=1.6)>>\par}
= <<.135|3>>
- <<.27|2>>
- <<.34|2>>
- <<.025|3>>
! $\frac{0.95-0.68}{2}$
?? Which data are \emph{least} likely to be close to normal?
= the incomes of all the adults in a country
- the heights of women in a city
- the exact lengths of bolts from one machine
- the scores of many students on a long test
! Incomes are strongly skewed right.
?? A normal distribution has mean 60 and standard deviation 10. In a sample of 1,000 values, about how many are from 50 to 80?
= 815
- 680
- 950
- 475
! $34\%+47.5\%=81.5\%$
?? Data are said to be normal with mean 25 and standard deviation 3. Of 500 values, 60 are more than 34. What should we think?
= The model is wrong, because only about 0.15\% should be more than 34.
- The model is right, because 60 is small.
- The model is right, because 34 is within 3 standard deviations.
- The mean must be 34.
! 34 is 3 standard deviations above. $\frac{60}{500}=12\%$
>> A normal distribution has $\mu=30$ and $\sigma=4$. What percent of the values are from 26 to 34? || about 68\%
>> A normal distribution has $\mu=500$ and $\sigma=50$. What percent of the values are greater than 600? || about 2.5\%
>> 95\% of the values of a normal distribution are from 60 to 100. Find $\mu$ and $\sigma$. || 80; 10
>> The times for a bus trip are normal with mean 40 minutes and standard deviation 5 minutes. (a) Sketch the curve and mark the axis. (b) About what percent of the trips take from 35 to 50 minutes? (c) About how many of 200 trips take more than 50 minutes? || (a) peak at 40; marks at 25, 30, 35, 40, 45, 50, 55. (b) $34+47.5=<<81.5|1>>\%$. (c) $2.5\%$ of 200 is 5 trips.
\end{practice}
