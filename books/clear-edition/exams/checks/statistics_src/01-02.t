\input{exams/statistics/stat}
\topic{1.2}{Tables and Graphs for One Categorical Variable}

\begin{definitions}
\defn{Frequency}{The number of units in a category. It is a count.}{}
\defn{Relative frequency}{The part of all the units that is in a category. It is a proportion or a percent.}{}
\defn{Bar chart}{A graph with one bar for each category. The height of the bar is the frequency or the relative frequency.}{}
\defn{Pie chart}{A circle cut into slices, one for each category. The area of a slice is the relative frequency.}{}
\end{definitions}

\key{$\text{relative frequency}=\dfrac{\text{frequency}}{\text{total}}$. \quad The relative frequencies always add to 1, or 100\%.}

\skill{Frequency and relative frequency tables}
@@
c=['Bus','Car','Walk','Bike'];v=[18,12,14,6];n=sum(v)
@@
\exfig{Fifty students say how they come to school: 18 bus, 12 car, 14 walk, 6 bike. Make a relative frequency table.}{
18+12+14+6=<<n>> & First find the total.\\
\text{Bus: }\fr{18}{50}=<<18/n|2>> & Count over total\\
\text{Car: }\fr{12}{50}=<<12/n|2>> & \\
\text{Walk: }\fr{14}{50}=<<14/n|2>> & \\
\text{Bike: }\fr{6}{50}=<<6/n|2>> & \\
0.36+0.24+0.28+0.12=1 & Check: they add to 1.}{<<tab(c,['Count','Rel. freq.'],[[str(a),show(a/n,'2')] for a in v],total=False)>>}
\ex{In a survey, 45 of 180 people choose tea. Find the relative frequency as a fraction, a decimal, and a percent.}{
\fr{45}{180}=\fr{1}{4}=<<45/180|2>>=<<45/180|0%>> & Four ways to say the same thing}
\ex{In a sample of 250 homes, 32\% heat with gas. How many homes is that?}{
0.32\times 250=<<.32*250>>\text{ homes} & Turn the percent into a decimal. Multiply by the total.}
\ex{A table shows relative frequencies 0.41, 0.27, 0.19, and one that is missing. Find it.}{
1-(0.41+0.27+0.19)=<<1-.41-.27-.19|2>> & All of them add to 1.}

\skill{Bar charts}
\exfig{Draw a bar chart of how the 50 students come to school.}{
\text{one bar for each category} & Leave gaps: the categories are separate.\\
\text{height}=\text{count} & Start the vertical axis at 0.\\
\text{order does not matter} & Categories have no natural order.}{<<bars(c,v,20,5,ylab='Students',w=4.6,h=2.4)>>}
@@
a=[30,45,15];b=[72,48,40];A1=sum(a);B1=sum(b)
@@
\exfig{A small clinic and a large hospital sort patients by how they arrived. Which place has the larger proportion of patients who came by car?}{
\text{Clinic: }\fr{45}{<<A1>>}=<<45/A1|2>> & The groups have different sizes.\\
\text{Hospital: }\fr{48}{<<B1>>}=<<48/B1|2>> & Use proportions, not counts.\\
\text{the clinic} & $0.50>0.30$, even though $45<48$}{<<tab(['Bus','Car','Walk'],['Clinic','Hospital'],[[x,y] for x,y in zip(a,b)])>>}
\exfig{The chart shows the same data as relative frequencies. Describe one difference between the two places.}{
\text{bus: }0.33\text{ and }0.45 & Compare the same category.\\
\multicolumn{2}{@{}p{.96\linewidth}@{}}{The hospital has a larger proportion of patients who came by bus (0.45) than the clinic (0.33).}}{<<bars(['Bus','Car','Walk'],[x/A1 for x in a],.6,.2,ylab='Relative frequency',w=4.4,h=2.3,vals2=[x/B1 for x in b],key=['Clinic','Hospital'])>>}

\skill{Pie charts}
\exfig{Find the angle of each slice in a pie chart for the 50 students.}{
\text{Bus: }0.36\times 360^\circ=<<.36*360|1z>>^\circ & A full turn is $360^\circ$.\\
\text{Car: }0.24\times 360^\circ=<<.24*360|1z>>^\circ & Relative frequency times 360\\
\text{Walk: }0.28\times 360^\circ=<<.28*360|1z>>^\circ & \\
\text{Bike: }0.12\times 360^\circ=<<.12*360|1z>>^\circ & Check: the sum is $360^\circ$.}{<<pie(c,v)>>}
\ex{A slice has an angle of $90^\circ$. What percent of the data is in that category?}{
\fr{90}{360}=<<90/360|0%>> & Angle over a full turn}

\skill{Use the display to support a claim}
\ext{A cook says, ``Most of our customers order soup.'' In a sample of 200 customers, 84 order soup, 66 order salad, and 50 order rice. Does the sample support the claim?}{
Soup: $\frac{84}{200}=<<84/200|2>>$ & Soup is the most common choice.\\
``Most'' means more than half. $0.42<0.50$ & Check the meaning of the word.\\
No. Soup is the most common order in the sample, but fewer than half of these customers order it. & Give the number and the context.}
\extfig{What makes this graph misleading?}{
The vertical axis starts at 40, not 0. & The bar for B looks 3 times as tall as the bar for A.\\
The real values are 44 and 52. & $52\div 44\approx <<52/44|2>>$. B is about 18\% larger.}{\begin{tikzpicture}\foreach \y/\t in {0/40,.7/44,1.4/48,2.1/52}{\draw[rulec](0,\y)--(3.2,\y);\node[left,font=\scriptsize] at (0,\y){\t};}\filldraw[fill=navy!45,draw=navy](.5,0)rectangle(1.2,.7);\filldraw[fill=navy!45,draw=navy](2,0)rectangle(2.7,2.1);\draw[side](0,0)--(3.2,0) (0,0)--(0,2.3);\node[below,font=\scriptsize] at (.85,0){A};\node[below,font=\scriptsize] at (2.35,0){B};\end{tikzpicture}}

\world{A bus company, Brazil}{bus}{A bus company asks 640 riders for their main complaint: 256 say late buses, 192 say crowded buses, 128 say high fares, 64 say other. Give each relative frequency. Which two complaints cover 70\% of the riders?}{$<<256/640|2>>$, $<<192/640|2>>$, $<<128/640|2>>$, $<<64/640|2>>$. Late buses and crowded buses: $0.40+0.30=0.70$.}
\storynote{William Playfair of Scotland published the first known bar chart in 1786 and the first known pie chart in 1801. Before him, trade figures were printed only as long tables.}{News sites, hospitals, and shops use bar charts so that people can compare groups in one look.}

\begin{practice}
@@
d=[24,36,12,8];D=sum(d)
@@
>> A shop sells 24 red, 36 blue, 12 green, and 8 white shirts. Find the total and the relative frequency of each color. || total <<D>>; red <<24/D|2>>, blue <<36/D|2>>, green <<12/D|2>>, white <<8/D|2>>
>> In problem 1, find the angle for blue in a pie chart. || $<<36/D*360>>^\circ$
>> Relative frequencies are 0.22, 0.35, 0.08, and one more. Find the missing one. || <<1-.22-.35-.08|2>>
>> In a sample of 640 people, 15\% are left-handed. How many people is that? || <<.15*640>>
>> A pie slice has an angle of $54^\circ$. What percent is it? || <<54/360|0%>>
>> A sample of 75 birds has 27 sparrows. Find the relative frequency of sparrows. || <<27/75|2>>
>> Why do the bars in a bar chart have gaps between them? || The categories are separate groups. They are not on a number line.
>> Class A has 9 of 20 students in a club. Class B has 12 of 30. Which class has the larger proportion in a club? || Class A: $<<9/20|2>>>0.40$
>> A table lists 40\%, 35\%, 20\%, and 10\% for four categories that do not overlap. What is wrong? || They add to <<40+35+20+10>>\%, not 100\%.
>> A sample of 90 dogs has 36 large, 30 medium, and the rest small. What percent are small? || $\frac{24}{90}\approx <<24/90|1%>>$
>> The vertical axis of a bar chart starts at 200. Why can this mislead a reader? || The heights no longer show the sizes. A small difference looks large.
?? A factory checks 400 lamps: 380 good, 12 cracked, 8 dark. What is the relative frequency of cracked lamps?
= <<12/400|2>>
- 0.12
- <<12/380|3>>
- 12
! $\frac{12}{400}$. Divide by the total, not by the good lamps.
?? A survey has 60 answers for yes and 90 for no. What proportion answered yes?
= <<60/150|2>>
- <<60/90|2>>
- 0.30
- <<90/150|2>>
! $\frac{60}{150}$
?? Which graph is right for the variable ``favorite sport''?
= a bar chart
- a histogram
- a stem-and-leaf plot
- a scatterplot
! Favorite sport is categorical.
?? School X has 300 students and 90 play music. School Y has 900 students and 180 play music. Which statement is true?
= The proportion who play music is larger in School X.
- The proportion who play music is larger in School Y.
- The number who play music is larger in School X.
- The two proportions are equal.
! $<<90/300|2>>$ and $<<180/900|2>>$
?? In a pie chart, two slices have angles of $120^\circ$ and $60^\circ$. The other slices hold 150 people. How many people are in the whole chart?
= <<150*2>>
- 180
- 200
- 330
! The two slices are $\frac{180}{360}$, one half. The other half is 150.
?? In a sample of 500 adults, 210 say A, 160 say B, and 130 say C. Which claim does the sample support?
= A is the most common answer, but fewer than half of the sample gave it.
- Most of the sample said A.
- More than one third of the sample said B.
- A was given twice as often as C.
! A is <<210/500|0%>>. B is <<160/500|0%>>, which is less than one third.
?? A bar chart shows relative frequencies for 250 shoppers. The bar for ``cash'' has height 0.18. How many shoppers paid with cash?
= <<.18*250>>
- 18
- 72
- 205
! $0.18\times 250$
?? Two towns have different numbers of people. Which display is best for comparing how people in the two towns travel to work?
= side-by-side bars of relative frequencies
- side-by-side bars of counts
- one pie chart of both towns together
- two histograms
! Relative frequencies remove the effect of the different sizes.
>> A category has 30 of 120 people. Find its angle in a pie chart. || $90^\circ$
>> 40\% of 350 workers are part-time. How many workers is that? || 140
>> Bus 18, train 27, car 45. Find the relative frequency of ``train''. || 0.30
\pr{Use the chart. (a)~How many trees are there in all? (b)~What proportion are pine? (c)~Does the chart support the claim that more than half of the trees are oak or pine? Explain.

\smallskip\centering<<bars(['Oak','Pine','Elm','Ash'],[30,20,25,15],30,10,ylab='Trees',w=4.6,h=2.2)>>}{(a) 90. (b) $\frac{20}{90}\approx <<20/90|3>>$. (c) Yes. $\frac{50}{90}\approx <<50/90|3>>$, which is more than 0.5.}
\end{practice}
