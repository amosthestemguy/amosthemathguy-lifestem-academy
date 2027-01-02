\input{exams/statistics/stat}
\topic{8.2}{t-Distributions and Confidence Interval for a Mean}

\begin{definitions}
\defn{Standard error of the mean}{$SE=\dfrac{s}{\sqrt n}$. We use $s$, because $\sigma$ is not known.}{}
\defn{$t$-distribution}{A symmetric curve with center 0 and more area in the tails than the normal curve. It has degrees of freedom.}{}
\defn{Degrees of freedom}{For one sample: $df=n-1$. With more degrees of freedom, $t$ gets closer to $z$.}{}
\defn{One-sample $t$-interval}{$\xb\pm t^*\dfrac{s}{\sqrt n}$}{}
\end{definitions}

\key{Proportions use $z$. Means use $t$. \textbf{Sample data condition}: the population is approximately normal, or $n\ge 30$, or (if $n<30$) the sample has no strong skewness and no outliers.}

\plan{one-sample $t$-interval for a population mean $\mu$}{\textbf{Random}: a random sample. \textbf{10\%}: $n\le 0.10N$. \textbf{Sample data}: see the key idea; for $n<30$, draw a graph}{$\xb\pm t^*\dfrac{s}{\sqrt n}$ with $df=n-1$}{We are C\% confident that the interval from \_\_ to \_\_ captures the true mean \_\_ of all \_\_.}

\skill{The t-distribution}
\extfig{Compare the normal curve with the $t$-curve for $df=2$.}{
Both are symmetric with center 0. & \\
The $t$-curve is lower at the center and has more area in the tails. & $s$ varies from sample to sample, so there is more uncertainty.}{<<curves([('z',0,'navy','$z$','(3.0,1.65)'),('t',2,'orange','$t$, $df=2$','(4.1,.62)')],-4,4,w=4.8,h=2,step=2)>>}
\extfig{Find $t^*$ for 95\% confidence and $n=12$.}{
$df=12-1=<<11>>$ & \\
Area in the right tail: 0.025 & 5\% outside, half on each side\\
$t^*=<<ts(.95,11)|3>>$ & Row 11, column .025}{{\footnotesize\begin{tabular}{|c|c|c|c|}\hline\rowcolor{tint}$df$&.05&.025&.01\\\hline 10&<<invt(.95,10)|3>>&<<invt(.975,10)|3>>&<<invt(.99,10)|3>>\\\hline 11&<<invt(.95,11)|3>>&\textbf{<<invt(.975,11)|3>>}&<<invt(.99,11)|3>>\\\hline 12&<<invt(.95,12)|3>>&<<invt(.975,12)|3>>&<<invt(.99,12)|3>>\\\hline\end{tabular}}}
\ext{For 95\% confidence, $t^*$ is <<ts(.95,5)|3>> for $df=5$, <<ts(.95,30)|3>> for $df=30$, and <<ts(.95,1000)|3>> for $df=1000$. What do you see?}{
$t^*$ gets closer to $z^*=1.96$. & A larger sample gives a better $s$.}

\skill{Check the sample data condition}
\extfig{Is the condition met? (a)~$n=45$, skewed sample. (b)~$n=14$, the dotplot shown. (c)~$n=14$, one outlier.}{
(a) Yes, because $45\ge 30$. & The central limit theorem\\
(b) Yes & No strong skewness and no outliers\\
(c) No & An outlier in a small sample changes $\xb$ and $s$ too much.}{<<dot([4,5,5,6,6,6,7,7,7,7,8,8,9,10],2,12,2,'(b)',w=4.6)>>}

\skill{Each step alone}
@@
a,b=tint(7.2,1.5,36,.95);t=ts(.95,35);se=1.5/6
@@
\ext{A random sample of 36 of the 2,000 nurses in a county sleeps a mean of 7.2 hours with standard deviation 1.5 hours. Name the method and check the conditions for a 95\% interval.}{
One-sample $t$-interval for $\mu$, the mean number of hours of sleep of all nurses in the county & Mean, one sample, $\sigma$ not known\\
Random sample; $36\le 200$; $36\ge 30$ & Three conditions with numbers}
\ext{Calculate and conclude.}{
$df=35$, \; $t^*\approx <<t|3>>$ & \\
$7.2\pm <<t|3>>\cdot\frac{1.5}{\sqrt{36}}=7.2\pm <<t*se|2>>$ & $SE=0.25$\\
$(<<a|2>>,\ <<b|2>>)$ & \\
We are 95\% confident that the interval from <<a|2>> to <<b|2>> hours captures the true mean number of hours of sleep of all nurses in the county. & Level, interval with unit, parameter}

\skill{A full answer with data}
@@
D=[48,52,45,60,55,50,47,58,53,52];xb,s=mean(D),sd(D);A,B=tint(xb,s,10,.90);T=ts(.90,9)
@@
\extfig{A random sample of 10 of the 300 buses in a city has these numbers of seats in use: <<lst(D)>>. Make a 90\% interval for the mean of all the buses.}{
$n=10<30$ & Draw a graph of the data.\\
No strong skewness, no outliers & Say what you see.}{<<dot(D,44,62,4,'Seats in use',w=4.6)>>}
\four{One-sample $t$-interval for $\mu$, the mean number of seats in use on all 300 buses.}{Random: a random sample of 10 buses. 10\%: $10\le 0.10(300)=30$. Sample data: $n<30$, but the dotplot shows no strong skewness and no outliers.}{$\xb=<<xb|1>>$, $s\approx <<s|3>>$, $df=9$, $t^*=<<T|3>>$. \; $<<xb|1>>\pm <<T|3>>\cdot\frac{<<s|3>>}{\sqrt{10}}=<<xb|1>>\pm <<T*s/sqrt(10)|2>>$, or $(<<A|2>>,\ <<B|2>>)$.}{We are 90\% confident that the interval from <<A|2>> to <<B|2>> captures the true mean number of seats in use on all the buses in the city.}
\scoring{4}{\pt{1}{names the interval and defines $\mu$}\pt{1}{checks random and 10\%, and shows a graph with a comment on skewness and outliers}\pt{1}{correct interval with work}\pt{1}{interprets with the level, the mean, and the population}}

\skill{Use the interval}
\ext{The city says that the mean is 55. What does the interval in Example 7 show?}{
55 is outside the interval, so 55 is not a likely value. & All the values are less than 55. There is convincing evidence (at the 90\% level) that the mean is less than 55.}
\ext{A headline says ``90\% of the city's buses have from 49 to 55 seats in use.'' What is wrong?}{
The interval is about the \textbf{mean} of all the buses, not about single buses. & Many buses may be outside the interval.}
\ext{Which changes make the interval for a mean narrower: larger $n$, larger $s$, higher level?}{
Only a larger $n$ & It makes $\frac{s}{\sqrt n}$ and $t^*$ smaller. Larger $s$ and a higher level make the interval wider.}

\calc{$t^*$: \ky{2nd} \ky{VARS}, \ky{4:invT(}, then \ky{invT(0.975,11)}: area to the left, $df$. Interval: \ky{STAT}, \ky{TESTS}, \ky{8:TInterval}. Choose \ky{Stats} for $\xb$, $s$, $n$, or \ky{Data} for a list in \ky{L1}.}
@@
wa,wb=tint(31.4,6.2,40,.95)
@@
\world{Sea turtles, Costa Rica}{turtle}{A random sample of 40 of the thousands of turtles on a beach has a mean shell length of 31.4 cm with standard deviation 6.2 cm. Find a 95\% interval for the mean shell length of all the turtles.}{One-sample $t$-interval. Random; 40 is less than 10\% of thousands; $40\ge 30$. $df=39$, $t^*\approx <<ts(.95,39)|3>>$. $31.4\pm <<ts(.95,39)|3>>\cdot\frac{6.2}{\sqrt{40}}$ gives $(<<wa|1>>,\ <<wb|1>>)$. We are 95\% confident that this interval captures the true mean shell length, in cm, of all the turtles on the beach.}
\storynote{William Gosset worked for a company in Dublin and had to use very small samples. In 1908 he published the $t$-distribution. The company did not let its workers use their own names, so he signed the paper ``Student''.}{Scientists who can test only a few animals or patients use Student's $t$ every day.}

\begin{practice}
>> $s=12$ and $n=36$. Find the standard error of $\xb$. || <<2>>
>> $n=20$. Find $df$ and $t^*$ for 95\% confidence. || 19; <<ts(.95,19)|3>>
>> $n=8$. Find $t^*$ for 90\% confidence. || $df=7$; <<ts(.9,7)|3>>
@@
p4=tint(50,8,16,.95);p5=tint(120,18,36,.90);p6=tint(4.6,.9,25,.99)
@@
>> $\xb=50$, $s=8$, $n=16$. Find a 95\% interval for $\mu$. || $(<<p4[0]|2>>,\ <<p4[1]|2>>)$
>> $\xb=120$, $s=18$, $n=36$. Find a 90\% interval for $\mu$. || $(<<p5[0]|1>>,\ <<p5[1]|1>>)$
>> $\xb=4.6$, $s=0.9$, $n=25$. Find a 99\% interval for $\mu$. || $(<<p6[0]|2>>,\ <<p6[1]|2>>)$
>> $n=12$ and the sample has a clear outlier. May we use the $t$-interval? || No. The sample data condition is not met.
>> $n=70$ and the sample is skewed. May we use the $t$-interval (random sample, large population)? || Yes. $70\ge 30$
>> A 95\% interval for $\mu$ is $(18.2,\ 21.8)$. Find $\xb$ and the margin of error. || 20; 1.8
>> In problem 9, is 22 a likely value for $\mu$? || No. It is outside the interval.
>> Why do we use $t$ and not $z$ for a mean? || We do not know $\sigma$. We use $s$, which varies from sample to sample.
?? A random sample of 25 homes uses a mean of 14 units of power with standard deviation 5. What is the 95\% interval for the mean of all the homes, if the conditions are met?
= $14\pm <<ts(.95,24)|3>>\cdot\frac{5}{\sqrt{25}}$
- $14\pm 1.960\cdot\frac{5}{\sqrt{25}}$
- $14\pm <<ts(.95,24)|3>>\cdot\frac{5}{25}$
- $14\pm <<ts(.90,24)|3>>\cdot\frac{5}{\sqrt{25}}$
! $df=24$, right tail 0.025
?? Which statement about $t$-distributions is true?
= They have more area in the tails than the standard normal curve.
- They are skewed right.
- They have less area in the tails than the standard normal curve.
- They do not depend on the sample size.
! They get closer to normal as $df$ grows.
?? A 95\% interval for the mean age of all members of a club is $(34.1,\ 38.7)$. Which is the correct interpretation?
= We are 95\% confident that the interval from 34.1 to 38.7 captures the true mean age of all members.
- 95\% of the members are from 34.1 to 38.7 years old.
- The mean age of 95\% of samples is from 34.1 to 38.7.
- There is a 95\% probability that a member is from 34.1 to 38.7 years old.
! The interval is about the population mean.
?? For which sample is it \emph{not} right to use a one-sample $t$-interval? All the samples are random and less than 10\% of the population.
= $n=15$, strongly skewed data
- $n=15$, symmetric data with no outliers
- $n=50$, skewed data
- $n=8$, from a normal population
! small sample with strong skewness
?? A 90\% interval and a 99\% interval are made from the same sample. Which is true?
= The 99\% interval is wider.
- The 90\% interval is wider.
- They have the same width.
- They have different centers.
! $t^*$ is larger for 99\%.
?? A margin of error is 2.4 with $n=50$. About which sample size gives a margin of 1.2, with the same $s$ and level?
= 200
- 100
- 25
- 71
! Half the margin needs about 4 times the sample.
?? For $n=18$, what is $df$ for a one-sample $t$-interval?
= 17
- 18
- 16
- 19
! $n-1$
?? A 95\% interval for the mean mass of a kind of bird is $(41.3,\ 44.9)$ g. A book says that the mean is 46 g. What does the interval show?
= There is convincing evidence that the mean is not 46 g.
- There is convincing evidence that the mean is 43.1 g.
- The book is right, because 46 is close to 44.9.
- The interval must be wrong, because it does not include 46.
! 46 is not a likely value.
@@
G=[22,25,19,28,24,26,21,23];gx,gs=mean(G),sd(G);ga,gb=tint(gx,gs,8,.95)
@@
>> A random sample of 8 of the 200 days in a school year has these numbers of absent students: <<lst(G)>>. Make and interpret a 95\% interval for the mean number of absent students per day. Show the four steps. || \textbf{1.}~One-sample $t$-interval for $\mu$, the mean number of absent students per day for all 200 days. \textbf{2.}~Random sample; $8\le 20$; $n<30$, but a dotplot shows no strong skewness and no outliers. \textbf{3.}~$\xb=<<gx|1>>$, $s\approx <<gs|3>>$, $df=7$, $t^*=<<ts(.95,7)|3>>$; $(<<ga|2>>,\ <<gb|2>>)$. \textbf{4.}~We are 95\% confident that the interval from <<ga|2>> to <<gb|2>> captures the true mean number of absent students per day for the school year.
\end{practice}
