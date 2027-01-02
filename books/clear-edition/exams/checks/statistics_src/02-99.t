\input{exams/statistics/stat}
\topic{}{Exam Practice}

\textbf{Multiple choice.} Choose the best answer. Aim for 45 minutes.
\begin{practice}
@@
d=[3,5,6,8,9,11,14];e=[14,17,18,20,23,25,28,31]
@@
??2.1 A list of 7 values has a sum of 56. An eighth value of 24 is added. What is the new mean?
= <<80/8>>
- 8
- 16
- <<80/7|1>>
! $\frac{56+24}{8}$
??2.1 The mean of a data set is 34, and the median is 41. Which shape is most likely?
= skewed left
- skewed right
- symmetric
- uniform
! Small values pull the mean below the median.
??2.1 A value is at the 64th percentile of 250 values. About how many values are less than or equal to it?
= <<.64*250>>
- 64
- 90
- 186
! $0.64\times 250$
??2.2 Data: <<lst(e)>>. What is the interquartile range?
= <<five(e)[3]-five(e)[1]|1z>>
- <<max(e)-min(e)>>
- <<five(e)[2]|1>>
- <<five(e)[3]|1z>>
! $Q_1=<<five(e)[1]|1>>$ and $Q_3=<<five(e)[3]|1>>$
??2.2 For a data set, $Q_1=22$ and $Q_3=38$. Which value is an outlier by the $1.5\times$IQR rule?
= 63
- 61
- 0
- 5
! The fences are $22-24=-2$ and $38+24=62$.
??2.2 The boxplot shows the weights of 80 packages. About how many packages weigh more than 12 kg? \par\smallskip{\centering<<box([('',(2,5,8,12,19),[])],0,20,4,'Weight (kg)',w=4.6)>>\par}
= 20
- 12
- 40
- 60
! 12 is $Q_3$. About 25\% of 80 are above it.
??2.3 Which change makes the standard deviation of a data set larger?
= The largest value is replaced by a much larger value.
- 10 is added to every value.
- 10 is subtracted from every value.
- The values are put in order.
! Only this change spreads out the values.
??2.3 A sample has 5 values and $\sum(x_i-\xb)^2=100$. What is the sample standard deviation?
= <<sqrt(25)>>
- <<sqrt(20)|2>>
- 25
- 20
! $\sqrt{\frac{100}{4}}$
??2.3 Lengths in meters have mean 1.7 and standard deviation 0.08. What are they in centimeters?
= mean 170, standard deviation 8
- mean 170, standard deviation 0.08
- mean 170, standard deviation 800
- mean 1.7, standard deviation 8
! Multiply both by 100.
??2.3 The daily fee for a tool is $F=12+5h$ dollars for $h$ hours. The hours have IQR 3 and median 4. What are the IQR and the median of the fees?
= IQR \$15, median \$32
- IQR \$27, median \$32
- IQR \$15, median \$20
- IQR \$27, median \$20
! IQR: $5(3)$. Median: $12+5(4)$
??2.1 A sample of home prices has two very high values. Which measures should be reported?
= median and IQR
- mean and standard deviation
- mean and IQR
- median and range
! The median and the IQR are resistant.
??2.4 Class 1 has median 78 and IQR 6. Class 2 has median 74 and IQR 15. Which comparison is correct?
= Class 1 typically scored higher, and its scores vary less in the middle half.
- Class 1 typically scored higher, and its scores vary more in the middle half.
- Class 2 typically scored higher, and its scores vary less in the middle half.
- Every student in Class 1 scored higher than every student in Class 2.
! $78>74$ and $6<15$
??2.4 Which pair of features can never be read from a boxplot?
= the mean and the number of peaks
- the median and the range
- $Q_1$ and $Q_3$
- the IQR and the outliers
! A boxplot shows five numbers and the outliers.
??2.4 A boxplot has min 20, $Q_1$ 48, median 60, $Q_3$ 66, and max 70. Which statement is most likely true?
= The mean is less than 60.
- The mean is greater than 60.
- The mean is equal to 60.
- The mean is equal to 45.
! The left side is much longer: skewed left.
??2.5 A value of 47 comes from a group with mean 62 and standard deviation 10. What is its $z$-score?
= $<<-15/10|1>>$
- 1.5
- $-15$
- <<47/62|2>>
! $\frac{47-62}{10}$
??2.5 On a test with mean 71 and standard deviation 8, a student's $z$-score is 1.75. What is the score?
= <<71+14>>
- <<71+1.75|2>>
- <<71-14>>
- 79
! $71+1.75(8)$
??2.5 Four students are in different classes. Who has the best position in the class?
= score 70, mean 58, SD 6
- score 90, mean 84, SD 6
- score 85, mean 70, SD 10
- score 78, mean 74, SD 2.5
! The $z$-scores are 2, 1, 1.5, and 1.6.
??2.3 The mean is 26 minutes and the standard deviation is 4 minutes. By the 2-standard-deviation rule, which time is an outlier?
= 17 minutes
- 19 minutes
- 33 minutes
- 34 minutes
! The limits are 18 and 34. The value 34 is not more than 2 standard deviations away.
??2.3 Which is the best interpretation of a standard deviation of 0.6 mm for the thickness of a sheet of glass?
= The thickness of a sheet typically differs from the mean thickness by about 0.6 mm.
- Every sheet is within 0.6 mm of the mean.
- The thickest sheet is 0.6 mm thicker than the thinnest.
- The mean thickness is 0.6 mm.
! It is a typical distance from the mean.
??2.1 All 30 values of a data set are different. The largest value is made 50 units larger. How does the mean change?
= It goes up by <<50/30|2>>.
- It goes up by 50.
- It does not change.
- It goes up by <<50/29|2>>.
! The sum goes up by 50, and $50\div 30\approx 1.67$.
\end{practice}

\textbf{Written questions.} Show your work and write in full sentences.
\begin{practice}[1]
@@
A=[21,24,25,27,28,30,31,33,35];B=[18,19,20,22,23,24,26,29,45]
@@
\pr{A clinic tries two ways to check in patients. The times, in minutes, for 9 patients with each way are:

\smallskip Paper: <<lst(A)>> \qquad Tablet: <<lst(B)>>

(a)~Find the five-number summary for each way. (3 points)
(b)~Use the $1.5\times$IQR rule to check each group for outliers. Show your work. (3 points)
(c)~Compare the two distributions of check-in times. (3 points)
(d)~Which way would you suggest to the clinic? Give a reason from the data. (1 point)}{(a) Paper: <<lst(five(A))>>. Tablet: <<lst(five(B))>>. (b) Paper: IQR $<<five(A)[3]-five(A)[1]|1z>>$, fences <<fences(A)[0]|2z>> and <<fences(A)[1]|2z>>, no outliers. Tablet: IQR $<<five(B)[3]-five(B)[1]|1z>>$, fences <<fences(B)[0]|2z>> and <<fences(B)[1]|2z>>, so 45 is an outlier. (c) The median time with the tablet (23 minutes) is less than with paper (28 minutes). The IQRs are about the same (8 and 7.5 minutes). The tablet times are skewed right with an outlier at 45 minutes; the paper times are about symmetric with no outliers. (d) for example: the tablet, because the typical time is 5 minutes shorter. \textbf{Scoring:} (a) 1 method, 1 each summary; (b) 1 fences for paper, 1 fences for tablet, 1 names 45 as the only outlier; (c) 1 center, 1 variability, 1 shape or outlier, each with comparing words in context; (d) 1.}
\pr{The mean of the daily high temperatures in Town A in June is $24^\circ$C with standard deviation $3^\circ$C. In Town B the mean is $77^\circ$F with standard deviation $7.2^\circ$F. The formula is $F=1.8C+32$.
(a)~Change the mean and the standard deviation of Town A to degrees Fahrenheit. (3 points)
(b)~Which town has the more variable temperatures? Explain. (2 points)
(c)~One June day had a high of $88^\circ$F in both towns. In which town was this day more unusual? Show your work. (4 points)
(d)~Interpret one of your $z$-scores in context. (1 point)}{(a) mean $1.8(24)+32=<<1.8*24+32|1>>^\circ$F; standard deviation $1.8(3)=<<5.4|1>>^\circ$F. (b) Town B: $7.2>5.4$. (c) Town A: $z=\frac{88-75.2}{5.4}\approx <<(88-75.2)/5.4|2>>$. Town B: $z=\frac{88-77}{7.2}\approx <<11/7.2|2>>$. The day was more unusual in Town A, because its $z$-score is farther from 0. (d) for example: in Town A, $88^\circ$F is about 2.37 standard deviations above the mean June high. \textbf{Scoring:} (a) 1 mean, 1 multiplies the SD by 1.8, 1 does not add 32 to the SD; (b) 1 town, 1 compares in the same unit; (c) 1 each $z$-score, 1 town, 1 reason; (d) 1 direction and number of standard deviations in context.}
\end{practice}
