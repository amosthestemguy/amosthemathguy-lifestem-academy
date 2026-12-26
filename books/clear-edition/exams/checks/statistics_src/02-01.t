\input{exams/statistics/stat}
\topic{2.1}{Mean, Median, and Percentiles}

\begin{definitions}
\defn{Mean}{The sum of the values divided by the number of values. The mean of a sample is $\xb$. The mean of a population is $\mu$.}{}
\defn{Median}{The middle value when the data are in order.}{}
\defn{Resistant}{A measure is resistant when an outlier does not change it much.}{}
\defn{Percentile}{The $p$th percentile is the value that has $p\%$ of the data less than or equal to it.}{}
\end{definitions}

\key{$\xb=\dfrac{\sum x_i}{n}$. \quad The mean uses every value, so an outlier pulls it. The median uses only the middle, so it is \textbf{resistant}.}

\skill{Mean and median}
@@
a=[4,7,8,10,16];b=[12,15,15,18,20,28]
@@
\ex{Find the mean and the median: 10, 4, 16, 7, 8.}{
\xb=\fr{10+4+16+7+8}{5}=\fr{45}{5}=<<mean(a)>> & Add all the values. Divide by how many there are.\\
4,\;7,\;\mathbf{8},\;10,\;16 & Put the values in order.\\
\text{median}=<<med(a)>> & 5 values: the 3rd is in the middle.}
\ex{Find the mean and the median: 12, 15, 15, 18, 20, 28.}{
\xb=\fr{108}{6}=<<mean(b)>> & The sum is 108.\\
12,\;15,\;\mathbf{15},\;\mathbf{18},\;20,\;28 & 6 values: two are in the middle.\\
\text{median}=\fr{15+18}{2}=<<med(b)|1>> & Take the mean of the two middle values.}
\ex{A data set has 41 values in order. Which one is the median?}{
\fr{41+1}{2}=<<42/2>> & The position is $\frac{n+1}{2}$.\\
\text{the 21st value} & 20 values below and 20 above}
\ex{The mean of 8 values is 14. A ninth value, 32, is added. Find the new mean.}{
8\times 14=<<8*14>> & Sum = number of values $\times$ mean\\
<<8*14>>+32=<<8*14+32>> & Add the new value.\\
\fr{144}{9}=<<144/9>> & Divide by 9.}
@@
fv=[0,1,2,3,4];fc=[3,8,10,6,3]
@@
\exfig{The table shows how many phones are in 30 homes. Find the mean and the median.}{
0+8+20+18+12=<<sum(x*y for x,y in zip(fv,fc))>> & Value times count: $0(3)$, $1(8)$, $2(10)$, $3(6)$, $4(3)$\\
\xb=\fr{58}{30}\approx <<58/30|2>> & Divide by 30 homes, not by 5.\\
\text{median}=2 & The 15th and 16th values are both 2.}{<<tab(list(map(str,fv)),['Homes'],[[c] for c in fc],corner='Phones',total=False)>>}

\skill{Outliers pull the mean}
@@
p=[38,40,41,43,48];q=[38,40,41,43,148]
@@
\ex{Five workers earn 38, 40, 41, 43, and 48 thousand dollars. The last pay changes to 148 thousand. What happens to the mean and the median?}{
\text{before: }\xb=<<mean(p)>>,\;\text{median}=<<med(p)>> & \\
\text{after: }\xb=<<mean(q)>>,\;\text{median}=<<med(q)>> & The sum grew by 100, so the mean grew by $\frac{100}{5}=20$.\\
\text{the median did not change} & The middle worker still earns 41. The median is resistant.}
\extfig{In which direction does the tail pull the mean?}{
Skewed right: mean $>$ median & The large values pull the mean up.\\
Skewed left: mean $<$ median & The small values pull it down.\\
Symmetric: mean $\approx$ median & The mean moves toward the tail.}{\begin{tikzpicture}\draw[navy,thick] plot[smooth] coordinates{(0,.05)(.4,.6)(.9,1.6)(1.4,1.75)(2,1.25)(2.8,.65)(3.8,.25)(5,.05)};\draw[side](-.1,0)--(5.2,0);\draw[orange,thick](1.65,0)--(1.65,1.62);\draw[navy,dashed](2.1,0)--(2.1,1.15);\node[font=\scriptsize,orange,anchor=north] at (1.4,0){median};\node[font=\scriptsize,anchor=north] at (2.4,0){mean};\end{tikzpicture}}
\ext{The mean price of a home in a town is \$412,000. The median is \$298,000. Describe the shape. Which number is better for a ``typical'' price?}{
The mean is larger than the median, so the prices are likely \textbf{skewed right}. & A few very expensive homes pull the mean up.\\
The median, \$298,000, is better. & It is resistant to the few expensive homes.}

\skill{Percentiles}
@@
r=[41,44,47,50,52,55,58,60,63,66,68,70,73,75,78,81,84,88,91,96]
@@
\ex{Twenty test scores in order: <<lst(r)>>. Find the percentile of a score of 75.}{
\text{values}\le 75:\;14 & Count the scores less than or equal to 75.\\
\fr{14}{20}=<<14/20|0%>> & Divide by the number of scores.\\
\text{75 is at the 70th percentile.} & 70\% of the scores are 75 or less.}
\ex{Use the same scores. Which score is at the 25th percentile?}{
0.25\times 20=5 & Five scores must be less than or equal to it.\\
\text{the 5th score, }52 & }
\ext{A baby's weight is at the 30th percentile for babies of the same age. Interpret this.}{
30\% of babies of this age weigh the same as this baby or less. & It is a position, not a percent of a weight.\\
70\% weigh more. & $100\%-30\%$}
\exfig{The graph shows the percent of 200 trips that took each time or less. Find the median time and the 90th percentile.}{
50\%\;\longrightarrow\;\text{about }20\text{ minutes} & Start at 50\%. Go across, then down.\\
90\%\;\longrightarrow\;\text{about }40\text{ minutes} & 90\% of trips took 40 minutes or less.}{<<scat([0,10,20,30,40,50],[0,20,50,75,90,100],(0,50,10),(0,100,25),'Time (minutes)','Percent of trips',w=4.6,h=2.6)[:-17]>>\draw[navy,thick](0,0)--(.92,.52)--(1.84,1.3)--(2.76,1.95)--(3.68,2.34)--(4.6,2.6);\draw[orange,dashed](0,1.3)--(1.84,1.3)--(1.84,0);\end{tikzpicture}}

\calc{\ky{STAT}, \ky{1:Edit}: type the data in \ky{L1}. Then \ky{STAT}, \ky{CALC}, \ky{1:1-Var Stats}. If there are counts, type them in \ky{L2} and set \ky{FreqList: L2}. Read $\xb$ and, lower down, \ky{Med}.}
\world{Marathon, Germany}{person-running}{A race website says a runner's time of 3 h 30 min is at the 28th percentile of all finishing times. Did the runner do well? Explain.}{Yes. Only 28\% of the times are 3 h 30 min or less, so about 72\% of the runners took longer. For times, a low percentile is good.}
\storynote{In the 1880s Francis Galton of England used percentiles to show where one person stands in a large group. The word ``median'' was also used in his work.}{Doctors use growth charts with percentile curves to follow the height and weight of children.}

\begin{practice}
>> Find the mean and the median: 6, 9, 11, 14, 15. || mean <<mean([6,9,11,14,15])>>, median 11
>> Find the mean and the median: 21, 5, 13, 9, 17, 25. || mean <<mean([21,5,13,9,17,25])>>, median <<med([21,5,13,9,17,25])>>
>> A data set has 60 values in order. Which positions are used to find the median? || the 30th and 31st
>> The mean of 5 numbers is 12. Four of them are 8, 10, 13, and 15. Find the fifth. || $60-46=<<60-46>>$
>> The mean of 10 values is 7. A value of 18 is added. Find the new mean. || $\frac{88}{11}=<<88/11>>$
>> A data set is strongly skewed left. Which is larger, the mean or the median? || the median
>> Mean = 52, median = 52. What shape is likely? || approximately symmetric
>> In a list of 50 values, 38 are less than or equal to 91. What percentile is 91? || the <<38/50*100>>th
>> A data set of 40 values is in order. Which value is at the 75th percentile? || the 30th value
>> A river's flow today is at the 95th percentile of all days on record. Interpret this. || On 95\% of the days on record, the flow was the same as today's or less.
>> Values 2, 3, 5, 6, 9 change to 2, 3, 5, 6, 59. How much does the mean change? How much does the median change? || mean up by $\frac{50}{5}=10$; median does not change
>> Goals in 20 games: 0 goals 5 times, 1 goal 7 times, 2 goals 4 times, 3 goals 4 times. Find the mean and the median. || mean $\frac{27}{20}=<<27/20|2>>$, median 1
?? Which pair of measures does an outlier change the least?
= median and IQR
- mean and range
- mean and standard deviation
- median and range
! Both are resistant.
?? The mean pay at a company is \$71,000 and the median is \$54,000. Which is the best explanation?
= A few workers earn much more than the others.
- A few workers earn much less than the others.
- Half of the workers earn more than \$71,000.
- The data were not put in order.
! The large values pull the mean up.
?? Data: 3, 8, 8, 11, 14, 22. What is the median?
= <<9.5|1>>
- 8
- 11
- 19
! $\frac{8+11}{2}$. The mean is 11, and the range is 19.
?? In a class of 25 students, the mean height is 160 cm. A new student of 186 cm joins. What is the new mean?
= 161 cm
- <<(160+186)/2>> cm
- 160 cm
- <<160+186/25|2>> cm
! $\frac{25(160)+186}{26}=<<(25*160+186)/26>>$
?? A score of 640 is at the 82nd percentile. Which statement is correct?
= 82\% of the scores are 640 or less.
- The student got 82\% of the questions right.
- 82\% of the scores are more than 640.
- 640 is 82\% of the highest score.
! A percentile is a position in the group.
?? The largest value in a list of 15 values is 90. By mistake it is typed as 900. Which measure does not change?
= the median
- the mean
- the range
- the sum
! The middle value stays the same.
?? Group A has 10 people with a mean of 6 hours. Group B has 30 people with a mean of 10 hours. What is the mean of all 40 people?
= <<(60+300)/40>> hours
- 8 hours
- 10 hours
- <<(6*30+10*10)/40>> hours
! $\frac{10(6)+30(10)}{40}$. The larger group counts more.
?? Which data set has a mean that is smaller than its median?
= 1, 9, 10, 10, 11
- 9, 10, 10, 11, 20
- 8, 9, 10, 11, 12
- 5, 5, 6, 7, 30
! Mean <<mean([1,9,10,10,11])|1>>, median 10
>> The amounts, in dollars, of 9 repair bills are 85, 90, 95, 100, 110, 120, 130, 140, and 750. (a) Find the mean and the median. (b) Which one better describes a typical bill? Give the reason. || (a) mean <<mean([85,90,95,100,110,120,130,140,750])>> dollars, median 110 dollars. (b) The median. The bill of 750 dollars pulls the mean above 8 of the 9 bills.
\end{practice}
