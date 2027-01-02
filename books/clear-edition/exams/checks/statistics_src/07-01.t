\input{exams/statistics/stat}
\topic{7.1}{The Difference Between Two Sample Proportions}

\begin{definitions}
\defn{Difference of proportions}{$p_1-p_2$ is the parameter. $\ph_1-\ph_2$ is the statistic that estimates it.}{}
\defn{Independent samples}{The choice of one sample does not affect the choice of the other. In an experiment, chance puts each unit in one of the two groups.}{}
\defn{Standard deviation of the difference}{$\sigma_{\ph_1-\ph_2}=\sqrt{\dfrac{p_1(1-p_1)}{n_1}+\dfrac{p_2(1-p_2)}{n_2}}$}{}
\end{definitions}

\key{The mean of $\ph_1-\ph_2$ is $p_1-p_2$. Inside the root, always \textbf{add}, even for a difference. The shape is approximately normal if $n_1p_1$, $n_1(1-p_1)$, $n_2p_2$, and $n_2(1-p_2)$ are all at least 10.}

\skill{Define the parameter}
\ext{A researcher compares the proportions of adults in Town A and Town B who recycle. Define the parameter.}{
$p_A-p_B$ & Say the order. A comes first here.\\
$p_A=$ the proportion of all adults in Town A who recycle; $p_B=$ the same for Town B & Use ``all''.}
\ext{$p_A-p_B$ is negative. What does this mean?}{
The proportion is smaller in Town A than in Town B. & The first is less than the second.}
\ext{In a sample of 120 from A, 78 recycle. In a sample of 150 from B, 81 recycle. Find the statistic.}{
$\ph_A=\frac{78}{120}=<<.65|2>>$, \; $\ph_B=\frac{81}{150}=<<.54|2>>$ & \\
$\ph_A-\ph_B=<<.11|2>>$ & In the samples, the proportion is 0.11 higher in A.}

\skill{Center and variability}
@@
s=sqrt(.6*.4/120+.5*.5/150)
@@
\ext{Suppose $p_A=0.60$ and $p_B=0.50$, with $n_A=120$ and $n_B=150$. Find the mean and the standard deviation of $\ph_A-\ph_B$.}{
Mean: $0.60-0.50=<<.1|2>>$ & \\
$\sqrt{\frac{0.60(0.40)}{120}+\frac{0.50(0.50)}{150}}$ & Add the two parts.\\
$=\sqrt{<<.24/120|5>>+<<.25/150|5>>}\approx <<s|4>>$ & }
\ext{Interpret the standard deviation in Example 4.}{
The difference between the sample proportions typically differs from the true difference of 0.10 by about 0.06. & For random samples of 120 and 150}
\ext{Why do we add, and not subtract, inside the root?}{
Each sample has its own variability. & A difference of two varying numbers varies more than each number alone.}

\skill{Conditions}
\ext{Which conditions are needed in Example 4?}{
Two independent random samples & Or random assignment in an experiment\\
$120\le 10\%$ of Town A and $150\le 10\%$ of Town B & Check \textbf{both} samples. This is not needed for a random assignment.\\
$72, 48, 75, 75$ are all at least 10 & Four counts: approximately normal}

\skill{Find a probability}
@@
z=(0-.1)/s;zr=round(z,2)
@@
\extfig{Use Example 4. Find the probability that the sample proportion in Town A is \textbf{less} than in Town B.}{
We need $P(\ph_A-\ph_B<0)$. & Less than means that the difference is negative.\\
$z=\frac{0-0.10}{<<s|4>>}\approx <<z|2>>$ & \\
$P\approx <<Phi(zr)|4>>$ & About 5\% of the pairs of samples}{<<norm(.1,s,((-1,0),),'$\\hat p_A-\\hat p_B$',[-.08,0,.1,.2,.28],w=5,h=1.6)>>}
@@
s2=sqrt(2*.3*.7/210)
@@
\ext{Two groups have the same true proportion, 0.30, and each sample has 210 people. Is a difference of 0.12 surprising?}{
Mean: 0 & \\
$\sqrt{\frac{0.3(0.7)}{210}+\frac{0.3(0.7)}{210}}\approx <<s2|4>>$ & \\
$z=\frac{0.12}{<<s2|4>>}\approx <<.12/s2|2>>$ & \\
Yes. $P(\text{difference}\ge 0.12)\approx <<1-Phi(round(.12/s2,2))|4>>$ & It would happen by chance in less than 1\% of the pairs of samples.}
\ext{How does the standard deviation change if both samples are 4 times as large?}{
It is divided by 2. & Both parts inside the root are divided by 4.}

\calc{Example 8: \ky{normalcdf(-1E99,0,0.10,0.0606)}. Keep at least 4 digits of the standard deviation.}
@@
s3=sqrt(.45*.55/99+.3*.7/84)
@@
\world{Bicycle roads, Colombia}{bicycle}{In one city 45\% of adults ride a bicycle each week. In another city 30\% do. Random samples of 99 and 84 adults are taken. Find the mean and the standard deviation of $\ph_1-\ph_2$.}{Mean: $0.45-0.30=0.15$. Standard deviation: $\sqrt{\frac{0.45(0.55)}{99}+\frac{0.30(0.70)}{84}}=\sqrt{0.0025+0.0025}\approx <<s3|4>>$.}
\storynote{In 1954 more than 400,000 children in the United States took part in an experiment with the polio vaccine of Jonas Salk. About half got the vaccine and half got a harmless liquid without vaccine. The proportion with polio was much lower in the vaccine group.}{Websites compare the proportion of visitors who press a button on two versions of a page.}

\begin{practice}
>> 45 of 90 in group 1 and 60 of 150 in group 2 are successes. Find $\ph_1-\ph_2$. || $0.50-0.40=<<.1|2>>$
>> $p_1=0.7$ and $p_2=0.4$. Find the mean of $\ph_1-\ph_2$. || <<.3|1>>
>> $p_1=p_2=0.5$, $n_1=n_2=200$. Find the standard deviation of $\ph_1-\ph_2$. || $\sqrt{0.00125+0.00125}=<<.05|2>>$
>> $p_1=0.2$, $n_1=100$, $p_2=0.1$, $n_2=100$. Find the standard deviation of $\ph_1-\ph_2$. || $\sqrt{0.0016+0.0009}=<<.05|2>>$
>> In problem 4, is the shape approximately normal? || Yes. 20, 80, 10, and 90 are all at least 10.
>> $n_1=40$, $p_1=0.15$, $n_2=200$, $p_2=0.5$. Is the shape approximately normal? || No. $40(0.15)=6$
>> $\ph_1-\ph_2=-0.07$. Which sample proportion is larger? || the second
>> The mean of $\ph_1-\ph_2$ is 0.05 and the standard deviation is 0.04. Find $P(\ph_1-\ph_2>0.11)$. || $z=1.5$; <<1-Phi(1.5)|4>>
>> In problem 8, find $P(\ph_1<\ph_2)$. || $z=-1.25$; <<Phi(-1.25)|4>>
>> In an experiment with volunteers, 60 people are assigned at random to two groups. Is the 10\% condition needed? || No. The groups come from random assignment, not from sampling without replacement.
>> Define $p_1-p_2$ to compare the proportions of all doctors and of all nurses in a state who work at night. || $p_1=$ the proportion of all doctors in the state who work at night; $p_2=$ the proportion of all nurses in the state who work at night
?? $p_1=0.8$, $n_1=64$, $p_2=0.5$, $n_2=100$. What is the standard deviation of $\ph_1-\ph_2$?
= <<sqrt(.0025+.0025)|4>>
- 0.0000
- <<.05+.05|4>>
- <<.005|4>>
! $\sqrt{0.0025+0.0025}$
?? Two independent random samples of 300 are taken from two states. The true proportions are equal. What is the mean of $\ph_1-\ph_2$?
= 0
- 0.5
- 1
- It cannot be found without the proportions.
! $p_1-p_2=0$
?? Which number is part of the check that $\ph_1-\ph_2$ is approximately normal?
= $n_2(1-p_2)$
- $n_1+n_2$
- $p_1-p_2$
- $\sqrt{n_1}$
! Successes and failures in both samples
?? Samples of 50 and 50 give a standard deviation of 0.09 for $\ph_1-\ph_2$. What do samples of 450 and 450 give?
= 0.03
- 0.01
- 0.27
- 0.045
! 9 times the sample size: divide by 3.
?? Which statistic estimates the difference between the proportions of all city homes and all country homes with a garden?
= the proportion in a random sample of city homes minus the proportion in a random sample of country homes
- the number of city homes minus the number of country homes with a garden
- the proportion with a garden in one sample of city homes
- the mean size of the gardens in the two samples
! $\ph_1-\ph_2$
@@
s9=.05
@@
?? $\ph_1-\ph_2$ is approximately normal with mean 0.08 and standard deviation 0.05. What is the probability that the difference is from 0 to 0.16?
= <<Phi(1.6)-Phi(-1.6)|4>>
- <<Phi(1.6)|4>>
- <<1-Phi(1.6)|4>>
- <<Phi(1.6)-.5|4>>
! $z=\pm 1.6$
?? For which samples is the standard deviation of $\ph_1-\ph_2$ the smallest, if $p_1$ and $p_2$ do not change?
= $n_1=200$, $n_2=200$
- $n_1=100$, $n_2=200$
- $n_1=200$, $n_2=100$
- $n_1=100$, $n_2=100$
! Larger samples in both groups give the least variability.
?? A researcher samples 80 married couples and compares the proportion of wives and the proportion of husbands who exercise. Which condition is not met?
= The two samples are independent.
- The samples have the same size.
- The variable is categorical.
- There are two groups.
! The husband and the wife in a couple are linked.
>> $p_1=0.55$ and $p_2=0.48$. Find the mean of $\ph_1-\ph_2$. || 0.07
>> 18 of 60 and 40 of 80 are successes. Find $\ph_1-\ph_2$. || $-0.20$
>> $p_1=0.05$ and $n_1=100$. Is the normal condition met for group 1? || No. $100(0.05)=5<10$
@@
sL=sqrt(.55*.45/110+.4*.6/160);zL=(.05-.15)/sL
@@
>> 55\% of the students at College 1 and 40\% at College 2 live at home. Random samples of 110 and 160 students are taken from these large colleges. (a) Find the mean and the standard deviation of $\ph_1-\ph_2$. (b) Check the shape. (c) Find the probability that the sample difference is less than 0.05. || (a) 0.15; $\sqrt{\frac{0.55(0.45)}{110}+\frac{0.4(0.6)}{160}}\approx <<sL|4>>$. (b) 60.5, 49.5, 64, and 96 are at least 10, so it is approximately normal. (c) $z=\frac{0.05-0.15}{<<sL|4>>}\approx <<zL|2>>$; about <<Phi(round(zL,2))|4>>
\end{practice}
