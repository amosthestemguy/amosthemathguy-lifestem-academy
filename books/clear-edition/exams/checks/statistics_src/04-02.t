\input{exams/statistics/stat}
\topic{4.2}{Simulation and the Law of Large Numbers}

\begin{definitions}
\defn{Random process}{A process whose next result cannot be known, but whose possible results are known.}{}
\defn{Probability}{The proportion of times that an event happens in a very large number of trials. It is a number from 0 to 1.}{}
\defn{Simulation}{A way to copy a random process with random numbers, slips of paper, or a computer.}{}
\defn{Trial}{One run of the process.}{}
\defn{Law of large numbers}{As the number of trials gets larger, the simulated probability gets closer to the true probability.}{}
\end{definitions}

\key{A simulation has five steps. \textbf{1.}~Say what the random numbers mean. \textbf{2.}~Say what one trial is. \textbf{3.}~Say what you record. \textbf{4.}~Repeat many times. \textbf{5.}~Find the proportion of trials with the event.}

\skill{What a probability means}
\ext{The probability that a bus is late is 0.15. Interpret this number.}{
If we watch a very large number of buses, & Use ``a very large number''.\\
about 15\% of them will be late. & It is a proportion in the long run. It does not say what the next bus will do.}
\extfig{A seed grows with probability 0.7. The graph shows the proportion that grew after each new seed. What does it show?}{
At first, the proportion moves up and down a lot. & A few seeds can give any proportion.\\
After many seeds, it stays close to 0.7. & The law of large numbers}{\begin{tikzpicture}[font=\scriptsize]\draw[->](0,0)--(4.8,0);\draw[->](0,0)--(0,2.7);\node[below] at (0.92,0){100};\node[below] at (2.76,0){300};\node[below] at (4.60,0){500};\node[left] at (0,0.50){0.2};\node[left] at (0,1.00){0.4};\node[left] at (0,1.50){0.6};\node[left] at (0,2.00){0.8};\node[left] at (0,2.50){1};\draw[orange,dashed](0,1.75)--(4.6,1.75)node[above left]{0.7};\draw[navy,thick](0.009,2.500) -- (0.018,2.500) -- (0.028,2.500) -- (0.037,2.500) -- (0.046,2.500) -- (0.055,2.500) -- (0.064,2.500) -- (0.074,2.188) -- (0.083,2.222) -- (0.092,2.250) -- (0.101,2.273) -- (0.110,2.292) -- (0.120,2.308) -- (0.129,2.321) -- (0.138,2.333) -- (0.147,2.188) -- (0.156,2.206) -- (0.166,2.083) -- (0.175,2.105) -- (0.184,2.125) -- (0.193,2.143) -- (0.202,2.159) -- (0.212,2.065) -- (0.221,2.083) -- (0.230,2.100) -- (0.239,2.019) -- (0.248,2.037) -- (0.258,2.054) -- (0.267,1.983) -- (0.276,1.917) -- (0.331,2.014) -- (0.386,2.024) -- (0.442,1.979) -- (0.497,1.991) -- (0.552,2.000) -- (0.607,2.008) -- (0.662,2.014) -- (0.718,2.051) -- (0.773,2.024) -- (0.828,1.972) -- (0.883,1.979) -- (0.938,1.961) -- (0.994,1.944) -- (1.049,1.930) -- (1.104,1.917) -- (1.159,1.925) -- (1.214,1.913) -- (1.270,1.884) -- (1.325,1.875) -- (1.380,1.833) -- (1.435,1.811) -- (1.490,1.821) -- (1.546,1.830) -- (1.601,1.853) -- (1.656,1.847) -- (1.711,1.868) -- (1.766,1.875) -- (1.822,1.881) -- (1.877,1.863) -- (1.932,1.869) -- (1.987,1.863) -- (2.042,1.881) -- (2.098,1.875) -- (2.153,1.870) -- (2.208,1.865) -- (2.263,1.870) -- (2.318,1.865) -- (2.374,1.851) -- (2.429,1.837) -- (2.484,1.843) -- (2.539,1.848) -- (2.594,1.853) -- (2.650,1.866) -- (2.705,1.854) -- (2.760,1.850) -- (2.815,1.855) -- (2.870,1.859) -- (2.926,1.840) -- (2.981,1.844) -- (3.036,1.833) -- (3.091,1.830) -- (3.146,1.820) -- (3.202,1.818) -- (3.257,1.829) -- (3.312,1.826) -- (3.367,1.831) -- (3.422,1.835) -- (3.478,1.845) -- (3.533,1.849) -- (3.588,1.859) -- (3.643,1.856) -- (3.698,1.859) -- (3.754,1.857) -- (3.809,1.854) -- (3.864,1.851) -- (3.919,1.843) -- (3.974,1.840) -- (4.030,1.849) -- (4.085,1.847) -- (4.140,1.839) -- (4.195,1.831) -- (4.250,1.834) -- (4.306,1.832) -- (4.361,1.835) -- (4.416,1.828) -- (4.471,1.821) -- (4.526,1.814) -- (4.582,1.817);\node at (2.30,-.55){Number of seeds};\end{tikzpicture}}
\ext{Five seeds in a row did not grow. Is the next one more likely to grow?}{
No. The probability is still 0.7. & The seeds do not remember what happened before.\\
The law of large numbers is about many trials, not the next trial. & Later seeds do not make up for earlier ones.}

\skill{Plan a simulation}
\ext{A clinic finds that 30\% of patients miss their visit. There are 6 visits this morning. Describe a simulation to estimate the probability that 3 or more patients miss.}{
1. Use random digits 0 to 9. Let 0, 1, 2 mean ``misses'' and 3 to 9 mean ``comes''. & 3 of 10 digits is 30\%.\\
2. One trial: choose 6 digits, with repeats allowed. & One digit for each patient\\
3. Record the number of digits that are 0, 1, or 2. & \\
4. Do 500 trials. & More trials give a better estimate.\\
5. Divide the number of trials with 3 or more misses by 500. & This is the estimate.}
\ext{Use the plan in Example 4 with these digits for three trials: \; 418062 \; 739155 \; 201948}{
418062: the digits 1, 0, 2 miss & 3 misses: yes\\
739155: the digit 1 misses & 1 miss: no\\
201948: the digits 2, 0, 1 miss & 3 misses: yes}
\ext{An event has probability 0.42. How can you use random numbers for it?}{
Use whole numbers from 1 to 100. Let 1 to 42 mean ``happens'' and 43 to 100 mean ``does not''. & 42 of 100 numbers is 0.42.}
\ext{A box of cereal has one of 4 cards, all equally likely. A simulation finds how many boxes are needed to get all 4 cards. What is one trial?}{
Choose random numbers from 1 to 4, with repeats allowed, until all four numbers have come up. & Here the number of boxes is not fixed.\\
Record how many numbers were needed. & }

\skill{Read the results}
@@
S=[59,151,162,93,28,6,1]
@@
\extfig{The graph shows 500 trials of Example 4. Estimate the probability that 3 or more patients miss.}{
$<<S[3]>>+<<S[4]>>+<<S[5]>>+<<S[6]>>=<<sum(S[3:])>>$ & Add the trials with 3, 4, 5, and 6 misses.\\
$\frac{<<sum(S[3:])>>}{500}=<<sum(S[3:])/500|3>>$ & Divide by the number of trials.}{<<bars([str(i) for i in range(7)],S,180,60,'Number who miss','Trials',w=4.6,h=2.4)>>}
\ext{Use the graph. Would it be surprising for 5 or more of the 6 patients to miss?}{
$\frac{6+1}{500}=<<7/500|3>>$ & \\
Yes. It happened in only 1.4\% of the trials. & A small proportion means that the event is unusual if 30\% is right.}
\ext{Two students simulate the same event. One gets 0.24 with 50 trials, and the other gets 0.19 with 5,000 trials. Which should you trust more?}{
0.19 & More trials are usually closer to the true probability.}

\calc{Six random digits: \ky{randInt(0,9,6)}. Count the misses in one trial of Example 4 directly: \ky{randBin(6,0.3)}. For 100 trials at once: \ky{randBin(6,0.3,100)} \ky{STO} \ky{L1}.}
\world{Rain on the farm, Kenya}{cloud-with-rain}{It rains on 20\% of the days in a dry season. A farmer needs at least 2 days of rain in the next 7 days. Describe one trial of a simulation with digits 0 to 9.}{Let 0 and 1 mean rain and 2 to 9 mean no rain. One trial is 7 random digits, with repeats allowed. Count the digits 0 and 1. Record whether the count is 2 or more.}
\storynote{John Kerrich, a mathematician from South Africa, was held in a camp in Denmark during World War II. He tossed a coin 10,000 times and wrote down each result. He got 5,067 heads, a proportion of 0.5067.}{Weather centers run a computer model many times with small changes. The percent of runs with rain gives the chance of rain.}

\begin{practice}
>> The probability that a phone call is answered within 1 minute is 0.8. Interpret this number. || In a very large number of calls, about 80\% will be answered within 1 minute.
>> Of 250 trials, the event happened in 45. Estimate the probability. || <<45/250|2>>
>> Name the law: the proportion gets closer to the true probability as the number of trials grows. || the law of large numbers
>> An event has probability 0.6. Which random digits can stand for it? || any six of the ten digits, such as 0 to 5
>> An event has probability 0.05. Which numbers from 1 to 100 can stand for it? || any five numbers, such as 1 to 5
>> In a simulation, a student uses the digits 1 to 6 for ``yes'' and 7 to 9 for ``no''. The probability of ``yes'' should be 0.6. What is wrong? || The digit 0 is not used. $\frac69\approx 0.67$, not 0.6.
>> A machine makes a bad part with probability 0.1. The last 40 parts were good. What is the probability that the next part is bad? || 0.1
>> A shop has 12 orders. Each is late with probability 0.25. Describe one trial with random numbers from 1 to 4. || Let 1 mean ``late''. Choose 12 numbers from 1 to 4 with repeats allowed. Count the 1s.
>> Use digits 0 to 3 for ``sick'' (0.4). How many of 5 plants are sick in the trial 72039? || 3 (the digits 2, 0, 3)
>> Which gives a better estimate, 100 trials or 10,000 trials? || 10,000 trials
>> A simulated probability is 0.31 and the true probability is 0.30. Is the simulation wrong? || No. A simulation gives an estimate that varies.
@@
D=[8,34,61,54,30,10,3]
@@
?? In 200 trials of a simulation, the number of late trains out of 6 was counted. \par\smallskip{\centering<<bars([str(i) for i in range(7)],D,80,20,'Late trains','Trials',w=4.6,h=2)>>\par}\smallskip Estimate the probability that 4 or more trains are late.
= <<43/200|3>>
- <<30/200|3>>
- <<97/200|3>>
- <<13/200|3>>
! $\frac{30+10+3}{200}$
?? Which statement agrees with the law of large numbers?
= After 10,000 trials, the proportion is likely to be close to the probability.
- After 5 failures, a success is more likely.
- After 10 trials, the proportion must equal the probability.
- The count of successes gets closer to half of the trials.
! It speaks about the proportion in many trials.
?? A basketball player makes 70\% of free throws. Which plan simulates 5 free throws?
= Choose 5 digits from 0 to 9 with repeats allowed. Digits 0 to 6 mean ``makes''.
- Choose 5 digits from 0 to 9 with repeats allowed. Digits 0 to 7 mean ``makes''.
- Choose 5 different digits from 0 to 9. Digits 0 to 6 mean ``makes''.
- Choose 7 digits from 0 to 9 with repeats allowed. Digits 0 to 4 mean ``makes''.
! Seven digits stand for 70\%. Repeats are allowed because each throw has the same probability.
?? In a simulation with 400 trials, an event happened 6 times. Which statement is best?
= The event is unusual under the conditions of the simulation.
- The event is impossible.
- The event has probability exactly 0.015.
- The event will happen in the next 60 trials.
! $\frac{6}{400}=0.015$ is only an estimate, and it is small.
?? What is the purpose of repeating a simulation many times?
= to get an estimate close to the true probability
- to make the true probability larger
- to make the trials depend on each other
- to remove all chance from each trial
! The law of large numbers
?? A factory says that 90\% of its lamps last a year. In a sample of 20 lamps, 14 last. A simulation with 0.90 gives 14 or fewer in 11 of 1,000 trials. What does this suggest?
= The result is unlikely if 90\% is right, so the claim may be too high.
- The claim is right, because 14 is close to 20.
- The probability that the claim is right is 0.011.
- The sample must have been counted wrong.
! The value 0.011 is about the sample result if the claim is right.
?? A person says, ``It rained the last 4 days, so it must be dry tomorrow.'' What is the mistake?
= The person thinks that later results must make up for earlier ones.
- The person used too many days.
- The person should have used a census.
- Rain is not a random process.
! The law of large numbers does not say this.
?? A trial is ``choose random numbers from 1 to 5 until all five have come up''. What should be recorded?
= the number of numbers chosen
- the sum of the numbers
- the largest number
- the number of different numbers
! We want to know how many are needed.
>> An event happens in 36 of 400 trials. Estimate its probability. || 0.09
>> An event has probability 0.3. How many of the digits 0 to 9 should stand for it? || 3
>> A simulation of 500 days gives rain on 85 days. Estimate the probability of no rain. || 0.83
>> A museum knows that 45\% of its visitors buy something in the shop. Eight people enter together. (a) Describe a simulation to estimate the probability that 6 or more of them buy something. Include all five steps. (b) In 1,000 trials, 88 had 6 or more. Give the estimate. || (a) 1. Use numbers from 1 to 100. Let 1 to 45 mean ``buys''. 2. One trial: choose 8 numbers with repeats allowed. 3. Count the numbers from 1 to 45, and record whether the count is 6 or more. 4. Repeat 1,000 times. 5. Divide the number of trials with 6 or more by 1,000. (b) 0.088
\end{practice}
