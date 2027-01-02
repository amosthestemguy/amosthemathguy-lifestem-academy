\input{exams/statistics/stat}
\topic{4.4}{Conditional Probability and Tree Diagrams}

\begin{definitions}
\defn{Conditional probability}{The probability of $B$ when we know that $A$ has happened. It is written $P(B\mid A)$ and read ``the probability of $B$ given $A$''.}{}
\defn{Multiplication rule}{$P(A\cap B)=P(A)\cdot P(B\mid A)$}{}
\defn{Tree diagram}{A picture of a process in stages. Each branch has the probability of the next step.}{}
\end{definitions}

\key{$P(B\mid A)=\dfrac{P(A\cap B)}{P(A)}$. Divide by the probability of what you \textbf{know}. On a tree, multiply \textbf{along} the branches, and add the \textbf{ends} that you need.}

\skill{From a table}
@@
T=[[45,15],[35,105]]
@@
\extfig{The table shows 200 trees in a park. One tree is chosen at random. Find $P(\text{sick}\mid \text{oak})$.}{
We know the tree is an oak: 60 oaks. & ``Given oak'' means look only at the oak row.\\
Sick oaks: 45 & \\
$P(\text{sick}\mid\text{oak})=\frac{45}{60}=<<.75|2>>$ & }{<<tab(['Oak','Pine'],['Sick','Healthy'],T)>>}
\ext{Use the table. Find $P(\text{oak}\mid\text{sick})$.}{
$\frac{45}{80}\approx <<45/80|3>>$ & Now we know the tree is sick: 80 trees.\\
It is not the same as $P(\text{sick}\mid\text{oak})$. & The order matters.}

\skill{Use the formula}
\ext{$P(A)=0.4$ and $P(A\cap B)=0.1$. Find $P(B\mid A)$.}{
$P(B\mid A)=\frac{P(A\cap B)}{P(A)}$ & Write the formula.\\
$=\frac{0.1}{0.4}=<<.25|2>>$ & Divide by the probability of $A$, because $A$ is known.}
\ext{Of the customers of a shop, 30\% buy bread, and 12\% buy bread and milk. A customer buys bread. Find the probability that this customer also buys milk.}{
$P(\text{milk}\mid\text{bread})=\frac{0.12}{0.30}$ & We know: bread.\\
$=<<.4|2>>$ & 40\% of the bread buyers also buy milk.}
\ext{65\% of the applicants for a job are called. Of those who are called, 20\% get the job. Find the probability that an applicant is called and gets the job.}{
$P(\text{called}\cap\text{job})=0.65\times 0.20$ & Multiplication rule. ``Of those who are called'' shows a conditional probability.\\
$=<<.13|2>>$ & }

\skill{Tree diagrams}
\extfig{A factory has two machines. Machine A makes 60\% of the parts, and 3\% of its parts are bad. Machine B makes 40\%, and 8\% of its parts are bad. Draw a tree.}{
First branches: the machine & 0.60 and 0.40 add to 1.\\
Second branches: bad or good, \textbf{given} the machine & Each pair adds to 1.}{<<tree(('A','B'),('bad','good'),.6,.03,.08)>>}
\ext{Find the probability that a part is bad.}{
$P(\text{A and bad})=0.60(0.03)=<<.018|3>>$ & Multiply along the branches.\\
$P(\text{B and bad})=0.40(0.08)=<<.032|3>>$ & \\
$P(\text{bad})=0.018+0.032=<<.05|3>>$ & Add the two ends that say ``bad''.}
\ext{A part is bad. Find the probability that it came from machine B.}{
$P(\text{B}\mid\text{bad})=\frac{P(\text{B and bad})}{P(\text{bad})}$ & We know: bad.\\
$=\frac{0.032}{0.050}=<<.64|2>>$ & B makes only 40\% of the parts but 64\% of the bad parts.}

\skill{Medical tests}
\extfig{A disease is present in 2\% of a population. The test is positive for 95\% of people with the disease and for 6\% of people without it. Find $P(\text{positive})$.}{
$0.02(0.95)=<<.019|4>>$ & Has it, and positive\\
$0.98(0.06)=<<.0588|4>>$ & Does not have it, and positive\\
$P(+)=<<.0778|4>>$ & Add.}{<<tree(('sick','well'),('$+$','$-$'),.02,.95,.06)>>}
\ext{A person tests positive. Find the probability that the person has the disease.}{
$P(\text{sick}\mid +)=\frac{0.0190}{0.0778}\approx <<.019/.0778|3>>$ & Divide by $P(+)$.\\
Only about 24\% & Most people are well, so most of the positive tests come from well people.}
\ext{Show Example 10 with a table for 10,000 people.}{
Sick: 200. Positive: $0.95(200)=<<190>>$ & 2\% of 10,000\\
Well: 9,800. Positive: $0.06(9800)=<<588>>$ & \\
$\frac{190}{190+588}\approx <<190/778|3>>$ & Counts give the same answer.}

\world{Email filter, South Korea}{laptop}{A company finds that 30\% of its email is junk. The filter blocks 96\% of junk email and 1\% of good email. An email is blocked. Find the probability that it is junk.}{$P(\text{blocked})=0.30(0.96)+0.70(0.01)=0.288+0.007=<<.295|3>>$. $P(\text{junk}\mid\text{blocked})=\frac{0.288}{0.295}\approx <<.288/.295|3>>$.}
\storynote{Thomas Bayes was a minister in England who studied how to go from a result back to its cause. His work was published in 1763, two years after his death.}{Doctors, email filters, and search teams for lost ships use his idea to change a probability when new facts come in.}

\begin{practice}
>> $P(A)=0.5$ and $P(A\cap B)=0.2$. Find $P(B\mid A)$. || <<.4|1>>
>> $P(A)=0.7$ and $P(B\mid A)=0.3$. Find $P(A\cap B)$. || <<.21|2>>
>> $P(A\cap B)=0.18$ and $P(B)=0.24$. Find $P(A\mid B)$. || <<.75|2>>
@@
D=[[30,20],[10,90]]
@@
\pr{Use this table of 150 workers for problems 4 to 7. Find $P(\text{late}\mid\text{bus})$. \par\smallskip{\centering<<tab(['Bus','Car'],['Late','On time'],D)>>\par}}{$\frac{30}{50}=<<.6|2>>$}
>> \needstable{}Find $P(\text{bus}\mid\text{late})$. || $\frac{30}{40}=<<.75|2>>$
>> \needstable{}Find $P(\text{late})$. || $\frac{40}{150}\approx <<40/150|3>>$
>> \needstable{}Find $P(\text{late}\mid\text{car})$. || $\frac{10}{100}=<<.1|2>>$
>> 80\% of flights leave on time. Of those, 95\% arrive on time. Find the probability that a flight leaves and arrives on time. || $0.80(0.95)=<<.76|2>>$
>> On a tree, two branches start at the same point. One has probability 0.35. What does the other have? || <<.65|2>>
>> School X has 70\% of the students in a contest, and 10\% of them win a prize. School Y has 30\%, and 20\% of them win. Find $P(\text{prize})$. || $0.07+0.06=<<.13|2>>$
>> In problem 10, a student wins a prize. Find the probability that the student is from School Y. || $\frac{0.06}{0.13}\approx <<.06/.13|3>>$
?? $P(A)=0.6$, $P(B)=0.5$, and $P(A\cap B)=0.3$. What is $P(A\mid B)$?
= <<.6|2>>
- <<.5|2>>
- <<.3|2>>
- <<.8|2>>
! $\frac{0.3}{0.5}$
?? Of the patients of a clinic, 40\% are children. Of the children, 15\% have an allergy. Of the adults, 25\% do. What proportion of all patients have an allergy?
= <<.21|2>>
- <<.4|2>>
- <<.2|2>>
- <<.06|2>>
! $0.40(0.15)+0.60(0.25)$
?? In the clinic of question 13, a patient has an allergy. What is the probability that the patient is a child?
= <<.06/.21|3>>
- <<.15|3>>
- <<.06|3>>
- <<.4|3>>
! $\frac{0.06}{0.21}$
?? Which sentence describes $P(\text{rain}\mid\text{clouds})$?
= Of the days with clouds, the proportion with rain
- Of the days with rain, the proportion with clouds
- Of all days, the proportion with rain and clouds
- Of all days, the proportion with rain or clouds
! We know that there are clouds.
@@
G=[[18,42],[12,28]]
@@
?? One student is chosen at random. What is $P(\text{glasses}\mid\text{grade 12})$? \par\smallskip{\centering<<tab(['Grade 11','Grade 12'],['Glasses','No glasses'],G)>>\par}
= <<12/40|2>>
- <<12/30|2>>
- <<12/100|2>>
- <<40/100|3>>
! $\frac{12}{40}$: divide by the grade 12 total.
?? A test is positive for 90\% of people with a rare illness and for 5\% of people without it. Only 1\% of people have the illness. Why are most people who test positive well?
= The group without the illness is much larger, so 5\% of it is more people than 90\% of the ill group.
- The test is positive for only 5\% of ill people.
- The test is wrong for 90\% of ill people.
- The probabilities 0.90 and 0.05 do not add to 1.
! In 10,000 people: 90 ill and positive, 495 well and positive
?? Two cards with names are drawn without replacement from a box with 4 names of teachers and 6 names of students. What is the probability that both are teachers?
= $\frac{4}{10}\cdot\frac{3}{9}$
- $\frac{4}{10}\cdot\frac{4}{10}$
- $\frac{4}{10}+\frac{3}{9}$
- $\frac{4}{10}\cdot\frac{3}{10}$
! After one teacher is drawn, 3 of the 9 names left are teachers.
?? $P(B\mid A)=0.25$ and $P(A\cap B)=0.05$. What is $P(A)$?
= <<.2|2>>
- <<.0125|4>>
- <<.3|2>>
- 5
! $\frac{0.05}{0.25}$
>> $P(A\cap B)=0.12$ and $P(A)=0.30$. Find $P(B\mid A)$. || 0.40
>> 60\% of visitors buy a drink. Of those, 20\% buy a snack. Find $P(\text{drink and snack})$. || 0.12
>> $P(B)=0.8$ and $P(A\mid B)=0.25$. Find $P(A\cap B)$. || 0.20
>> At an airport, 5\% of bags hold a forbidden item. A scanner rings for 92\% of these bags and for 4\% of the other bags. (a) Draw a tree. (b) Find $P(\text{rings})$. (c) The scanner rings. Find the probability that the bag holds a forbidden item. (d) Interpret your answer. || (a) first branches 0.05 and 0.95; then 0.92 and 0.08, and 0.04 and 0.96. (b) $0.046+0.038=<<.084|3>>$. (c) $\frac{0.046}{0.084}\approx <<.046/.084|3>>$. (d) Of all the bags for which the scanner rings, about 55\% hold a forbidden item.
\end{practice}
