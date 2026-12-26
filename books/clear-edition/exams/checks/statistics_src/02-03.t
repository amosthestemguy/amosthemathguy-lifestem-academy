\input{exams/statistics/stat}
\topic{2.3}{Standard Deviation and Changing Units}

\begin{definitions}
\defn{Deviation}{The distance of a value from the mean, with its sign: $x_i-\xb$.}{}
\defn{Standard deviation}{A typical distance of the values from their mean. For a sample it is $s$. For a population it is $\sigma$.}{}
\defn{Variance}{The square of the standard deviation, $s^2$.}{}
\end{definitions}

\key{$s=\sqrt{\dfrac{\sum (x_i-\xb)^2}{n-1}}$. \quad Subtract the mean, square, add, divide by $n-1$, take the square root.}

\skill{Find the standard deviation}
@@
a=[2,4,4,6,9];m=mean(a)
@@
\exfig{Find the standard deviation of the sample 2, 4, 4, 6, 9 hours.}{
\xb=\fr{25}{5}=<<m>> & First find the mean.\\
-3,\;-1,\;-1,\;1,\;4 & Subtract 5 from each value. The deviations add to 0.\\
9+1+1+1+16=<<sum((x-m)**2 for x in a)>> & Square each one. Add.\\
s^2=\fr{28}{5-1}=<<28/4>> & Divide by $n-1=4$.\\
s=\sqrt{7}\approx <<sd(a)|2>>\text{ hours} & Take the square root. The unit is hours again.}{<<dot(a,1,10,1,'Hours')>>}
\ext{Interpret $s=2.65$ hours from Example 1.}{
The number of hours typically differs from the mean of 5 hours by about 2.65 hours. & Say: typical distance, from the mean, with the unit and the context.}
\ex{Find $s$ for the sample 10, 12, 14.}{
\xb=12,\quad (-2)^2+0^2+2^2=8 & \\
s=\sqrt{\fr{8}{2}}=<<sd([10,12,14])>> & $n-1=2$}
\ex{Find $s$ for the sample 7, 7, 7, 7.}{
s=0 & Every value equals the mean. There is no spread.}
\ex{Without a calculator, which set has the larger standard deviation: A: 1, 5, 9 \; or \; B: 4, 5, 6?}{
\text{A} & Both means are 5. The values of A are farther from 5.}

\calc{Put the data in \ky{L1}. \ky{STAT}, \ky{CALC}, \ky{1:1-Var Stats}. Use $S_x$ for a sample. The value $\sigma_x$ divides by $n$, so use it only when the list is the whole population.}

\skill{Outliers with the 2-standard-deviation rule}
\key{One common rule: a value is an outlier if it is more than 2 standard deviations from the mean. \; Limits: $\xb-2s$ and $\xb+2s$.}
\ex{A set has $\xb=50$ and $s=6$. Is 65 an outlier by this rule?}{
50+2(6)=<<50+12>>,\qquad 50-2(6)=<<50-12>> & The limits\\
65>62 & Yes. 65 is more than 2 standard deviations above the mean.}
\ex{A set has $\xb=18.4$ and $s=3.1$. Which of 11, 13, and 25 are outliers?}{
18.4-6.2=<<18.4-6.2|1>>,\qquad 18.4+6.2=<<18.4+6.2|1>> & $2(3.1)=6.2$\\
11\text{ and }25 & $11<12.2$ and $25>24.6$. The value 13 is inside.}

\skill{Change the units}
\key{Add a number to every value: the center moves, the spread stays. \; Multiply every value by a positive number $c$: the center \textbf{and} the spread are multiplied by $c$.}
@@
u=[20,22,25,27,31]
@@
\ex{Daily high temperatures have mean $25^\circ$C, median $25^\circ$C, standard deviation $4.3^\circ$C, and IQR $8^\circ$C. The thermometer read 2 degrees too low. Correct the statistics.}{
\text{mean }27,\;\text{median }27 & Add 2 to each center.\\
s=4.3,\;\text{IQR}=8 & All values moved together. Their distances did not change.}
\ex{Lengths have mean 5 ft and standard deviation 0.5 ft. Change both to inches.}{
\text{mean }=12(5)=<<12*5>>\text{ in.} & 1 ft = 12 in.\\
s=12(0.5)=<<12*.5>>\text{ in.} & Multiplying stretches the distances too.}
\ex{Temperatures have $\xb=20^\circ$C and $s=5^\circ$C. Use $F=1.8C+32$ to change both to Fahrenheit.}{
\xb=1.8(20)+32=<<1.8*20+32>>^\circ\text{F} & The mean follows the whole formula.\\
s=1.8(5)=<<1.8*5>>^\circ\text{F} & Use only the 1.8. Adding 32 does not change the spread.}
\ex{A taxi ride costs \$3 plus \$2 for each mile. The miles have median 4 and IQR 2.5. Find the median and the IQR of the cost.}{
\text{median }=3+2(4)=<<3+8>>\text{ dollars} & \\
\text{IQR}=2(2.5)=<<2*2.5>>\text{ dollars} & Leave out the 3.}

\skill{Choose the right pair}
\ext{A data set is skewed right and has two large outliers. Which measures of center and spread should you report?}{
Median and IQR & They are resistant.\\
For a symmetric set with no outliers, use the mean and the standard deviation. & They use every value.}

\world{Bread factory, France}{bread}{Two machines cut loaves of about 500 g. In samples, machine A has mean 501 g and $s=2$ g. Machine B has mean 500 g and $s=9$ g. Which machine is more consistent? What does $s=9$ g mean?}{Machine A, because its standard deviation is smaller. For machine B, the weight of a loaf typically differs from the mean of 500 g by about 9 g.}
\storynote{Karl Pearson used the name ``standard deviation'' in the 1890s. Earlier workers, such as Gauss, had used closely related measures for errors in the positions of stars and planets.}{Factories track the standard deviation of a part's size. A growing $s$ warns that a machine needs repair.}

\begin{practice}
>> Find $s$ for the sample 3, 5, 7, 9, 11. || $\sqrt{10}\approx <<sd([3,5,7,9,11])|2>>$
>> Find $s$ for the sample 6, 6, 8, 12. || $\sqrt{8}\approx <<sd([6,6,8,12])|2>>$
>> The squared deviations of 13 values add to 108. Find $s$. || $\sqrt{\frac{108}{12}}=<<sqrt(108/12)>>$
>> The variance of a sample is 20.25 cm$^2$. Find $s$ with its unit. || <<sqrt(20.25)|1>> cm
>> What does $s=0$ tell you about a data set? || All the values are equal.
>> The mean is 80 and $s=7$. Find the limits of the 2-standard-deviation rule. || <<80-14>> and <<80+14>>
>> The mean is 12.5 and $s=1.5$. Is 9 an outlier by the 2-standard-deviation rule? || Yes. $9< <<12.5-3|1>>$
>> Every score on a test goes up by 5 points. What happens to the mean, the median, the IQR, and $s$? || The mean and the median go up by 5. The IQR and $s$ do not change.
>> Weights have mean 3 kg and $s=0.4$ kg. Change both to grams. || 3000 g and <<.4*1000>> g
>> $\xb=10$ and $s=4$ for $x$. Find the mean and the standard deviation of $y=3x-5$. || mean <<30-5>>, standard deviation <<12>>
>> Temperatures have $\xb=15^\circ$C and $s=10^\circ$C. Change both to Fahrenheit. || $<<1.8*15+32>>^\circ$F and $<<1.8*10>>^\circ$F
>> The mean time to finish a puzzle is 14 minutes with $s=3.2$ minutes. Interpret $s$. || The times typically differ from the mean of 14 minutes by about 3.2 minutes.
?? Which data set has the largest standard deviation?
= 0, 0, 10, 10
- 0, 4, 6, 10
- 4, 5, 5, 6
- 100, 101, 102, 103
! Its values are farthest from their mean.
?? A machine measures every length 0.3 cm too long. After the correction, which statistic is the same as before?
= the interquartile range
- the mean
- the median
- the third quartile
! Subtracting 0.3 moves all values together.
?? Prices have mean \$40 and standard deviation \$6. All prices go up by 10\%. What are the new mean and standard deviation?
= \$<<44>> and \$<<6*1.1|2>>
- \$<<44>> and \$6.00
- \$50 and \$16.00
- \$<<44>> and \$7.00
! Multiply both by 1.1.
?? A sample of 16 values has $\sum(x_i-\xb)^2=240$. What is $s$?
= <<sqrt(240/15)>>
- <<240/15>>
- <<sqrt(240/16)|2>>
- 15
! $\sqrt{\frac{240}{15}}$. Divide by $n-1$. Do not forget the root.
?? Which is the best interpretation of $s=12$ minutes for the travel times of workers?
= The travel times typically differ from the mean by about 12 minutes.
- Every worker travels 12 minutes more than the mean.
- The longest trip is 12 minutes longer than the shortest trip.
- Half of the workers travel less than 12 minutes.
! Standard deviation is a typical distance from the mean.
?? A distribution is strongly skewed with one very large value. Which pair should be used to describe it?
= median and IQR
- mean and standard deviation
- mean and range
- median and standard deviation
! Use resistant measures.
?? A value of 8 is added to a data set whose mean is 8 and whose standard deviation is 3. What happens to the standard deviation?
= It gets smaller.
- It gets larger.
- It stays exactly 3.
- It becomes 0.
! The new value has a deviation of 0, but $n$ is larger.
?? For $y=0.5x+20$, the standard deviation of $x$ is 14. What is the standard deviation of $y$?
= <<.5*14>>
- 27
- 14
- 34
! Only the 0.5 changes the spread.
>> A sample of commute times, in minutes, is 20, 25, 25, 30, 35, 75. (a) Use a calculator to find $\xb$ and $s$. (b) Use the 2-standard-deviation rule to test 75. (c) Use the $1.5\times$IQR rule to test 75. || (a) $\xb=<<mean([20,25,25,30,35,75])>>$, $s\approx <<sd([20,25,25,30,35,75])|2>>$. (b) The upper limit is $35+2(<<sd([20,25,25,30,35,75])|2>>)=<<35+2*sd([20,25,25,30,35,75])|2>>$. 75 is not greater, so it is not an outlier by this rule. (c) $Q_1=25$, $Q_3=35$, upper fence $35+15=50$. By this rule 75 is an outlier. The two rules can disagree. Always name the rule you use.
\end{practice}
