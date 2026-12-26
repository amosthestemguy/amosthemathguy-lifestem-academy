\input{exams/statistics/stat}
\topic{5.7}{Sampling Distributions and the Central Limit Theorem}

\begin{definitions}
\defn{Sampling distribution}{The distribution of a statistic for \textbf{all possible samples} of the same size from a population.}{}
\defn{Randomization distribution}{The values of a statistic from many simulated random assignments, made as if the treatment has no effect.}{}
\defn{Central limit theorem (CLT)}{If the sample size is large and the values are independent, the sampling distribution of the sample \textbf{mean} is approximately normal, for any shape of the population.}{}
\end{definitions}

\key{Keep three distributions apart: the \textbf{population} (all the values), one \textbf{sample} (the data you have), and the \textbf{sampling distribution} (the statistic from every possible sample).}

@@
from itertools import combinations
P=[2,4,6,10,13];S=[mean(c) for c in combinations(P,2)]
@@
\skill{Build a sampling distribution}
\ext{A small population has the values 2, 4, 6, 10, 13. List all the samples of size 2 without replacement, and find each mean.}{
(2,4) 3 \; (2,6) 4 \; (2,10) 6 \; (2,13) 7.5 & There are $\binom52=10$ samples.\\
(4,6) 5 \; (4,10) 7 \; (4,13) 8.5 & \\
(6,10) 8 \; (6,13) 9.5 \; (10,13) 11.5 & Each sample has its own mean.}
\extfig{Draw the sampling distribution of the sample mean. Compare its center with the population mean.}{
Mean of the 10 sample means: $\frac{70}{10}=<<mean(S)|0>>$ & \\
Population mean: $\frac{35}{5}=<<mean(P)|0>>$ & They are equal.\\
The sample means vary less than the population. & From 3 to 11.5, not from 2 to 13}{<<dot(S,2,13,1,'Sample mean',w=4.8)>>}

\skill{Three different distributions}
\ext{A city has 40,000 homes. A worker takes a random sample of 50 homes and records the water used. Match: (a)~population distribution, (b)~distribution of the sample, (c)~sampling distribution of the mean.}{
(a) the water used by all 40,000 homes & \\
(b) the water used by the 50 homes in the sample & This looks like the population.\\
(c) the means from all possible samples of 50 homes & We see only one of these means.}
\ext{Can we list the full sampling distribution in Example 3?}{
No. There are far too many samples. & We take many random samples by computer, or we use a theorem.}

\skill{The central limit theorem}
\extfig{A population is strongly skewed right. The curves show the sampling distribution of the mean for $n=2$, $n=10$, and $n=40$. What happens?}{
As $n$ gets larger, the shape gets closer to normal. & This is the central limit theorem.\\
The curve also gets narrower. & Means of large samples vary less.}{\begin{tikzpicture}[font=\scriptsize]\draw[side](0,0)--(4.6,0);\draw[side](1.437,.05)--(1.437,-.05)node[below,black]{$\mu$};\draw[navy,thick] plot coordinates{(0.000,0.000)(0.057,0.144)(0.115,0.265)(0.172,0.368)(0.230,0.452)(0.287,0.522)(0.345,0.578)(0.402,0.623)(0.460,0.657)(0.517,0.682)(0.575,0.700)(0.632,0.711)(0.690,0.716)(0.747,0.716)(0.805,0.711)(0.862,0.704)(0.920,0.693)(0.977,0.680)(1.035,0.664)(1.092,0.647)(1.150,0.629)(1.208,0.610)(1.265,0.590)(1.322,0.569)(1.380,0.548)(1.438,0.527)(1.495,0.506)(1.552,0.485)(1.610,0.464)(1.667,0.444)(1.725,0.424)(1.782,0.404)(1.840,0.385)(1.897,0.367)(1.955,0.349)(2.012,0.331)(2.070,0.315)(2.127,0.299)(2.185,0.283)(2.242,0.268)(2.300,0.254)(2.357,0.240)(2.415,0.227)(2.472,0.215)(2.530,0.203)(2.587,0.192)(2.645,0.181)(2.702,0.170)(2.760,0.161)(2.817,0.151)(2.875,0.143)(2.932,0.134)(2.990,0.126)(3.047,0.119)(3.105,0.112)(3.162,0.105)(3.220,0.099)(3.277,0.093)(3.335,0.087)(3.393,0.082)(3.450,0.077)(3.507,0.072)(3.565,0.068)(3.622,0.064)(3.680,0.060)(3.737,0.056)(3.795,0.052)(3.852,0.049)(3.910,0.046)(3.967,0.043)(4.025,0.040)(4.082,0.038)(4.140,0.035)(4.197,0.033)(4.255,0.031)(4.312,0.029)(4.370,0.027)(4.427,0.025)(4.485,0.024)(4.542,0.022)(4.600,0.021)};\node[navy,anchor=west] at (2.55,0.55){$n=2$};\draw[orange,thick] plot coordinates{(0.000,0.000)(0.057,0.000)(0.115,0.000)(0.172,0.000)(0.230,0.000)(0.287,0.002)(0.345,0.006)(0.402,0.017)(0.460,0.038)(0.517,0.074)(0.575,0.129)(0.632,0.204)(0.690,0.299)(0.747,0.411)(0.805,0.537)(0.862,0.670)(0.920,0.803)(0.977,0.929)(1.035,1.041)(1.092,1.136)(1.150,1.208)(1.208,1.256)(1.265,1.280)(1.322,1.280)(1.380,1.258)(1.438,1.218)(1.495,1.162)(1.552,1.094)(1.610,1.017)(1.667,0.935)(1.725,0.850)(1.782,0.766)(1.840,0.683)(1.897,0.604)(1.955,0.530)(2.012,0.461)(2.070,0.398)(2.127,0.341)(2.185,0.291)(2.242,0.246)(2.300,0.207)(2.357,0.174)(2.415,0.145)(2.472,0.120)(2.530,0.099)(2.587,0.081)(2.645,0.066)(2.702,0.054)(2.760,0.044)(2.817,0.035)(2.875,0.028)(2.932,0.023)(2.990,0.018)(3.047,0.014)(3.105,0.011)(3.162,0.009)(3.220,0.007)(3.277,0.006)(3.335,0.004)(3.393,0.003)(3.450,0.003)(3.507,0.002)(3.565,0.002)(3.622,0.001)(3.680,0.001)(3.737,0.001)(3.795,0.001)(3.852,0.000)(3.910,0.000)(3.967,0.000)(4.025,0.000)(4.082,0.000)(4.140,0.000)(4.197,0.000)(4.255,0.000)(4.312,0.000)(4.370,0.000)(4.427,0.000)(4.485,0.000)(4.542,0.000)(4.600,0.000)};\node[orange,anchor=west] at (2.10,1.05){$n=10$};\draw[black!60,thick] plot coordinates{(0.000,0.000)(0.057,0.000)(0.115,0.000)(0.172,0.000)(0.230,0.000)(0.287,0.000)(0.345,0.000)(0.402,0.000)(0.460,0.000)(0.517,0.000)(0.575,0.000)(0.632,0.000)(0.690,0.001)(0.747,0.004)(0.805,0.016)(0.862,0.049)(0.920,0.121)(0.977,0.261)(1.035,0.489)(1.092,0.813)(1.150,1.214)(1.208,1.643)(1.265,2.036)(1.322,2.327)(1.380,2.471)(1.438,2.451)(1.495,2.284)(1.552,2.010)(1.610,1.676)(1.667,1.330)(1.725,1.007)(1.782,0.730)(1.840,0.509)(1.897,0.341)(1.955,0.221)(2.012,0.138)(2.070,0.084)(2.127,0.049)(2.185,0.028)(2.242,0.016)(2.300,0.008)(2.357,0.004)(2.415,0.002)(2.472,0.001)(2.530,0.001)(2.587,0.000)(2.645,0.000)(2.702,0.000)(2.760,0.000)(2.817,0.000)(2.875,0.000)(2.932,0.000)(2.990,0.000)(3.047,0.000)(3.105,0.000)(3.162,0.000)(3.220,0.000)(3.277,0.000)(3.335,0.000)(3.393,0.000)(3.450,0.000)(3.507,0.000)(3.565,0.000)(3.622,0.000)(3.680,0.000)(3.737,0.000)(3.795,0.000)(3.852,0.000)(3.910,0.000)(3.967,0.000)(4.025,0.000)(4.082,0.000)(4.140,0.000)(4.197,0.000)(4.255,0.000)(4.312,0.000)(4.370,0.000)(4.427,0.000)(4.485,0.000)(4.542,0.000)(4.600,0.000)};\node[black!60,anchor=west] at (1.95,2.20){$n=40$};\end{tikzpicture}}
\ext{The times between buses are skewed right. For which sample size is the sampling distribution of the mean closest to normal: 5, 15, or 60?}{
60 & A larger sample gives a shape closer to normal. For most populations, $n\ge 30$ is enough.}
\ext{A student says, ``With a sample of 200, the data in the sample will look normal.'' Mend the sentence.}{
With a sample of 200, the \textbf{sampling distribution of the mean} is approximately normal. & The data in the sample still look like the population.}
\ext{A population is normal. A sample has only 4 values. What is the shape of the sampling distribution of the mean?}{
Normal & If the population is normal, the sampling distribution of the mean is normal for every $n$.}

\skill{Use a simulated distribution}
@@
R=[1,4,13,34,63,85,96,83,65,35,15,5,1]
@@
\extfig{Twenty volunteers were assigned at random to two groups. The difference of the means was 7 points. To see what chance can do, a computer mixed the 20 results and split them into two groups 500 times. Is a difference of 7 or more surprising?}{
Differences of 7 or more: \newline none in 500 trials & The graph goes from $-6$ to 6.\\
Yes. Chance alone rarely gives 7. & The treatment probably has an effect.}{<<hist(-6.5,1,R,100,50,'','Trials',w=4.8,h=2).replace('$-6.5$','').replace('$-5.5$','$-6$').replace('$-4.5$','').replace('$-3.5$','$-4$').replace('$-2.5$','').replace('$-1.5$','$-2$').replace('$-0.5$','').replace('$0.5$','$0$').replace('$1.5$','').replace('$2.5$','$2$').replace('$3.5$','').replace('$4.5$','$4$').replace('$5.5$','').replace('$6.5$','$6$')>>}
\ext{In Example 9, suppose the observed difference was 3. Use the counts <<R[9]>>, <<R[10]>>, <<R[11]>>, <<R[12]>> for 3, 4, 5, 6. Is 3 or more surprising?}{
$\frac{35+15+5+1}{500}=<<sum(R[9:])/500|3>>$ & Add the trials with 3 or more.\\
No. Chance gives a difference of 3 or more in about 11\% of the trials. & This is not strong evidence of an effect.}

\world{Coffee farms, Ethiopia}{seedling}{The harvest of 9,000 small farms is skewed right. A team takes many random samples of 45 farms and records the mean of each. What shape will the graph of the means have? What shape will the harvests in one sample have?}{The means: approximately normal, by the central limit theorem ($45\ge 30$). One sample: skewed right, like the population.}
\storynote{Pierre-Simon Laplace proved an early form of the central limit theorem in 1810. The Hungarian mathematician George P\'olya gave the theorem its name in 1920.}{Computers can mix data thousands of times in a second. Scientists use this to see which results chance alone can give.}

\begin{practice}
>> What is a sampling distribution? || the distribution of a statistic for all possible samples of the same size from a population
>> A population has 6 values. How many samples of size 2 without replacement are there? || <<15>>
@@
P2=[1,3,5,9];S2=[mean(c) for c in combinations(P2,2)]
@@
>> List the means of all samples of size 2 without replacement from 1, 3, 5, 9. || 2, 3, 5, 4, 6, 7
>> In problem 3, compare the mean of the sample means with the population mean. || Both are <<mean(S2)|1>>.
>> State the central limit theorem in your own words. || When the sample size is large and the values are independent, the sampling distribution of the sample mean is approximately normal, for any population shape.
>> A population is uniform. Which gives a sampling distribution of the mean closer to normal, $n=4$ or $n=40$? || $n=40$
>> A population is normal, and $n=3$. Is the sampling distribution of the mean normal? || Yes.
>> A sample of 500 incomes is graphed. The population is skewed right. What shape will the graph have? || skewed right, like the population
>> A researcher records the median of each of 1,000 random samples. What does the graph of the 1,000 medians show? || an estimate of the sampling distribution of the sample median
>> In a simulation as if a treatment has no effect, a difference as large as the observed one came up in 4 of 1,000 trials. What does this suggest? || Chance alone rarely gives such a difference. The treatment probably has an effect.
>> In problem 10, the count was 230 of 1,000. What does this suggest? || Chance alone often gives such a difference. There is no strong evidence of an effect.
?? What does the central limit theorem describe?
= the shape of the sampling distribution of the mean for large samples
- the shape of a large sample of data
- the shape of the population when it is large
- the center of any set of data
! It is about sample means.
?? A population has 5 values. How many different samples of size 3 without replacement are there?
= 10
- 15
- 20
- 60
! $\binom53=10$
?? The ages of the cars in a country are skewed right. One random sample of 400 cars is taken. Which graph will be approximately normal?
= the means of many random samples of 400 cars
- the ages of the 400 cars in the sample
- the ages of all the cars in the country
- the ages of the oldest 400 cars
! Only the sampling distribution of the mean becomes normal.
?? Graph A shows the means of many samples with $n=10$. Graph B shows the means of many samples with $n=90$ from the same population. Which is true?
= B has less variability.
- A has less variability.
- They have the same variability.
- B has a larger center.
! Means of larger samples vary less. The centers are about equal.
?? Which is a value in the sampling distribution of the sample mean for $n=25$?
= the mean of one random sample of 25 values
- one value in the population
- the largest value in a sample of 25
- the number 25
! Each sample gives one mean.
?? In a study with random assignment, how is a randomization distribution made?
= The results are mixed and assigned again to the groups at random many times, and the statistic is found each time.
- New volunteers are found many times.
- The study is done again with a larger sample each time.
- The results of one group are doubled.
! It shows what chance can do if the treatment has no effect.
?? The observed difference of two proportions is 0.18. In 800 simulated random assignments with no effect, 12 differences were 0.18 or more. Which conclusion is best?
= A difference this large happens by chance in about 1.5\% of trials, so it is evidence of an effect.
- The treatment has no effect, because the simulation used no effect.
- The probability that the treatment has an effect is 0.18.
- The difference is common by chance alone.
! $\frac{12}{800}=0.015$
?? For which case is the sampling distribution of the mean \emph{least} likely to be close to normal?
= a strongly skewed population with $n=5$
- a strongly skewed population with $n=100$
- a normal population with $n=5$
- a symmetric population with $n=40$
! The population is not normal, and the sample is small.
>> The number of minutes that callers wait is skewed right with mean 8. (a) Describe the shape of the waits of one random sample of 60 callers. (b) Describe the shape and the center of the sampling distribution of the mean wait for samples of 60. (c) One sample of 60 has a mean of 8.9. Is this a parameter or a statistic? || (a) skewed right, like the population. (b) approximately normal, because $60\ge 30$; center at 8 minutes. (c) a statistic
\end{practice}
