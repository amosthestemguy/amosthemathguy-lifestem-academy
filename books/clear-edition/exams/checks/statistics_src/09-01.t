\input{exams/statistics/stat}
\topic{9.1}{Scatterplots and Correlation}

\begin{definitions}
\defn{Explanatory variable, $x$}{The variable that we use to explain or predict. It goes on the horizontal axis.}{}
\defn{Response variable, $y$}{The variable that we want to predict. It goes on the vertical axis.}{}
\defn{Scatterplot}{A graph with one point for each unit. The point shows its values of $x$ and $y$.}{}
\defn{Correlation, $r$}{A number from $-1$ to $1$. It measures the direction and the strength of a \textbf{linear} association.}{}
\end{definitions}

\key{Describe a scatterplot with four things and the context: \textbf{direction} (positive or negative), \textbf{form} (linear or not), \textbf{strength} (weak, moderate, strong), and \textbf{unusual points}.}

@@
X=[1,2,2,3,4,4,5,6,6,7,8];Y=[52,55,60,61,66,63,72,70,78,79,85];a,b,r=linreg(X,Y)
@@
\skill{Describe a scatterplot}
\extfig{The graph shows the hours of study in a week and the test score for 11 students. Describe the association.}{
Direction: positive & Students who study more have higher scores.\\
Form: linear & The points are near a line.\\
Strength: strong & The points are close to the line.\\
Unusual points: none & No point is far from the pattern.}{<<scat(X,Y,(0,9,3),(50,90,10),'Study (h)','Score',w=4.2,h=2.6)>>}
\ext{Write one full sentence for Example 1.}{
There is a strong, positive, linear association between the hours of study and the test score, with no unusual points. & Strength, direction, form, both variables, unusual points}
@@
X2=[1,2,3,4,5,6,7,8,9];Y2=[4,9,13,15,16,15,13,9,4]
@@
\extfig{Describe this graph of the age of a tree (in tens of years) and its growth in a year (cm).}{
The form is not linear: it is curved. & Growth goes up and then down.\\
It is strong. & The points are close to a curve.\\
One direction does not fit all of it. & First positive, then negative}{<<scat(X2,Y2,(0,10,2),(0,20,5),'Age (tens of years)','Growth (cm)',w=4.2,h=2.4)>>}
\ext{Which is the explanatory variable: the outside temperature or the number of cups of soup sold in a day?}{
The temperature & It can help to predict the sales of soup.}

\skill{Read r}
@@
import random
def cloud(rho,seed,n=22):
    random.seed(seed);x=[random.gauss(0,1) for _ in range(n)];y=[rho*u+sqrt(1-rho*rho)*random.gauss(0,1) for u in x]
    x=[round(5+1.8*u/max(map(abs,x))*2,1) for u in x];q=max(map(abs,y));y=[round(5+4*v/q,1) for v in y];return x,y
def pick(t,rho):
    for sd_ in range(4000):
        x,y=cloud(rho,sd_)
        if abs(linreg(x,y)[2]-t)<.004:return x,y
c1,c2,c3=pick(.95,.95),pick(-.6,-.6),pick(0,0)
g=lambda c:scat(c[0],c[1],(0,10,5),(0,10,5),'','',w=2.5,h=2.0)
@@
\ext{Match each graph with $r=0.95$, $r=-0.60$, or $r=0$.}{
Graph 1: 0.95; graph 2: $-0.60$; graph 3: 0 & Close to a rising line; loosely falling; no direction}
\smallskip\noindent\hspace*{1.4em}<<g(c1)>>\hspace{1.2em}<<g(c2)>>\hspace{1.2em}<<g(c3)>>\par\smallskip
\ext{For Example 1, a calculator gives $r\approx <<r|3>>$. Interpret it.}{
The linear association between hours of study and score is positive and strong. & Sign: direction. Near 1: strong}
\ext{Which is stronger, $r=-0.85$ or $r=0.60$?}{
$r=-0.85$ & Compare the distances from 0: $0.85>0.60$. The sign shows only the direction.}
\ext{The study time is changed from hours to minutes. What happens to $r$?}{
Nothing & $r$ has no unit. It also stays the same if $x$ and $y$ change places.}

\skill{What r does not tell}
@@
r2=linreg(X2,Y2)[2]
@@
\ext{For the curved graph in Example 3, $r=<<abs(r2)|0>>$. Does this mean ``no association''?}{
No. There is a strong \textbf{curved} association. & $r$ measures only linear association. Always look at the graph.}
\ext{$r=0.9$ for a set of data. Must the form be linear?}{
No. A curve that always goes up can also have $r$ near 1. & Look at the graph and the residuals (Topic 9.3).}
\ext{In 50 cities, the number of schools and the number of car accidents have $r=0.88$. Do schools cause accidents?}{
No. & Correlation does not show cause and effect.\\
A third variable, the size of the city, can explain both. & Larger cities have more schools and more cars.}

\calc{Put $x$ in \ky{L1} and $y$ in \ky{L2}. Graph: \ky{2nd} \ky{Y=}, \ky{Plot1}, \ky{On}, the first picture, then \ky{ZOOM} \ky{9}. For $r$: \ky{STAT}, \ky{CALC}, \ky{8:LinReg(a+bx)}. If $r$ is not shown, press \ky{MODE} and set \ky{Stat Diagnostics: On}.}
@@
WX=[0,500,1000,1500,2000,2500,3000];WY=[29,26,23,19,17,13,10];wr=linreg(WX,WY)[2]
@@
\world{Up the mountain, Tanzania}{mountain}{At heights 0, 500, 1000, 1500, 2000, 2500, 3000 m, the temperatures at noon are <<lst(WY)>> °C. Describe the association, and find $r$ with a calculator.}{There is a strong, negative, linear association between height and temperature, with no unusual points: it is colder higher up. $r\approx <<wr|3>>$.}
\storynote{In the 1880s Francis Galton compared the heights of parents and their grown children, and he was one of the first to measure correlation. Karl Pearson gave the formula for $r$ that we use today.}{Doctors look at the correlation between a habit, such as walking, and a result, such as blood pressure.}

\begin{practice}
>> Which is the response variable: the mass of a package or the price to send it? || the price
>> Points fall from left to right, close to a line. Describe the direction, form, and strength. || negative, linear, strong
>> $r=0.12$. Describe the linear association. || positive and very weak
>> $r=-1$. What do the points look like? || All the points are on a line that falls.
>> Which is stronger: $r=-0.7$ or $r=0.5$? || $r=-0.7$
>> A student finds $r=1.3$. What is wrong? || $r$ is never more than 1.
>> $r=0.8$ for height in inches and mass in pounds. What is $r$ in centimeters and kilograms? || 0.8
>> The association of $x$ with $y$ has $r=0.6$. What is $r$ for $y$ with $x$? || 0.6
@@
q=linreg([1,2,3,4,5],[3,5,4,8,9])[2];q2=linreg([10,20,30,40],[8,6,5,1])[2]
@@
>> Use a calculator: $x$: 1, 2, 3, 4, 5; $y$: 3, 5, 4, 8, 9. Find $r$. || <<q|3>>
>> Use a calculator: $x$: 10, 20, 30, 40; $y$: 8, 6, 5, 1. Find $r$. || $<<q2|3>>$
>> Sales of sun hats and sales of cold drinks have $r=0.9$. Name a third variable that explains both. || the temperature, or the season
?? A scatterplot shows older cars with lower prices. The points are close to a line. Which value of $r$ is most likely?
= $-0.92$
- 0.92
- $-0.15$
- $-1.20$
! negative and strong
?? Which statement about $r$ is true?
= It does not change when the units change.
- It has the same unit as $y$.
- It shows which variable is the cause.
- It is 0 only if there is no association of any kind.
! $r$ has no unit.
?? $r=0.93$ between the size of a fire and the number of firefighters. Which conclusion is right?
= Larger fires tend to have more firefighters.
- Firefighters cause fires to be larger.
- 93\% of the fires have many firefighters.
- The points are all on a line.
! Association, not cause
?? Which value shows the weakest linear association?
= $-0.08$
- 0.35
- $-0.90$
- 1
! closest to 0
?? A scatterplot of speed and fuel use goes down and then up. What is the best comment?
= The association is not linear, so $r$ is not a good summary.
- The association is weak, because $r$ is near 0.
- The association is positive.
- There is no association.
! Look at the form first.
?? What does one point in a scatterplot show?
= the two values for one unit
- the mean of the two variables
- one value of $x$ and its frequency
- the correlation for one unit
! one unit, two variables
?? Which is a complete description?
= There is a moderate, negative, linear association between age and running speed, with one unusual point.
- The graph goes down.
- $r$ is negative, so age makes people slow.
- The points are linear and good.
! strength, direction, form, context, unusual points
?? All the values of $y$ are made larger by 10. What happens to $r$?
= It does not change.
- It increases by 10.
- It increases by 0.10.
- It is divided by 10.
! The pattern only moves up.
@@
hx=[2,3,3,4,5,6,6,7,8,9];hy=[34,30,31,28,27,22,24,20,17,14];hr=linreg(hx,hy)[2]
@@
\pr{The graph shows the age (years) and the resale price (hundreds of dollars) of 10 laptops of one kind. \par\smallskip{\centering<<scat(hx,hy,(0,10,2),(10,40,10),'Age','Price',w=3.8,h=2.2)>>\par}\smallskip (a) Describe the association in one full sentence. (b) A calculator gives $r=<<hr|2>>$. What does the sign tell you, and what does the size tell you? (c) A new point (9, 38) is added. How does it change the description?}{(a) There is a strong, negative, linear association between the age and the price of these laptops, with no unusual points. (b) The sign: older laptops tend to have lower prices. The size: near 1, so the linear association is strong. (c) There is now one unusual point: an old laptop with a high price. The association is weaker.}
\end{practice}
