\input{exams/statistics/stat}
\topic{6.2}{Confidence Interval for a Proportion}

\begin{definitions}
\defn{Confidence interval}{A range of likely values for a parameter: \; statistic $\pm$ margin of error.}{}
\defn{Margin of error}{Critical value $\times$ standard error. It tells how far the statistic is likely to be from the parameter.}{}
\defn{Standard error}{The estimated standard deviation of a statistic. For $\ph$: \; $SE=\sqrt{\dfrac{\ph(1-\ph)}{n}}$}{}
\defn{Critical value $z^*$}{1.645 for 90\%, 1.96 for 95\%, 2.576 for 99\%.}{}
\end{definitions}

\key{Every inference answer has the same four steps: \textbf{1.}~Name the method. \textbf{2.}~Check the conditions. \textbf{3.}~Calculate. \textbf{4.}~Conclude in context.}

\plan{one-sample $z$-interval for a population proportion}{\textbf{Random}: a random sample. \textbf{10\%}: $n\le 0.10N$. \textbf{Normal}: at least 10 successes and at least 10 failures in the sample}{$\ph\pm z^*\sqrt{\dfrac{\ph(1-\ph)}{n}}$}{We are C\% confident that the interval from \_\_ to \_\_ captures the true proportion of \_\_.}

\skill{Each step alone}
\ext{In a random sample of 250 homes in a large city, 90 have solar panels. A 95\% interval is needed for the proportion of all homes in the city with solar panels. Name the method.}{
One-sample $z$-interval for a population proportion & One sample, a yes-or-no variable, and an estimate is needed.\\
$p=$ the proportion of all homes in the city that have solar panels & Define the parameter with ``all''.}
\ext{Check the conditions.}{
Random: the problem says ``random sample''. & Quote the problem.\\
10\%: 250 homes are less than 10\% of all homes in a large city. & Needed because we sample without replacement.\\
Normal: 90 successes and $250-90=160$ failures; both are at least 10. & Give the numbers. Do not write only ``checked''.}
@@
a,b=zint1(90,250,.95);se=sqrt(.36*.64/250)
@@
\ext{Calculate.}{
$\ph=\frac{90}{250}=<<.36|2>>$ & \\
$SE=\sqrt{\frac{0.36(0.64)}{250}}\approx <<se|4>>$ & Use $\ph$, because $p$ is not known.\\
$0.36\pm 1.96(<<se|4>>)=0.36\pm <<1.96*se|3>>$ & $z^*=1.96$ for 95\%\\
$(<<a|3>>,\ <<b|3>>)$ & }
\ext{Conclude in context.}{
We are 95\% confident that the interval from <<a|3>> to <<b|3>> captures the true proportion of all homes in this city that have solar panels. & Confidence level, interval, parameter, population}

\skill{A full answer}
@@
A,B=zint1(132,400,.90);s2=sqrt(.33*.67/400)
@@
\ext{In a random sample of 400 of the 52,000 workers in a county, 132 say that they work from home. Make and interpret a 90\% confidence interval.}{
Write all four steps. & The model answer is below, with a list of what earns the points.}
\four{One-sample $z$-interval for $p$, the proportion of all workers in the county who work from home.}{Random: a random sample of 400 workers was taken. 10\%: $400\le 0.10(52{,}000)=5{,}200$. Normal: 132 successes and 268 failures are both at least 10.}{$\ph=\frac{132}{400}=<<.33|2>>$. \; $0.33\pm 1.645\sqrt{\frac{0.33(0.67)}{400}}=0.33\pm <<1.645*s2|4>>$, or $(<<A|3>>,\ <<B|3>>)$.}{We are 90\% confident that the interval from <<A|3>> to <<B|3>> captures the true proportion of all workers in the county who work from home.}
\scoring{4}{\pt{1}{names the interval and defines the parameter}\pt{1}{checks all three conditions with numbers}\pt{1}{correct interval, with the formula or the calculator command and its inputs}\pt{1}{interprets with the level, the parameter, and the population}}

\skill{Mistakes to avoid}
\ext{What is wrong? ``There is a 90\% probability that $p$ is from 0.291 to 0.369.''}{
$p$ is a fixed number. This interval captures it or does not. & Write ``we are 90\% confident''.}
\ext{What is wrong? ``90\% of the workers work from home from 0.291 to 0.369 of the time.''}{
The interval is about the \textbf{proportion of workers}. It is not about single workers. & Name the parameter.}
\ext{What is wrong? ``We are 90\% confident that the sample proportion is from 0.291 to 0.369.''}{
We know the sample proportion: it is 0.33. & The interval is for the \textbf{population} proportion.}
\ext{In a random sample of 60 parts, 4 have a fault. Can we use the interval?}{
No. There are only 4 successes. & At least 10 are needed. $\ph$ is not close to normal.}

\skill{Work backward}
\ext{A confidence interval for $p$ is $(0.42,\ 0.50)$. Find $\ph$ and the margin of error.}{
$\ph=\frac{0.42+0.50}{2}=<<.46|2>>$ & The middle\\
Margin of error: $\frac{0.50-0.42}{2}=<<.04|2>>$ & Half of the width}

\calc{\ky{STAT}, \ky{TESTS}, \ky{A:1-PropZInt}. Type $x=132$, $n=400$, C-Level: $0.90$, \ky{Calculate}. The number $x$ must be a whole number. For $z^*$: \ky{invNorm(0.95,0,1)} gives 1.645 for 90\% confidence.}
@@
Aw,Bw=zint1(171,300,.95)
@@
\world{Safe water, Peru}{water-wave}{In a random sample of 300 of the 20,000 homes in a region, 171 have clean water inside the home. Find a 95\% interval for the proportion of all homes in the region with clean water inside.}{Random sample; $300\le 2{,}000$; 171 and 129 are at least 10. $0.57\pm 1.96\sqrt{\frac{0.57(0.43)}{300}}$ gives $(<<Aw|3>>,\ <<Bw|3>>)$. We are 95\% confident that the interval from <<Aw|3>> to <<Bw|3>> captures the true proportion of all homes in the region with clean water inside.}
\storynote{Jerzy Neyman, who was born to a Polish family and later worked in London and California, gave the idea of confidence intervals its modern form in 1937.}{News reports on opinion surveys give a margin of error, such as ``plus or minus 3 points''.}

\begin{practice}
>> Write $z^*$ for 90\%, 95\%, and 99\% confidence. || 1.645, 1.96, 2.576
>> $\ph=0.5$ and $n=100$. Find the standard error. || <<.05|2>>
>> In problem 2, find the margin of error for 95\% confidence. || $1.96(0.05)=<<.098|3>>$
>> $\ph=0.24$ and the margin of error is 0.03. Write the interval. || $(0.21,\ 0.27)$
>> An interval is $(0.615,\ 0.675)$. Find $\ph$ and the margin of error. || <<.645|3>>; <<.03|3>>
>> $n=80$ and $x=74$. Is the normality condition met? || No. There are only 6 failures.
>> A sample of 200 is taken from 1,500 students. Is the 10\% condition met? || No. 200 is more than 150.
@@
p8=zint1(45,180,.95);p9=zint1(210,350,.99);p10=zint1(64,200,.90)
@@
>> $x=45$, $n=180$. Find a 95\% interval for $p$. || $(<<p8[0]|3>>,\ <<p8[1]|3>>)$
>> $x=210$, $n=350$. Find a 99\% interval for $p$. || $(<<p9[0]|3>>,\ <<p9[1]|3>>)$
>> $x=64$, $n=200$. Find a 90\% interval for $p$. || $(<<p10[0]|3>>,\ <<p10[1]|3>>)$
>> Name the four steps of an inference answer. || name the method, check the conditions, calculate, conclude in context
?? In a random sample of 500 voters, 280 support a plan. What is the 95\% confidence interval for the proportion of all voters who support it?
= $0.56\pm 1.96\sqrt{\frac{0.56(0.44)}{500}}$
- $0.56\pm 1.645\sqrt{\frac{0.56(0.44)}{500}}$
- $0.56\pm 1.96\cdot\frac{0.56(0.44)}{500}$
- $280\pm 1.96\sqrt{\frac{0.56(0.44)}{500}}$
! $\ph=\frac{280}{500}$ and $z^*=1.96$
?? Which is the correct interpretation of a 95\% interval $(0.31,\ 0.39)$ for the proportion of all homes in a town with a dog?
= We are 95\% confident that the interval from 0.31 to 0.39 captures the true proportion of all homes in the town with a dog.
- 95\% of the homes have from 0.31 to 0.39 dogs.
- There is a 95\% probability that the sample proportion is from 0.31 to 0.39.
- 95\% of all samples have a proportion from 0.31 to 0.39.
! It names the level, the parameter, and the population.
?? For a one-sample $z$-interval, which counts must be at least 10?
= the successes and the failures in the sample
- the sample size and the population size
- the successes only
- the expected counts found with a claimed value $p_0$
! For an interval, no value $p_0$ is claimed.
?? A random sample of 90 of the 700 members of a club is taken without replacement. Which condition is not met?
= $90\le 0.10(700)$
- The sample is random.
- There are at least 10 successes, if $\ph=0.5$.
- There are at least 10 failures, if $\ph=0.5$.
! $0.10(700)=70$
?? A 95\% interval from a sample of 400 is $(0.451,\ 0.549)$. What was the number of successes?
= 200
- 180
- 220
- 98
! $\ph=0.50$
?? Which is the standard error of $\ph$ for $x=36$ and $n=144$?
= <<sqrt(.1875/144)|4>>
- <<sqrt(.1875)|4>>
- <<.1875/144|4>>
- <<sqrt(.25/144)|4>>
! $\sqrt{\frac{0.25(0.75)}{144}}$
?? A student writes, ``Conditions: random, 10\%, normal. All checked.'' Why does this not earn full points?
= The student did not show how each condition is met, with numbers and words from the problem.
- The conditions should be checked after the calculation.
- There are only two conditions.
- The student should have written the population standard deviation.
! Show, for example, $400\le 0.10(52{,}000)$.
?? Which question can be answered with a one-sample $z$-interval for a proportion?
= What proportion of all bus riders in the city pay by phone?
- What is the mean time of a bus ride in the city?
- Do more than half of the riders pay by phone?
- Is the way of paying associated with age?
! One proportion, and an estimate is needed.
@@
q=zint1(63,150,.95)
@@
\pr{In a random sample of 150 of the 8,400 patients of a clinic, 63 had a flu shot. Make and interpret a 95\% confidence interval for the proportion of all patients of the clinic who had a flu shot. Show the four steps.}{\textbf{1.}~One-sample $z$-interval for $p$, the proportion of all patients of the clinic who had a flu shot. \textbf{2.}~Random: a random sample. 10\%: $150\le 840$. Normal: 63 and 87 are at least 10. \textbf{3.}~$0.42\pm 1.96\sqrt{\frac{0.42(0.58)}{150}}$, or $(<<q[0]|3>>,\ <<q[1]|3>>)$. \textbf{4.}~We are 95\% confident that the interval from <<q[0]|3>> to <<q[1]|3>> captures the true proportion of all patients of the clinic who had a flu shot.}
\end{practice}
