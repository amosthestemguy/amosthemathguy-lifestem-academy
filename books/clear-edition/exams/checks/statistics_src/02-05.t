\input{exams/statistics/stat}
\topic{2.5}{z-Scores}

\begin{definitions}
\defn{z-score}{The number of standard deviations a value is above or below the mean. It is also called a \textbf{standardized score}.}{}
\defn{Relative position}{Where a value stands inside its own group.}{}
\end{definitions}

\key{$z=\dfrac{x-\mu}{\sigma}=\dfrac{\text{value}-\text{mean}}{\text{standard deviation}}$. \quad Positive: above the mean. Negative: below the mean. Zero: at the mean.}

\skill{Find a z-score}
\exfig{Test scores have mean 70 and standard deviation 8. Find the $z$-score of 86.}{
z=\fr{86-70}{8} & Value minus mean. Then divide by the standard deviation.\\
z=\fr{16}{8}=<<16/8>> & \\
\text{2 SDs above the mean} & Positive means above.}{<<norm(0,1,(),'',[-2,-1,0,1,2],w=5.2,R=2.8,h=1.3)[:-17]>>\fill[orange](4.457,0) circle(.08);\node[font=\scriptsize,anchor=north] at (2.6,-.45){$z$-score};\end{tikzpicture}}
\ex{Use the same test. Find the $z$-score of 64 and interpret it.}{
z=\fr{64-70}{8}=<<-6/8|2>> & Keep the order: value first, mean second.\\
\text{0.75 SD below the mean} & Negative means below.}
\ex{The mean height of a group is 165 cm and the standard deviation is 6 cm. Find the $z$-score of 165.}{
z=\fr{165-165}{6}=0 & The value is equal to the mean.}
\ex{A sample has $\xb=12.4$ and $s=2.5$. Find the $z$-score of 18.9.}{
z=\fr{18.9-12.4}{2.5}=<<6.5/2.5|1>> & When $\mu$ and $\sigma$ are not known, use $\xb$ and $s$.}

\skill{Go back from z to the value}
\key{$x=\mu+z\sigma$}
\ex{Scores have $\mu=500$ and $\sigma=100$. Find the score with $z=1.3$.}{
x=500+1.3(100) & Start at the mean. Move 1.3 standard deviations up.\\
x=<<500+130>> & }
\ex{Weights have $\mu=3.4$ kg and $\sigma=0.5$ kg. Find the weight with $z=-1.6$.}{
x=3.4+(-1.6)(0.5)=<<3.4-.8|1>>\text{ kg} & A negative $z$ gives a value below the mean.}
\ex{The value 58 has $z=1.5$ and the standard deviation is 4. Find the mean.}{
1.5=\fr{58-\mu}{4}\;\longrightarrow\;6=58-\mu & Multiply both sides by 4.\\
\mu=<<58-6>> & }
\ex{The value 23 has $z=-2$ and the mean is 31. Find the standard deviation.}{
-2=\fr{23-31}{\sigma}\;\longrightarrow\;\sigma=\fr{-8}{-2}=<<-8/-2>> & A standard deviation is never negative.}

\skill{Compare values from different groups}
\exfig{A student scores 82 in history and 75 in science. In which subject did the student do better, compared with the class?}{
\text{History: }z=\fr{82-76}{6}=<<6/6>> & Each score uses its own class.\\
\text{Science: }z=\fr{75-60}{10}=<<15/10|1>> & \\
\text{science} & The larger $z$ is the better position, even though 75 is less than 82.}{<<tab(['History','Science'],['Mean','SD'],[['76','6'],['60','10']],total=False)>>}
\ext{A runner has $z=-1.8$ for the 100-meter time. A swimmer has $z=-1.1$ for the 50-meter time. Who did better, compared with the others in the same event?}{
The runner & For times, a smaller value is better. So a more negative $z$ is better.\\
$-1.8$ is farther below the mean than $-1.1$. & Think about what ``better'' means.}
\ext{All values of a data set are changed to $z$-scores. What are the mean and the standard deviation of the $z$-scores? Does the shape change?}{
Mean 0 and standard deviation 1 & Subtracting the mean moves the center to 0. Dividing by the SD makes the spread 1.\\
The shape stays the same. & A skewed set stays skewed.}
\ext{A city has a mean March rainfall of 80 mm with a standard deviation of 15 mm. This March had 122 mm. Was this unusual? Use the 2-standard-deviation rule.}{
$z=\frac{122-80}{15}=<<42/15|1>>$ & \\
Yes. The rainfall was 2.8 standard deviations above the mean, which is more than 2. & Say the $z$-score, the rule, and the context.}

\world{School sports day, Jamaica}{sports-medal}{An athlete jumps 5.6 m and throws 38 m. The jumps have mean 5.2 m and SD 0.25 m. The throws have mean 34 m and SD 4 m. Which result is better, compared with the other athletes?}{Jump: $z=\frac{5.6-5.2}{0.25}=<<.4/.25|1>>$. Throw: $z=\frac{38-34}{4}=1$. The jump is better.}
\storynote{Adolphe Quetelet of Belgium studied the ``average man'' in 1835. He measured how far people's heights and weights fall from the average, which is the idea behind a standardized score.}{A bone scan gives a T-score: the number of standard deviations from the mean of healthy young adults.}

\begin{practice}
>> $\mu=40$, $\sigma=5$. Find the $z$-score of 52. || <<12/5|1>>
>> $\mu=40$, $\sigma=5$. Find the $z$-score of 33. || $<<-7/5|1>>$
>> $\xb=6.8$, $s=0.4$. Find the $z$-score of 6.1. || $<<-.7/.4|2>>$
>> $\mu=120$, $\sigma=15$. Find $x$ when $z=2.2$. || <<120+33>>
>> $\mu=120$, $\sigma=15$. Find $x$ when $z=-0.6$. || <<120-9>>
>> $x=70$, $z=2$, $\mu=58$. Find $\sigma$. || <<12/2>>
>> $x=15$, $z=-1.25$, $\sigma=8$. Find $\mu$. || <<15+10>>
>> What does $z=0$ mean? || The value is equal to the mean.
>> A letter takes 6 days. The mean is 4 days and the standard deviation is 0.8 day. Find $z$ and interpret it. || $z=<<2/.8|1>>$; the letter took 2.5 standard deviations longer than the mean
>> A car gets 34 miles per gallon where cars of its class have mean 30 and SD 2.5. A truck gets 21 where trucks have mean 18 and SD 1.5. Which one is better for its class? || the truck: $z=<<3/1.5>>$; the car has $z=<<4/2.5|1>>$
>> A data set is skewed right. Its values are changed to $z$-scores. What is the shape now? || skewed right; the shape does not change
>> Which value is more unusual: one with $z=1.9$ or one with $z=-2.3$? || the one with $z=-2.3$; it is farther from the mean
?? A plant is 48 cm tall. Plants of this kind have mean 42 cm and standard deviation 4 cm. What is the $z$-score?
= <<6/4|1>>
- 6
- $<<-6/4|1>>$
- <<4/6|2>>
! $\frac{48-42}{4}$
?? A value has a $z$-score of $-0.5$. Which statement is correct?
= The value is half a standard deviation below the mean.
- The value is half of the mean.
- The value is negative.
- The value is 0.5 unit below the mean.
! The unit of a $z$-score is one standard deviation.
?? Scores on Test 1 have mean 20 and SD 4. Scores on Test 2 have mean 50 and SD 12. Which score on Test 2 has the same position as 27 on Test 1?
= <<50+12*7/4>>
- 57
- <<50+12*7/4+6>>
- <<27*2.5|1>>
! $z=\frac{27-20}{4}=<<7/4|2>>$ and $50+1.75(12)=71$
?? For a data set, $\mu=100$. The value 118 has $z=1.5$. What is the $z$-score of 91?
= $<<-9/12|2>>$
- $-9$
- 0.75
- $<<-9/18|1>>$
! $\sigma=\frac{18}{1.5}=12$, so $z=\frac{91-100}{12}$.
?? All values are changed from feet to meters. What happens to the $z$-score of each value?
= It does not change.
- It is multiplied by 0.3048.
- It is divided by 0.3048.
- It becomes 0.
! The value, the mean, and the SD all change by the same factor.
?? In golf, a lower score is better. Four players have these $z$-scores in the same event. Who played best?
= $z=-1.4$
- $z=0$
- $z=2.1$
- $z=-0.3$
! The lowest score has the most negative $z$.
?? A $z$-score is $-2.4$ for a baby's weight. What does this say?
= The baby weighs 2.4 standard deviations less than the mean weight.
- The baby weighs 2.4 kg less than the mean weight.
- The baby lost 2.4 kg.
- 2.4\% of babies weigh less.
! Standard deviations, not kilograms or percents
?? By the 2-standard-deviation rule, which value is an outlier when $\mu=35$ and $\sigma=6$?
= 22
- 24
- 41
- 47
! $z=\frac{22-35}{6}\approx <<-13/6|2>>$. The value 47 is exactly 2, not more.
>> A nurse works at two hospitals. At North, the mean waiting time is 40 minutes with SD 10. At South, it is 25 minutes with SD 4. One patient waited 55 minutes at North, and another waited 33 minutes at South. (a) Find both $z$-scores. (b) Whose wait was more unusual for that hospital? Explain in context. || (a) North $z=<<15/10|1>>$; South $z=<<8/4>>$. (b) The patient at South. That wait was 2 standard deviations above South's mean, and the wait at North was 1.5 standard deviations above North's mean.
\end{practice}
