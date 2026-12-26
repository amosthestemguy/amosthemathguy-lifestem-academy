\input{exams/statistics/stat}
\topic{5.1}{Discrete Random Variables}

\begin{definitions}
\defn{Random variable}{A variable whose value is a number that comes from a random process. We write $X$ for the variable and $x$ for one value.}{}
\defn{Discrete random variable}{A random variable whose possible values can be listed, such as $0, 1, 2, 3$.}{}
\defn{Probability distribution}{A table, graph, or formula that gives every value of $X$ and its probability.}{}
\defn{Cumulative probability}{$P(X\le x)$: the probability of the value $x$ \textbf{or less}.}{}
\end{definitions}

\key{In a probability distribution, every probability is from 0 to 1, and all of them add to 1.}
@@
x=[0,1,2,3,4];p=[.1,.25,.3,.2,.15]
def pt(x,p,X='x'):return '{\\renewcommand{\\arraystretch}{1.2}\\begin{tabular}{|c|'+'c|'*len(x)+'}\\hline\\rowcolor{tint}$'+X+'$&'+'&'.join(map(str,x))+'\\\\\\hline$P('+X.upper()+'='+X+')$&'+'&'.join((show(q,'2') if not isinstance(q,str) else q) for q in p)+'\\\\\\hline\\end{tabular}}'
@@

\skill{Read a distribution}
\extfig{$X$ is the number of pets in a home chosen at random from a town. Find $P(X=2)$ and say what it means.}{
$P(X=2)=0.30$ & Read the table under 2.\\
30\% of the homes have exactly 2 pets. & Interpret it in context.}{{\footnotesize\setlength{\tabcolsep}{3pt}<<pt(x,p)>>}}
\ext{Show that the table is a probability distribution.}{
$0.10+0.25+0.30+0.20+0.15=<<sum(p)|2>>$ & The sum is 1, and each probability is from 0 to 1.}
\ext{Find the probability that a home has \textbf{at least} 3 pets.}{
$P(X\ge 3)=P(X=3)+P(X=4)$ & ``At least 3'' includes 3.\\
$=0.20+0.15=<<.35|2>>$ & }
\ext{Find the probability that a home has \textbf{more than} 1 pet.}{
$P(X>1)=1-P(X\le 1)$ & ``More than 1'' does not include 1.\\
$=1-(0.10+0.25)=<<.65|2>>$ & The complement is shorter here.}
\ext{Find $P(X\ge 3\mid X\ge 1)$ and interpret it.}{
$\frac{P(X\ge 3)}{P(X\ge 1)}=\frac{0.35}{0.90}\approx <<.35/.9|3>>$ & We know that the home has at least 1 pet.\\
Of the homes with a pet, about 39\% have at least 3. & }

\skill{Make a distribution}
\ext{$P(X=0)=0.2$, $P(X=1)=0.45$, $P(X=2)=k$, $P(X=3)=0.1$. These are all the values. Find $k$.}{
$0.2+0.45+0.1=<<.75|2>>$ & \\
$k=1-0.75=<<.25|2>>$ & The probabilities add to 1.}
\ext{Of 80 days, a shop had 0 complaints on 32 days, 1 on 28 days, and 2 on 20 days. Make an estimated distribution for the number of complaints on a day.}{
$P(0)=\frac{32}{80}=<<.4|2>>$ & Use relative frequencies.\\
$P(1)=\frac{28}{80}=<<.35|2>>$, \; $P(2)=\frac{20}{80}=<<.25|2>>$ & Check: they add to 1.}
\extfig{Two seeds are planted. Each grows with probability 0.8, independently. $X$ is the number that grow. Find the distribution.}{
$P(X=2)=0.8(0.8)=<<.64|2>>$ & Both grow.\\
$P(X=0)=0.2(0.2)=<<.04|2>>$ & Neither grows.\\
$P(X=1)=1-0.64-0.04=<<.32|2>>$ & Or $2(0.8)(0.2)$}{<<bars(['0','1','2'],[.04,.32,.64],.8,.2,'Number that grow','Probability',w=3.6,h=2.2)>>}

\skill{Describe the graph}
\extfig{Describe the shape of the distribution of the number of pets.}{
One peak at 2, about symmetric & Use the words for shape from Topic 1.4.\\
Values from 0 to 4 & }{<<bars(['0','1','2','3','4'],p,.4,.1,'Number of pets','Probability',w=4.4,h=2.2)>>}

\skill{Cumulative probability}
\ext{Make a cumulative table for the number of pets.}{
$P(X\le 0)=0.10$, \; $P(X\le 1)=0.35$, & Add from the left.\\
$P(X\le 2)=0.65$, \; $P(X\le 3)=0.85$, \; $P(X\le 4)=1.00$ & The last value is always 1.}
\ext{A cumulative table gives $P(X\le 5)=0.72$ and $P(X\le 4)=0.58$. Find $P(X=5)$.}{
$0.72-0.58=<<.14|2>>$ & Subtract to get one value.}

\world{Bicycle repair, Denmark}{person-biking}{$X$ is the number of bicycles that a shop repairs in an hour: $P(0)=0.15$, $P(1)=0.35$, $P(2)=0.30$, $P(3)=0.20$. Find the probability that the shop repairs at least one bicycle in an hour. Then find it for two hours in a row if the hours are independent.}{$P(X\ge 1)=1-0.15=0.85$. For both hours: $0.85^2\approx <<.85**2|3>>$.}
\storynote{In 1657 the Dutch scientist Christiaan Huygens printed one of the first books on probability. He showed how to find a fair average value for a process with an unknown result. This average is the subject of the next topic.}{Hospitals use the distribution of the number of patients in an hour to decide how many nurses to have.}

\begin{practice}
\pr{Use this table for problems 1 to 7. $X$ is the number of phone calls in a minute. Find $k$. \par\smallskip{\centering\footnotesize <<pt([0,1,2,3,4],[.24,.34,'$k$',.12,.05])>>\par}}{$k=<<.25|2>>$}
>> \needstable{}Find $P(X\ge 3)$. || <<.17|2>>
>> \needstable{}Find $P(X<2)$. || <<.58|2>>
>> \needstable{}Find $P(X\le 2)$. || <<.83|2>>
>> \needstable{}Find $P(1\le X\le 3)$. || <<.71|2>>
>> \needstable{}Find $P(X=4\mid X\ge 3)$. || $\frac{0.05}{0.17}\approx <<.05/.17|3>>$
>> \needstable{}Interpret $P(X=0)$ in context. || In 24\% of the minutes, there are no calls.
>> Can $0.5, 0.3, 0.3$ be the probabilities of a distribution with three values? || No. The sum is 1.1.
>> Is the time that a runner needs for a race a discrete random variable? || no; it can be any value in an interval (continuous)
>> $P(X\le 2)=0.64$ and $P(X\le 3)=0.89$. Find $P(X=3)$. || <<.25|2>>
>> $P(X\le 6)=0.93$. Find $P(X>6)$. || <<.07|2>>
?? $X$ takes the values 1, 2, 3, and 4 with $P(X=x)=\frac{x}{10}$. What is $P(X\ge 3)$?
= <<.7|1>>
- <<.3|1>>
- <<.4|1>>
- <<.6|1>>
! $\frac{3}{10}+\frac{4}{10}$
?? Which is a discrete random variable?
= the number of students absent tomorrow
- the exact weight of a puppy
- the time until a bus comes
- the color of the next car
! It can be counted. A color is not a number.
?? Which expression is the probability of ``at most 5''?
= $P(X\le 5)$
- $P(X<5)$
- $P(X\ge 5)$
- $1-P(X\le 5)$
! At most 5 means 5 or less.
?? A light works with probability 0.9. Two lights are independent, and $X$ is the number that work. What is $P(X=1)$?
= <<.18|2>>
- <<.09|2>>
- <<.81|2>>
- <<.9|2>>
! $2(0.9)(0.1)$
?? $P(X=0)=0.3$, $P(X=1)=0.5$, $P(X=2)=0.2$. $X$ is recorded on two independent days. What is the probability that both values are 1 or more?
= <<.49|2>>
- <<.7|2>>
- <<.25|2>>
- <<.91|2>>
! $0.7^2$
?? The graph shows the distribution of $X$. What is $P(X>2)$? \par\smallskip{\centering<<bars(['0','1','2','3','4'],[.35,.3,.2,.1,.05],.4,.1,'$x$','Probability',w=4.2,h=2)>>\par}
= <<.15|2>>
- <<.35|2>>
- <<.85|2>>
- <<.2|2>>
! $0.10+0.05$
?? What is the shape of the distribution in question 17?
= skewed right
- skewed left
- symmetric
- uniform
! The tail is on the right.
?? $P(X=1)=c$, $P(X=2)=2c$, $P(X=3)=5c$. These are all the values. What is $c$?
= <<.125|3z>>
- <<1/3|3>>
- <<.2|1>>
- 8
! $8c=1$
>> $P(X\le 4)=0.72$. Find $P(X\ge 5)$ if $X$ is a whole number. || 0.28
>> $X$ has $P(0)=0.4$, $P(1)=0.35$, and $P(2)=k$. Find $k$. || 0.25
>> Is the number of emails in a day a discrete random variable? || yes
>> A taxi can carry 1 to 4 riders. The probabilities for 1, 2, and 3 riders are 0.48, 0.27, and 0.15. (a) Find $P(X=4)$. (b) Find the probability of at least 2 riders. (c) There are at least 2 riders. Find the probability that there are 4. (d) Interpret your answer to (c). || (a) <<.1|2>>. (b) <<.52|2>>. (c) $\frac{0.10}{0.52}\approx <<.1/.52|3>>$. (d) Of the trips with at least 2 riders, about 19\% have 4 riders.
\end{practice}
