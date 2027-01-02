\input{exams/statistics/stat}
\topic{4.5}{Independent Events}

\begin{definitions}
\defn{Independent events}{Two events are independent if knowing that one happened does not change the probability of the other: $P(B\mid A)=P(B)$.}{}
\defn{Dependent events}{Events that are not independent.}{}
\defn{Multiplication rule for independent events}{$P(A\cap B)=P(A)\cdot P(B)$. Use it only for independent events.}{}
\end{definitions}

\key{To test for independence, compare $P(B\mid A)$ with $P(B)$. Equal: independent. Not equal: not independent. You may also compare $P(A\cap B)$ with $P(A)\cdot P(B)$.}

\skill{Test for independence}
@@
T=[[24,56],[36,84]];U=[[24,56],[51,69]]
@@
\extfig{Are ``adult'' and ``likes the park'' independent for these 200 people?}{
$P(\text{likes})=\frac{60}{200}=<<.3|2>>$ & For all the people\\
$P(\text{likes}\mid\text{adult})=\frac{24}{80}=<<.3|2>>$ & For adults only\\
They are equal, so the events are independent. & Being an adult does not change the probability.}{<<tab(['Adult','Child'],['Likes','Does not'],T)>>}
\ext{$P(A)=0.5$, $P(B)=0.4$, $P(A\cap B)=0.15$. Are $A$ and $B$ independent?}{
$P(A)\cdot P(B)=0.5(0.4)=<<.2|2>>$ & What the overlap would be with independence\\
$0.15\ne 0.20$ & Compare with the given overlap.\\
$A$ and $B$ are not independent. & Give the numbers as the reason.}
\ext{40\% of all homes in a town have a garden. Of the homes with children, 55\% have a garden. Are ``garden'' and ``children'' independent?}{
No. $P(\text{garden}\mid\text{children})=0.55$, but $P(\text{garden})=0.40$. & Homes with children are more likely to have a garden.}

\skill{Independent is not the same as mutually exclusive}
\ext{$P(A)=0.3$ and $P(B)=0.2$. Find $P(A\cap B)$ if the events are (a)~independent; (b)~mutually exclusive.}{
(a) $0.3(0.2)=<<.06|2>>$ & Independent: multiply.\\
(b) 0 & Mutually exclusive: they cannot happen together.}
\ext{Can two mutually exclusive events with probabilities greater than 0 be independent?}{
No. & If $A$ happens, then $B$ cannot happen.\\
So $P(B\mid A)=0$, which is not $P(B)$. & Knowing $A$ changes the probability of $B$.}

\skill{Multiply for independent events}
\ext{The probability that a light works for a year is 0.9. A room has 3 lights that work independently. Find the probability that all three work for a year.}{
$0.9\times 0.9\times 0.9=<<.9**3|3>>$ & Multiply, because the lights are independent.}
\ext{Use Example 6. Find the probability that \textbf{at least one} light stops working.}{
$1-P(\text{none stop})=1-P(\text{all work})$ & ``At least one'' is the complement of ``none''.\\
$=1-0.729=<<.271|3>>$ & This is much faster than adding every case.}
\ext{4\% of the eggs in a large shipment are broken. Six eggs are chosen at random. Find the probability that at least one is broken.}{
$1-0.96^6\approx 1-<<.96**6|4>>=<<1-.96**6|4>>$ & $P(\text{not broken})=0.96$ for each egg\\
The shipment is large, so we treat the eggs as independent. & Six eggs are far less than 10\% of the shipment.}
\ext{A box holds 10 pens, and 3 do not write. You take 2 pens without replacement. Are the two pens independent? Find the probability that both do not write.}{
No. After one pen is taken, the box has changed. & Use a conditional probability for the second pen.\\
$\frac{3}{10}\times\frac{2}{9}=\frac{6}{90}\approx <<6/90|3>>$ & Do not use $0.3^2$ here.}
\ext{A pump works with probability 0.95. A backup pump works with probability 0.90. They are independent. Find the probability that at least one works.}{
$P(\text{both fail})=0.05(0.10)=<<.005|3>>$ & \\
$1-0.005=<<.995|3>>$ & }

\skill{Is independence reasonable?}
\ext{The probability that a home loses power in a storm is 0.1. Is the probability that two homes on the same street both lose power equal to 0.01?}{
Probably not & Homes on one street share the same power line.\\
If one loses power, the other is more likely to lose it. & Multiply only when one event gives no information about the other.}

\world{Rescue radios, Nepal}{satellite-antenna}{A climbing team carries 3 radios. In deep cold, each works with probability 0.85, independently. Find the probability that at least one radio works.}{All three fail with probability $0.15^3=<<.15**3|6>>$. So the probability that at least one works is $1-0.003375\approx <<1-.15**3|4>>$.}
\storynote{In 1713 the book \emph{Ars Conjectandi} by Jakob Bernoulli was printed, eight years after he died. It studied independent trials that each succeed or fail, and it gave the first proof of a law of large numbers.}{Airplanes carry more than one copy of important systems, so that one failure does not stop the flight.}

\begin{practice}
>> $A$ and $B$ are independent, $P(A)=0.6$, $P(B)=0.5$. Find $P(A\cap B)$. || <<.3|1>>
>> $A$ and $B$ are independent and $P(B)=0.35$. Find $P(B\mid A)$. || <<.35|2>>
>> $P(A)=0.2$, $P(B)=0.7$, $P(A\cap B)=0.14$. Are $A$ and $B$ independent? || Yes. $0.2(0.7)=0.14$
>> $P(A)=0.5$, $P(B)=0.6$, $P(B\mid A)=0.4$. Are $A$ and $B$ independent? || No. $0.4\ne 0.6$
>> A key opens a door with probability 0.8 on each try, independently. Find the probability that it fails twice. || $0.2^2=<<.04|2>>$
>> In problem 5, find the probability that it opens at least once in two tries. || <<.96|2>>
>> 15\% of the people in a city are left-handed. Four people are chosen at random. Find the probability that none is left-handed. || $0.85^4\approx <<.85**4|3>>$
>> In problem 7, find the probability that at least one is left-handed. || <<1-.85**4|3>>
>> A drawer has 5 red and 5 blue socks. Two are taken without replacement. Find the probability that both are red. || $\frac{5}{10}\cdot\frac{4}{9}\approx <<20/90|3>>$
>> $A$ and $B$ are independent, $P(A)=0.4$, $P(B)=0.5$. Find $P(A\cup B)$. || $0.4+0.5-0.2=<<.7|1>>$
>> $P(A)=0.3$, $P(B)=0.4$, $P(A\cup B)=0.7$. Are $A$ and $B$ mutually exclusive? Are they independent? || mutually exclusive: yes, the overlap is 0; independent: no, $0\ne 0.12$
?? $A$ and $B$ are independent. $P(A)=0.25$ and $P(A\cap B)=0.10$. What is $P(B)$?
= <<.4|2>>
- <<.15|2>>
- <<.35|2>>
- <<.025|3>>
! $\frac{0.10}{0.25}$
?? Each of 5 seeds grows with probability 0.7, independently. What is the probability that at least one does \emph{not} grow?
= $1-0.7^5$
- $0.3^5$
- $1-0.3^5$
- $5(0.3)$
! The complement is ``all five grow''.
@@
V=[[30,20],[90,60]]
@@
?? Are ``has a car'' and ``works downtown'' independent for these 200 people? \par\smallskip{\centering<<tab(['Downtown','Not downtown'],['Car','No car'],V)>>\par}
= Yes, because $\frac{30}{50}=\frac{120}{200}$.
- No, because $\frac{30}{50}\ne\frac{30}{120}$.
- No, because $30\ne 90$.
- Yes, because $30+20=50$.
! Both proportions are 0.60.
?? Events $A$ and $B$ are mutually exclusive with $P(A)=0.4$ and $P(B)=0.3$. Which is true?
= $P(B\mid A)=0$
- $P(B\mid A)=0.3$
- $P(A\cap B)=0.12$
- $A$ and $B$ are independent.
! They cannot happen together.
?? A bridge has two alarm systems that work independently with probabilities 0.9 and 0.8. What is the probability that at least one works?
= <<.98|2>>
- <<.72|2>>
- <<1.7|2>>
- <<.85|2>>
! $1-0.1(0.2)$
?? 60\% of voters support a plan. Of voters under 30, 60\% support it. What does this tell us?
= Support and being under 30 are independent.
- Support and being under 30 are mutually exclusive.
- 60\% of the supporters are under 30.
- 36\% of voters are under 30.
! $P(\text{support}\mid\text{under 30})=P(\text{support})$
?? In which case is it wrong to multiply $P(A)\cdot P(B)$ to get $P(A\cap B)$?
= $A$: a brother has blue eyes; $B$: his sister has blue eyes.
- $A$: it rains in Lima today; $B$: a train in Rome is late today.
- $A$: one random adult in a large city is a nurse; $B$: another random adult there is a nurse.
- $A$: a random digit is 7; $B$: the next random digit is 7.
! A brother and a sister have the same parents, so the events are not independent.
?? A machine has 4 parts. Each works with probability 0.98, independently. The machine works only if all the parts work. What is the probability that it works?
= <<.98**4|3>>
- 0.980
- <<4*.98/4-.08|3>>
- <<1-.02**4|3>>
! $0.98^4$
>> A lamp works with probability 0.9. Two lamps are independent. Find the probability that both work. || 0.81
>> $A$ and $B$ are independent, $P(A)=0.3$, $P(B)=0.6$. Find $P(A\mid B)$. || 0.3
>> $P(A\mid B)=0.45$ and $P(A)=0.45$. Are $A$ and $B$ independent? || yes
>> A store knows that 8\% of its online orders are sent back. Three orders are chosen at random. (a) Find the probability that none is sent back. (b) Find the probability that at least one is sent back. (c) The three orders are all from the same customer. Does your method still work? Explain. || (a) $0.92^3\approx <<.92**3|3>>$. (b) $1-0.779\approx <<1-.92**3|3>>$. (c) Perhaps not. One customer may send back more or fewer orders than others, so the orders may not be independent.
\end{practice}
