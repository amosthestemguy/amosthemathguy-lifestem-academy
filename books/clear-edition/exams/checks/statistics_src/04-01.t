\input{exams/statistics/stat}
\topic{4.1}{Two-Way Tables and Graphs}

\begin{definitions}
\defn{Two-way table}{A table of counts for two categorical variables.}{}
\defn{Joint relative frequency}{One inside cell divided by the \textbf{table total}.}{}
\defn{Marginal relative frequency}{A row total or a column total divided by the \textbf{table total}.}{}
\defn{Conditional relative frequency}{A cell divided by its own \textbf{row total} or \textbf{column total}.}{}
\defn{Association}{Two variables are associated if knowing one of them changes the proportions of the other.}{}
\end{definitions}

\key{The question tells you what to divide by. ``Of \emph{all} people'' means the table total. ``Of the \emph{adults}'' means the total for adults only.}

@@
T=[[60,30,10],[40,70,90]];R=['Child','Adult'];C=['Bus','Bike','Car']
@@
\skill{Read the table}
\extfig{The table shows how 300 visitors came to a museum. What proportion of all visitors are adults who came by bike?}{
Adults and bike: 70 & Find the row and the column.\\
All visitors: 300 & ``Of all visitors''\\
$\frac{70}{300}\approx <<70/300|3>>$ & A joint relative frequency}{<<tab(R,C,T)>>}
\ext{What proportion of all visitors came by bus?}{
Bus total: $60+40=100$ & Look at the bottom margin.\\
$\frac{100}{300}\approx <<1/3|3>>$ & A marginal relative frequency}
\ext{Of the children, what proportion came by bus?}{
Total children: 100 & ``Of the children'' means divide by the row total.\\
$\frac{60}{100}=<<.6|2>>$ & A conditional relative frequency}
\ext{Of the visitors who came by bus, what proportion are children?}{
$\frac{60}{100}=0.60$ & Divide by the bus total, which is also 100 here.\\
Of the visitors who came by car: $\frac{10}{100}=<<.1|2>>$ are children. & In most tables, the two directions give different answers.}

\skill{Compare the groups}
\ext{Make a table of conditional relative frequencies by age group.}{
Child: 0.60, 0.30, 0.10 & Divide the row by 100.\\
Adult: <<40/200|2>>, <<70/200|2>>, <<90/200|2>> & Divide the row by 200. Each row adds to 1.}
\ext{Are age group and way of travel associated? Explain.}{
Yes. The proportion who came by bus is 0.60 for children but only 0.20 for adults. & Compare \textbf{conditional} proportions, and give the numbers.}
\ext{There are more adults on bikes (70) than children on bikes (30). A student says, ``Adults are much more likely to bike.'' Is this right?}{
Not much more likely: 0.35 of adults and 0.30 of children. & The counts mislead, because there are twice as many adults.}
\ext{What would the table look like with no association?}{
Children and adults would have the same proportions for bus, bike, and car. & Then knowing the age group tells nothing about the way of travel.}

\skill{Three graphs}
\extfig{Make a side-by-side bar chart of the relative frequencies.}{
One pair of bars for each way of travel & One bar for each age group\\
The bus bars differ the most. & A large difference in height shows an association.}{<<bars(C,[.6,.3,.1],.7,.2,'','Proportion',w=4.2,h=2.3,vals2=[.2,.35,.45],key=('Child','Adult'))>>}
\extfig{Make a segmented bar chart.}{
Each bar has height 1. & One bar for each age group\\
Each bar is cut into the conditional proportions. & If the cuts are at different heights, there is an association.}{<<seg(R,T,C,w=2.8,h=2.6,widths=False)>>}
\extfig{Make a mosaic plot.}{
It is like a segmented bar chart, but the \textbf{width} of each bar shows the size of the group. & 200 adults, 100 children: the adult bar is twice as wide.\\
The area of each piece shows the joint relative frequency. & }{<<seg(R,T,C,w=2.8,h=2.6,widths=True)>>}

\skill{Fill in a table}
\ext{Of 250 workers, 100 work at night. Of the night workers, 35\% have children at home. Of the day workers, 48\% do. How many workers have children at home?}{
Night: $0.35(100)=<<35>>$ & Use the row total for each group.\\
Day: $0.48(150)=<<72>>$ & $250-100=150$ day workers\\
Total: $35+72=<<107>>$ & }

@@
W=[[84,36],[48,72]]
@@
\world{Mosquito nets, Ghana}{house}{In 240 homes, a nurse records whether the family uses nets and whether anyone had malaria this year. With nets: 36 of 120 homes had malaria. Without nets: 72 of 120. Compare. Is there an association?}{With nets, $\frac{36}{120}=0.30$ had malaria. Without nets, $\frac{72}{120}=0.60$. The proportions differ, so there is an association in these homes. The nurse did not assign the nets, so this does not prove cause.}
\storynote{In 1900 Karl Pearson published a way to test tables of counts. In the same years, the British statistician Udny Yule also studied how to measure association in two-way tables.}{Doctors read two-way tables to compare how often a treatment works in different groups of patients.}

@@
P=[[45,30,25],[27,63,90]];pr=['Small dog','Large dog'];pc=['Park','Yard','Street']
@@
\begin{practice}
>> In a table of 400 people, 88 are teachers who drive. Find the joint relative frequency. || <<88/400|2>>
>> In the same table, 160 people are teachers. Of the teachers, what proportion drive? || $\frac{88}{160}=<<88/160|2>>$
>> Which total do you use for ``of the people who drive, what proportion are teachers''? || the total number of people who drive
>> The rows of a table are towns A and B. In A, 30 of 50 people like tea. In B, 60 of 100 do. Is there an association between town and liking tea? || No. Both proportions are 0.60.
>> In a segmented bar chart, how tall is each bar? || 1 (or 100\%)
>> What does the width of a bar show in a mosaic plot? || the size of the group compared with the total
\pr{Use this table for problems 7 to 11. It shows where 280 dogs are walked. What proportion of all the dogs are large dogs walked in a yard? \par\smallskip{\centering<<tab(pr,pc,P)>>\par}}{$\frac{63}{280}=<<63/280|3>>$}
>> \needstable{}What proportion of all the dogs are walked in a park? || $\frac{72}{280}\approx <<72/280|3>>$
>> \needstable{}Of the small dogs, what proportion are walked in a park? || $\frac{45}{100}=0.45$
>> \needstable{}Of the large dogs, what proportion are walked in a park? || $\frac{27}{180}=0.15$
>> Is there an association between size and place? Give numbers. || Yes. 0.45 of small dogs and 0.15 of large dogs are walked in a park.
?? In a class of 30, 12 students play a sport. Of these 12, 9 walk to school. Of the other 18, 9 walk. What proportion of those who walk play a sport?
= <<9/18|2>>
- <<9/12|2>>
- <<9/30|2>>
- <<18/30|2>>
! 18 students walk, and 9 of them play a sport.
?? Which numbers must you compare to see if hair color and eye color are associated?
= the conditional relative frequencies of eye color for each hair color
- the joint relative frequencies of the largest cells
- the marginal relative frequencies of eye color and hair color
- the counts of people in each cell
! Compare the proportions inside each group.
?? In a segmented bar chart, the bars for three cities have cuts at the same heights. What does this show?
= City and the other variable are not associated in these data.
- The three cities have the same number of people.
- City and the other variable have a strong association.
- The three cities each have three categories.
! The conditional proportions are the same.
?? In a survey of 500 adults, the joint relative frequency of ``has a garden and owns a dog'' is 0.18. How many adults is this?
= 90
- 18
- 180
- 410
! $0.18\times 500$
?? In a mosaic plot, the bar for ``rural'' is one third as wide as the bar for ``city''. There are 480 people in all and only these two groups. How many are rural?
= 120
- 160
- 360
- 320
! The parts are 1 and 3, so rural is $\frac14$ of 480.
?? A drug helped 40 of 50 mild cases and 15 of 50 severe cases. Which statement is correct?
= Of the mild cases, 80\% were helped.
- Of the people who were helped, 80\% were mild cases.
- Of all the people, 80\% were helped.
- Of all the people, 80\% were mild cases that were helped.
! $\frac{40}{50}=0.80$. Of the 55 people who were helped, about 73\% were mild.
?? Of 200 workers, 120 are in sales, and 30\% of the sales workers travel. Of the others, 10\% travel. How many workers travel?
= 44
- 80
- 36
- 40
! $0.30(120)+0.10(80)=36+8$
?? Which graph shows both the group sizes and the conditional relative frequencies?
= mosaic plot
- segmented bar chart
- side-by-side boxplots
- histogram
! The widths show the sizes.
>> Of 80 adults, 32 swim. Of 50 teens, 25 swim. Which group has the larger proportion of swimmers? || teens: $0.50>0.40$
>> In a table of 200 people, 46 are nurses who drive. What proportion of all the people is this? || 0.23
>> 60 people ski, and 24 of them are over 40. Of the people who ski, what proportion are over 40? || 0.40
@@
M=[[72,48],[45,135]]
@@
\pr{A school asks 300 students if they have a job and if they feel tired. \par\smallskip{\centering<<tab(['Job','No job'],['Tired','Not tired'],M)>>\par}\smallskip (a) Find the proportion of students with a job who are tired, and the proportion of students without a job who are tired. (b) Is there an association? (c) Can the school say that jobs make students tired?}{(a) $\frac{72}{120}=0.60$; $\frac{45}{180}=0.25$. (b) Yes, because the proportions differ. (c) No. No treatment was assigned, so a confounding variable is possible.}
\end{practice}
