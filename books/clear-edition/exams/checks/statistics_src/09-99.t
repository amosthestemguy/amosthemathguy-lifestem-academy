\input{exams/statistics/stat}
\topic{}{Exam Practice}

\textbf{Multiple choice.} Choose the best answer. Aim for 45 minutes.
\begin{practice}
@@
gx=[1,2,3,3,4,5,6,7,7,8];gy=[46,41,43,37,35,30,28,21,24,17];ga,gb,gr=linreg(gx,gy)
@@
?? The graph shows the number of hours since a phone was charged and the battery level (\%). Which is the best description? \par\smallskip{\centering<<scat(gx,gy,(0,9,3),(10,50,10),'Hours','Level',w=3.8,h=2.1)>>\par}
= strong, negative, linear
- strong, positive, linear
- weak, negative, linear
- strong, negative, curved
! falling points, close to a line
?? For the graph in question 1, which value of $r$ is most likely?
= $<<gr|2>>$
- <<-gr|2>>
- $-0.35$
- $-1.35$
! negative and strong; never less than $-1$
?? A researcher uses the size of a garden to predict the cost of water. Which is the explanatory variable?
= the size of the garden
- the cost of water
- the number of gardens
- the correlation
! It is used to predict.
?? $r=0.75$ for length in centimeters and mass in grams. The lengths are changed to meters. What is the new $r$?
= 0.75
- 0.0075
- 75
- 0.075
! $r$ has no unit.
?? $r=-0.05$ for two variables, and the scatterplot shows a clear U shape. What is the best conclusion?
= There is a strong association that is not linear.
- There is no association.
- There is a strong negative linear association.
- The calculation of $r$ must be wrong.
! $r$ measures only linear association.
?? In 100 towns, ice cream sales and the number of sunburns have $r=0.84$. Which explanation is best?
= Hot, sunny weather is associated with both.
- Ice cream causes sunburn.
- Sunburn causes people to buy ice cream.
- 84\% of the people who buy ice cream get sunburned.
! a third variable
?? $\hat y=3.5+0.8x$. What is the predicted value for $x=15$?
= 15.5
- 12.0
- 64.5
- 19.3
! $3.5+0.8(15)$
?? Predicted time to deliver (min) $=9+3.4(\text{distance in km})$. What does 3.4 mean?
= For each increase of 1 km, the predicted time increases by 3.4 minutes.
- For each increase of 1 minute, the predicted distance increases by 3.4 km.
- A delivery to 0 km takes 3.4 minutes.
- Each delivery takes 3.4 minutes more than the last one.
! slope
?? In question 8, what does 9 mean?
= The predicted time for a distance of 0 km is 9 minutes.
- For each increase of 1 km, the time increases by 9 minutes.
- The shortest delivery took 9 minutes.
- The mean time is 9 minutes.
! $y$-intercept
?? For the line in question 8, a delivery of 5 km takes 22 minutes. What is the residual?
= $-4$ minutes
- 4 minutes
- 26 minutes
- $-5$ minutes
! $\hat y=26$; $22-26$
?? What does a residual of $-4$ minutes in question 10 tell us?
= The delivery was 4 minutes faster than predicted.
- The delivery was 4 minutes slower than predicted.
- The delivery took 4 minutes.
- The slope is negative.
! actual less than predicted
?? $r^2=0.81$ and the slope is negative. What is $r$?
= $-0.90$
- 0.90
- $-0.66$
- 0.81
! same sign as the slope
?? The regression line for age (years) and value (\$) of a machine has $r^2=0.72$. Which is the correct interpretation?
= 72\% of the variation in value is explained by the linear association with age.
- 72\% of the machines are on the line.
- The value falls by 72\% each year.
- 72\% of the variation in age is explained by the value of each machine.
! variation in $y$
?? The data have $x$ from 5 to 25. For which $x$ is a prediction extrapolation?
= 40
- 6
- 15
- 24
! outside 5 to 25
?? A residual plot shows points that go up, then down, in a clear arch. What does it show?
= A linear model is not appropriate.
- A linear model is appropriate.
- $r$ must be 0.
- The slope must be negative.
! There is a pattern.
?? For a least-squares line, $\xb=20$, $\bar y=50$, and the $y$-intercept is 10. What is the slope?
= 2
- 2.5
- 3
- 0.5
! $50=10+b(20)$
?? The line $\hat y=6+1.5x$ goes with 25 points. Which is always true for a least-squares line?
= The sum of the residuals is 0.
- The sum of the squares of the residuals is 0.
- Half of the points are above the line.
- At least one point is on the line.
! Positive and negative residuals balance.
?? This output is for the number of pages and the price (\$) of 30 books with 80 to 600 pages. Use it for questions 18 to 20. What is the predicted price of a book of 250 pages? \par\smallskip{\centering\footnotesize\ttfamily\begin{tabular}{|lr|}\hline Predictor&Coef\\Constant&6.50\\Pages&0.03\\\hline R-Sq = 64.0\%&\\\hline\end{tabular}\par}
= \$14.00
- \$7.50
- \$16.00
- \$6.53
! $6.50+0.03(250)$
?? What is the correlation between pages and price?
= 0.80
- 0.64
- $-0.80$
- 0.41
! $\sqrt{0.64}$, positive slope
?? A book of 400 pages has a residual of 2.20. What is its actual price?
= \$20.70
- \$16.30
- \$18.50
- \$2.20
! $\hat y=18.50$; $18.50+2.20$
\end{practice}
\textbf{Written questions.} Show your work and write in full sentences.
@@
X=[10,12,15,18,20,22,25,28,30,32];Y=[118,130,141,160,163,180,189,208,211,226];a,b,r=linreg(X,Y);A,B=round(a,1),round(b,1)
U=[1,2,3,4,5,6,7,8];V=[3.1,5.8,7.9,9.6,10.9,11.8,12.3,12.4];ua,ub,ur=linreg(U,V);res=[round(v-ua-ub*u,2) for u,v in zip(U,V)]
@@
\begin{practice}[1]
\pr{A school records the outside temperature $x$ (°C) and the number of bottles of water $y$ sold on 10 days. The graph shows the data and the regression line $\hat y=<<A|1>>+<<B|1>>x$, with $r=<<r|3>>$. \par\smallskip{\centering<<scat(X,Y,(5,35,5),(100,240,20),'Temperature (°C)','Bottles',line=(a,b),w=6,h=2.8)>>\par}\smallskip
(a)~Describe the association. (3~points)
(b)~Interpret the slope. (2~points)
(c)~On one day the temperature was 28 °C, and 208 bottles were sold. Find and interpret the residual. (3~points)
(d)~Should the school use the line to predict the sales at $-5$ °C? Explain. (2~points)}{(a) There is a strong, positive, linear association between the temperature and the number of bottles sold, with no unusual points. (b) For each increase of 1 °C, the predicted number of bottles sold increases by <<B|1>>. (c) $\hat y=<<A|1>>+<<B|1>>(28)=<<A+28*B|1>>$; residual $=208-<<A+28*B|1>>=<<208-A-28*B|1>>$. The number of bottles sold was about <<abs(208-A-28*B)|1>> more than predicted for 28 °C. (d) No. The data are from 10 to 32 °C, so this is extrapolation, and the pattern may not continue. \textbf{Scoring:} (a) 1 strength and form; 1 direction; 1 context. (b) 1 ``for each increase of 1 °C''; 1 predicted bottles with the correct number. (c) 1 predicted value; 1 residual with sign; 1 meaning. (d) 1 no; 1 extrapolation with the range of the data.}
\pr{A plant grows for 8 weeks. The regression line for its height (cm) on the week is $\hat y=<<ua|2>>+<<ub|2>>x$, with $r=<<ur|3>>$. The residual plot is shown. \par\smallskip{\centering<<scat(U,res,(0,9,3),(-2,2,1),'Week','Residual (cm)',w=5.5,h=2.4,zero=True)>>\par}\smallskip
(a)~Find and interpret $r^2$. (3~points)
(b)~A student says, ``$r$ is near 1, so a linear model is appropriate.'' Is the student right? Use the residual plot. (3~points)
(c)~In week 1, is the actual height higher or lower than predicted? Explain with the graph. (2~points)
(d)~Does the graph tell what the height will be in week 20? Explain. (2~points)}{(a) $r^2\approx <<ur*ur|3>>$: about <<100*ur*ur|0>>\% of the variation in height is explained by the linear association with the week. (b) No. The residual plot has a clear curve: negative, then positive, then negative. So a linear model is not appropriate, although $r$ is near 1. (c) Lower: the residual for week 1 is negative (about $<<res[0]|1>>$ cm), so the point is below the line. (d) No. Week 20 is far outside the data (weeks 1 to 8), so any prediction is extrapolation. The growth is also slower in the last weeks. \textbf{Scoring:} (a) 1 value; 1 ``variation in height''; 1 ``explained by the linear association with the week''. (b) 1 no; 1 names the pattern in the residual plot; 1 connects the pattern with the linear model. (c) 1 lower; 1 negative residual. (d) 1 no; 1 outside the data.}
\end{practice}
