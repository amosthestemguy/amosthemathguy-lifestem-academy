\input{exams/statistics/stat}
\topic{6.3}{Using an Interval: Meaning, Margin of Error, Sample Size}

\begin{definitions}
\defn{Confidence level}{The percent of all possible samples whose intervals capture the parameter, if we use the same method each time.}{}
\defn{Sample size formula}{$n=\dfrac{(z^*)^2\,\ph(1-\ph)}{(\text{margin of error})^2}$. Always round \textbf{up}. If no estimate is known, use $\ph=0.5$.}{}
\end{definitions}

\key{An interval gives the \textbf{likely values} of the parameter. If a claimed value is outside the interval, there is convincing evidence against it. If it is inside, the claim is a likely value, but it is not proved.}

\skill{The meaning of the confidence level}
\extfig{The picture shows 20 intervals from 20 random samples. The line is the true $p$. What does 90\% confidence mean?}{
18 of these 20 intervals capture $p$. & Two miss it (dashed).\\
In a very large number of random samples, about 90\% of the intervals made this way capture $p$. & The level describes the \textbf{method}, not one interval.}{\begin{tikzpicture}[font=\scriptsize]\draw[orange,thick](0,-.1)--(0,3.1);\node[orange] at (0,3.25){$p$};\draw[navy](-0.65,3.00)--(0.95,3.00);\fill[navy](0.15,3.00)circle(.03);\draw[navy](-0.51,2.85)--(1.09,2.85);\fill[navy](0.29,2.85)circle(.03);\draw[navy](-0.45,2.70)--(1.15,2.70);\fill[navy](0.35,2.70)circle(.03);\draw[navy](-0.27,2.55)--(1.33,2.55);\fill[navy](0.53,2.55)circle(.03);\draw[navy](-0.51,2.40)--(1.09,2.40);\fill[navy](0.29,2.40)circle(.03);\draw[navy](-0.29,2.25)--(1.31,2.25);\fill[navy](0.51,2.25)circle(.03);\draw[navy,thick,dashed](0.18,2.10)--(1.78,2.10);\fill[navy](0.98,2.10)circle(.03);\draw[navy](-1.37,1.95)--(0.23,1.95);\fill[navy](-0.57,1.95)circle(.03);\draw[navy](-0.84,1.80)--(0.76,1.80);\fill[navy](-0.04,1.80)circle(.03);\draw[navy](-0.27,1.65)--(1.33,1.65);\fill[navy](0.53,1.65)circle(.03);\draw[navy](-0.62,1.50)--(0.98,1.50);\fill[navy](0.18,1.50)circle(.03);\draw[navy](-0.32,1.35)--(1.28,1.35);\fill[navy](0.48,1.35)circle(.03);\draw[navy](-1.26,1.20)--(0.34,1.20);\fill[navy](-0.46,1.20)circle(.03);\draw[navy](-0.84,1.05)--(0.76,1.05);\fill[navy](-0.04,1.05)circle(.03);\draw[navy](-1.10,0.90)--(0.50,0.90);\fill[navy](-0.30,0.90)circle(.03);\draw[navy,thick,dashed](-1.80,0.75)--(-0.20,0.75);\fill[navy](-1.00,0.75)circle(.03);\draw[navy](-0.75,0.60)--(0.85,0.60);\fill[navy](0.05,0.60)circle(.03);\draw[navy](-0.71,0.45)--(0.89,0.45);\fill[navy](0.09,0.45)circle(.03);\draw[navy](-1.38,0.30)--(0.22,0.30);\fill[navy](-0.58,0.30)circle(.03);\draw[navy](-1.14,0.15)--(0.46,0.15);\fill[navy](-0.34,0.15)circle(.03);\end{tikzpicture}}
\ext{Interpret the confidence \emph{level} for a 95\% interval for the proportion of homes with solar panels.}{
If we take a very large number of random samples of the same size and make a 95\% interval from each, & Repeat the sampling\\
about 95\% of the intervals will capture the true proportion of homes with solar panels. & Compare with Topic 6.2: there we interpreted one \emph{interval}.}

\skill{Use an interval to judge a claim}
\ext{A 95\% interval for the proportion of customers who are satisfied is $(0.71,\ 0.79)$. The company says that 80\% are satisfied. Does the interval support the claim?}{
No. 0.80 is not in the interval. & All the values in the interval are less than 0.80.\\
The interval gives convincing evidence that the true proportion is less than 0.80. & }
\ext{Use the same interval. Does it support the claim that more than 70\% are satisfied?}{
Yes. Every value in the interval is greater than 0.70. & Compare the \textbf{whole} interval with 0.70.}
\ext{Another 95\% interval is $(0.47,\ 0.55)$. Is there convincing evidence that more than half of the customers will come back?}{
No. The interval includes values below 0.50. & The proportion could be 0.48, for example.}

\skill{What changes the width}
\ext{How does the margin of error change in each case? (a)~The confidence level goes up. (b)~The sample size goes up.}{
(a) It gets larger. & $z^*$ is larger. To be more confident, the interval must be wider.\\
(b) It gets smaller. & The standard error is divided by a larger number.}
\ext{A sample of 300 gives a margin of error of 0.054. What margin will a sample of 1,200 give, with the same $\ph$ and level?}{
$\frac{0.054}{\sqrt4}=<<.027|3>>$ & 4 times the sample gives half the margin.}
\ext{A company wants a margin of error that is one third as large. How should the sample size change?}{
$3^2=9$ times as large & The margin of error changes with $\frac{1}{\sqrt n}$.}

\skill{Find the sample size}
@@
n1=1.96**2*.25/.03**2;n2=1.645**2*.2*.8/.04**2
@@
\ext{How large a sample is needed for a margin of error of at most 0.03 with 95\% confidence? No estimate of $p$ is known.}{
$n=\frac{1.96^2(0.5)(0.5)}{0.03^2}\approx <<f'{n1:,.1f}'|raw>>$ & Use 0.5. It gives the largest $n$, so the sample is large enough for any $p$.\\
$n=1{,}068$ & Round up, even if the decimal is small.}
\ext{An earlier study found $\ph=0.20$. Find $n$ for a margin of error of at most 0.04 with 90\% confidence.}{
$n=\frac{1.645^2(0.20)(0.80)}{0.04^2}\approx <<n2|1>>$ & Use the earlier estimate.\\
$n=271$ & Round up.}
\ext{Why do we round up and not to the nearest whole number?}{
A smaller $n$ gives a margin of error a little larger than allowed. & 270 people would not be enough in Example 10.}

@@
Z=1.96**2*.25/.05**2
@@
\world{Tree disease, Norway}{evergreen-tree}{A forest service wants to estimate the proportion of trees with a disease, within 5 percentage points, with 95\% confidence. (a)~Find the sample size with no earlier estimate. (b)~A small study found 10\%. Find the sample size now.}{(a) $\frac{1.96^2(0.25)}{0.05^2}=<<Z|2>>$, so 385 trees. (b) $\frac{1.96^2(0.10)(0.90)}{0.05^2}\approx <<1.96**2*.09/.0025|1>>$, so 139 trees.}
\storynote{In 1948, the main surveys before the US election for president said that Dewey would win. Truman won. One reason was the method: workers could choose the people to ask, so the samples were not random. The margin of error does not cover this kind of mistake.}{Survey companies choose the sample size from the margin of error that they want and the money that they have.}

\begin{practice}
>> The confidence level goes from 95\% to 99\%. Does the interval get wider or narrower? || wider
>> The sample size goes from 100 to 400. What happens to the margin of error? || It is half as large.
>> The margin of error is 0.08 for $n=150$. Find it for $n=1{,}350$ with the same $\ph$. || $\frac{0.08}{3}\approx <<.08/3|3>>$
>> A 90\% interval for $p$ is $(0.22,\ 0.30)$. Is $p=0.25$ a likely value? || Yes. It is in the interval.
>> A 95\% interval for $p$ is $(0.52,\ 0.60)$. Is there convincing evidence that $p>0.5$? || Yes. All the values are greater than 0.5.
@@
f=lambda z,p,m:z*z*p*(1-p)/m/m
@@
>> Find $n$ for a margin of 0.04 at 95\% confidence with no estimate. || $<<f(1.96,.5,.04)|2>>$, so 601
>> Find $n$ for a margin of 0.02 at 90\% confidence with $\ph=0.35$. || $<<f'{f(1.645,.35,.02):,.1f}'|raw>>$, so 1,540
>> Find $n$ for a margin of 0.05 at 99\% confidence with $\ph=0.5$. || $<<f(2.576,.5,.05)|1>>$, so 664
>> What value of $\ph$ gives the largest sample size? || 0.5
>> Interpret the level: ``90\% confidence interval for the proportion of students who bike''. || In a very large number of random samples of the same size, about 90\% of the intervals made this way will capture the true proportion of students who bike.
>> Of 200 random samples, about how many 95\% intervals will miss the true proportion? || 10
?? A 95\% interval for the proportion of adults who can swim is $(0.58,\ 0.66)$. Which claim is \emph{not} a likely value for the true proportion?
= 0.55
- 0.60
- 0.62
- 0.65
! 0.55 is outside the interval.
?? What does ``95\% confidence'' mean?
= In a very large number of random samples, about 95\% of the intervals made this way capture the parameter.
- The probability that this interval captures the parameter is 95\%.
- 95\% of the population is in the interval.
- The sample proportion is correct 95\% of the time.
! It describes the method.
?? Which change makes the interval narrower?
= a larger sample and a lower confidence level
- a smaller sample and a lower confidence level
- a larger sample and a higher confidence level only
- a sample from a larger population
! Both changes make the margin of error smaller.
?? A survey has a margin of error of 0.06 with $n=250$. What sample size gives a margin of 0.03, with the same $\ph$ and level?
= 1,000
- 500
- 125
- 750
! Half the margin needs 4 times the sample.
?? A formula gives $n=752.1$. How many people should be asked?
= 753
- 752
- 750
- 760
! Always round up.
?? A 95\% interval for the proportion of voters for a plan is $(0.49,\ 0.57)$. A newspaper writes, ``Most voters support the plan.'' What should you say?
= The interval does not give convincing evidence, because it has values below 0.50.
- The headline is right, because 0.53 is greater than 0.50.
- The headline is right, because most of the interval is above 0.50.
- The headline is wrong, because the true proportion is 0.49.
! Values from 0.49 to 0.50 are possible.
?? Two 95\% intervals come from random samples of the same population: $(0.40,\ 0.48)$ and $(0.42,\ 0.46)$. What is the best explanation for the different widths?
= The second sample was larger.
- The second sample had a higher confidence level.
- The second sample was biased.
- The second population has more variability.
! The level is the same, so $n$ makes the difference.
?? A margin of error is 3 points. Which error does it cover?
= the chance variation from one random sample to another
- people who did not answer
- questions with leading words
- people missing from the list
! The margin of error does not cover bias.
@@
iv=zint1(312,480,.95)
@@
>> In a random sample of 480 students of a large university, 312 use the bus. (a) Find a 95\% interval for the proportion of all students who use the bus. (b) The university says that 70\% use the bus. What does the interval show? (c) How many students are needed for a margin of 0.03 with 95\% confidence? Use $\ph=0.65$. || (a) $(<<iv[0]|3>>,\ <<iv[1]|3>>)$. (b) 0.70 is not in the interval, so there is convincing evidence that the true proportion is less than 0.70. (c) $\frac{1.96^2(0.65)(0.35)}{0.03^2}\approx <<f(1.96,.65,.03)|1>>$, so 972 students
\end{practice}
