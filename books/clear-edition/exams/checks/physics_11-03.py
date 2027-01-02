from _phys import *
c(4+8,12,'12')  # Resistors of 4.0 [Ω] and 8.0 [Ω] are in series with a 6.0 [V] battery.
c(6/12,0.50,'0.50')  # Resistors of 4.0 [Ω] and 8.0 [Ω] are in series with a 6.0 [V] battery.
c(.5*4,2.0,'2.0')  # Resistors of 4.0 [Ω] and 8.0 [Ω] are in series with a 6.0 [V] battery.
c(.5*8,4.0,'4.0')  # Resistors of 4.0 [Ω] and 8.0 [Ω] are in series with a 6.0 [V] battery.
c(12/6,2.0,'2.0')  # Resistors of 6.0 [Ω] and 12 [Ω] are in parallel with a 12 [V] battery.
c(12/12,1.0,'1.0')  # Resistors of 6.0 [Ω] and 12 [Ω] are in parallel with a 12 [V] battery.
c(12/3,4.0,'4.0')  # Resistors of 6.0 [Ω] and 12 [Ω] are in parallel with a 12 [V] battery.
c(1/(1/6+1/12),4.0,'4.0')  # Resistors of 6.0 [Ω] and 12 [Ω] are in parallel with a 12 [V] battery.
c(30/3,10,'10')  # Three equal 30 [Ω] resistors are in parallel. Find $R_{/text{eq}}$. Th
c(3*30,90,'90')  # Three equal 30 [Ω] resistors are in parallel. Find $R_{/text{eq}}$. Th
c(1/(1/20+1/20),10,'10')  # Find the total resistance and the battery current. /text{parallel part
c(5+10,15,'15')  # Find the total resistance and the battery current. /text{parallel part
c(30/15,2.0,'2.0')  # Find the total resistance and the battery current. /text{parallel part
c(30-10,20,'20')  # In this circuit, find the voltage and the current of each 20 [Ω] resis
c(20/20,1.0,'1.0')  # In this circuit, find the voltage and the current of each 20 [Ω] resis
c(4*5,20,'20')  # Find the power of each resistor and of the battery in this circuit. P_
c(60,60,'60')  # Find the power of each resistor and of the battery in this circuit. P_
c(1/3,0.33333333,'#0.33333333')  # Three equal lamps: A is in series with B and C, which are in parallel.
c(1/1.5/2,0.33333333,'#0.33333333')  # Three equal lamps: A is in series with B and C, which are in parallel.
c(6+3,9.0,'9.0')  # (Exam style) You have three 6.0 [Ω] resistors. How do you join them to
c(72/18,4.0,'4.0')  # (Exam style) You have three 6.0 [Ω] resistors. How do you join them to
c(2300/230,10,'10')  # Seville, Spain | house | In a kitchen a 2300 W oven and a 1150 W toast
c(1150/230,5.0,'5.0')  # Seville, Spain | house | In a kitchen a 2300 W oven and a 1150 W toast
c(60,60,'60')  # Find $R_{/text{eq}}$ of 10, 20 and 30 $/Omega$ in series. | 60 $/Omega
c(600/50,12,'12')  # Find $R_{/text{eq}}$ of 20 $/Omega$ and 30 $/Omega$ in parallel. | 12 
c(40/4,10,'10')  # Find $R_{/text{eq}}$ of four 40 $/Omega$ resistors in parallel. | 10 $
c(20/40,0.50,'0.50')  # 15 $/Omega$ and 25 $/Omega$ are in series with 20 V. Find $I$. | 0.50 
c(12.5,12.5,'12.5')  # Find the voltage across the 25 $/Omega$ resistor in problem 4. | 12.5 
c(3+1,4.0,'4.0')  # 8.0 $/Omega$ and 24 $/Omega$ are in parallel with 24 V. Find the total
c(4+6,10,'10')  # A 4.0 $/Omega$ resistor is in series with two parallel 12 $/Omega$ res
c(20/10/2,1.0,'1.0')  # The circuit in problem 7 is joined to 20 V. Find the current in each 1
c(4*4,16,'16')  # Find the power of the 4.0 $/Omega$ resistor in problem 8. | 16 W
c(1/(1/6-1/10),15,'15')  # Two resistors in parallel have $R_{/text{eq}}=6.0$ $/Omega$. One is 10
c(12/4,3.0,'3.0')  # Resistors of $R$ and $3R$ are in series with 12 V. Find the voltage of
c(9,9.0,'9.0')  # Resistors of $R$ and $3R$ are in series with 12 V. Find the voltage of
c(8*3/4,6.0,'6.0')  # Resistors of $R$ and $3R$ are in parallel. The total current is 8.0 A.
c(8/4,2.0,'2.0')  # Resistors of $R$ and $3R$ are in parallel. The total current is 8.0 A.
c(45,45,'45')  # Three equal resistors in parallel have $R_{/text{eq}}=5.0$ $/Omega$. I
c(30*10/15,20,'20')  # In a series circuit of 5 $/Omega$ and 10 $/Omega$ with 30 V, the 10 $/
c(6/3,2.0,'2.0')  # What is the smallest $R_{/text{eq}}$ of three 6.0 $/Omega$ resistors? 
print("ok physics_11-03",40)
# Idea answers, solved again by hand:
#  E More lamps are added in parallel to an ideal battery. What happens to the first lamp and to the battery curren
#  E A 10 [Ω] resistor is in parallel with a wire of zero resistance. What happens?
#  Q One lamp in a series circuit breaks. What happens to the others? | They go out, because the only pat
#  Q Why is $R_{/text{eq}}$ of a parallel group smaller than each resistor? | Each new path lets more cur
#  M A resistor is added in series to a circuit with an ideal battery. The battery current | falls | rise
#  M Two resistors, $2R$ and $R$, are in parallel. The current in $2R$ is | half of that in $R$ | twice t
#  M Two equal lamps in series are joined to a battery. Then the same lamps are joined in parallel to it.
#  M A switch in one branch of a parallel circuit is opened. The current in the other branch (ideal batte
#  M Lamp A is in series with a parallel pair B and C. All are equal. The power of A is | 4 times that of
