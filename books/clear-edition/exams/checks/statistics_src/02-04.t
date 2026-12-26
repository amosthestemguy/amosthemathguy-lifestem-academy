\input{exams/statistics/stat}
\topic{2.4}{Comparing Distributions}

\begin{definitions}
\defn{Side-by-side boxplots}{Boxplots of two or more groups drawn on the same number line.}{}
\defn{Comparison}{A sentence that says which group is larger or smaller, or that they are about the same.}{}
\defn{Overlap}{The part of the number line where both groups have values.}{}
\end{definitions}

\key{Compare \textbf{s}hape, \textbf{c}enter, \textbf{v}ariability, and \textbf{u}nusual features. Use comparing words, such as ``larger than'', ``less variable than'', ``about the same as''. Two separate descriptions are not a comparison.}

\skill{Read the shape from a boxplot}
\extfig{Describe the shape of the distribution.}{
The right half of the box is longer than the left half. & Median to $Q_3$ is longer than $Q_1$ to the median.\\
The right whisker is longer too. & The largest values are spread out.\\
The shape is \textbf{skewed right}. & Name the longer side.}{<<box([('',(2,5,8,17,30),[])],0,32,4,'Minutes')>>}
\extfig{What can you say about the mean of the data in this boxplot?}{
The left side is longer: skewed left. & The small values are spread out.\\
The mean is likely less than the median, 40. & The mean is pulled toward the tail.\\
The plot does not show the mean. & It shows only five numbers.}{<<box([('',(10,28,40,46,50),[])],0,55,10,'Score')>>}
\ext{Can a boxplot show that a distribution is bimodal?}{
No. & It shows four parts, not peaks or gaps. A histogram or dotplot can show two peaks.}

\skill{Compare two boxplots}
@@
A=('Store A',(2,6,9,12,19),[]);B=('Store B',(5,11,14,17,22),[31])
@@
\extfig{Compare the waiting times, in minutes, at two stores.}{
\textbf{Center}: the median at Store B (14) is larger than at Store A (9). & Use the word ``larger'' or ``smaller''.\\
\textbf{Variability}: the IQRs are equal, 6 minutes each. & $12-6=6$ and $17-11=6$\\
\textbf{Unusual}: Store B has an outlier at 31. Store A has none. & The star is an outlier.\\
\textbf{Shape}: the middle half of each is about symmetric. & The median is near the center of each box.}{<<box([A,B],0,34,4,'Waiting time (minutes)',w=5)>>}
\ext{Write the comparison of Example 4 as you would on an exam.}{
Waiting times at Store B are typically longer than at Store A: the median is 14 minutes compared with 9 minutes. The middle half of the times is equally variable at both stores, with an IQR of 6 minutes. Store B has an outlier at 31 minutes, and Store A has no outliers. & Every sentence compares both stores, uses the variable, and gives the unit.}
\extfig{Use the same boxplots. About what percent of the times at Store B are longer than 11 minutes? And at Store A?}{
Store B: about 75\% & 11 is $Q_1$ for B.\\
Store A: between 25\% and 50\% & 11 is between the median 9 and $Q_3=12$.}{<<box([A,B],0,34,4,'Waiting time (minutes)',w=5)>>}

\skill{Compare dotplots, histograms, and stem-and-leaf plots}
@@
o=[4,5,5,6,6,6,7,7,8];n=[1,2,4,5,6,8,9,10,12]
assert med(o)==med(n)==6
@@
\extfig{Two bus lines were late by these numbers of minutes on 9 days. Compare the lines.}{
\textbf{Center}: the median is 6 minutes for both. & Middle dot: the 5th of 9\\
\textbf{Variability}: Line 2 varies much more than Line 1. & Ranges: $12-1=11$ and $8-4=4$\\
\textbf{Shape}: both are roughly symmetric. & \\
Line 1 is more dependable. & Same center, smaller spread}{<<dot(o,0,13,1,'',w=4.9,name='Line 1')>>\par\smallskip <<dot(n,0,13,1,'Minutes late',w=4.9,name='Line 2')>>}
@@
L=[52,55,58,61,63,64,70];R=[61,68,72,74,75,79,83,86];
@@
\extfig{The plot shows the test scores of two classes. Compare the centers.}{
Class A: 7 scores, median <<med(L)>> & The 4th value\\
Class B: 8 scores, median <<med(R)|1>> & Mean of the 4th and 5th values, 74 and 75\\
The median of Class B is <<med(R)-med(L)|1>> points higher than the median of Class A. & A difference is a good comparison.}{{\footnotesize Class A \hspace{4pt}$|$\hspace{4pt} Class B\par}\smallskip <<stem(R,key=False,left=L)>>\par{\footnotesize Key: 6\,$|$\,1 means 61 points}}

\skill{Compare summary statistics and support a claim}
\extfig{The table shows the battery life, in hours, of two phones. Which phone would you choose if you need 20 hours every day?}{
Phone X has the larger mean. & $24>22$\\
Phone Y is less variable. & $1.5<5$\\
For X, 20 hours is less than 1 standard deviation below the mean. & $24-5=19$: many days could fall below 20.\\
For Y, 20 hours is more than 1 standard deviation below the mean. & $22-1.5=20.5$\\
Phone Y is the safer choice. & Use both center and spread.}{<<tab(['X','Y'],['$n$','Mean','SD'],[['40','24','5.0'],['40','22','1.5']],total=False,corner='Phone')>>}
\ext{Medians: Group 1 has 30 and Group 2 has 34. The boxes overlap. A student says, ``Everyone in Group 2 is above everyone in Group 1.'' Is this right?}{
No. & The medians compare the middles only.\\
Because the boxes overlap, some values in Group 1 are larger than some in Group 2. & Say ``typically'', not ``always''.}

\world{Coffee farms, Ethiopia}{potted-plant}{Two fields give these harvests in kg for each tree. Field A: min 2, $Q_1$ 4, median 5, $Q_3$ 6, max 8. Field B: min 1, $Q_1$ 3, median 6, $Q_3$ 9, max 14. Compare the center and the variability.}{The median of Field B (6 kg) is larger than that of Field A (5 kg). Field B is more variable: its IQR is $9-3=6$ kg, compared with $6-4=2$ kg for Field A.}
\storynote{John Tukey, an American mathematician, introduced the boxplot around 1970. He wanted a picture that people could draw by hand in a minute.}{Doctors compare the results of two treatments with side-by-side boxplots.}

\begin{practice}
>> A boxplot has min 10, $Q_1$ 30, median 44, $Q_3$ 50, max 55. Name the shape. || skewed left
>> A boxplot has min 3, $Q_1$ 5, median 6, $Q_3$ 12, max 25. Is the mean likely larger or smaller than 6? || larger; the shape is skewed right
>> Group 1 has $Q_1=20$ and $Q_3=35$. Group 2 has $Q_1=24$ and $Q_3=32$. Which group has the larger IQR, and by how much? || Group 1: 15 compared with 8, larger by 7
>> Set P has mean 60 and SD 4. Set Q has mean 60 and SD 11. Compare them in one sentence. || They have the same mean, but Q is more variable than P.
>> A student writes: ``Class A has a median of 70. Class B has a median of 76.'' Turn this into a comparison. || The median of Class B (76) is higher than the median of Class A (70).
@@
C=('East',(14,20,26,30,38),[]);D=('West',(10,18,21,24,33),[45])
@@
\pr{Compare the center, the variability, and the unusual features.

\smallskip\centering<<box([C,D],8,48,8,'Speed (miles per hour)',w=4.7)>>}{Center: the median in the East, 26 mph, is higher than in the West, 21 mph. Variability: the IQR in the East, 10 mph, is larger than in the West, 6 mph. Unusual: the West has an outlier at 45 mph; the East has none.}
>> In problem 6, about what percent of the speeds in the East are 20 mph or more? || about 75\%
>> Two histograms have the same center. One is bimodal and one is unimodal. Could their boxplots look alike? || Yes. A boxplot does not show peaks.
>> Name three graphs that can compare two groups on one quantitative variable. || any three of: side-by-side boxplots, two dotplots, two histograms, back-to-back stem-and-leaf plot
>> Plant A has a median height of 40 cm and an IQR of 3 cm. Plant B has 46 cm and 12 cm. A gardener wants plants of nearly equal height. Which one is better? || Plant A; it has the smaller IQR
>> Two sets have the same five-number summary. Must all their values be the same? || No. Many different sets can share five numbers.
?? Which sentence is a correct comparison?
= The delivery times of Company 1 are typically shorter than those of Company 2.
- Company 1 has a median of 3 days.
- Company 1 has short times, and Company 2 has an outlier.
- Both companies deliver packages.
! It uses a comparing word for the same feature of both groups.
?? The boxplots of two groups both have a median of 50. Group 1 has a box from 45 to 55. Group 2 has a box from 30 to 70. Which statement is true?
= The middle half of Group 2 is more spread out.
- Group 2 has more values than Group 1.
- Group 1 has a smaller median.
- Group 2 must have outliers.
! IQR 40 compared with 10
?? Which feature can you see in a dotplot but not in a boxplot?
= a gap in the middle of the data
- the median
- an outlier
- the largest value
! A boxplot hides gaps and peaks inside the box.
?? In a boxplot, the part from $Q_3$ to the maximum is much longer than the part from the minimum to $Q_1$. What does this mean?
= The largest fourth of the values is more spread out than the smallest fourth.
- There are more values above $Q_3$ than below $Q_1$.
- The distribution is skewed left.
- The median is larger than the mean.
! Each part holds about 25\% of the values. Long means spread out.
?? Times for Route 1: mean 30 minutes, SD 2. Times for Route 2: mean 27 minutes, SD 9. A driver must arrive in less than 36 minutes. Which choice has the best reason?
= Route 1, because 36 is 3 standard deviations above its mean
- Route 2, because its mean is smaller
- Route 1, because its mean is larger
- Route 2, because its standard deviation is larger
! For Route 2, 36 is only 1 standard deviation above the mean.
?? Two groups have these five-number summaries. Group K: 5, 9, 12, 15, 21. Group L: 5, 7, 8, 14, 21. Which value is the same for both groups?
= the range
- the IQR
- the median
- the third quartile
! $21-5=16$ for both. IQR: 6 and 7
?? A group of 200 has a boxplot with $Q_1=12$ and median 15. About how many values are between 12 and 15?
= 50
- 3
- 25
- 100
! Each part holds about 25\% of 200.
?? The mean is 18 and the median is 25. Which boxplot fits best?
= one with a long left whisker
- one with a long right whisker
- one that is symmetric
- one with a star far to the right
! The mean is less than the median, so the shape is likely skewed left.
\pr{Two teams record the minutes of exercise of each player last week.

\smallskip{\centering<<tab(['Red','Blue'],['Min','$Q_1$','Med','$Q_3$','Max'],[['40','90','120','150','200'],['60','100','110','125','260']],total=False,corner='Team')>>\par}\smallskip (a)~Test each maximum with the $1.5\times$IQR rule. (b)~Compare the two teams.}{(a) Red: $150+1.5(60)=<<150+90>>$; 200 is not an outlier. Blue: $125+1.5(25)=<<125+37.5|1>>$; 260 is an outlier. (b) The median for Red (120 minutes) is higher than for Blue (110 minutes). Red is more variable in the middle half: IQR 60 compared with 25 minutes. Blue has an outlier at 260 minutes; Red's maximum of 200 is not an outlier.}
\end{practice}
