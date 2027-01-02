\input{exams/statistics/stat}
\topic{9.2}{The Least-Squares Regression Line}

\begin{definitions}
\defn{Regression line}{$\hat y=a+bx$. It predicts a value of $y$ for each $x$. Say ``y-hat''.}{}
\defn{Slope $b$}{The change in the \textbf{predicted} $y$ when $x$ increases by 1 unit.}{}
\defn{$y$-intercept $a$}{The \textbf{predicted} $y$ when $x=0$.}{}
\defn{Coefficient of determination $r^2$}{The proportion of the variation in $y$ that is explained by the linear association with $x$.}{}
\defn{Extrapolation}{A prediction for an $x$ outside the values in the data. It may be very wrong.}{}
\end{definitions}

\key{Always write the word \textbf{predicted}, or the hat on $\hat y$. The line gives a prediction, not the real value.}

@@
X=[1,2,2,3,4,4,5,6,6,7,8];Y=[52,55,60,61,66,63,72,70,78,79,85];a,b,r=linreg(X,Y);R=round;A,B=R(a,1),R(b,1)
@@
\skill{Predict}
\extfig{For 11 students, $\hat y=<<A|1>>+<<B|1>>x$, where $x$ is hours of study in a week and $y$ is the test score. Predict the score for 5 hours.}{
$\hat y=<<A|1>>+<<B|1>>(5)$ & Put 5 in the place of $x$.\\
$\hat y=<<A+5*B|1>>$ points & A prediction, so it can have a decimal part}{<<scat(X,Y,(0,9,3),(40,90,10),'Study (h)','Score',line=(a,b),w=4.2,h=2.6)>>}
\ext{Write the equation with words in place of $x$ and $y$.}{
predicted score $=<<A|1>>+<<B|1>>(\text{hours of study})$ & This is a clear way to write it in an answer.}
\ext{Should you use the line to predict the score for 20 hours?}{
No. The data go only from 1 to 8 hours. & This is extrapolation.\\
$\hat y=<<A|1>>+<<B|1>>(20)=<<A+20*B|1>>$ & More than 100 points is not possible.}

\skill{Interpret the slope and the intercept}
\ext{Interpret the slope <<B|1>>.}{
For each increase of 1 hour of study, the predicted test score increases by <<B|1>> points. & ``For each increase of 1 [unit of $x$], the predicted [$y$] increases by $b$ [units]''}
\ext{Interpret the $y$-intercept <<A|1>>.}{
The predicted test score for a student who studies 0 hours is <<A|1>> points. & Here 0 is just below the data, so it is a small extrapolation.}
\ext{For adults, predicted mass (kg) $=-85+0.95(\text{height in cm})$. Does the intercept have a meaning?}{
No. & A height of 0 cm is not possible. The intercept only sets the position of the line.}

\skill{Use the facts about the line}
@@
mx,my=mean(X),mean(Y)
@@
\ext{Which point is always on the regression line?}{
$(\xb,\ \bar y)$ & The point of the two means\\
For another set of data, $\hat y=12+3x$ and $\xb=6$. Then $\bar y=12+3(6)=<<30>>$. & Put $\xb$ in the equation.}
\ext{For Example 1, $r\approx <<r|3>>$. Find and interpret $r^2$.}{
$r^2\approx <<r|3>>^2\approx <<r*r|3>>$ & Square the correlation.\\
About <<100*r*r|0>>\% of the variation in the test scores is explained by the linear association with hours of study. & ``Variation in $y$''; ``explained by the linear association with $x$''}
\ext{$r^2=0.64$ and the slope is $-2.5$. Find $r$.}{
$r=-0.80$ & $\sqrt{0.64}=0.80$. The sign of $r$ is the same as the sign of the slope.}

\skill{Read computer output}
\extfig{The output is for the age (years) and the price (hundreds of dollars) of 24 used bicycles. Write the equation and interpret the slope.}{
$\widehat{\text{price}}=9.40-0.72(\text{age})$ & ``Constant'' is $a$. The name of $x$ gives $b$.\\
For each increase of 1 year in age, the predicted price decreases by 0.72 hundred dollars, or \$72. & A negative slope: ``decreases''\\
$r=-\sqrt{0.81}=-0.90$ & \texttt{R-Sq} is $r^2$; the slope is negative.}{{\footnotesize\ttfamily\begin{tabular}{|lr|}\hline Predictor&Coef\\Constant&9.40\\Age&-0.72\\\hline R-Sq = 81.0\%&\\\hline\end{tabular}}}

\calc{\ky{STAT}, \ky{CALC}, \ky{8:LinReg(a+bx)}, Xlist \ky{L1}, Ylist \ky{L2}, Store RegEQ \ky{Y1}, \ky{Calculate}. The screen shows $a$, $b$, $r^2$, and $r$. To predict, type \ky{Y1(5)}: \ky{VARS}, \ky{Y-VARS}, \ky{Function}, \ky{Y1}.}
@@
wx=[2,4,5,7,8,10,12];wy=[15,22,28,36,38,49,57];wa,wb,wr=linreg(wx,wy)
@@
\world{Bamboo, China}{evergreen-tree}{The ages of 7 young plants (weeks) are <<lst(wx)>>. The heights (cm) are <<lst(wy)>>. Find the line with a calculator. Predict the height at 9 weeks, and interpret the slope.}{$\hat y\approx <<wa|2>>+<<wb|2>>x$. At 9 weeks: $\hat y\approx <<wa+9*wb|1>>$ cm. For each increase of 1 week in age, the predicted height increases by about <<wb|2>> cm.}
\storynote{In 1805 Adrien-Marie Legendre published the method of least squares to find the paths of comets. In 1809 Carl Friedrich Gauss also published work on it. The word ``regression'' comes from Francis Galton's study of heights in the 1880s.}{Companies use regression lines to predict sales, travel times, and the use of power.}

\begin{practice}
>> $\hat y=20+4x$. Predict $y$ for $x=6$. || <<44>>
>> $\hat y=150-2.5x$. Predict $y$ for $x=30$. || <<75>>
>> In problem 1, what is the slope, and what is the intercept? || 4; 20
>> Predicted cost (\$) $=35+0.12(\text{miles})$. Interpret the slope. || For each increase of 1 mile, the predicted cost increases by \$0.12.
>> In problem 4, interpret the intercept. || The predicted cost for 0 miles is \$35.
>> The data have $x$ from 10 to 40. Is a prediction for $x=25$ extrapolation? || No. 25 is inside the data.
>> $r=0.7$. Find $r^2$ as a percent. || <<49>>\%
>> $r^2=0.36$ and the slope is 1.8. Find $r$. || 0.6
>> $\hat y=5+2x$ and $\xb=11$. Find $\bar y$. || <<27>>
@@
q=linreg([1,2,3,4,5],[3,5,4,8,9]);q2=linreg([10,20,30,40],[8,6,5,1])
@@
>> Use a calculator: $x$: 1, 2, 3, 4, 5; $y$: 3, 5, 4, 8, 9. Find the line. || $\hat y=<<q[0]|1>>+<<q[1]|1>>x$
>> Use a calculator: $x$: 10, 20, 30, 40; $y$: 8, 6, 5, 1. Find the line. || $\hat y=<<q2[0]|1>>-<<-q2[1]|2>>x$
?? Predicted weight of a puppy (kg) $=1.2+0.45(\text{age in weeks})$. What is the correct interpretation of 0.45?
= For each increase of 1 week in age, the predicted weight increases by 0.45 kg.
- For each increase of 1 kg in weight, the predicted age increases by 0.45 week.
- A puppy weighs 0.45 kg at birth.
- 45\% of the variation in weight is explained by age.
! slope: change in the predicted $y$ for 1 unit of $x$
?? $\hat y=80-1.5x$, where $x$ is the number of days and $y$ is the battery level (\%). What is the predicted level at 20 days?
= 50\%
- 110\%
- 78.5\%
- 30\%
! $80-1.5(20)$
?? For a regression, $r=-0.6$. Which statement is true?
= 36\% of the variation in $y$ is explained by the linear association with $x$.
- 60\% of the variation in $y$ is explained by the linear association with $x$.
- 36\% of the points are on the line.
- The predictions are wrong 60\% of the time.
! $(-0.6)^2=0.36$
?? Data on children from 2 to 10 years old give a line for height. Why should it not be used for a person of 30?
= It is extrapolation: the pattern may not continue.
- The slope is not positive.
- $r$ is not near 1.
- 30 is not a mean.
! People stop growing.
?? The output shows \texttt{Constant 14.2}, \texttt{Hours 3.1}, and \texttt{R-Sq 90.3\%}. Which is the regression line?
= $\hat y=14.2+3.1(\text{hours})$
- $\hat y=3.1+14.2(\text{hours})$
- $\hat y=14.2+0.903(\text{hours})$
- $\hat y=0.903+3.1(\text{hours})$
! Constant is $a$; the coefficient of hours is $b$.
?? In question 16, what is $r$?
= <<sqrt(.903)|3>>
- 0.903
- $-<<sqrt(.903)|3>>$
- <<.903**2|3>>
! $\sqrt{0.903}$, positive slope
?? For $n$ points, $\xb=8$, $\bar y=30$, and the slope is 2.5. What is the intercept of the regression line?
= 10
- 30
- 20
- 50
! $30=a+2.5(8)$
?? Predicted price (\$1,000s) $=210+0.09(\text{area in square feet})$. For 100 more square feet, how does the predicted price change?
= It increases by \$9,000.
- It increases by \$90.
- It increases by \$219,000.
- It increases by \$900.
! $100(0.09)=9$ thousand dollars
>> For 30 days, predicted number of cold drinks sold $=-40+6.5(\text{temperature in °C})$ and $r^2=0.72$. The temperatures were from 15 to 35 °C. (a) Interpret the slope. (b) Predict the sales at 28 °C. (c) Interpret $r^2$. (d) Is it right to predict the sales at 2 °C? || (a) For each increase of 1 °C, the predicted number of cold drinks sold increases by 6.5. (b) $-40+6.5(28)=<<142>>$ drinks. (c) 72\% of the variation in the number of drinks sold is explained by the linear association with temperature. (d) No. It is extrapolation, and the prediction, $-27$ drinks, is not possible.
\end{practice}
