\input{exams/statistics/stat}
\topic{}{Exam Practice}

\textbf{Multiple choice.} Choose the best answer. Aim for 45 minutes.
\begin{practice}
??1.1 A bakery has 18 shops. To learn how long customers wait, a worker records the waiting time of 120 customers chosen at random from all the shops. What is the population?
= all customers of the bakery's shops
- the 120 customers
- the 18 shops
- all people who buy bread
! The study is about all customers of these shops.
??1.1 A researcher weighs every one of the 64 turtles in a small lake. The mean weight is 4.1 kg. What is 4.1 kg for the turtles in this lake?
= a parameter
- a statistic
- a variable
- an observational unit
! All the turtles were weighed.
??1.1 Which list has only quantitative variables?
= height, number of steps, temperature
- height, eye color, temperature
- postal code, height, age
- phone number, number of steps, weight
! Codes and phone numbers are labels.
??1.1 Two random samples of 80 students from the same school give means of 6.8 and 7.3 hours of sleep. What is the best explanation?
= Statistics vary from sample to sample.
- One of the samples is biased.
- The parameter changed between the samples.
- A sample of 80 is always too small.
! Different students are in each sample.
@@
A=[42,28,20,10]
@@
??1.2 In a sample of 350 cars, the relative frequencies are white 0.42, black 0.28, red 0.20, and other 0.10. How many cars are black or red?
= <<350*.48>>
- <<350*.28>>
- 48
- <<350*.7>>
! $0.48\times 350$
??1.2 Which slice angle in a pie chart stands for 35\% of the data?
= $<<.35*360>>^\circ$
- $35^\circ$
- $<<.35*180>>^\circ$
- $<<.65*360>>^\circ$
! $0.35\times 360^\circ$
??1.2 Office A has 40 workers and 18 walk to work. Office B has 160 workers and 56 walk to work. Which statement is true?
= The proportion who walk is higher at Office A.
- The proportion who walk is higher at Office B.
- The number who walk is higher at Office A.
- The two proportions are the same.
! $<<18/40|2>>$ and $<<56/160|2>>$
??1.2 A bar chart has a vertical axis that starts at 90. The bars show 92 and 98. Why may the chart mislead?
= The second bar looks 4 times as tall, but 98 is only about 7\% more than 92.
- A bar chart cannot show two bars.
- The bars should touch.
- The chart should be a histogram.
! Heights above 90 are 2 and 8. $98\div 92\approx <<98/92|2>>$
??1.3 Which data set is best shown with a histogram?
= the weights of 2,000 packages
- the colors of 2,000 packages
- the cities where 2,000 packages are sent
- the names of the companies that sent 2,000 packages
! Many values of a quantitative variable
??1.3 In a stem-and-leaf plot, the key is $12\,|\,4=124$. Which row shows 108 and 102?
= $10\,|\,2\,8$
- $1\,|\,08\,02$
- $10\,|\,8\,2$
- $100\,|\,2\,8$
! The leaves are in order.
@@
H=[4,9,12,8,5,2];N=sum(H)
@@
??1.3 The histogram shows the ages of the cars in a parking lot. What proportion of the cars are less than 4 years old? \par\smallskip{\centering<<hist(0,2,H,15,5,'Age (years)','Cars',w=4.6,h=2)>>\par}
= <<13/N|3>>
- <<9/N|3>>
- <<25/N|3>>
- <<13/100|2>>
! $\frac{4+9}{40}$
??1.3 For the histogram in question 11, which statement must be true?
= The oldest car is less than 12 years old.
- The oldest car is exactly 12 years old.
- Two cars have the same age.
- The youngest car is 0 years old.
! The last bin is from 10 to less than 12. Exact values are hidden.
??1.4 A distribution of the prices of paintings has a long tail toward high prices. What is its shape?
= skewed right
- skewed left
- uniform
- symmetric
! The tail is on the right.
??1.4 The wait for an elevator is equally likely to be any time from 0 to 60 seconds. What shape will a histogram of 5,000 waits have?
= approximately uniform
- skewed right
- skewed left
- bimodal
! All bars have about the same height.
??1.4 A histogram of the lengths of fish has peaks at 12 cm and 30 cm. What should the researcher think of first?
= There may be two groups, such as young fish and adult fish.
- The mean must be 21 cm.
- The fish were measured wrong.
- The fish of 30 cm are outliers.
! Bimodal shapes often come from two groups.
??1.4 Which description of the distribution is the most complete?
= The delivery times are skewed right with a median of 3 days, vary from 1 to 14 days, and have a possible outlier at 14 days.
- The delivery times are skewed right with a possible outlier.
- The median delivery time is 3 days and the shape is skewed.
- The data go from 1 to 14 with a center of 3.
! Shape, center, variability, and unusual features, in context
??1.4 The dotplot shows the number of errors on 12 pages. Which statement is true? \par\smallskip{\centering<<dot([0,0,1,1,1,1,2,2,3,3,4,9],0,10,1,'Errors')>>\par}
= There is a gap from 4 to 9 and a possible outlier at 9.
- The distribution is skewed left.
- The distribution is uniform.
- Most pages have 3 or more errors.
! Only 4 of the 12 pages have 3 or more errors.
??1.3 The bin width of a histogram is changed from 1 to 10 for data from 0 to 30. What is the most likely result?
= Details such as gaps and small peaks may disappear.
- The number of values gets smaller.
- The mean of the data changes.
- The variable becomes categorical.
! Wide bins hide detail.
??1.1 A researcher records the breed, the weight, and the number of puppies of each of 50 dogs. What is one observational unit?
= one dog
- one puppy
- one breed
- one kilogram
! The data are recorded for each dog.
??1.2 A survey allows each person to choose more than one favorite food. The percents add to 160\%. Which display is wrong for these data?
= a pie chart
- a bar chart
- a frequency table
- a list of percents
! The slices of a pie chart must add to 100\%.
\end{practice}

\textbf{Written questions.} Show your work and write in full sentences.
\begin{practice}[1]
@@
T=[12,15,16,18,18,20,21,21,22,24,25,27,30,34,52];b=bins(T,10,10,5)
@@
\pr{A bus company records how many minutes late 15 buses were in one week: <<lst(T)>>.
(a)~Name the observational unit, the variable, and the type of the variable. (2 points)
(b)~Make a histogram with bins of width 10 that start at 10. (3 points)
(c)~Describe the distribution. (4 points)
(d)~The company says that most of its buses were less than 30 minutes late. Do these data support the claim? (1 point)}{(a) one bus; the number of minutes late; quantitative (continuous). (b) heights <<', '.join(map(str,b))>> for 10 to $<20$, 20 to $<30$, 30 to $<40$, 40 to $<50$, 50 to $<60$; both axes labeled. (c) The number of minutes late is skewed right, with a median of <<med(T)>> minutes. The values vary from 12 to 52 minutes, a range of <<max(T)-min(T)>> minutes. There is a gap from 34 to 52, and 52 minutes is a possible outlier. (d) Yes: $\frac{12}{15}=<<12/15|0%>>$ were less than 30 minutes late. \textbf{Scoring:} (a) 1 unit and variable, 1 type; (b) 1 correct heights, 1 touching bars and equal bins, 1 labels; (c) 1 shape, 1 center, 1 variability, 1 unusual feature, with context needed for the center or the variability; (d) 1 yes with a number.}
@@
a=[60,90,30,20];b2=[45,81,99,75]
@@
\pr{Two hotels ask their guests for the main reason for the trip.

\smallskip{\centering<<tab(['Work','Vacation','Family','Other'],['Hotel P','Hotel Q'],[[x,y] for x,y in zip(a,b2)])>>\par}\smallskip
(a)~Make a relative frequency table for each hotel. (3 points)
(b)~Why should relative frequencies be used, and not counts, to compare the hotels? (2 points)
(c)~Name a graph that is good for this comparison, and tell what each axis shows. (2 points)
(d)~Write two sentences that compare the reasons for the trips at the two hotels. (3 points)}{(a) P: <<', '.join(show(x/sum(a),'2') for x in a)>>. Q: <<', '.join(show(x/sum(b2),'2') for x in b2)>>. (b) The hotels have different numbers of guests, 200 and 300. Proportions remove the effect of the size. (c) side-by-side bar chart: reasons on the horizontal axis, relative frequency on the vertical axis, one bar for each hotel. (d) for example: The proportion of guests on vacation is higher at Hotel P (0.45) than at Hotel Q (0.27). The proportion on family trips is lower at Hotel P (0.15) than at Hotel Q (0.33). \textbf{Scoring:} (a) 1 correct totals, 1 for each correct column; (b) 1 different sizes, 1 proportions allow a fair comparison; (c) 1 graph, 1 axes; (d) 1 for each correct comparison with numbers, 1 context.}
\end{practice}
