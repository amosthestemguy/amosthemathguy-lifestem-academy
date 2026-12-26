\input{exams/statistics/stat}
\topic{7.4}{Expected Counts and the Chi-Square Statistic}

\begin{definitions}
\defn{Observed count}{A count in the data.}{}
\defn{Expected count}{The count that we would expect in a cell if $H_0$ is true:\newline expected $=\dfrac{(\text{row total})(\text{column total})}{\text{table total}}$}{}
\defn{Chi-square statistic}{$\chi^2=\sum\dfrac{(\text{observed}-\text{expected})^2}{\text{expected}}$. Say ``kai square''. It measures how far the data are from $H_0$.}{}
\defn{Degrees of freedom}{$df=(\text{rows}-1)(\text{columns}-1)$}{}
\end{definitions}

\key{If the observed counts are close to the expected counts, $\chi^2$ is small. A large $\chi^2$ is evidence against $H_0$. The $p$-value is always the area to the \textbf{right}.}

@@
T=[[50,30,20],[40,60,50]];E=expected(T);X,df,P=chi2(T);R=['Young','Old'];C=['Red','Blue','Green']
@@
\skill{Expected counts}
\extfig{The table shows the favorite color of 250 people. Find the expected count for ``young and red''.}{
Row total 100, column total 90 & Find the margins.\\
$\frac{100(90)}{250}=<<E[0][0]|1>>$ & Divide by the table total.\\
Do not round to a whole number. & An expected count is an average.}{<<tab(R,C,T)>>}
\ext{Why does this formula work?}{
90 of the 250 people chose red: the proportion is <<90/250|2>>. & If age makes no difference, this proportion holds in each row.\\
$100(0.36)=<<36>>$ & 36\% of the 100 young people}
\extfig{Find all the expected counts.}{
Young: $36$, $36$, $28$ & Each row and column has the same total as before.\\
Old: $54$, $54$, $42$ & $90-36$, $90-36$, $70-28$}{<<tab(R,C,E,fmt='0')>>}

\skill{The statistic}
@@
t=[(T[i][j]-E[i][j])**2/E[i][j] for i in range(2) for j in range(3)]
@@
\ext{Find $\chi^2$ for the table.}{
$\frac{(50-36)^2}{36}=<<t[0]|3>>$, \; $\frac{(30-36)^2}{36}=<<t[1]|3>>$ & One part for each cell\\
$\frac{(20-28)^2}{28}=<<t[2]|3>>$, \; $\frac{(40-54)^2}{54}=<<t[3]|3>>$ & Divide by the \textbf{expected} count.\\
$\frac{(60-54)^2}{54}=<<t[4]|3>>$, \; $\frac{(50-42)^2}{42}=<<t[5]|3>>$ & \\
$\chi^2\approx <<X|2>>$ & Add all six parts.}
\ext{Which cell adds the most to $\chi^2$? What does this tell you?}{
Young and red: <<t[0]|3>> & The largest part\\
More young people chose red (50) than expected (36). & Compare observed with expected.}
\ext{Find the degrees of freedom.}{
$(2-1)(3-1)=<<2>>$ & Do not count the ``Total'' row or column.}

\skill{Chi-square distributions}
\extfig{How does the shape change with the degrees of freedom?}{
All values are 0 or more. & Squares are never negative.\\
The curves are skewed right. & With more degrees of freedom, the peak moves right, and the skew is weaker.}{<<curves([('x',2,'navy','$df=2$','(1.15,1.6)'),('x',4,'orange','$df=4$','(2.0,.95)'),('x',8,'black!60','$df=8$','(3.55,.62)')],0,16,w=4.8,h=2.1,step=4)>>}
\extfig{Find the $p$-value for $\chi^2=<<X|2>>$ with $df=2$.}{
$P(\chi^2\ge <<X|2>>)\approx <<P|4>>$ & Right area, from a calculator\\
Table: for $df=2$, <<invchi(.999,2)|2>> has area 0.001 to the right. & $<<X|2>>$ is greater than 13.82, so the $p$-value is less than 0.001.}{<<chicurve(2,X,20,5,w=4.8)>>}
\ext{Use a table with $df=3$: areas 0.05 and 0.025 have the values <<invchi(.95,3)|2>> and <<invchi(.975,3)|2>>. What is the $p$-value for $\chi^2=8.60$?}{
$7.81<8.60<9.35$ & Find the two values around it.\\
The $p$-value is between 0.025 and 0.05. & A calculator gives <<chicdf(8.6,INF,3)|3>>.}

\skill{Condition}
\ext{A chi-square test needs all the \textbf{expected} counts to be greater than 5. The observed counts in a table are 3, 27, 9, 21, with expected counts 6, 24, 6, 24. Is the condition met?}{
Yes. The smallest expected count is 6. & Look at the expected counts, not the observed count of 3.}

\calc{$p$-value: \ky{2nd} \ky{VARS}, \ky{8:}$\chi^2$\ky{cdf(}, then \ky{(<<X|2>>,1E99,2)}: lower, upper, $df$. For the whole test, put the counts in matrix \ky{[A]}: \ky{2nd} $x^{-1}$, \ky{EDIT}. The next topic shows the test.}
@@
Tw=[[30,20],[20,30]];Ew=expected(Tw);Xw,dw,Pw=chi2(Tw)
@@
\world{Fishing boats, Iceland}{fish}{Of 50 boats in the north, 30 use a new net. Of 50 boats in the south, 20 do. Find the expected counts and $\chi^2$.}{Totals: 50 boats use the new net, and 50 do not. Each expected count is $\frac{50(50)}{100}=25$. $\chi^2=4\cdot\frac{5^2}{25}=<<Xw|0>>$ with $df=1$. The $p$-value is about <<Pw|3>>.}
\storynote{Karl Pearson described the chi-square test in 1900. In 1922 Ronald Fisher corrected the rule for the degrees of freedom in two-way tables.}{Biologists use the chi-square statistic to see if two features of a plant are passed on together.}

@@
Q=[[20,30],[40,10]];QE=expected(Q);QX,qd,qp=chi2(Q)
S=[[25,35,40],[35,45,20]];SE_=expected(S);SX,sd_,sp=chi2(S)
@@
\begin{practice}
>> The row total is 60, the column total is 45, and the table total is 180. Find the expected count. || <<15>>
>> A table has 4 rows and 3 columns. Find $df$. || <<6>>
>> A cell has observed count 18 and expected count 12. Find its part of $\chi^2$. || $\frac{36}{12}=<<3>>$
\pr{Use this table for problems 4 to 7. Find the expected count for ``home and yes''. \par\smallskip{\centering<<tab(['Home','Office'],['Yes','No'],Q)>>\par}}{$\frac{50(60)}{100}=<<QE[0][0]|0>>$}
>> \needstable{}Find the other three expected counts. || home, no: 20; office, yes: 30; office, no: 20
>> \needstable{}Find $\chi^2$. || $3.333+5+3.333+5\approx <<QX|2>>$
>> \needstable{}Find $df$ and the $p$-value. || 1; about <<qp|5>>
>> Can $\chi^2$ be negative? || No. It is a sum of squares divided by positive numbers.
>> All the observed counts are equal to the expected counts. Find $\chi^2$. || 0
>> $\chi^2=5.2$ and $df=2$. Find the $p$-value with a calculator. || <<chicdf(5.2,INF,2)|3>>
>> $\chi^2=5.2$ and $df=4$. Is the $p$-value larger or smaller than in problem 10? || larger (<<chicdf(5.2,INF,4)|3>>)
?? In a table with 300 people, 120 are from Town A and 90 like the plan. If town and opinion are not associated, how many people from Town A are expected to like the plan?
= 36
- 90
- 40
- 30
! $\frac{120(90)}{300}$
?? A two-way table has 5 rows and 2 columns, without the totals. What is $df$?
= 4
- 10
- 7
- 18
! $(5-1)(2-1)$
?? Which gives the strongest evidence against $H_0$?
= $\chi^2=12$ with $df=2$
- $\chi^2=12$ with $df=6$
- $\chi^2=3$ with $df=2$
- $\chi^2=3$ with $df=6$
! The $p$-values are about <<chicdf(12,INF,2)|3>>, <<chicdf(12,INF,6)|3>>, <<chicdf(3,INF,2)|3>>, and <<chicdf(3,INF,6)|3>>.
?? What does an expected count tell us?
= the count we expect in the cell if $H_0$ is true
- the count we expect if $H_a$ is true
- the smallest count that is allowed
- the count in the next sample
! It is found from the totals, with no association.
?? A cell has observed count 9 and expected count 16. What is its part of $\chi^2$?
= <<49/16|2>>
- <<49/9|2>>
- <<7/16|2>>
- $-0.44$
! $\frac{(9-16)^2}{16}$
?? Which condition about counts is needed for a chi-square test?
= All the expected counts are greater than 5.
- All the observed counts are greater than 5.
- All the expected counts are at least 30.
- The table total is less than 10.
! Check the expected counts.
?? The test statistic is $\chi^2=9.8$ with $df=4$. The table shows the areas 0.05 at 9.49 and 0.025 at 11.14. What is the $p$-value?
= between 0.025 and 0.05
- between 0.05 and 0.10
- less than 0.025
- 0.975
! $9.49<9.8<11.14$
?? Which describes a chi-square distribution with a small number of degrees of freedom?
= skewed right, with values of 0 or more
- symmetric with center 0
- skewed left, with values of 0 or more
- uniform
! The tail is on the right.
>> A row has total 50, a column has total 80, and all the counts add to 200. Find the expected count. || 20
>> A cell has observed count 30 and expected count 24. Find its part of $\chi^2$. || 1.5
>> A two-way layout has 3 rows and 5 columns. Find $df$ for a chi-square test. || 8
\pr{A shop records how 200 customers pay. \par\smallskip{\centering<<tab(['Morning','Evening'],['Cash','Card','Phone'],S)>>\par}\smallskip (a) Find the expected counts. (b) Find $\chi^2$ and $df$. (c) Find the $p$-value. (d) Which cells add the most to $\chi^2$?}{(a) each row: 30, 40, 30. (b) $\chi^2=2\left(\frac{25}{30}+\frac{25}{40}+\frac{100}{30}\right)\approx <<SX|2>>$; $df=<<sd_>>$. (c) about <<sp|4>>. (d) the two cells for phone: more in the morning and fewer in the evening than expected}
\end{practice}
