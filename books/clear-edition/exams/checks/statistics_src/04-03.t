\input{exams/statistics/stat}
\topic{4.3}{Probability Rules: Complements and Unions}

\begin{definitions}
\defn{Sample space}{All the possible outcomes of a random process.}{}
\defn{Event}{A set of one or more outcomes.}{}
\defn{Complement}{All the outcomes that are \textbf{not} in the event. The complement of $A$ is written $A^C$.}{}
\defn{Intersection}{The outcomes in $A$ \textbf{and} in $B$, written $A\cap B$.}{}
\defn{Union}{The outcomes in $A$ \textbf{or} in $B$ or in both, written $A\cup B$.}{}
\defn{Mutually exclusive}{Two events that cannot happen at the same time. Then $P(A\cap B)=0$.}{}
\end{definitions}

\key{$P(A^C)=1-P(A)$ \qquad $P(A\cup B)=P(A)+P(B)-P(A\cap B)$. Subtract the overlap, because it was counted twice.}

\skill{Basic probabilities}
\ext{A bag has 5 green, 8 yellow, and 7 white buttons. One button is chosen at random. Find $P(\text{yellow})$.}{
Total: $5+8+7=<<20>>$ & Each button is equally likely.\\
$\frac{8}{20}=<<.4|2>>$ & Favorable outcomes divided by all outcomes}
\ext{The probability of rain tomorrow is 0.35. Find the probability of no rain.}{
$1-0.35=<<.65|2>>$ & The complement. The two probabilities add to 1.}
\ext{A store sells shirts in four sizes: $P(S)=0.20$, $P(M)=0.35$, $P(L)=0.30$. Find $P(XL)$.}{
$0.20+0.35+0.30=<<.85|2>>$ & \\
$1-0.85=<<.15|2>>$ & All the probabilities in a sample space add to 1.}
\ext{Which number cannot be a probability: 0, \; 1.2, \; 0.04, \; 1?}{
1.2 & A probability is from 0 to 1. Zero means impossible, and 1 means certain.}

\skill{Unions}
\extfig{Of the workers in an office, 60\% drink coffee, 45\% drink tea, and 25\% drink both. Find the probability that a worker chosen at random drinks coffee or tea.}{
$P(C\cup T)=P(C)+P(T)-P(C\cap T)$ & Write the rule.\\
$=0.60+0.45-0.25$ & The 25\% are in both circles, so they were counted twice.\\
$=<<.8|2>>$ & }{\begin{tikzpicture}[font=\scriptsize]\draw[navy,fill=tint](-.65,0)circle(1.05);\draw[orange,fill=orange!20,fill opacity=.6](.65,0)circle(1.05);\node at(-1.05,0){0.35};\node at(0,0){0.25};\node at(1.05,0){0.20};\node[navy] at(-1.2,1.15){coffee};\node[orange] at(1.2,1.15){tea};\draw(-2,-1.35)rectangle(2,1.4);\node at(1.6,-1.1){0.20};\end{tikzpicture}}
\ext{Use Example 5. Find the probability that a worker drinks neither.}{
$1-0.80=<<.2|2>>$ & ``Neither'' is the complement of ``coffee or tea''.}
\ext{Use Example 5. Find the probability that a worker drinks coffee but not tea.}{
$0.60-0.25=<<.35|2>>$ & Take the overlap away from the coffee circle.}
@@
T=[[60,30,10],[40,70,90]]
@@
\extfig{Of 300 visitors, find the probability that one chosen at random is an adult or came by bike.}{
$\frac{200}{300}+\frac{100}{300}-\frac{70}{300}$ & 70 adults on bikes are in both.\\
$=\frac{230}{300}\approx <<230/300|3>>$ & }{<<tab(['Child','Adult'],['Bus','Bike','Car'],T)>>}

\skill{Mutually exclusive events}
\ext{A visitor in Example 8 is chosen at random. Are ``bus'' and ``car'' mutually exclusive? Find $P(\text{bus or car})$.}{
Yes & Each visitor has one way of travel, so $P(\text{bus and car})=0$.\\
$\frac{100}{300}+\frac{100}{300}\approx <<2/3|3>>$ & There is no overlap to subtract.}
\ext{$P(A)=0.5$, $P(B)=0.3$, and $P(A\cup B)=0.7$. Are $A$ and $B$ mutually exclusive?}{
$P(A)+P(B)=<<.8|2z>>$ & If there were no overlap, the union would be 0.8.\\
$P(A\cap B)=0.8-0.7=<<.1|2z>>$ & Solve the rule for the overlap.\\
No, because $P(A\cap B)\ne 0$. & Give the reason with the number.}
\ext{Can $P(A)=0.7$ and $P(B)=0.5$ if $A$ and $B$ are mutually exclusive?}{
No. The sum is 1.2. & A union cannot have a probability greater than 1.}

\world{Language school, Morocco}{open-book}{Of the students at a language school, 70\% study French, 40\% study Spanish, and 5\% study neither. Find the probability that a student chosen at random studies both.}{$P(F\cup S)=1-0.05=0.95$. Then $P(F\cap S)=0.70+0.40-0.95=<<.15|2>>$.}
\storynote{In 1933 the Russian mathematician Andrey Kolmogorov wrote down three short rules from which the other rules of probability follow: no probability is negative, the whole sample space has probability 1, and the probabilities of events that do not overlap are added.}{Insurance companies use these rules to set the price for a house that can be hit by a flood, a fire, or both.}

\begin{practice}
>> $P(A)=0.62$. Find $P(A^C)$. || <<.38|2>>
>> $P(A)=0.4$, $P(B)=0.5$, $P(A\cap B)=0.2$. Find $P(A\cup B)$. || <<.7|1>>
>> $P(A)=0.3$, $P(B)=0.25$, and $A$ and $B$ are mutually exclusive. Find $P(A\cup B)$. || <<.55|2>>
>> $P(A\cup B)=0.9$, $P(A)=0.6$, $P(B)=0.5$. Find $P(A\cap B)$. || <<.2|1>>
>> A drawer has 6 black, 4 blue, and 10 gray socks. One is chosen at random. Find $P(\text{not gray})$. || <<.5|1>>
>> Blood types in a town: O 0.46, A 0.38, B 0.12. The only other type is AB. Find $P(AB)$. || <<.04|2>>
>> Of the homes on a street, 55\% have a cat, 30\% have a dog, and 10\% have both. Find $P(\text{cat or dog})$. || <<.75|2>>
>> In problem 7, find $P(\text{neither})$. || <<.25|2>>
>> In problem 7, find $P(\text{dog but not cat})$. || <<.2|2>>
>> Are ``the person is 15 years old'' and ``the person is an adult over 30'' mutually exclusive? || yes
>> Are ``the person is a doctor'' and ``the person is left-handed'' mutually exclusive? || No. A person can be both.
?? $P(A)=0.55$, $P(B)=0.35$, $P(A\cap B)=0.15$. What is $P(A\cup B)$?
= <<.75|2>>
- <<.9|2>>
- <<1.05|2>>
- <<.6|2>>
! $0.55+0.35-0.15$
?? In a school, 48\% play a sport, 30\% are in a club, and 12\% do both. What is the probability that a student does neither?
= <<1-.66|2>>
- <<.66|2>>
- <<.22|2>>
- <<.1|2>>
! $1-(0.48+0.30-0.12)$
?? Which pair of events is mutually exclusive for one person chosen at random?
= is under 18; is over 65
- is under 18; likes fish
- owns a car; owns a bicycle
- is a nurse; works at night
! One person cannot be in both age groups.
@@
Q=[[24,36],[56,84]]
@@
?? One book is chosen at random. What is the probability that it is new or a novel? \par\smallskip{\centering<<tab(['New','Used'],['Novel','Other'],Q)>>\par}
= <<116/200|2>>
- <<140/200|2>>
- <<24/200|2>>
- <<80/200|2>>
! $\frac{60+80-24}{200}$
?? $P(A)=0.8$ and $P(B)=0.6$. What is the smallest possible value of $P(A\cap B)$?
= 0.4
- 0
- 0.2
- 0.48
! The union cannot be more than 1, so the overlap is at least $0.8+0.6-1$.
?? $P(A\cup B)=0.64$ and $P(B)=0.24$. $A$ and $B$ are mutually exclusive. What is $P(A)$?
= <<.4|2>>
- <<.88|2>>
- <<.36|2>>
- <<.64|2>>
! $0.64-0.24$
?? The probability that a flight is late is 0.18, and the probability that it is full is 0.52. A student says that the probability of ``late or full'' is 0.70. When is this correct?
= only if no flight is both late and full
- always
- only if every late flight is full
- never
! The overlap must be 0.
?? The probabilities of the four outcomes of a random process are $x$, $2x$, $3x$, and 0.4. What is $x$?
= 0.1
- 0.6
- 0.2
- 0.06
! $6x=0.6$
>> $P(A)=0.35$ and $P(B)=0.45$, and they cannot happen together. Find $P(A\cup B)$. || 0.80
>> 60\% of homes have a garden, 40\% have a garage, and 25\% have both. Find $P(\text{garden or garage})$. || 0.75
>> The probability of snow is 0.15. Find the probability of no snow. || 0.85
>> At a clinic, 32\% of patients have a cough, 26\% have a fever, and 50\% have neither. (a) Find $P(\text{cough or fever})$. (b) Find $P(\text{cough and fever})$. (c) Are the two events mutually exclusive? Explain. || (a) $1-0.50=0.50$. (b) $0.32+0.26-0.50=<<.08|2>>$. (c) No, because the probability of both is 0.08, not 0.
\end{practice}
