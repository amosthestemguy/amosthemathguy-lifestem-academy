\input{exams/statistics/stat}
\topic{1.4}{Describing a Distribution}

\begin{definitions}
\defn{Shape}{\textbf{Symmetric}: the left half is about the mirror image of the right half. \textbf{Skewed}: one side has a longer tail.}{}
\defn{Peaks}{\textbf{Unimodal}: one main peak. \textbf{Bimodal}: two clear peaks. \textbf{Uniform}: all bars about the same height.}{}
\defn{Outlier}{A value that is unusually small or unusually large compared with the rest.}{}
\defn{Gap}{An interval inside the data with no values.}{}
\defn{Cluster}{A group of values close together, often with a gap on each side.}{}
\end{definitions}

\key{Describe four things, always in context: \textbf{S}hape, \textbf{C}enter, \textbf{V}ariability (spread), and \textbf{U}nusual features. The skew is on the side of the \textbf{long tail}, not the side of the tall bars.}

\skill{Name the shape}
\extfig{Name the shape of the ages of people at a playground.}{
The tall bars are on the left. & Most ages are small.\\
The long tail points to the right. & A few people are much older.\\
The shape is \textbf{skewed right}. & Name the side of the tail.}{<<hist(0,10,[14,9,5,3,2,1],15,5,'Age (years)','People',h=2.1)>>}
\extfig{Name the shape of the scores on a quiz that most students knew well.}{
The tall bars are on the right. & Most scores are high.\\
The long tail points to the left. & A few scores are low.\\
The shape is \textbf{skewed left}. & Tail on the left}{<<hist(0,2,[1,2,4,9,14],15,5,'Score','Students',h=2.1)>>}
\extfig{Name the shape of the weights of loaves of bread.}{
One peak in the middle & Unimodal\\
The two sides are about the same. & \textbf{Approximately symmetric}}{<<hist(480,10,[2,6,11,12,6,2],15,5,'Weight (grams)','Loaves',h=2.1)>>}
\extfig{Name the shape of the heights of plants from two kinds of seed.}{
Two clear peaks & \textbf{Bimodal}\\
Two groups may be mixed: the two kinds of seed. & Two peaks are a clue to look for two groups.}{<<hist(10,5,[3,10,6,2,5,11,4],15,5,'Height (cm)','Plants',h=2.1)>>}
\extfig{Name the shape of the last digit of 100 phone numbers.}{
All bars have about the same height. & No clear peak\\
The shape is \textbf{approximately uniform}. & Each digit comes up about equally often.}{<<hist(0,1,[10,9,11,10,10,9,11,10,11,9],15,5,'Last digit','Numbers',h=2.1)>>}

\skill{Gaps, clusters, and outliers}
@@
g=[2,3,3,4,4,4,5,5,6,14]
@@
\extfig{Ten workers say how many days of leave they took. Describe the unusual features.}{
Cluster from 2 to 6 days & Nine workers\\
Gap from 6 to 14 days & No values between them\\
Possible outlier: 14 days & One worker is far from the rest.}{<<dot(g,0,16,2,'Days of leave')>>}
\ext{What should you do when you find an outlier?}{
First check for a mistake in the record. & 14 could be 4 typed wrong.\\
If it is correct, keep it and mention it. & It is part of the data. Do not remove it to make the graph look better.}

\skill{The full description}
@@
v=[1,2,2,3,3,3,4,4,5,5,6,7,9,15]
@@
\extfig{Describe the distribution of the time 14 callers waited on the phone.}{
\textbf{Shape}: skewed right & Long tail to the right\\
\textbf{Center}: the median is 4 minutes. & Middle of the 14 values: 4 and 4\\
\textbf{Variability}: from 1 to 15 minutes, a range of 14 minutes & Give the unit.\\
\textbf{Unusual}: a gap from 9 to 15, and a possible outlier at 15 minutes & }{<<dot(v,0,16,2,'Waiting time (minutes)')>>}
\ext{Write the description of Example 8 as you would on an exam.}{
The distribution of waiting times for the 14 callers is skewed right, with a median of 4 minutes. The times vary from 1 to 15 minutes. The time of 15 minutes is a possible outlier, with a gap below it. & All four parts are there. ``Waiting times'' and ``minutes'' give the context.}
\ext{A student writes: ``It is skewed right, the center is 4, and there is an outlier.'' What is missing?}{
The context & What was measured? For whom? In what unit?\\
The variability & Range, IQR, or standard deviation}

\skill{Use the graph to support a claim}
\extfig{A manager says, ``A typical repair takes less than 3 hours.'' Do the 40 repairs in the histogram support this?}{
Repairs under 3 hours: $6+13+11=30$ & First three bars\\
$\frac{30}{40}=<<30/40|0%>>$ of the repairs took less than 3 hours. & Most of them\\
Yes. The center is below 3 hours, although a few repairs took more than 5 hours. & Use numbers from the graph.}{<<hist(0,1,[6,13,11,5,3,2],15,5,'Repair time (hours)','Repairs',h=2.1)>>}

\world{Rainfall, Kenya}{cloud-with-rain}{In one place, daily rain on 60 days has this pattern: 38 days with less than 5 mm, 12 days from 5 to less than 10, 6 days from 10 to less than 15, 3 days from 15 to less than 20, and 1 day from 45 to less than 50. Describe the shape and any unusual feature.}{The counts fall from left to right with a long right tail: skewed right. There is a gap from 20 to 45 mm. The day with 45 mm or more is a possible outlier.}
\storynote{In 1858 Florence Nightingale used graphs to show that most deaths of British soldiers in the Crimean War came from disease, not from wounds. The clear pictures helped win support for cleaner hospitals.}{Hospitals still draw the distribution of waiting times. A long right tail warns that a few patients wait far too long.}

\begin{practice}
>> The long tail of a histogram points to the left. Name the shape. || skewed left
>> A histogram has its tall bars on the left and a long tail on the right. Name the shape. || skewed right
>> What does ``bimodal'' mean? || The distribution has two clear peaks.
>> House prices: most are near \$300,000 and a few are above \$2 million. What shape do you expect? || skewed right
>> Age at retirement: most people are near 65 and a few stop much earlier. What shape do you expect? || skewed left
>> A histogram of adult heights has peaks near 64 and 70 inches. Give a likely reason. || Two groups are mixed, such as women and men.
\pr{Describe the shape, center, variability, and unusual features.

\smallskip\centering<<dot([10,11,11,12,12,12,12,13,13,14,20],9,21,2,'Length of a nail (mm)')>>}{One peak, about symmetric apart from the high value; median 12 mm; values from 10 to 20 mm; a gap from 14 to 20 and a possible outlier at 20 mm}
>> Values: $3, 4, 4, 5, 5, 6, 21, 22, 23$. Name the clusters and the gap. || clusters 3 to 6 and 21 to 23; gap from 6 to 21
>> A student finds a value of 610 cm in a list of heights of adults. What should the student do first? || Check the record. It is likely a typing mistake.
>> Name the four things to describe in a distribution. || shape, center, variability, unusual features (in context)
>> Data: 5, 5, 6, 6, 6, 7, 7, 7, 8, 8, 20. Name the possible outlier and the gap. || 20; the gap is from 8 to 20
>> A histogram has one tall peak in the middle, and the two sides look alike. Use two shape words for it. || unimodal, approximately symmetric
?? Which distribution is most likely to be approximately uniform?
= the day of the month on which 3,000 people were born, from 1 to 28
- the yearly pay of 3,000 workers
- the height of 3,000 adult men
- the number of children in 3,000 homes
! Births are spread about equally over the days.
?? A quiz has 10 points. Most students score 9 or 10, a few score 7 or 8, and very few score below 5. What is the shape?
= skewed left
- skewed right
- symmetric
- uniform
! The tail is toward the low scores.
?? The histogram shows the number of emails that 50 workers get in a day. Which description is best? \par\smallskip{\centering<<hist(0,20,[22,15,7,4,2],25,5,'Emails','Workers',w=4.6,h=2)>>\par}
= skewed right, with most workers getting fewer than 40 emails
- skewed left, with most workers getting fewer than 40 emails
- symmetric, with a center near 60 emails
- skewed right, with most workers getting more than 60 emails
! $22+15=37$ of the 50 workers get fewer than 40.
?? Which statement about an outlier is correct?
= It should be checked, and kept if it is a true value.
- It must be removed before any graph is drawn.
- It is always a mistake.
- It can only be a large value.
! Outliers can be true values and can be small or large.
?? A set of data has a gap between 30 and 50. What does this mean?
= No values were observed between 30 and 50.
- The values 30 and 50 are outliers.
- The median is 40.
- The variable cannot be between 30 and 50.
! A gap describes the data, not what is possible.
?? Which sentence gives a description \emph{in context}?
= The commute times are centered at about 25 minutes.
- The center is 25.
- The data are centered in the middle.
- The mean is about average.
! It names the variable and the unit.
?? A histogram is approximately symmetric with one peak at 50. Which is the best estimate of the center?
= 50
- the height of the tallest bar
- the largest value minus the smallest
- the number of bars divided by 2
! For a symmetric shape the center is in the middle.
?? A graph of the times of 200 runners has two peaks, at 30 minutes and at 55 minutes. Which reason is most likely?
= Two different groups, runners and walkers, were in the race.
- The clock stopped between 30 and 55 minutes.
- The bins were too wide.
- The times are skewed right.
! Two peaks often mean two groups.
>> Most people in a race finish in 25 to 35 minutes, and a few need more than 60. Name the shape. || skewed right
>> The values are 12, 13, 13, 14, 15, 15, 16. Is there a gap or an outlier? || no
>> Every digit from 0 to 9 has about the same frequency. Name the shape. || approximately uniform
\pr{The dotplot shows the number of books that 15 students read in a year. (a)~Describe the distribution in full sentences. (b)~A teacher claims that at least half of the students read 5 or more books. Is this true for these students?

\smallskip\centering<<dot([1,2,2,3,3,3,4,4,5,5,6,8,9,12,18],0,20,4,'Books')>>}{(a) The number of books is skewed right with a median of 4 books. It varies from 1 to 18 books. The value 18 is a possible outlier. (b) No. Seven of the 15 students, $<<7/15|2>>$, read 5 or more.}
\end{practice}
