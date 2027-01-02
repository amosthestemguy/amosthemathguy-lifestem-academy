\input{exams/statistics/stat}
\topic{8.1}{The Sampling Distribution of a Sample Mean}

\begin{definitions}
\defn{Center}{$\mu_{\xb}=\mu$. The sample mean is an unbiased estimator of the population mean.}{}
\defn{Variability}{$\sigma_{\xb}=\dfrac{\sigma}{\sqrt n}$, if the sample is at most 10\% of the population or is taken with replacement.}{}
\defn{Shape}{Normal if the population is normal. Approximately normal if $n\ge 30$, for almost any population.}{}
\defn{Difference of two sample means}{$\mu_{\xb_1-\xb_2}=\mu_1-\mu_2$ \; and \; $\sigma_{\xb_1-\xb_2}=\sqrt{\dfrac{\sigma_1^2}{n_1}+\dfrac{\sigma_2^2}{n_2}}$}{}
\end{definitions}

\key{One value: use $\sigma$. The mean of $n$ values: use $\dfrac{\sigma}{\sqrt n}$. Read the question for the word ``mean''.}

\skill{Center and variability}
\ext{The waiting times at a clinic have mean 25 minutes and standard deviation 12 minutes. Random samples of 36 patients are taken from thousands. Find the mean and the standard deviation of $\xb$.}{
$\mu_{\xb}=<<25>>$ minutes & The same center as the population\\
36 patients are less than 10\% of all patients. & Check this before the formula.\\
$\sigma_{\xb}=\frac{12}{\sqrt{36}}=<<12/6|0>>$ minutes & Divide by $\sqrt n$, not by $n$.}
\ext{Interpret $\sigma_{\xb}=2$ minutes.}{
The mean waiting time in a random sample of 36 patients typically differs from the population mean of 25 minutes by about 2 minutes. & Sample mean, sample size, context}
\ext{How large must the sample be to make $\sigma_{\xb}=1$ minute?}{
$\frac{12}{\sqrt n}=1$, so $\sqrt n=12$ and $n=<<144>>$ & Half the variability needs 4 times the sample.}

\skill{Shape}
\ext{The waiting times are skewed right. Is $\xb$ approximately normal for $n=36$? For $n=6$?}{
$n=36$: yes, because $36\ge 30$. & Central limit theorem\\
$n=6$: no. & The population is skewed, and the sample is small.}
\ext{The masses of apples from a farm are normal. Is $\xb$ normal for $n=4$?}{
Yes & A normal population gives a normal $\xb$ for every $n$.}

\skill{Find a probability}
@@
z=(22-25)/2
@@
\extfig{Use Example 1. Find the probability that the mean waiting time of a random sample of 36 patients is less than 22 minutes.}{
$\xb$ is approximately normal with mean 25 and standard deviation 2. & Shape ($36\ge 30$), center, variability\\
$z=\frac{22-25}{2}=<<z|1>>$ & \\
$P(\xb<22)\approx <<Phi(z)|4>>$ & }{<<norm(25,2,((0,22),),'Mean of 36 waits (min)',[19,22,25,28,31],w=5,h=1.6)>>}
\ext{Can we find the probability that \textbf{one} patient waits less than 22 minutes?}{
No. & The population is skewed, and we do not know its exact shape. The central limit theorem is only about means.}
@@
z1=(155-150)/20;z2=(155-150)/(20/5)
@@
\ext{Masses of apples are normal with mean 150 g and standard deviation 20 g. Find the probability (a)~that one apple is more than 155 g; (b)~that the mean of 25 apples is more than 155 g.}{
(a) $z=\frac{5}{20}=<<z1|2>>$; \; <<1-Phi(z1)|4>> & One value: use $\sigma=20$.\\
(b) $z=\frac{5}{20/\sqrt{25}}=<<z2|2>>$; \; <<1-Phi(z2)|4>> & A mean: use $\frac{20}{5}=4$. Means vary less.}
\ext{A bag holds 25 of these apples. Find the probability that the total mass is more than 3,900 g.}{
Total more than 3,900 means $\xb>\frac{3900}{25}=<<3900/25|0>>$. & Change the total to a mean.\\
$z=\frac{156-150}{4}=<<1.5|1>>$; \; <<1-Phi(1.5)|4>> & }

\skill{A difference of two means}
@@
s=sqrt(12**2/36+9**2/40)
@@
\extfig{Clinic 1 has mean wait 25 and standard deviation 12. Clinic 2 has mean 22 and standard deviation 9. Random samples of 36 and 40 are taken. Find the mean and the standard deviation of $\xb_1-\xb_2$.}{
Mean: $25-22=<<3>>$ minutes & \\
$\sqrt{\frac{12^2}{36}+\frac{9^2}{40}}\approx <<sqrt(4+81/40)|2>>$ & Square first, then add.}{<<norm(3,sqrt(4+81/40),((-20,0),),'$\\bar x_1-\\bar x_2$',[-2,0,3,8],w=5,h=1.5)>>}
\ext{Find the probability that the sample mean is lower for Clinic 1 than for Clinic 2.}{
$z=\frac{0-3}{<<sqrt(4+81/40)|2>>}\approx <<-3/sqrt(4+81/40)|2>>$ & Lower means that the difference is negative.\\
$P\approx <<Phi(round(-3/sqrt(4+81/40),2))|4>>$ & Both samples are at least 30, so the difference is approximately normal.}

\calc{Example 6: \ky{normalcdf(-1E99,22,25,12/}$\sqrt{\ }$\ky{(36))}. You can type the division in the place of $\sigma$. In writing, give the shape, the mean 25, and the standard deviation $\frac{12}{\sqrt{36}}$.}
\world{Bags of cement, Egypt}{building-construction}{A machine fills bags with mean 50 kg and standard deviation 0.6 kg. Each hour, a worker finds the mean of 36 random bags. Find the probability that the mean is more than 50.2 kg if the machine works well.}{$\sigma_{\xb}=\frac{0.6}{\sqrt{36}}=0.1$. $36\ge 30$, so $\xb$ is approximately normal. $z=\frac{0.2}{0.1}=2$ and $P\approx <<1-Phi(2)|4>>$. A mean this large is a sign that the machine may need to be set again.}
\storynote{In the 1920s Walter Shewhart, who worked for a telephone company in the United States, drew charts of sample means from a factory. A mean too far from the center line was a signal to check the machine.}{Factories around the world still use these control charts.}

\begin{practice}
>> $\mu=80$, $\sigma=15$, $n=25$. Find $\mu_{\xb}$ and $\sigma_{\xb}$. || 80; <<3>>
>> $\mu=6.2$, $\sigma=1.4$, $n=49$. Find $\sigma_{\xb}$. || <<.2|1>>
>> $\sigma=30$. Find $n$ so that $\sigma_{\xb}=5$. || <<36>>
>> A population is skewed. For which $n$ is $\xb$ approximately normal: 10, 20, 50? || 50
>> $\mu=100$, $\sigma=18$, $n=81$. Find $P(\xb>103)$. || $\sigma_{\xb}=2$, $z=1.5$; <<1-Phi(1.5)|4>>
>> In problem 5, find $P(98<\xb<102)$. || $z=\pm 1$; <<Phi(1)-Phi(-1)|4>>
>> A normal population has $\mu=40$ and $\sigma=6$. Find the probability that one value is more than 43. || $z=0.5$; <<1-Phi(.5)|4>>
>> In problem 7, find the probability that the mean of 9 values is more than 43. || $z=1.5$; <<1-Phi(1.5)|4>>
>> $\sigma_1=8$, $n_1=64$, $\sigma_2=6$, $n_2=36$. Find $\sigma_{\xb_1-\xb_2}$. || $\sqrt{1+1}\approx <<sqrt(2)|3>>$
>> $\mu_1=50$ and $\mu_2=54$. Find the mean of $\xb_1-\xb_2$. || $-4$
>> A sample of 60 is taken without replacement from 400 people. May we use $\frac{\sigma}{\sqrt n}$? || No. 60 is more than 10\% of 400.
?? A population has mean 70 and standard deviation 24. What is the standard deviation of the sample mean for $n=64$?
= 3
- 24
- 0.375
- 8
! $\frac{24}{\sqrt{64}}$
?? The amount that customers spend is skewed right with mean \$42 and standard deviation \$20. What is the probability that the mean of a random sample of 100 customers is more than \$45?
= <<1-Phi(1.5)|4>>
- <<1-Phi(.15)|4>>
- <<Phi(1.5)|4>>
- It cannot be found, because the population is skewed.
! $\sigma_{\xb}=2$, $z=1.5$, and $100\ge 30$
?? The sample size changes from 50 to 200. How does $\sigma_{\xb}$ change?
= It is divided by 2.
- It is divided by 4.
- It is multiplied by 2.
- It does not change.
! $\sqrt4=2$
?? Heights are normal with mean 165 cm and standard deviation 7 cm. Which is the most likely?
= One person is taller than 168 cm.
- The mean height of 4 random people is more than 168 cm.
- The mean height of 25 random people is more than 168 cm.
- The mean height of 100 random people is more than 168 cm.
! Means of larger samples are closer to 165.
?? For which case is the shape of the sampling distribution of $\xb$ \emph{not} known to be approximately normal?
= skewed population, $n=8$
- skewed population, $n=60$
- normal population, $n=8$
- uniform population, $n=45$
! small sample, population not normal
?? $\xb_1-\xb_2$ has $\sigma_1=10$, $n_1=50$, $\sigma_2=12$, $n_2=48$. What is its standard deviation?
= <<sqrt(5)|2>>
- <<10/sqrt(50)+12/sqrt(48)|2>>
- 5.00
- <<sqrt(22/98)|2>>
! $\sqrt{\frac{100}{50}+\frac{144}{48}}=\sqrt{2+3}$
?? A box holds 40 books. The masses have mean 0.8 kg and standard deviation 0.2 kg. ``The total mass is more than 34 kg'' is the same as which event?
= The mean mass is more than 0.85 kg.
- The mean mass is more than 0.80 kg.
- Each book is more than 0.85 kg.
- The mean mass is more than 34 kg.
! $\frac{34}{40}=0.85$
?? What does ``$\xb$ is an unbiased estimator of $\mu$'' mean?
= The mean of $\xb$ over all possible samples of the same size is $\mu$.
- $\xb=\mu$ for each random sample.
- $\xb$ is closer to $\mu$ than the sample median for each sample.
- The sample has no nonresponse.
! It is about the center of the sampling distribution.
@@
sg=9/sqrt(45);zg=round((30-32)/sg,2)
@@
>> The times that students need for homework are skewed right with mean 32 minutes and standard deviation 9 minutes. A random sample of 45 students is taken from a large school district. (a) Describe the shape, center, and variability of $\xb$. (b) Find the probability that $\xb$ is less than 30 minutes. (c) Why can we use the normal distribution? || (a) approximately normal, mean 32, standard deviation $\frac{9}{\sqrt{45}}\approx <<sg|3>>$ minutes. (b) $z=\frac{-2}{<<sg|3>>}\approx <<zg|2>>$; about <<Phi(zg)|4>>. (c) $n=45\ge 30$, so the central limit theorem works.
\end{practice}
