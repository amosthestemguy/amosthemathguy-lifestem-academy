\input{exams/statistics/stat}
\topic{9.3}{Residuals and Residual Plots}

\begin{definitions}
\defn{Residual}{residual $=y-\hat y$: the actual value minus the predicted value.}{}
\defn{Least-squares line}{The line that makes the sum of the \textbf{squares} of the residuals as small as possible.}{}
\defn{Residual plot}{A graph with the residuals on the vertical axis and $x$ (or $\hat y$) on the horizontal axis.}{}
\end{definitions}

\key{Positive residual: the point is \textbf{above} the line, and the prediction is too low. Negative residual: the point is \textbf{below} the line, and the prediction is too high. A residual plot with no pattern means that a linear model fits.}

@@
X=[1,2,2,3,4,4,5,6,6,7,8];Y=[52,55,60,61,66,63,72,70,78,79,85];a,b,r=linreg(X,Y);A,B=round(a,1),round(b,1);e=[y-a-b*x for x,y in zip(X,Y)]
seg=[(x,y,a+b*x) for x,y in zip(X,Y)]
@@
\skill{Find a residual}
\extfig{For $\hat y=<<A|1>>+<<B|1>>x$, one student studies 6 hours and has a score of 78. Find the residual.}{
$\hat y=<<A|1>>+<<B|1>>(6)=<<A+6*B|1>>$ & First predict.\\
$78-<<A+6*B|1>>=<<78-A-6*B|1>>$ & Actual minus predicted\\
The point is above the line. & Positive residual}{<<scat(X,Y,(0,9,3),(40,90,10),'Study (h)','Score',line=(a,b),w=4.2,h=2.7,seglist=seg)>>}
\ext{Interpret this residual.}{
The student's score is <<78-A-6*B|1>> points higher than the score predicted from 6 hours of study. & Number, unit, ``higher than predicted'', the value of $x$}
\ext{Another student studies 6 hours and has a score of 70. Find and interpret the residual.}{
$70-<<A+6*B|1>>=<<70-A-6*B|1>>$ & Negative: below the line\\
The score is <<A+6*B-70|1>> points lower than predicted for 6 hours of study. & The line predicts too high.}
\ext{The residual is 4 and the predicted value is 31. Find the actual value.}{
$y=\hat y+\text{residual}=31+4=<<35>>$ & Solve residual $=y-\hat y$ for $y$.}

\skill{Residual plots}
\extfig{Here is the residual plot for the data in Example 1. Is a linear model appropriate?}{
The points are spread at random above and below 0. & There is no curve or other pattern.\\
Yes. A linear model is appropriate. & Give the reason: ``no pattern in the residual plot''.}{<<scat(X,[round(v,2) for v in e],(0,9,3),(-6,6,3),'Study (h)','Residual',w=4.2,h=2.3,zero=True)>>}
@@
X2=[1,2,3,4,5,6,7,8,9];Y2=[2,4,8,14,23,33,46,60,77];a2,b2,r2=linreg(X2,Y2);e2=[round(y-a2-b2*x,2) for x,y in zip(X2,Y2)]
@@
\extfig{For another set of data, $r\approx <<r2|2>>$. The residual plot is shown. Is a linear model appropriate?}{
The residuals are positive, then negative, then positive: a curve. & There is a clear pattern.\\
No. A curved model is better. & $r$ near 1 does not prove that the form is linear.}{<<scat(X2,e2,(0,10,2),(-12,12,6),'$x$','Residual',w=4.2,h=2.3,zero=True)>>}

\skill{Facts about residuals}
\ext{What is the sum of all the residuals of a least-squares line?}{
0 & The positive and the negative residuals balance, except for rounding.}
@@
sx,sy=[1,2,3,4],[3,4,8,9];sa,sb,sr=linreg(sx,sy);se_=[round(y-sa-sb*x,1) for x,y in zip(sx,sy)]
@@
\ext{The points are (1, 3), (2, 4), (3, 8), (4, 9), and $\hat y=<<sa|1>>+<<sb|1>>x$. Find the residuals and the sum of their squares.}{
Predicted: $<<sa+sb|1>>$, $<<sa+2*sb|1>>$, $<<sa+3*sb|1>>$, $<<sa+4*sb|1>>$ & Put $x=1,2,3,4$ in the equation.\\
Residuals: $<<se_[0]|1>>$, $<<se_[1]|1>>$, $<<se_[2]|1>>$, $<<se_[3]|1>>$ & Actual minus predicted; the sum is 0.\\
Squares: $<<sum(v*v for v in se_)|1>>$ in total & Any other line gives a larger total.}
\ext{All the points are on the regression line. What are the residuals, and what is $r^2$?}{
All the residuals are 0, and $r^2=1$. & 100\% of the variation in $y$ is explained.}

\skill{An exam-like question}
\ext{For 20 towns, predicted cost of a meal (\$) $=6.10+0.08(\text{number of restaurants})$. A town with 50 restaurants has a residual of $-1.35$. Find the actual cost and say what the residual tells.}{
$\hat y=6.10+0.08(50)=<<10.1|2>>$ & Predict.\\
$y=10.10+(-1.35)=\$<<8.75|2>>$ & Actual $=$ predicted $+$ residual\\
A meal costs \$1.35 less than predicted for a town with 50 restaurants. & Negative: less than predicted}

\calc{After \ky{LinReg(a+bx)}, the calculator saves the residuals in the list \ky{RESID}. For the plot: \ky{2nd} \ky{Y=}, \ky{Plot1}, Xlist \ky{L1}, Ylist \ky{RESID} (\ky{2nd} \ky{STAT}), then \ky{ZOOM} \ky{9}. Turn off the line in \ky{Y1}.}
\world{Whale songs, Hawaii}{whale}{For 30 whales, predicted length of a song (minutes) $=8+1.9(\text{age in years})$, for ages from 2 to 9. A whale of 6 years has a song of 21 minutes. Find and interpret the residual. The numbers are made up for this problem.}{$\hat y=8+1.9(6)=19.4$. Residual $=21-19.4=1.6$. The song is 1.6 minutes longer than predicted for a whale of 6 years.}
\storynote{In 1973 the statistician Francis Anscombe made four small sets of data with almost the same means, the same line, and the same $r$. The graphs are completely different. His message: always look at the graph.}{Engineers look at residual plots to see if their model misses a pattern.}

\begin{practice}
>> $y=25$ and $\hat y=22$. Find the residual. || <<3>>
>> $y=8.4$ and $\hat y=9.1$. Find the residual. || $<<-.7|1>>$
>> $\hat y=10+3x$. Find the residual for the point $(4,\ 19)$. || $<<-3>>$
>> In problem 3, is the point above or below the line? || below
>> The residual is $-5$ and $\hat y=60$. Find $y$. || <<55>>
>> The residual is 2.5 and $y=40$. Find $\hat y$. || <<37.5|1>>
>> A residual plot shows a U shape. Is a linear model appropriate? || No. There is a pattern.
>> A residual plot shows points at random above and below 0. Is a linear model appropriate? || Yes. There is no pattern.
>> The residuals of a least-squares line for 5 points are 2, $-1$, $-3$, 1, and one more. Find it. || <<1>>
>> Predicted time (min) $=5+2.2(\text{km})$. A trip of 10 km takes 30 min. Interpret the residual. || $30-27=3$: the trip takes 3 minutes longer than predicted for 10 km.
>> The prediction is too high. Is the residual positive or negative? || negative
?? Predicted mass (g) $=12+5(\text{length in cm})$. A fish of 14 cm has a mass of 75 g. What is the residual?
= $-7$ g
- 7 g
- 82 g
- $-5$ g
! $75-82$
?? Which residual plot shows that a linear model is appropriate?
= points at random, with no pattern, around 0
- points on a curve
- points on a line that rises
- all the points above 0
! no pattern
?? What does a residual of 6.2 mean, if $y$ is a price in dollars?
= The actual price is \$6.20 more than the predicted price.
- The predicted price is \$6.20 more than the actual price.
- The price increases by \$6.20 for each unit of $x$.
- The correlation is 6.2.
! actual minus predicted
?? What does the least-squares line make as small as possible?
= the sum of the squares of the residuals
- the sum of the residuals
- the number of points below the line
- the largest residual
! ``least squares''
?? $r=0.98$, but the residual plot shows a clear curve. What is the best conclusion?
= The association is strong, but a linear model is not the best.
- A linear model is appropriate, because $r$ is near 1.
- The association is weak.
- There is a mistake, because this is not possible.
! The residual plot shows the form.
?? Two points have the same $x$, with $y=30$ and $y=36$. The residual of the first point is $-4$. What is the residual of the second point?
= 2
- $-10$
- 4
- 10
! $\hat y=34$, and $36-34=2$
?? For a point on the regression line, what is the residual?
= 0
- 1
- the slope
- the value of $y$
! $y=\hat y$
?? A residual plot has most points close to 0 and one point at $-15$. What does this point show?
= one actual value that is much lower than predicted
- one actual value that is much higher than predicted
- a point with a negative value of $x$
- a negative correlation
! far below the line
@@
px=[3,5,6,8,10,12];py=[20,24,29,33,41,46];pa,pb,pr=linreg(px,py);Pa,Pb=round(pa,2),round(pb,2)
@@
>> Six boxes have volumes $x$ of <<lst(px)>> liters and masses $y$ of <<lst(py)>> kg. (a) Find the regression line with a calculator. (b) Find the residual for the box of 8 liters. (c) Interpret it. (d) What must the residual plot look like, if a linear model is appropriate? || (a) $\hat y\approx <<pa|2>>+<<pb|2>>x$. (b) $\hat y\approx <<Pa+8*Pb|2>>$; residual $\approx 33-<<Pa+8*Pb|2>>=<<33-Pa-8*Pb|2>>$ kg. (c) The box has a mass about <<abs(33-Pa-8*Pb)|2>> kg less than predicted for a volume of 8 liters. (d) points at random above and below 0, with no pattern
\end{practice}
