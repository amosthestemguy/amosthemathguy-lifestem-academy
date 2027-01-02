\input{exams/statistics/stat}\providecommand{\tq}{}\fronthead{Two Full Practice Tests}
Each test has the same parts, the same number of questions, and the same minutes as the exam. The shares of the units are close to those of the exam. Every question is our own. Sit in a quiet room and use a timer. You may use a graphing calculator and the formulas and tables in this book for the whole test. Answer every question: a wrong answer costs nothing.\par\vspace{6pt}
{\renewcommand{\arraystretch}{1.3}\begin{tabular}{@{}p{2.1in}>{\centering\arraybackslash}p{.9in}>{\centering\arraybackslash}p{.9in}>{\raggedright\arraybackslash}p{2.1in}@{}}\toprule
\textbf{Part}&\textbf{Questions}&\textbf{Minutes}&\textbf{Tools}\\\midrule
Multiple choice&42&90&graphing calculator, formulas, tables\\
Written questions&4&90&graphing calculator, formulas, tables\\\bottomrule\end{tabular}}\par\vspace{8pt}
Take Test 1 before you begin the book. Take Test 2 one week before the exam.
\fsub{Count your points}
Multiple choice: 1 point for each right answer, 42 in all. Written: 10 points for each question, 40 in all. Each part is 50\% of the exam. To see your percent: $50\times\frac{\text{right}}{42}+50\times\frac{\text{written points}}{40}$. This number only shows you where you are. It is not an AP score.
\backpart{Practice Test 1}
\fsub{Multiple Choice: 42 questions, 90 minutes}
Choose A, B, C, or D. Questions 13 to 15 go together, and so do questions 31 to 33.\par
\startexam{t1}
\begin{multicols}{2}\raggedcolumns
??1.1 A hotel records the number of nights, the type of room, the total cost, and the home country for each guest. Which variables are categorical?
= type of room and home country
- number of nights and total cost
- type of room only
- home country and number of nights
! They name groups.
@@
t1h=[1,3,6,9,7,4,2]
@@
??1.4 The histogram shows the times of 32 runners. What is the best description of the shape? \par\smallskip{\centering<<hist(20,5,t1h,10,2,'Time (min)','Runners',w=4.2,h=2.1)>>\par}
= about symmetric with one peak
- skewed right with one peak
- skewed left with one peak
- about symmetric with two peaks
! The two sides are about the same.
??2.1 Ten workers have a mean pay of \$18 an hour. One more worker, who is paid \$29 an hour, joins. What is the new mean?
= \$<<(180+29)/11|2>>
- \$23.50
- \$18.00
- \$20.90
! $\frac{180+29}{11}$
@@
@@
??2.2 The five numbers of a data set are 12, 16.5, 21.5, 25.5, 45. Which values are outliers by the rule $1.5\times\text{IQR}$?
= values above 39
- values above 25.5
- values above 34.5
- values above 43
! $\text{IQR}=9$; $25.5+13.5=39$
??2.3 Each temperature in a list is changed with $F=1.8C+32$. The standard deviation in °C is 5. What is it in °F?
= 9
- 41
- 5
- 37
! Multiply by 1.8. Adding 32 does not change it.
??2.4 Two boxplots have the same median. Box A is much longer than box B. What does this show?
= The middle half of the data in A varies more.
- A has more values than B.
- A has a larger mean than B.
- A has more outliers than B.
! The box shows the IQR.
??2.5 A test has mean 70 and standard deviation 8. Another test has mean 55 and standard deviation 5. A student has 82 on the first and 64 on the second. On which test was the student better, compared with the class?
= the second, because $z=1.8>1.5$
- the first, because $82>64$
- the first, because $12>9$
- They are equal, because both are above the mean.
! $\frac{12}{8}=1.5$, $\frac{9}{5}=1.8$
??3.3 A school has 40 classes. It chooses 5 classes at random and asks every student in those classes. Which method is this?
= cluster sample
- stratified random sample
- simple random sample
- systematic random sample
! All the students in a few random groups
??3.4 A radio host asks listeners to call and give their opinion on a new road. 82\% of the callers are against it. What is the main problem?
= People with strong opinions are more likely to call.
- The sample is too small.
- The question has only two answers.
- The listeners were assigned to groups.
! voluntary response bias
??3.5 In an experiment on plant food, all the plants get the same light and water. Why?
= to keep other variables from changing the result
- to make the sample random
- to make the experiment blind
- to make the groups the same size
! control
??3.6 60 volunteers are assigned at random to two sleep programs, and the difference is statistically significant. What can we conclude?
= The program caused the difference, for people like the volunteers.
- The program caused the difference, for all adults.
- There is an association, but nothing about cause.
- Nothing, because they were volunteers.
! random assignment, no random selection
??4.3 $P(A)=0.5$, $P(B)=0.4$, and $P(A\cap B)=0.2$. What is $P(A\cup B)$?
= 0.7
- 0.9
- 0.2
- 0.3
! $0.5+0.4-0.2$
@@
M1=[[45,30,25],[35,15,50]]
@@
??4.1 The table shows how 200 people travel to work. Use it for questions 13 to 15. One person is chosen at random. What is the probability that the person is from the city and takes the bus? \par\smallskip{\centering<<tab(['City','Suburb'],['Bus','Bike','Car'],M1)>>\par}
= 0.225
- 0.450
- 0.563
- 0.400
! $\frac{45}{200}$
??4.4 One person who takes the bus is chosen at random. What is the probability that the person is from the city?
= <<45/80|3>>
- 0.450
- 0.225
- 0.500
! $\frac{45}{80}$
??4.5 Are ``from the city'' and ``takes the bus'' independent for this group?
= No, because $P(\text{bus}\mid\text{city})=0.45$ and $P(\text{bus})=0.40$.
- Yes, because 100 people are in each row.
- Yes, because the two events can happen together.
- No, because $45\ne 35+30$.
! For independent events, the two would be equal.
??5.2 $X$ is the number of calls in an hour: $P(0)=0.2$, $P(1)=0.5$, $P(2)=0.2$, $P(3)=0.1$. What is the mean of $X$?
= 1.2
- 1.5
- 1.0
- 0.3
! $0.5+0.4+0.3$
??5.3 30\% of the seeds of a plant do not grow. In a random group of 10 seeds, what is the probability that exactly 2 do not grow?
= <<binompdf(10,.3,2)|3>>
- <<binomcdf(10,.3,2)|3>>
- <<.09|3>>
- <<binompdf(10,.7,2)|3>>
! \ky{binompdf(10,0.3,2)}
@@
z18=(150-134)/10
@@
??5.5 The masses of a kind of fruit are normal with mean 134 g and standard deviation 10 g. What proportion are more than 150 g?
= <<1-Phi(1.6)|4>>
- <<Phi(1.6)|4>>
- <<Phi(1.6)-.5|4>>
- 0.1600
! $z=1.6$, right area
??5.6 Times to finish a puzzle are normal with mean 50 seconds and standard deviation 6 seconds. Which time is the 90th percentile?
= <<invnorm(.9,50,6)|1>> s
- <<invnorm(.1,50,6)|1>> s
- <<50+6*1.645|1>> s
- 45.0 s
! $50+1.282(6)$
??6.1 40\% of the many customers of a bank use the app. For random samples of 150 customers, what is the standard deviation of $\ph$?
= <<sqrt(.24/150)|3>>
- <<.24/150|4>>
- <<sqrt(150*.24)|1>>
- 0.400
! $\sqrt{\frac{0.4(0.6)}{150}}$
@@
ia,ib=zint1(132,240,.95)
@@
??6.2 132 of 240 random visitors to a park come by car. What is a 95\% confidence interval for the proportion of all visitors?
= $(<<ia|3>>,\ <<ib|3>>)$
- $(<<.55-1.645*sqrt(.55*.45/240)|3>>,\ <<.55+1.645*sqrt(.55*.45/240)|3>>)$
- $(<<.55-sqrt(.55*.45/240)|3>>,\ <<.55+sqrt(.55*.45/240)|3>>)$
- $(<<.55-2.576*sqrt(.55*.45/240)|3>>,\ <<.55+2.576*sqrt(.55*.45/240)|3>>)$
! $0.55\pm 1.96\sqrt{\frac{0.55(0.45)}{240}}$
??6.3 A survey will be made with 95\% confidence and a margin of error of at most 0.04. With $\ph=0.5$, what is the smallest sample size?
= <<601>>
- 600
- 423
- 25
! $0.25\left(\frac{1.96}{0.04}\right)^2=600.25$; round up.
??6.4 A company says that 90\% of its orders arrive on time. A customer group thinks that the proportion is lower. Which hypotheses are right?
= $H_0\colon p=0.90$; $H_a\colon p<0.90$
- $H_0\colon p=0.90$; $H_a\colon p>0.90$
- $H_0\colon \ph=0.90$; $H_a\colon \ph<0.90$
- $H_0\colon p<0.90$; $H_a\colon p=0.90$
! The group's idea is $H_a$. Use $p$.
??6.5 A test of $H_0\colon p=0.3$ has a $p$-value of 0.04. What does this mean?
= If $p=0.3$, a result at least as extreme as this has probability 0.04.
- The probability that $p=0.3$ is 0.04.
- The probability that $H_a$ is true is 0.96.
- 4\% of the population are successes.
! ``If $H_0$ is true''
??6.6 A test checks $H_0$: the water is safe, against $H_a$: the water is not safe. What is a Type II error?
= The water is not safe, but the test does not find convincing evidence of this.
- The water is safe, but the test says that it is not safe.
- The water is not safe, and the test finds this.
- The water is safe, and the test does not say that it is not safe.
! $H_0$ is false but is not rejected.
@@
z26,p26=ztest2(48,80,36,80,'>')
@@
??7.3 In an experiment, 48 of 80 plants with treatment 1 and 36 of 80 with treatment 2 have flowers. What is $z$ for $H_0\colon p_1=p_2$?
= <<z26|2>>
- <<.15/sqrt(.6*.4/80+.45*.55/80)|2>>
- <<.15/sqrt(.525*.475/160)|2>>
- <<z26/2|2>>
! $\ph_c=\frac{84}{160}=0.525$
??7.4 A table has rows with totals 90 and 60 and columns with totals 100 and 50. What is the expected count for the row with 60 and the column with 50?
= 20
- 30
- 25
- 40
! $\frac{60(50)}{150}$
??7.5 One random sample of 500 adults is sorted by region (4) and by main sport (5). Which test and which $df$ are right for an association?
= independence, $df=12$
- homogeneity, $df=12$
- independence, $df=20$
- homogeneity, $df=9$
! one sample, two variables; $3(4)$
??8.1 A population is skewed with mean 80 and standard deviation 24. What is the probability that the mean of 64 random values is more than 83?
= <<1-Phi(1)|4>>
- <<1-Phi(.125)|4>>
- <<Phi(1)|4>>
- It cannot be found, because the population is skewed.
! $\sigma_{\xb}=3$, $z=1$, $64\ge 30$
@@
j1,j2=tint(18.4,4.2,16,.95)
@@
??8.2 A random sample of 16 values from a normal population has $\xb=18.4$ and $s=4.2$. What is a 95\% interval for $\mu$?
= $(<<j1|2>>,\ <<j2|2>>)$
- $(<<18.4-1.96*1.05|2>>,\ <<18.4+1.96*1.05|2>>)$
- $(<<18.4-ts(.9,15)*1.05|2>>,\ <<18.4+ts(.9,15)*1.05|2>>)$
- $(<<18.4-ts(.95,15)*4.2|2>>,\ <<18.4+ts(.95,15)*4.2|2>>)$
! $df=15$, $t^*=<<ts(.95,15)|3>>$
??9.2 The output is for 40 used cars from 1 to 12 years old: age (years) and price (\$1,000s). Use it for questions 31 to 33. What is the correct interpretation of $-1.80$? \par\smallskip{\centering\footnotesize\ttfamily\begin{tabular}{|lr|}\hline Predictor&Coef\\Constant&26.40\\Age&-1.80\\\hline R-Sq = 81.0\%&\\\hline\end{tabular}\par}
= For each increase of 1 year in age, the predicted price decreases by \$1,800.
- For each increase of 1 year in age, the price of every car decreases by \$1,800.
- For each increase of \$1,800, the age decreases by 1 year.
- A new car has a predicted price of \$1,800.
! slope, with ``predicted'' and units
??9.3 A car of 5 years has a price of \$16,000. What is its residual, in \$1,000s?
= $-1.40$
- 1.40
- 17.40
- $-9.00$
! $\hat y=26.4-9=17.4$; $16-17.4$
??9.2 What is the correlation between age and price?
= $-0.90$
- 0.90
- 0.81
- $-0.81$
! $-\sqrt{0.81}$: the slope is negative.
@@
q34=ttest(52.6,7.8,36,50,'>')
@@
??8.3 A random sample of 36 has $\xb=52.6$ and $s=7.8$. What is the $p$-value for $H_a\colon\mu>50$?
= <<q34[1]|3>>
- <<2*q34[1]|3>>
- <<tcdf(1/3,INF,35)|3>>
- <<1-q34[1]|3>>
! $t=\frac{2.6}{1.3}=2.00$, $df=35$
??8.4 Fifteen drivers use a car with old tires and with new tires, in a random order. The distance to stop is measured. Which test compares the means?
= one-sample $t$-test for a mean difference, $df=14$
- two-sample $t$-test, $df=28$
- one-sample $t$-test for a mean difference, $df=29$
- chi-square test for homogeneity, $df=14$
! matched pairs
??8.5 A 95\% interval for $\mu_1-\mu_2$ is $(-6.2,\ -1.8)$. Which statement is correct?
= There is convincing evidence that $\mu_1$ is less than $\mu_2$.
- There is convincing evidence that $\mu_1$ is greater than $\mu_2$.
- There is not convincing evidence of a difference.
- 95\% of the differences are from $-6.2$ to $-1.8$.
! All the values are negative.
??8.6 Which change makes the $p$-value of a two-sample $t$-test smaller, if the sample means do not change?
= smaller sample standard deviations
- smaller samples
- a larger $\alpha$
- larger sample standard deviations
! A smaller standard error puts $t$ farther from 0.
??8.7 A researcher wants to estimate how much the mean height of two kinds of trees differs, from a random sample of each kind. Which method is right?
= two-sample $t$-interval for a difference of means
- two-sample $t$-test for a difference of means
- one-sample $t$-interval for a mean difference
- two-sample $z$-interval for a difference of proportions
! estimate, two samples, numerical
@@
import random
def cl(rho,seed,n=20):
    random.seed(seed);x=[random.gauss(0,1) for _ in range(n)];y=[rho*u+sqrt(1-rho*rho)*random.gauss(0,1) for u in x]
    q=max(map(abs,x));w=max(map(abs,y));return [round(5+4*v/q,1) for v in x],[round(5+4*v/w,1) for v in y]
def pk(t):
    for k in range(6000):
        c=cl(t,k)
        if abs(linreg(*c)[2]-t)<.004:return c
g1=pk(-.8)
@@
??9.1 Which value is closest to the correlation in this graph? \par\smallskip{\centering<<scat(g1[0],g1[1],(0,10,2),(0,10,5),'$x$','$y$',w=3.8,h=2.1)>>\par}
= $-0.8$
- 0.8
- $-0.2$
- $-1$
! falling, fairly close to a line
??9.1 In 80 towns, the number of doctors and the number of traffic lights have $r=0.91$. Which conclusion is right?
= A larger town tends to have more of both.
- More doctors cause more traffic lights.
- 91\% of the towns have doctors and traffic lights.
- The form must be linear, because $r$ is near 1.
! a third variable: the size of the town
??9.3 Which residual plot tells us that a line is \emph{not} a good model?
= one with a U shape
- one with points at random around 0
- one with half of the points above 0
- one where the sum of the residuals is 0
! A pattern shows that the form is not linear.
??9.2 $\hat y=14+0.6x$ was found from data with $x$ from 20 to 60. Which prediction is extrapolation?
= $\hat y$ for $x=90$
- $\hat y$ for $x=25$
- $\hat y$ for $x=40$
- $\hat y$ for $x=59$
! 90 is outside the data.
\end{multicols}
\backsub{Answers: Practice Test 1}The colored number is the topic to study again.\par\vspace{6pt}\showanswers{t1}
\backsub{Practice Test 1: Written Questions}
4 questions, 90 minutes. Each question has 10 points. Show your work and write in full sentences.\par
\startexam{w1}
\q{3.6}{A town has 24,000 homes: 15,000 houses and 9,000 apartments. The town wants to know if a phone message each week makes homes use less water.\par
(A)~The town first wants to estimate the mean water use of all its homes. Describe how to take a stratified random sample of 200 homes, with the type of home as strata. Say how many homes to take from each stratum. (3 points)\par
(B)~Why is this better than taking the first 200 homes that answer a letter? (2 points)\par
(C)~Next, 120 homes volunteer for a study of the messages. Name the experimental units, the treatments, and the response variable, and describe how to assign the treatments at random. (4 points)\par
(D)~The study finds a significant difference. Can the town say that the messages cause all 24,000 homes to use less water? Explain. (1 point)}{(A) Give each house a number from 1 to 15,000 and each apartment a number from 1 to 9,000. Use random numbers, and skip repeats, to choose $200\cdot\frac{15000}{24000}=<<125>>$ houses and $200\cdot\frac{9000}{24000}=<<75>>$ apartments. (B) Homes that answer a letter first may care more about water, so the estimate may be too low. The random sample represents both types of home and lets chance choose. (C) Units: the 120 homes. Treatments: a message each week and no message. Response: the amount of water used in the study. Number the homes 1 to 120, take 60 different random numbers for the message group, and give no message to the other 60. (D) No. The homes were volunteers, so the result is only for homes like them. \textbf{Scoring:} (A) 1 separate lists for the two strata; 1 random method without repeats; 1 the numbers 125 and 75. (B) 1 names the bias; 1 says how it can change the estimate or why random selection helps. (C) 1 units; 1 treatments; 1 response; 1 a complete random assignment to two groups. (D) 1 no, with the reason.}
@@
F1=[22,24,25,27,28,28,30,31,33,34,36,41];F2=[18,21,23,26,29,33,35,38,42,44,47,52]
s1=five(F1);s2=five(F2)
@@
\q{2.4}{The boxplots show the number of minutes to reach the airport at 12 random times by train and by car. \par\smallskip{\centering<<box([('Train',F1),('Car',F2)],15,55,5,'Time (minutes)',w=8)>>\par}\smallskip
(A)~Compare the two distributions. (4 points)\par
(B)~The mean time by train is about <<mean(F1)|1>> minutes, and its standard deviation is about <<sd(F1)|1>> minutes. Find and interpret the $z$-score of a train trip of 41 minutes. (3 points)\par
(C)~A traveler must be at the airport in 45 minutes. Use the graph to say which way is better. (1 point)\par
(D)~Suppose that the times by car are approximately normal with mean 34 minutes and standard deviation 10.6 minutes. Find the probability that a trip by car takes more than 45 minutes. (2 points)}{(A) Center: the median time by car (<<s2[2]|1>> minutes) is larger than by train (<<s1[2]|1>> minutes). Variability: the car times vary much more (IQR about <<s2[3]-s2[1]|1>> minutes) than the train times (IQR about <<s1[3]-s1[1]|1>> minutes). Shape: the train times are a little skewed right; the car times are about symmetric. There are no outliers in either graph. (B) $z=\frac{41-<<mean(F1)|1>>}{<<sd(F1)|1>>}\approx <<(41-round(mean(F1),1))/round(sd(F1),1)|2>>$. This trip was about <<(41-round(mean(F1),1))/round(sd(F1),1)|1>> standard deviations longer than the mean train trip. (C) The train: all 12 train trips took less than 45 minutes, but some car trips took longer. (D) $z=\frac{45-34}{10.6}\approx <<11/10.6|2>>$; $P(X>45)\approx <<1-Phi(11/10.6)|3>>$. \textbf{Scoring:} (A) 1 center; 1 variability; 1 shape or outliers; 1 comparison words with the context (minutes, train, car). (B) 1 work; 1 value; 1 meaning in context. (C) 1 train, with a reason from the graph. (D) 1 normal distribution with mean, standard deviation, and the area needed; 1 answer.}
@@
zq,pq=ztest2(93,150,72,150,'!=');cq=165/300
@@
\q{7.3}{A health center wants to know if the way of booking changes the proportion of patients who come to their visit. It assigns 300 patients who agree to take part at random: 150 book with an app, and 150 book by phone. Of these, 93 app patients and 72 phone patients come early.\par
(A)~Name the explanatory variable and the response variable, and say if each is categorical or numerical. (2 points)\par
(B)~Name the inference procedure to see if the proportions who come early differ. (1 point)\par
(C)~Carry out the procedure at $\alpha=0.05$. (5 points)\par
(D)~Write a conclusion, and say if the way of booking is the cause. (2 points)}{(A) Explanatory: the way of booking (app or phone), categorical. Response: whether the patient comes early (yes or no), categorical. (B) Two-sample $z$-test for a difference between two proportions. (C) $p_A$, $p_P=$ the proportions of patients like these who would come early with the app and by phone. $H_0\colon p_A=p_P$, $H_a\colon p_A\ne p_P$. Conditions: random assignment; $\ph_c=\frac{165}{300}=<<cq|2>>$, and the counts $150(0.55)=<<82.5|1>>$ and $150(0.45)=<<67.5|1>>$ in each group are at least 10. $z=\frac{0.62-0.48}{\sqrt{0.55(0.45)\left(\frac1{150}+\frac1{150}\right)}}\approx <<zq|2>>$, $p$-value $\approx <<pq|3>>$. (D) $<<pq|3>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence that the proportions who come early differ for the two ways of booking. The way of booking is the cause for patients like these, because it was assigned at random. \textbf{Scoring:} (A) 1 the two variables; 1 both categorical. (B) 1 correct name. (C) 1 parameters; 1 hypotheses; 1 random assignment; 1 the four counts; 1 $z$ and $p$-value. (D) 1 compares with $\alpha$ and concludes in context; 1 cause, with random assignment.}
@@
X=[4,6,7,9,10,12,13,15,16,18];Y=[31,36,37,45,46,55,54,63,66,72];a4,b4,r4=linreg(X,Y);A4,B4=round(a4,1),round(b4,1)
@@
\q{9.2}{A company sends 10 packages of one kind. The graph shows the mass $x$ (kg) and the cost $y$ (\$) with the regression line $\hat y=<<A4|1>>+<<B4|1>>x$, and $r=<<r4|3>>$. \par\smallskip{\centering<<scat(X,Y,(0,20,5),(20,80,10),'Mass (kg)','Cost (\\$)',line=(a4,b4),w=6,h=2.8)>>\par}\smallskip
(A)~Describe the association between mass and cost. (3 points)\par
(B)~Interpret the slope. (2 points)\par
(C)~A package of 12 kg has a cost of \$55. Find and interpret its residual. (3 points)\par
(D)~The masses of all the packages that the company sends in a year are approximately normal with mean 11 kg and standard deviation 4 kg. Find the probability that the mean mass of 25 random packages is more than 12 kg. (2 points)}{(A) There is a strong, positive, linear association between the mass and the cost of these packages, with no unusual points. (B) For each increase of 1 kg in mass, the predicted cost increases by about \$<<B4|2>>. (C) $\hat y=<<A4|1>>+<<B4|1>>(12)=<<A4+12*B4|2>>$; residual $=55-<<A4+12*B4|2>>=<<55-A4-12*B4|2>>$. The cost is about \$<<55-A4-12*B4|2>> more than predicted for a package of 12 kg. (D) $\sigma_{\xb}=\frac{4}{\sqrt{25}}=0.8$; $z=\frac{12-11}{0.8}=1.25$; $P(\xb>12)\approx <<1-Phi(1.25)|3>>$. \textbf{Scoring:} (A) 1 strength and form; 1 direction; 1 context. (B) 1 ``for each increase of 1 kg''; 1 predicted cost with the number. (C) 1 predicted value; 1 residual with sign; 1 meaning. (D) 1 standard deviation 0.8 with a normal distribution; 1 probability.}
\backsub{Written Answers and Points: Practice Test 1}The colored number is the topic to study again.\par\vspace{6pt}\showanswers{w1}
\backpart{Practice Test 2}
\fsub{Multiple Choice: 42 questions, 90 minutes}
Choose A, B, C, or D. Questions 5 to 7 go together, and so do questions 26 to 28.\par
\startexam{t2}
\begin{multicols}{2}\raggedcolumns
??3.1 A city wants to know the proportion of its adults who read a newspaper each day. In a random sample of 500 adults, the proportion is 0.31. What is 0.31?
= a statistic
- a parameter
- a population
- a variable
! It comes from the sample.
??1.2 Two schools have different numbers of students. Which graph is best to compare the ways that students travel to school?
= bar charts of relative frequency, side by side
- bar charts of frequency, side by side
- two histograms
- two dotplots
! categorical variable, groups of different sizes
??1.3 The stem-and-leaf plot shows ages. How many people are older than 35? \par\smallskip{\centering<<stem([21,24,28,30,33,35,36,37,42,45,51])>>\par}
= 5
- 6
- 8
- 3
! 36, 37, 42, 45, 51
??2.1 A distribution of house prices is strongly skewed right. Which is true?
= The mean is probably greater than the median.
- The mean is probably less than the median.
- The mean and the median must be equal.
- The median is changed more by the largest prices.
! The long tail pulls the mean.
@@
bA=[8,12,15,19,26];bB=[5,9,11,14,18]
@@
??2.2 The boxplots show the waiting times (minutes) of many patients at two clinics. Use them for questions 5 to 7. What is the IQR for Clinic A? \par\smallskip{\centering<<box([('A',bA,[]),('B',bB,[])],0,30,5,'Time (minutes)',w=4.6)>>\par}
= 7
- 18
- 4
- 11
! $19-12$
??2.4 About what proportion of the patients at Clinic A wait longer than \emph{every} patient at Clinic B waits?
= a little more than 25\%
- a little more than 50\%
- exactly 75\%
- 0\%
! The longest time at B is 18, and $Q_3$ of A is 19.
??2.4 Which comparison is correct?
= The times at Clinic A have a larger median and vary more.
- The times at Clinic A have a larger median and vary less.
- The times at Clinic B have a larger median and vary more.
- The medians are equal, but the times at Clinic A vary more.
! Medians 15 and 11; IQRs 7 and 5
??2.5 A value of 46 has $z=-1.5$ in a distribution with standard deviation 6. What is the mean?
= 55
- 37
- 47.5
- 44.5
! $46+1.5(6)$
??3.2 A study finds that people who own a dog walk more than people who do not. Nobody told the people to own a dog. What kind of study is this?
= an observational study, so it cannot show cause and effect
- an experiment, so it can show cause and effect
- an experiment without a control group
- a census of dog owners
! No treatment was assigned.
??3.3 Each student in a school of 900 has a number. A computer chooses 60 different numbers, and every group of 60 students has the same chance. Which sample is this?
= simple random sample
- cluster sample
- stratified random sample
- systematic random sample
! Every group of 60 has the same chance.
??3.6 A researcher thinks that a new lamp will work differently for old plants and young plants. Which design is best?
= Make blocks of old and young plants, then assign the lamps at random in each block.
- Give the new lamp to the old plants and the usual lamp to the young plants.
- Assign the lamps at random and do not record the age.
- Let each plant owner choose the lamp.
! randomized block design
??4.4 $P(A)=0.6$, $P(B\mid A)=0.5$, and $P(B\mid A^C)=0.25$. What is $P(B)$?
= 0.40
- 0.30
- 0.75
- 0.375
! $0.6(0.5)+0.4(0.25)$
??4.5 Two alarms work independently. Each one works with probability 0.9. What is the probability that at least one works?
= 0.99
- 0.81
- 0.90
- 0.18
! $1-0.1^2$
??4.2 A simulation of 1,000 trials gives 137 trials with the event. What is the best estimate of the probability?
= 0.137
- 0.0137
- 0.863
- 0.5
! $\frac{137}{1000}$
??5.1 $X$ has $P(1)=0.15$, $P(2)=0.35$, $P(3)=k$, and $P(4)=0.2$. What is $P(X\ge 3)$?
= 0.5
- 0.3
- 0.2
- 0.65
! $k=0.3$; $0.3+0.2$
??5.3 A binomial variable has $n=80$ and $p=0.25$. What are its mean and its standard deviation?
= 20 and <<sqrt(15)|2>>
- 20 and 15.00
- 60 and <<sqrt(15)|2>>
- 20 and <<sqrt(20)|2>>
! $80(0.25)$ and $\sqrt{80(0.25)(0.75)}$
??5.4 Heights of a kind of flower are normal with mean 40 cm and standard deviation 3 cm. About what percent are from 34 to 46 cm?
= 95\%
- 68\%
- 99.7\%
- 47.5\%
! two standard deviations on each side
??5.5 A normal variable has mean 200 and standard deviation 25. What is $P(180<X<230)$?
= <<Phi(1.2)-Phi(-.8)|4>>
- <<Phi(1.2)|4>>
- <<Phi(-.8)|4>>
- <<1-Phi(1.2)+Phi(-.8)|4>>
! $z$ from $-0.8$ to 1.2
??5.7 What is a sampling distribution of a statistic?
= the distribution of the statistic for all possible samples of the same size
- the distribution of the values in one sample
- the distribution of the values in the population
- the distribution of the sample sizes
! many samples, one statistic from each
??6.2 For a one-sample $z$-interval, 8 of 120 random items have a fault. Which condition is not met?
= at least 10 successes and 10 failures
- a random sample
- $n\ge 30$
- independence of the two groups
! $8<10$
??6.3 A 95\% interval for $p$ is $(0.42,\ 0.50)$. Which claim about the population is \emph{not} likely?
= More than half of the population are successes.
- 45\% of the population are successes.
- Less than half of the population are successes.
- 48\% of the population are successes.
! All the values are at most 0.50.
@@
zz=ztest1(66,150,.36,'>')
@@
??6.5 $H_0\colon p=0.36$ and $H_a\colon p>0.36$. In a random sample, 66 of 150 are successes. What are $z$ and the $p$-value?
= <<zz[0]|2>> and <<zz[1]|3>>
- <<zz[0]|2>> and <<2*zz[1]|3>>
- <<.08/sqrt(.44*.56/150)|2>> and <<2*(1-Phi(.08/sqrt(.44*.56/150)))|3>>
- <<zz[0]/2|2>> and <<1-Phi(zz[0]/2)|3>>
! Use $p_0=0.36$ in the standard deviation.
??6.6 Which change raises the power of a test and also raises the probability of a Type I error?
= a larger $\alpha$
- a larger sample
- a smaller $\alpha$
- a smaller sample
! It is less difficult to reject $H_0$ in both cases.
@@
d1,d2=zint2(90,200,64,200,.95)
@@
??7.2 In random samples, 90 of 200 people in Region 1 and 64 of 200 in Region 2 grow vegetables. What is a 95\% interval for $p_1-p_2$?
= $(<<d1|3>>,\ <<d2|3>>)$
- $(<<.13-1.645*se2(.45,200,.32,200)|3>>,\ <<.13+1.645*se2(.45,200,.32,200)|3>>)$
- $(<<.13-se2(.45,200,.32,200)|3>>,\ <<.13+se2(.45,200,.32,200)|3>>)$
- $(<<.13-2.576*se2(.45,200,.32,200)|3>>,\ <<.13+2.576*se2(.45,200,.32,200)|3>>)$
! $0.13\pm 1.96\sqrt{\frac{0.45(0.55)}{200}+\frac{0.32(0.68)}{200}}$
??7.1 In two large populations, $p_1=0.6$ and $p_2=0.5$. Random samples of 100 are taken from each. What are the mean and the standard deviation of $\ph_1-\ph_2$?
= 0.10 and <<se2(.6,100,.5,100)|3>>
- 0.10 and <<sqrt(.24/100)+.05|3>>
- 0.10 and <<se2(.6,100,.5,100)**2|4>>
- 1.10 and <<se2(.6,100,.5,100)|3>>
! $\sqrt{\frac{0.24}{100}+\frac{0.25}{100}}$
@@
K=[[50,30,20],[30,40,30]];KE=expected(K);kx,kd,kp=chi2(K)
@@
??7.5 Random samples of 100 adults in each of two cities name the season they like most (summer, spring, or another season). Use the table for questions 26 to 28. Which null hypothesis is right? \par\smallskip{\centering<<tab(['City 1','City 2'],['Summer','Spring','Other'],K)>>\par}
= The distributions of the favorite season are the same in the two cities.
- The distributions of the favorite season are different in the two cities.
- Each season has the same proportion in each city.
- The mean number of adults for each season is 33.3.
! test for homogeneity
??7.4 What is the expected count for ``City 2 and summer''?
= 40
- 30
- 50
- 33.3
! $\frac{100(80)}{200}$
??7.5 The test gives $\chi^2\approx <<kx|2>>$. What are the $p$-value and the decision at $\alpha=0.05$?
= <<kp|3>>; reject $H_0$
- <<kp|3>>; fail to reject $H_0$
- <<chicdf(kx,INF,5)|3>>; fail to reject $H_0$
- <<chicdf(kx,INF,1)|3>>; reject $H_0$
! $df=2$
??8.1 The standard deviation of a population is 30. Which sample size gives $\sigma_{\xb}=2.5$?
= 144
- 12
- 75
- 36
! $\sqrt n=\frac{30}{2.5}=12$
??8.2 As the degrees of freedom increase, what happens to $t^*$ for 95\% confidence?
= It gets smaller and closer to 1.96.
- It gets larger and larger.
- It gets smaller and closer to 0.
- It does not change.
! The $t$-curve gets close to the normal curve.
??8.3 A random sample of 18 values has a histogram with no strong skewness and no outliers. Which condition does this check for a $t$-test?
= the sample data condition
- the 10\% condition
- the randomization condition
- the condition for expected counts
! $n<30$: look at a graph.
@@
qd=tint(3.2,4,25,.95)
@@
??8.4 For 25 pairs, $\xb_d=3.2$ and $s_d=4$. What is a 95\% interval for $\mu_d$?
= $(<<qd[0]|2>>,\ <<qd[1]|2>>)$
- $(<<3.2-ts(.9,24)*.8|2>>,\ <<3.2+ts(.9,24)*.8|2>>)$
- $(<<3.2-ts(.95,24)*4|2>>,\ <<3.2+ts(.95,24)*4|2>>)$
- $(<<3.2-ts(.99,24)*.8|2>>,\ <<3.2+ts(.99,24)*.8|2>>)$
! $3.2\pm <<ts(.95,24)|3>>\cdot\frac{4}{\sqrt{25}}$
@@
qe=ttest2(64,9,45,60,12,48,'!=')
@@
??8.6 $\xb_1=64$, $s_1=9$, $n_1=45$, $\xb_2=60$, $s_2=12$, $n_2=48$. What is $t$ for $H_0\colon\mu_1=\mu_2$?
= <<qe[0]|2>>
- <<4/(9/sqrt(45)+12/sqrt(48))|2>>
- <<4/21|2>>
- <<4/4.8|2>>
! $\sqrt{\frac{81}{45}+\frac{144}{48}}=\sqrt{4.8}$
??8.6 A two-sample $t$-test gives a $p$-value of 0.21 for $H_a\colon\mu_1>\mu_2$. Which conclusion is right at $\alpha=0.05$?
= There is not convincing statistical evidence that $\mu_1$ is greater than $\mu_2$.
- There is convincing statistical evidence that $\mu_1=\mu_2$.
- There is convincing statistical evidence that $\mu_1$ is greater than $\mu_2$.
- $\mu_1$ is greater than $\mu_2$ with probability 0.21.
! Never accept $H_0$.
??8.7 A random sample of 80 workers is asked if they like their work (yes or no). Is there evidence that more than half of all the workers do? Which method is right?
= one-sample $z$-test for a proportion
- one-sample $t$-test for a mean
- one-sample $z$-interval for a proportion
- chi-square test for independence
! categorical, one sample, look for evidence
??9.1 Which describes $r=-0.93$?
= a strong, negative linear association
- a weak, negative linear association
- a strong association where $x$ causes $y$ to fall
- a line with slope $-0.93$
! $r$ is not the slope, and it does not show cause.
??9.1 A scatterplot of the age of a machine and the cost to repair it has points that rise more and more quickly. Which description is best?
= positive and not linear
- positive and linear
- negative and not linear
- no association
! The points follow a curve.
??9.2 Predicted height of a child (cm) $=74+6.5(\text{age in years})$, for ages 2 to 12. What is the predicted height at 8 years?
= 126 cm
- 80.5 cm
- 644 cm
- 52 cm
! $74+52$
??9.3 With the line in question 38, a child of 10 years has a residual of 3. How tall is the child?
= 142 cm
- 139 cm
- 136 cm
- 3 cm
! $\hat y=139$; $139+3$
??9.2 For temperature $x$ and use of heating $y$, $r^2=0.88$. Which is the correct interpretation?
= 88\% of the variation in the use of heating is explained by the linear association with temperature.
- 88\% of the points are on the regression line.
- 88\% of the variation in temperature is explained by the use of heating.
- The use of heating falls by 88\% for each degree.
! variation in $y$
??9.3 What does a least-squares line make as small as possible?
= the sum of the squares of $y-\hat y$
- the sum of $y-\hat y$
- the sum of the squares of $x-\xb$
- the number of residuals that are not 0
! squares of the residuals
??9.3 A residual plot has points spread at random above and below 0. What does this show?
= A linear model is appropriate.
- A linear model is not appropriate.
- The correlation is 0.
- The explanatory variable is the cause of the response.
! no pattern
\end{multicols}
\backsub{Answers: Practice Test 2}The colored number is the topic to study again.\par\vspace{6pt}\showanswers{t2}
\backsub{Practice Test 2: Written Questions}
4 questions, 90 minutes. Each question has 10 points. Show your work and write in full sentences.\par
\startexam{w2}
\q{3.4}{A bus company has 1,800 drivers in 60 garages, with 30 drivers in each garage. It wants to know the proportion of its drivers who sleep at least 7 hours before a work day.\par
(A)~Name the population, the variable, and the type of the variable. (3 points)\par
(B)~The company plans to choose 6 garages at random and to ask every driver in them. Name this method. Give one advantage and one possible disadvantage here. (3 points)\par
(C)~The company's manager will ask the question face to face. Explain how this could change the answers, and in which direction. (2 points)\par
(D)~In the data, drivers who sleep at least 7 hours have fewer accidents. A report says, ``More sleep lowers the number of accidents.'' Is this conclusion right? Explain. (2 points)}{(A) Population: all 1,800 drivers of the company. Variable: whether the driver sleeps at least 7 hours before a work day (yes or no). Type: categorical. (B) Cluster sampling. Advantage: the company goes to only 6 places, so it saves time and money. Disadvantage: drivers in one garage may be like each other, for example with the same early start, so 6 garages may not represent all drivers well. (C) Drivers may not want to say to a manager that they sleep too little, so more of them may answer ``yes''. The estimate would be too high. (D) No. This is an observational study, because nobody assigned the amount of sleep. Another variable, such as the length of the route or the age of the driver, may be connected with both. \textbf{Scoring:} (A) 1 population; 1 variable; 1 type. (B) 1 cluster; 1 advantage; 1 disadvantage in context. (C) 1 reason; 1 direction: too high. (D) 1 no, no random assignment; 1 another variable that could explain it.}
@@
px=[1,2,3,4,5];pp_=[.10,.25,.35,.20,.10];pm,ps=rv(px,pp_)
@@
\q{5.2}{$X$ is the number of books that a random visitor takes home from a large library.\par\smallskip{\centering\small\renewcommand{\arraystretch}{1.2}\begin{tabular}{|l|c|c|c|c|c|}\hline\rowcolor{tint}$x$&1&2&3&4&5\\\hline$P(x)$&0.10&0.25&0.35&0.20&0.10\\\hline\end{tabular}\par}\smallskip
(A)~Show that this is a probability distribution, and describe its shape. (2 points)\par
(B)~Find and interpret the mean of $X$. (3 points)\par
(C)~Find the standard deviation of $X$. (2 points)\par
(D)~A random sample of 100 visitors is taken. Find the probability that the mean number of books is more than 3.2. (3 points)}{(A) Each probability is from 0 to 1, and the sum is 1. The shape is about symmetric with one peak at 3. (B) $\mu=1(0.10)+2(0.25)+3(0.35)+4(0.20)+5(0.10)=<<pm|2>>$ books. If many visitors are chosen at random, the mean number of books that they take home is about <<pm|2>>. (C) $\sigma=\sqrt{\sum(x-<<pm|2>>)^2P(x)}\approx <<ps|3>>$ books. (D) $\xb$ is approximately normal, because $100\ge 30$, with mean <<pm|2>> and standard deviation $\frac{<<ps|3>>}{\sqrt{100}}\approx <<ps/10|3>>$. $z=\frac{3.2-<<pm|2>>}{<<ps/10|3>>}\approx <<(3.2-pm)/(ps/10)|2>>$; $P(\xb>3.2)\approx <<1-Phi((3.2-pm)/(ps/10))|3>>$. \textbf{Scoring:} (A) 1 both rules; 1 shape. (B) 1 work; 1 value; 1 meaning ``in the long run'' in context. (C) 1 work; 1 value. (D) 1 approximately normal, with the reason; 1 mean and standard deviation of $\xb$; 1 probability.}
@@
S1=(27.4,5.2,40);S2=(24.6,6.1,36);tt,tp=ttest2(*S1,*S2,'!=');td=wdf(5.2,40,6.1,36);ti=tint2(*S1,*S2,.95)
@@
\q{8.6}{A farm group takes independent random samples of 40 cows from the thousands of cows that eat grass outside and 36 cows from the thousands that eat dry food inside. The table shows the milk per day in liters. \par\smallskip{\centering<<tab(['Grass','Dry food'],['$n$','Mean','SD'],[['40','27.4','5.2'],['36','24.6','6.1']],total=False)>>\par}\smallskip
(A)~Name the two variables in this study, and say if each is categorical or numerical. (2 points)\par
(B)~Name the inference procedure to see if the mean amounts of milk differ. (1 point)\par
(C)~Carry out the procedure at $\alpha=0.05$. (5 points)\par
(D)~Write a conclusion. Can the group say that the food is the cause of the difference? (2 points)}{(A) The kind of food (grass or dry), categorical; the amount of milk per day, numerical. (B) Two-sample $t$-test for a difference between two means. (C) $\mu_G$, $\mu_D=$ the mean liters per day for all cows of each kind. $H_0\colon\mu_G=\mu_D$, $H_a\colon\mu_G\ne\mu_D$. Conditions: independent random samples; 40 and 36 are less than 10\% of thousands; both are at least 30. $t=\frac{27.4-24.6}{\sqrt{\frac{5.2^2}{40}+\frac{6.1^2}{36}}}\approx <<tt|2>>$, $df\approx <<td|1>>$, $p$-value $\approx <<tp|3>>$. (D) $<<tp|3>>\le 0.05$, so reject $H_0$. There is convincing statistical evidence that the mean amounts of milk per day differ for the two groups of cows. The food may not be the cause: the cows were not assigned to the food at random. \textbf{Scoring:} (A) 1 the two variables; 1 the types. (B) 1 correct name. (C) 1 parameters; 1 hypotheses; 1 random and 10\%; 1 both samples at least 30; 1 $t$, $df$, and $p$-value. (D) 1 compares with $\alpha$ and concludes in context; 1 no cause, with the reason.}
@@
n4,c4=400,152;L4=zint1(152,400,.95);T4=[[90,60],[62,188]];cond=90/150
@@
\q{6.3}{In a random sample of 400 of the 50,000 adults in a city, 152 have a garden. The table shows the same people by type of home. \par\smallskip{\centering<<tab(['House','Apartment'],['Garden','No garden'],T4)>>\par}\smallskip
(A)~The conditions are met. Find a 95\% confidence interval for the proportion of all adults in the city who have a garden, and interpret it. (4 points)\par
(B)~A newspaper writes, ``Nearly half of the adults in our city have a garden.'' What does the interval show? (2 points)\par
(C)~One person from the sample is chosen at random. Find the probability that the person has a garden, if the person lives in a house. Then say if having a garden and living in a house are independent for this group. (3 points)\par
(D)~The city wants a margin of error of half this size. About how many adults must it ask? (1 point)}{(A) $\ph=\frac{152}{400}=0.38$; $0.38\pm 1.96\sqrt{\frac{0.38(0.62)}{400}}=0.38\pm <<1.96*sqrt(.38*.62/400)|3>>$: $(<<L4[0]|3>>,\ <<L4[1]|3>>)$. We are 95\% confident that the interval from <<L4[0]|3>> to <<L4[1]|3>> captures the true proportion of all adults in the city who have a garden. (B) The interval does not support this. All the values are less than 0.43, so 0.5 is not a likely value. (C) $P(\text{garden}\mid\text{house})=\frac{90}{150}=<<cond|2>>$. This is not equal to $P(\text{garden})=0.38$, so they are not independent. (D) about $4(400)=<<1600|,>>$ adults. \textbf{Scoring:} (A) 1 correct interval method; 1 values; 1 confidence level and interval in words; 1 population proportion in context. (B) 1 not supported; 1 uses the values in the interval. (C) 1 value 0.60; 1 compares with 0.38; 1 not independent. (D) 1 about 1,600.}
\backsub{Written Answers and Points: Practice Test 2}The colored number is the topic to study again.\par\vspace{6pt}\showanswers{w2}
