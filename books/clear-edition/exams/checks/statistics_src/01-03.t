\input{exams/statistics/stat}
\topic{1.3}{Dotplots, Stem-and-Leaf Plots, and Histograms}

\begin{definitions}
\defn{Distribution}{The values a variable takes and how often it takes each one.}{}
\defn{Dotplot}{A graph with one dot for each value above a number line.}{}
\defn{Stem-and-leaf plot}{A graph that splits each number into a stem (the first digits) and a leaf (the last digit).}{}
\defn{Histogram}{A graph of touching bars. Each bar stands on an interval, called a bin, and its height is the frequency or relative frequency in that bin.}{}
\end{definitions}

\key{All three graphs keep the number line in order. Dotplots and stem-and-leaf plots show every value. A histogram shows groups of values, so it is best for large data sets.}

\skill{Dotplots}
@@
d=[2,3,3,4,4,4,5,5,6,9]
@@
\exfig{Ten families report the number of trips they made to a park: 3, 5, 4, 2, 4, 9, 3, 6, 4, 5. Make a dotplot.}{
2, 3, 3, 4, 4, 4, 5, 5, 6, 9 & Put the data in order.\\
\text{number line from 2 to 9} & From the smallest value to the largest\\
\text{one dot for each family} & Stack equal values.\\
\text{10 dots} & Check: count the dots.}{<<dot(d,1,10,1,'Trips to the park')>>}
\ex{Use the dotplot. How many families made at least 5 trips? What proportion is that?}{
5, 5, 6, 9\;\longrightarrow\;4\text{ families} & ``At least 5'' means 5 or more.\\
\fr{4}{10}=<<4/10|1>> & Count over total}
\ex{Use the dotplot. How many families made fewer than 4 trips?}{
2, 3, 3\;\longrightarrow\;3\text{ families} & ``Fewer than 4'' does not include 4.}

\skill{Stem-and-leaf plots}
@@
s=[42,45,51,53,53,58,60,64,67,75]
@@
\exfig{Make a stem-and-leaf plot of the ages of ten nurses: $51, 42, 67, 53, 58, 45, 60, 53, 75, 64$.}{
\text{stems }4, 5, 6, 7 & The tens digits\\
51\;\longrightarrow\;5\,|\,1 & The leaf is the ones digit.\\
53, 53\;\longrightarrow\;5\,|\,3\;3 & Write equal values twice.\\
\text{leaves in order} & Smallest leaf next to the stem\\
\text{write a key} & A plot without a key has no meaning.}{<<stem(s,unit=' years')>>}
@@
L=[61,64,72,72,75,83];R=[58,66,69,74,81,87,90]
@@
\extfig{The back-to-back plot shows the pulse rates of two groups. Read the slowest and the fastest rate in each group.}{
Resting: slowest <<min(L)>>, fastest <<max(L)>> & Read the left leaves away from the stem: $6\,|\,1$ is 61.\\
After a walk: slowest <<min(R)>>, fastest <<max(R)>> & Read the right leaves as usual.}{{\footnotesize Resting \hspace{6pt}$|$\hspace{6pt} After a walk\par}\smallskip <<stem(R,key=False,left=L)>>\par{\footnotesize Key: 6\,$|$\,1 means 61 beats}}
\ex{A plot has the key $3\,|\,7=3.7$ cm. What does $12\,|\,4$ mean?}{
12\,|\,4=12.4\text{ cm} & The key says the leaf is a tenth.}

\skill{Histograms}
@@
w=[12,14,17,21,22,23,25,26,28,28,31,33,34,37,42,45,46,58,59,33];B=bins(w,10,10,5);assert sum(B)==20
@@
\exfig{Twenty people wait at a clinic. The waiting times, in minutes, are <<lst(sorted(w))>>. Make a histogram with bins of width 10.}{
10\text{ to }<20:\;<<B[0]>> & Count the values in each bin.\\
20\text{ to }<30:\;<<B[1]>> & A value of 20 goes in the bin that starts at 20.\\
30\text{ to }<40:\;<<B[2]>> & \\
40\text{ to }<50:\;<<B[3]>> & \\
50\text{ to }<60:\;<<B[4]>> & Check: $3+7+5+3+2=20$}{<<hist(10,10,B,8,2,'Waiting time (minutes)','People')>>}
\ex{Use the histogram. What proportion of the people waited less than 30 minutes?}{
\fr{3+7}{20}=<<10/20|2>> & Add the first two bars. Divide by the total.}
\ex{Can you find the longest waiting time from the histogram alone?}{
\text{No} & It shows only that 2 people waited from 50 to less than 60 minutes. It hides each value.}
@@
B2=bins(w,10,5,10)
@@
\exfig{The same data are drawn with bins of width 5. What changes?}{
\text{10 bins, not 5} & Narrow bins show more detail.\\
\text{lower, rougher bars} & Fewer values fall in each bin.\\
\text{an empty bin at }50\text{ to }55 & The wide bins hid this gap. The data did not change.}{<<hist(10,5,B2,5,1,'Waiting time (minutes)','People',every=2)>>}
@@
rf=[.10,.25,.35,.20,.10]
@@
\exfig{The histogram shows the lengths of 80 fish. How many fish are 30 cm or longer?}{
0.20+0.10=<<.2+.1|2>> & The last two bars\\
0.30\times 80=<<.3*80>>\text{ fish} & Relative frequency times the total}{<<hist(0,10,rf,.4,.1,'Length (cm)','Rel. frequency',w=4)>>}

\skill{Bar chart or histogram?}
\ext{A student graphs the number of patients with each blood type and leaves no gaps between the bars. What should change?}{
Blood type is categorical. & There is no number line under the bars.\\
Use a bar chart with gaps. & Histograms are for quantitative data. Their bars touch.}

\calc{\ky{STAT}, \ky{1:Edit}. Type the values in \ky{L1}. Press \ky{2nd}, \ky{Y=}, choose \ky{Plot1}, turn it \ky{On}, and choose the histogram picture. Press \ky{ZOOM}, \ky{9:ZoomStat}. In \ky{WINDOW}, \ky{Xscl} is the bin width.}
\world{Snowfall, Japan}{snow-capped-mountain}{A mountain town writes down its snow depth, in centimeters, on 12 days: 31, 45, 38, 52, 47, 33, 60, 41, 58, 39, 44, 49. Make a stem-and-leaf plot. On what proportion of the days was the depth 40 cm or more?}{$3\,|\,1\,3\,8\,9$; $4\,|\,1\,4\,5\,7\,9$; $5\,|\,2\,8$; $6\,|\,0$. Days with 40 cm or more: $5+2+1=8$, so $\frac{8}{12}\approx <<8/12|2>>$.}
\storynote{Karl Pearson used the word ``histogram'' in his lectures in the 1890s. John Tukey made the stem-and-leaf plot well known in his 1977 book \emph{Exploratory Data Analysis}.}{A phone camera can show a histogram of light and dark. A tall bar at one end warns that the photo is too bright or too dark.}

\begin{practice}
@@
p=[0,1,1,1,2,2,3,3,5,8,0,1]
@@
\pr{The dotplot shows the number of pets in 12 homes. (a)~How many homes have no pets? (b)~What proportion have more than 2 pets?

\smallskip\centering<<dot(p,0,8,1,'Pets')>>}{(a) 2. (b) $\frac{4}{12}\approx <<4/12|2>>$}
>> Make a stem-and-leaf plot: $23, 31, 28, 35, 31, 40, 26$. || $2\,|\,3\,6\,8$; $3\,|\,1\,1\,5$; $4\,|\,0$. Key: $2\,|\,3$ means 23.
>> A key says $5\,|\,2$ means 520. What does $7\,|\,8$ mean? || 780
>> Bins are 0 to $<5$, 5 to $<10$, 10 to $<15$. In which bin does 10 go? || 10 to $<15$
>> A histogram has bars of height 4, 9, 6, and 1. How many values are in the data set? || <<4+9+6+1>>
>> Relative frequency bars are 0.15, 0.40, 0.30, and one more. Find the height of the last bar. || <<1-.15-.4-.3|2>>
>> Name one thing a dotplot shows that a histogram hides. || the value of each observation
>> When is a histogram better than a dotplot? || when the data set is large, or the values are measured to many decimals
@@
h=[2,6,9,5,3]
@@
\pr{Use the histogram. (a)~How many days are shown? (b)~What proportion of the days had a high temperature of $80^\circ$ or more?

\smallskip\centering<<hist(50,10,h,10,2,'High temperature (degrees F)','Days',w=4.8,h=2.2)>>}{(a) <<sum(h)>>. (b) $\frac{8}{25}=<<8/25|2>>$}
>> The bins of a histogram change from width 20 to width 5. Do the data change? What can change? || The data do not change. The look of the shape can change. Narrow bins can show gaps.
>> Should the bars of a histogram touch? Give the reason. || Yes. The bins are next to each other on one number line.
>> A dotplot of 30 values has 4 dots above 7 and 2 dots above 8. The largest value is 8. What proportion of the values is at least 7? || $\frac{6}{30}=<<6/30|2>>$
?? Which variable can be shown with a histogram?
= the weight of each suitcase on a flight
- the color of each suitcase on a flight
- the airline of each suitcase
- the city where each suitcase is going
! Weight is quantitative.
?? Data: 14, 15, 21, 27, 27, 30, 38. In a histogram with bins 10 to $<20$, 20 to $<30$, 30 to $<40$, what are the heights?
= 2, 3, 2
- 2, 4, 1
- 3, 3, 1
- 2, 2, 3
! 30 goes in the bin that starts at 30. Count 27 twice.
?? In a stem-and-leaf plot with key $4\,|\,6=4.6$, which row holds 5.0 and 5.3?
= $5\,|\,0\,3$
- $5\,|\,3$
- $0\,|\,5\,5$
- $50\,|\,0\,3$
! Write the 0 as a leaf.
?? A histogram of 40 values has a bar of relative frequency 0.15. How many values are in that bin?
= <<.15*40>>
- 15
- 25
- 34
! $0.15\times 40$
?? A histogram shows 12 values from 60 to less than 70. Which statement must be true?
= Twelve values are at least 60 and less than 70.
- Twelve values are equal to 65.
- The mean of the data is 65.
- One of the values is 60.
! The histogram does not show the exact values.
?? Which graph lets you find the exact median of 25 values?
= a stem-and-leaf plot
- a histogram with 5 bins
- a pie chart of 5 intervals
- a bar chart of relative frequencies
! It keeps every value in order.
?? A dotplot has stacks of 1, 3, 5, 2, and 1 dots above the values 4, 5, 6, 7, and 8. What proportion of the values is greater than 6?
= <<3/12|2>>
- <<8/12|2>>
- 0.30
- 0.40
! There are 12 dots, and $2+1=3$ are above 7 and 8.
?? A student changes the bin width of a histogram and sees a gap that was not there before. What is the reason?
= The wider bins put values from both sides of the gap in one bar.
- The student typed the data wrong.
- The new histogram has fewer values.
- The variable changed from quantitative to categorical.
! Bin width changes the picture, not the data.
>> A histogram has bars of height 3, 8, 5, and 4. What proportion of the values are in the second bar? || 0.40
>> A dotplot has 2 dots at 4, 5 dots at 5, and 3 dots at 6. What proportion of the values are 6? || 0.30
>> In a stem-and-leaf plot with key $4\,|\,1$ means 41, what are the stem and the leaf of 78? || stem 7, leaf 8
\pr{A teacher records 15 test scores: 62, 88, 75, 91, 70, 84, 77, 68, 95, 73, 82, 79, 86, 71, 90. (a)~Make a stem-and-leaf plot. (b)~Give the heights of a histogram with bins of width 10 that start at 60. (c)~What proportion of the scores is at least 80?}{(a) $6\,|\,2\,8$; $7\,|\,0\,1\,3\,5\,7\,9$; $8\,|\,2\,4\,6\,8$; $9\,|\,0\,1\,5$. Key: $6\,|\,2$ means 62. (b) <<', '.join(map(str,bins([62,88,75,91,70,84,77,68,95,73,82,79,86,71,90],60,10,4)))>>. (c) $\frac{7}{15}\approx <<7/15|2>>$}
\end{practice}
