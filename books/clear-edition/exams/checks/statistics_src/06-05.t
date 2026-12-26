\input{exams/statistics/stat}
\topic{6.5}{p-Values and Carrying Out the Test}

\begin{definitions}
\defn{Test statistic}{$z=\dfrac{\ph-p_0}{\sqrt{\frac{p_0(1-p_0)}{n}}}$. It tells how many standard deviations $\ph$ is from the null value.}{}
\defn{$p$-value}{The probability of a statistic as extreme as the observed one, or more extreme, \textbf{if $H_0$ is true}.}{}
\defn{Reject $H_0$}{The decision when the $p$-value is less than or equal to $\alpha$.}{}
\defn{Fail to reject $H_0$}{The decision when the $p$-value is greater than $\alpha$. We never ``accept'' $H_0$.}{}
\end{definitions}

\key{$p\text{-value}\le\alpha$: reject $H_0$; there \textbf{is} convincing statistical evidence for $H_a$. $p\text{-value}>\alpha$: fail to reject $H_0$; there is \textbf{not} convincing statistical evidence for $H_a$.}

\plan{one-sample $z$-test for a population proportion; define $p$; write $H_0$ and $H_a$}{\textbf{Random}. \textbf{10\%}: $n\le 0.10N$. \textbf{Normal}: $np_0\ge 10$ and $n(1-p_0)\ge 10$}{$z$ and the $p$-value}{Compare the $p$-value with $\alpha$. Reject or fail to reject $H_0$. Say whether there is convincing statistical evidence for $H_a$, in context.}

\skill{The test statistic and the p-value}
@@
z1=(.625-.7)/sqrt(.21/160);z1r=round(z1,2)
@@
\extfig{$H_0\colon p=0.70$, $H_a\colon p<0.70$, $n=160$, and 100 customers in the sample are satisfied. Find $z$ and the $p$-value.}{
$\ph=\frac{100}{160}=<<.625|3>>$ & \\
$z=\frac{0.625-0.70}{\sqrt{\frac{0.70(0.30)}{160}}}\approx <<z1|2>>$ & Use $p_0$ in the root.\\
$P(Z\le <<z1|2>>)\approx <<Phi(z1r)|4>>$ & $H_a$ has $<$: left area}{<<norm(0,1,((-4,z1),),'$z$',[z1r,0,2],w=5,h=1.6,dec='2z')>>}
\ext{Interpret the $p$-value in Example 1.}{
If the true proportion of satisfied customers is 0.70, & Start with ``if $H_0$ is true''.\\
the probability of a sample proportion of 0.625 or less in a random sample of 160 is about 0.019. & Then: the statistic, the direction, and the sample size}
\extfig{Find the $p$-value for $z=1.8$ and (a)~$H_a\colon p>p_0$; (b)~$H_a\colon p\ne p_0$.}{
(a) $1-<<Phi(1.8)|4>>=<<1-Phi(1.8)|4>>$ & Right area\\
(b) $2(<<1-Phi(1.8)|4>>)=<<2*round(1-Phi(1.8),4)|4>>$ & Both tails: 1.8 or more in either direction}{<<norm(0,1,((-4,-1.8),(1.8,4)),'$z$',[-1.8,0,1.8],w=5,h=1.6)>>}

\skill{Make the decision}
\ext{$p$-value 0.019 and $\alpha=0.05$. What is the decision?}{
$0.019\le 0.05$, so reject $H_0$. & Write the comparison.\\
There is convincing statistical evidence for $H_a$. & }
\ext{$p$-value 0.12 and $\alpha=0.05$. A student writes, ``We accept $H_0$. The proportion is 0.70.'' Mend this.}{
$0.12>0.05$, so we \textbf{fail to reject} $H_0$. & \\
There is not convincing statistical evidence for $H_a$. & A large $p$-value does not prove $H_0$. Other values are possible too.}
\ext{The $p$-value is 0.03. What is the decision for $\alpha=0.05$? For $\alpha=0.01$?}{
$0.03\le 0.05$: reject $H_0$. & \\
$0.03>0.01$: fail to reject $H_0$. & A smaller $\alpha$ asks for stronger evidence.}

\skill{A full answer}
@@
zf,pf=ztest1(64,240,.22,'>')
@@
\ext{In the past, 22\% of the 6,000 students at a college walked to class. This year the college made new paths. In a random sample of 240 students, 64 walk. Is there convincing statistical evidence, at $\alpha=0.05$, that the proportion who walk has increased?}{
Write all four steps. & ``Increased'' gives $H_a\colon p>0.22$.}
\four{One-sample $z$-test for $p$, the proportion of all students at the college who walk to class this year. $H_0\colon p=0.22$; $H_a\colon p>0.22$.}{Random: a random sample of 240 students. 10\%: $240\le 0.10(6{,}000)=600$. Normal: $240(0.22)=52.8$ and $240(0.78)=187.2$ are both at least 10.}{$\ph=\frac{64}{240}\approx <<64/240|3>>$. \; $z=\dfrac{0.267-0.22}{\sqrt{\frac{0.22(0.78)}{240}}}\approx <<zf|2>>$. \; $p\text{-value}=P(Z\ge <<zf|2>>)\approx <<pf|3>>$.}{Because the $p$-value $<<pf|3>>\le 0.05$, we reject $H_0$. There is convincing statistical evidence that the proportion of all students at this college who walk to class this year is greater than 0.22.}
\scoring{6}{\pt{1}{names the test}\pt{1}{correct hypotheses with $p$ defined}\pt{1}{checks the three conditions with numbers}\pt{1}{correct $z$ and $p$-value}\pt{1}{compares the $p$-value with $\alpha$ and makes the right decision}\pt{1}{concludes about $H_a$ in context}}

\skill{Test and interval}
@@
c1,c2=zint1(64,240,.95)
@@
\ext{A 95\% interval for $p$ in Example 7 is $(<<c1|3>>,\ <<c2|3>>)$. It includes 0.22. Does this disagree with the test?}{
No. The test was one-sided at $\alpha=0.05$. & A 95\% interval almost always agrees with a \textbf{two-sided} test at $\alpha=0.05$.\\
The two-sided $p$-value is $2(<<pf|4>>)\approx <<2*pf|3>>$. & Greater than 0.05, so both methods agree.}
\ext{$H_0\colon p=0.5$, $H_a\colon p\ne 0.5$, $\alpha=0.05$. A 95\% interval is $(0.52,\ 0.61)$. What is the decision?}{
Reject $H_0$. & 0.5 is not a likely value.}
\ext{A sample of 40,000 gives $\ph=0.507$ for $H_0\colon p=0.5$ with $p$-value $<<2*(1-Phi(.007/sqrt(.25/40000)))|3>>$. Is the difference important?}{
There is convincing evidence that $p$ is not 0.5. & Statistical evidence\\
But 0.507 may be too close to 0.5 to matter in practice. & With a very large sample, a tiny difference can give a small $p$-value.}

\calc{\ky{STAT}, \ky{TESTS}, \ky{5:1-PropZTest}. Type $p_0=0.22$, $x=64$, $n=240$, choose \ky{>}$p_0$, \ky{Calculate}. The screen shows $z$ and $p$. The $p$ on the screen is the $p$-value. In writing, always give both $z$ and the $p$-value.}
@@
zw,pw=ztest1(41,120,.45,'<')
@@
\world{Hospital infections, Kenya}{hospital}{In the past, 45\% of the patients with a deep cut got an infection. With a new way of cleaning, 41 of a random sample of 120 of the 5,000 patients in a year got one. Test at $\alpha=0.01$ whether the proportion is lower.}{One-sample $z$-test; $H_0\colon p=0.45$, $H_a\colon p<0.45$. Random; $120\le 500$; 54 and 66 are at least 10. $\ph\approx <<41/120|3>>$, $z\approx <<zw|2>>$, $p$-value $\approx <<pw|4>>$. Because $<<pw|4>>\le 0.01$, reject $H_0$. There is convincing statistical evidence that the proportion of all such patients who get an infection is lower than 0.45 now.}
\storynote{In the 1920s a woman in England said that she could taste whether milk or tea was put in the cup first. Ronald Fisher planned a test with 8 cups in random order. He wrote about the test in 1935. He asked: how likely is this result by chance alone?}{Scientific papers in medicine and biology report $p$-values for their main results.}

\begin{practice}
>> $\ph=0.56$, $p_0=0.50$, $n=100$. Find $z$. || $\frac{0.06}{0.05}=<<1.2|1>>$
>> $\ph=0.17$, $p_0=0.20$, $n=400$. Find $z$. || $\frac{-0.03}{0.02}=<<-1.5|1>>$
>> $z=2.05$, $H_a\colon p>p_0$. Find the $p$-value. || <<1-Phi(2.05)|4>>
>> $z=-1.4$, $H_a\colon p<p_0$. Find the $p$-value. || <<Phi(-1.4)|4>>
>> $z=-2.2$, $H_a\colon p\ne p_0$. Find the $p$-value. || $2(<<Phi(-2.2)|4>>)=<<2*Phi(-2.2)|4>>$
>> $z=-1.3$, $H_a\colon p>p_0$. Find the $p$-value. || $1-<<Phi(-1.3)|4>>=<<1-Phi(-1.3)|4>>$
>> The $p$-value is 0.048 and $\alpha=0.05$. Give the decision. || Reject $H_0$.
>> The $p$-value is 0.21 and $\alpha=0.10$. Give the decision. || Fail to reject $H_0$.
>> Why do we never write ``accept $H_0$''? || A large $p$-value only means that the data do not disagree strongly with $H_0$. It does not prove that $H_0$ is true.
>> A 99\% interval for $p$ is $(0.31,\ 0.43)$. Test $H_0\colon p=0.45$ against $p\ne 0.45$ at $\alpha=0.01$. || Reject $H_0$. 0.45 is not in the interval.
>> Write the first words of the interpretation of any $p$-value. || ``If $H_0$ is true'' (with the null value and the context)
?? In a test of $H_0\colon p=0.40$, $H_a\colon p>0.40$, 92 of 200 are successes. What is $z$?
= <<ztest1(92,200,.4,'>')[0]|2>>
- <<.06/sqrt(.46*.54/200)|2>>
- <<.06/.24|2>>
- <<-ztest1(92,200,.4,'>')[0]|2>>
! $\frac{0.46-0.40}{\sqrt{\frac{0.4(0.6)}{200}}}$
?? The $p$-value of a test is 0.03. Which is the correct interpretation?
= If $H_0$ is true, the probability of a result at least as extreme as the observed one is 0.03.
- The probability that $H_0$ is true is 0.03.
- The probability that $H_a$ is true is 0.97.
- The probability of a wrong decision is 0.03.
! A $p$-value is found with $H_0$ taken as true.
?? A test of $H_0\colon p=0.25$, $H_a\colon p<0.25$ has $p$-value 0.17. Which conclusion is right at $\alpha=0.05$?
= There is not convincing statistical evidence that $p$ is less than 0.25.
- There is convincing statistical evidence that $p$ is equal to 0.25.
- There is convincing statistical evidence that $p$ is less than 0.25.
- $H_0$ is accepted, so $p=0.25$.
! $0.17>0.05$: fail to reject $H_0$.
?? A two-sided test has $z=1.96$. What is the $p$-value?
= 0.05
- 0.025
- 0.95
- 0.975
! $2(0.025)$
?? Which result gives the strongest evidence against $H_0$?
= $p$-value 0.002
- $p$-value 0.02
- $p$-value 0.20
- $p$-value 0.98
! A smaller $p$-value is stronger evidence.
?? For the same $\ph$ and $p_0$, with $\ph>p_0$ and $H_a\colon p>p_0$, the sample size goes from 100 to 400. What happens?
= $z$ is 2 times as large, and the $p$-value is smaller.
- $z$ is 4 times as large, and the $p$-value is smaller.
- $z$ is half as large, and the $p$-value is larger.
- $z$ and the $p$-value do not change.
! The standard deviation is divided by 2.
?? A 95\% interval for $p$ is $(0.18,\ 0.26)$. For which null value would a two-sided test at $\alpha=0.05$ reject $H_0$?
= 0.28
- 0.19
- 0.22
- 0.25
! 0.28 is outside the interval.
?? In a test of $H_0\colon p=0.5$ against $H_a\colon p\ne 0.5$, a student finds $z=-2.3$ and writes a $p$-value of 0.0107. What is the mistake?
= The student used one tail and not two.
- The student should have used the right tail.
- The student should have used $\alpha$ in place of the $p$-value.
- The $z$-score cannot be negative.
! $2(0.0107)=0.0214$
@@
zz,pp=ztest1(150,400,.42,'<')
@@
\pr{A radio station had 42\% of the listeners in a city of 300,000 people last year. In a random sample of 400 listeners this year, 150 choose the station. Is there convincing statistical evidence at $\alpha=0.05$ that its proportion of the listeners has decreased? Show the four steps.}{\textbf{1.}~One-sample $z$-test for $p$, the proportion of all listeners in the city who choose the station this year. $H_0\colon p=0.42$, $H_a\colon p<0.42$. \textbf{2.}~Random sample; 400 is less than 10\% of all listeners; $400(0.42)=168$ and $400(0.58)=232$ are at least 10. \textbf{3.}~$\ph=0.375$, $z\approx <<zz|2>>$, $p$-value $\approx <<pp|3>>$. \textbf{4.}~$<<pp|3>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence that the proportion of all listeners in the city who choose the station is less than 0.42 this year.}
\end{practice}
