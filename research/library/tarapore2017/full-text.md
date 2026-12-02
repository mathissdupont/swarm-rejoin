# Generic, scalable and decentralized fault detection for robot swarms

Automatic full-document text transcription. All source pages are represented below. Page text is preformatted to retain extracted line breaks; equations, columns, tables, and figures must be checked against the unchanged original PDF. This is not a paper review.

## PDF page 1

````text
RESEARCH ARTICLE
Generic,scalable and decentralizedfault
detectionfor robot swarms
Danesh Tarapore1,2*, Anders Lyhne Christensen3,4,5, Jon Timmis2
1 School of Electronics and Computer Science, University of Southampton, Southampton, United Kingdom,
2 York Robotics Laboratory and the Department of Electronic Engineering, University of York, Heslington,
York, United Kingdom, 3 Bio-inspired Computation and Intelligent Machines Lab, Lisbon, Portugal, 4 Instituto
Universita´rio de Lisboa (ISCTE-IUL), Lisbon, Portugal, 5 Instituto de Telecomunicac¸ões, Lisbon, Portugal
* d.s.tarapore@soton.ac.uk
Abstract
Robot swarms are large-scale multirobot systems with decentralized control which means
that each robot acts based only on local perception and on local coordination with neighbor-
ing robots. The decentralized approach to control confers number of potential benefits. In
particular, inherent scalability and robustness are often highlighted as key distinguishing
features of robot swarms compared with systems that rely on traditional approaches to mul-
tirobot coordination. It has, however, been shown that swarm robotics systems are not
always fault tolerant. To realize the robustness potential of robot swarms, it is thus essential
to give systems the capacity to actively detect and accommodate faults. In this paper, we
present a generic fault-detection system for robot swarms. We show how robots with limited
and imperfect sensing capabilities are able to observe and classify the behavior of one
another. In order to achieve this, the underlying classifier is an immune system-inspired
algorithm that learns to distinguish between normal behavior and abnormal behavior online.
Through a series of experiments, we systematically assess the performance of our
approach in a detailed simulation environment. In particular, we analyze our system’s
capacity to correctly detect robots with faults, false positive rates, performance in a foraging
task in which each robot exhibits a composite behavior, and performance under perturba-
tions of the task environment. Results show that our generic fault-detection system is robust,
that it is able to detect faults in a timely manner, and that it achieves a low false positive rate.
The developed fault-detection system has the potential to enable long-term autonomy for
robust multirobot systems, thus increasing the usefulness of robots for a diverse repertoire
of upcoming applications in the area of distributed intelligent automation.
Introduction
Robot swarms have the potential to take on numerous real-world tasks [1]. In particular, tasks
that require sensing or action over large areas or at a high spatiotemporal resolution, such as
warehouse management, agriculture automation and environmental monitoring, are candi-
dates for application of future swarm robotics systems. In many cases, however, a system must
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 1 / 29
a1111111111
a1111111111
a1111111111
a1111111111
a1111111111
OPEN ACCESS
Citation:TaraporeD, Christensen AL, TimmisJ
(2017)Generic,scalableand decentralizedfault
detectionfor robotswarms.PLoS ONE 12(8):
e0182058.https://doi.org/10.1371/journal.
pone.0182058
Editor:XiaosongHu, ChongqingUniversity, CHINA
Received:April26, 2017
Accepted:July 11, 2017
Published:August14, 2017
Copyright:© 2017 Taraporeet al. This is an open
accessarticledistributedunderthe termsof the
CreativeCommonsAttributionLicense,which
permitsunrestricted use, distribution,and
reproductionin any medium,providedthe original
authorand sourceare credited.
Data Availability Statement:Data are available
from https://doi.org/10.5281/zenodo.831593.
Funding:D.T. acknowledges supportfrom a Marie
CurieIntra-European Fellowship(Project:GiFteD-
MrS, EC GrantNo. 623620). A.C. acknowledges
supportfrom the Fundac¸ão para a Ciênciae a
Tecnologia (FCT)throughgrantUID/EEA/50008/
2013.J.T. acknowledgessupportfrom the EPSRC
grantnumberEP/K040820/1.
Competinginterests: The authorshave declared
that no competinginterestsexist.
````

## PDF page 2

````text
be dependable and display a high degree of tolerance to faults before it can be deployed in real-
world scenarios.
The autonomous detection of faults in robotic systems is a challenging problem. For robot
swarms operating in real-world scenarios, we can not rely on any external observatory infra-
structure to directly detect presence of faults. Rather, the robots of the swarm have to employ a
more localized solution and execute fault-detection software onboard. The software must rely
on readings from the robots’ limited, imperfect sensors, to infer the presence of robots whose
behavior deviates from the normal or expected behavior. Such fault detection systems can be
divided into two categories:endogenousfaultdetection andexogenousfaultdetection. The aim
of endogenous fault detection is to enable a robot to detect the presence of faults in itself. Sev-
eral approaches to endogenous fault detection for autonomous robots have been proposed: in
model-based approaches, the actual behavior is compared to the predictions of either a single
model of normal behavior, or to a set of models of the robot in different operational states [2].
In data-driven approaches, normal behavior and faulty behavior are learned based on observa-
tions [3]. It has been demonstrated that endogenous fault detection approaches can enable a
robot to detect the presence of faults such as broken sensors and actuators, see [3–6] for exam-
ples. However, catastrophic faults, such as a malfunctioning power source or issues with the
onboard computational hardware usually cannot be detected endogenously as they render the
robot completely non-operational.
In multirobot systems, robots are not limited to detecting faults endogenously: robots also
have the opportunity to perform exogenous fault detection, that is, to detect the presence of
faults in one another. Exogenous fault detection has the potential to detect any type of fault,
including catastrophic faults. When endogenous fault detection and exogenous fault detection
are combined, it is sometimes referred to asmulti-layeredfaultdetection [7].
For tightly coupled multirobot systems, in which coordination is based on negotiation and
global knowledge, fault detection and fault accommodation can be an integral part of task allo-
cation. In ALLIANCE [8], for instance, robots communicate or observe one another’s progress
and allocate tasks based on priorities. Robots getimpatient when there is a lack of progress in
critical tasks, and robots that are unsuccessfully executing a task, potentially due to a fault,
become increasingly likely to abandon the task over time. In market-based approaches [9, 10],
unresponsive robots do not participate in task negotiation and are therefore not allocated to
tasks, and robots underperforming due to faults may lose their assignment or be reassigned
[11]. However, scalability and communication issues, along with the reliance on global knowl-
edge, prevent such approaches from being applied in robot swarms.
In some of the simplest approaches to decentralized fault detection in robot swarms, robots
periodically communicate, either explicitly [12] or implicitly [13], that they are still alive and
operational. Absence of communication is indicative of a fault. Such an approach to fault
detection in robot swarms is one of the few that have been demonstrated on real robotic hard-
ware [13], but only complete failures (robot death) were considered.
Several model-based approaches to fault detection in decentralized multirobot systems
have been studied. In [14], for instance, an approach in which distributed fault detection based
on a bond-graph modeling framework for robots in a leader-follower formation was proposed.
Residuals, defined as the difference between model-predicted and actual measurement out-
puts, were used for the detection. To compensate for the noise and model imperfections, actual
trajectories were tracked using a scheme based on distributed, decentralized, extended Kalman
filters [15]. Millard et al. [16] proposed a fault detection approach for robotic swarms, in
which robots use onboard simulation to predict the behavior of nearby robots. Although the
approach has not yet been demonstrated on a swarm of real robots, exogenous, forward simu-
lation of behavior for a single real robot was studied in [17].
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 2 / 29
````

## PDF page 3

````text
Different data-driven approaches to fault detection in multirobot systems have been pro-
posed. In [7], for instance, robots that meet one another share their respective estimates on the
relative distance and direction to one another. Based on a comparison, robots can infer the
presence of faults in their onboard sonars and compass sensor. In [18], faults are inferred
based on a comparison of task performance rather than on behavior or specific sensor read-
ings. The rationale is that a fault would compromise a robot’s ability to perform the task, and
consequently its individual performance. In the approach, robots record their individual per-
formance and transmit it to nearby robots. To detect faults, each robot uses a statistical classi-
fier to determine if its performance is an outlier with respect to the performance of recently
encountered robots. In [18], the approach is assessed on robots performing a foraging task,
and it is demonstrated that faulty robots are detected even in environments with heteroge-
neous resource distributions and in environments in which the concentration of forageable
resources change over time.
Flexibility and adaptivity are important features in fault-detectionsystems, in particular, for
systems deployed in unknown and changing environments.In tasks where frequent perfor-
mance assessment is possible, local comparisons of performance indicators may be sufficient to
detect faulty units due to their inferior performance,such as in [18] discussed above. However,
when no easily quantifiableand frequently updated performance indicators are available, such
approaches cannot be applied. Model-based approaches, such as [14], and Millard’s et al.’s sim-
ulation-basedapproach [16], are not applicable in scenarios in which the robots’ behavior
changes over time due to adaptation or changing environmentalconditions, given that detailed
knowledge about correct robot behavior is assumed to be available prior to deployment.
A recently proposed approach to fault detection was presented in [19], where the presence
of faults is inferred based on the detection of abnormal behavior. For the classification of nor-
mal vs. abnormal behaviors, thecrossregulationmodel (CRM) [20–22] was used. The CRM
describes the dynamics of effector T-cell populations and regulatory T-cell populations during
interactions with antigen presenting cells. In the approach presented [19], behavior was repre-
sented as a fixed-length vector of binary behavioral features. The notion of normal and abnor-
mal behavior was learned online, and it was demonstrated that the fault-detection system
continued to display a high level of performance even when behaviors changed over time [19]
and when displaying composite behaviors [23]. While promising, the approach has so far only
been assessed in an simulated abstract toroidal environment, where the robots were idealized
point-sized entities with unrestricted sensing capabilities.
In this paper, we present and study a fault detection approach based on CRM-based abnor-
mality detection for robot swarms. The approach takes into account the limited sensing and
actuation capabilities of a real swarm robotics hardware platform, the e-puck [24]. Our study
presents three novel contributions, namely: (i) a distributed behavior observation model for
large-scale spatially distributed robot swarms, that allow a robot to characterize the behavior of
its neighboring robots using limited sensing capabilities and sporadic observations; (ii) fault
detection that can be parameterized to balance the trade-off between latency in identifying
faulty robots in the swarm, and the number of false-positive incidents; and (iii) a distributed
swarm coalition algorithm to transcend the decisions made by individual robots on their
neighbors to a robust swarm-level decision on the normal/faulty status of the robot, crucially
required to provide collective fault-recovery strategies for the swarm.
Materials and methods
In this section, we describe our exogenous fault-detection approach for large-scale robot
swarms (physical parameters of robot swarm in Table 1). The process of fault detection is
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 3 / 29
````

## PDF page 4

````text
divided into the following three phases (see Fig 1): (i) robots observe and characterize the
behavior of their neighbors over a period of time, and estimate the corresponding behavioral
features; (ii) every robot classifies the observed behaviors as normal/abnormal, where abnor-
malities are consequent to faults in the robot; and (iii) the robots form voting coalitions to con-
solidate their individual-level decisions on the detected behavioral abnormalities. The three
phases of robot fault detection are described below.
A. Robot behavior characterization
In the first phase of fault detection, every robot of the swarm executes Algorithm 1 (Phase A)
at the start of each control cycle to observe the behavior of its neighbors over a period of time,
and characterize their behaviors. Individual characterization is followed by an exchange of
behavioral characterizations between neighboring robots, and a voting scheme to select the
most likely characterization. The characterization of robot behavior is divided into three differ-
ent classes: (i) the robot’s immediate environment (sensors), (ii) the robot’s actions (actuators),
and (iii) the robot’s response to events (sensorimotor interactions). Behavioral features from
each class are used to characterize an observed robot’s behavior, with each feature encoded in
Boolean form (present = 1, absent = 0). Features are concatenated to form a binary string, the
feature vector. In our simulations, a feature vector comprises the concatenation of six features
(F1,F2,F3,F4,F5,F6), with two features from each class.
Table 1. Parameters of the robot swarm.
Parameter Description Value
|R| Number of robots in swarm 20
j~vmaxj Maximum linear speed of a robot 5 cm/s
j~vj Linear speed of a robot –
_omax Maximum change in heading of a robot 1.9 radians/s
_o Change in heading of a robot –
h Robot inter-wheel distance 5.3 cm
Δt Length of control-cycle 0.1 s
Ws Length of the time window for estimating change in heading of observed robot 5 s
Wl Length of the time window for feature-vector estimation of observed robot 10 s
https://doi.org/10.1371/journal.pone.0182058.t001
Fig 1. Overview of our distributed fault detection approach. A: Robots observe the behavior of their neighbors, and estimate the corresponding
behavioral features. B: Each robot executes an individual instance of the CRM to detect abnormal behaviors in the observations. C: Robots of the swarm form
voting coalition on the detected abnormalities to consolidate their individual-level decisions.
https://doi.org/10.1371/journal.pone.0182058.g001
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 4 / 29
````

## PDF page 5

````text
Algorithm 1 A robot’s control loop (fault-detection algorithm).
1: time 0 s
2: while time < Experiment Duration do
3: Increment time
4: {Phase A: Estimate behaviors of neighboring robots, using the range-
and-bearing sensors}
5: Estimate behavioral feature vectors of all observed robots (Eqs (1)–
(19), Algorithm 2).
6: Communicatecharacterizedfeature vectors to neighboringrobots, and
similarly receive feature vectors estimated by neighbors (data-packet
details, see Fig 2a).
7: Delete feature vectors from observations older than Wl s.
8: For each observed robot rj, improve the estimate on its feature vector
FVj, using a simple majority vote on all received feature-vectorinfor-
mation on rj.
9: {Phase B: Classify behaviors of observed robots as normal/abnormal}
10: Execute the CRM instance on all characterizedfeature vectors (Algo-
rithm 3).
11: if time partitionedin Wl s Wl − 1s then
12: For each observed feature vector, update the number of times the
observed feature vector is reported normal, and abnormal, by the CRM.
13: end if
14: {Phase C: Form inter-robot coalition on detected robot abnormalities}
15: if time partitionedin Wl s > Wl − 1s then
Fig 2. Types of data packets for inter-robot communication. A depiction of the data packet (4 bytes) transmitted by the range-and-bearing device of the
robot. The first byte (shaded) identifies the header of feature vectors of observed robots, normal/abnormal votes on estimated feature vectors, and coalition
information on observed robots. The remaining three bytes comprise the actual message, corresponding to each observed robot (feature vector and coalition
packet types), and each observed feature vector (voter packet type).
https://doi.org/10.1371/journal.pone.0182058.g002
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 5 / 29
````

## PDF page 6

````text
16: Receive coalition packet from neighbors (Fig 2c).
17: Update local coalition list to include robots identified in received
coalition packets.
18: For each observed robot not on local coalition list, communicatevote
on its behavior as normal/abnormal,based on simple majority on num-
ber of past instances it was detected normal/abnormal.Similarly,
receive communicatedvotes from neighboring robots (Fig 2b).
19: For each observed robot not in local coalition list, if number of
received votes exceeds 5 (determinedempirically),add robot to
local coalition list.
20: Send updated coalition list to neighbors.
21: end if
22: if time is at end of partitionedWl s time iterval then
23: Clear the local coalition list.
24: end if
25: end while
To estimate the behavioral features, we define:
1. R: the swarm of robots,ri,i = 1. . .|R|, with 2π radians field of view of the onboard range-
and-bearing sensors. Readings are noisy and have limited range of 1 m.
2. Oi(τ): a set of observable robotsrj ofri, such thatrj2R andrj is located within sensing
range ofri at timeτ.
a. Observed rangedij:8rj2Oi(τ) the range of observed robotrj from robotri, withdij2
[0, 1] m.
b. Observed bearing fij:8rj2Oi(τ) the bearing of observed robotrj from robotri, with fij
2 [0˚, 360˚].
1. Features on observed robot’s immediate environment. The first two featuresF1ijðtÞ
andF2ijðtÞ at timeτ pertain to the number of neighbors of robotrj as observed byri.
For all the robots in the swarmrk2Oi(t), the distance between the observed robotrj and
neighborsrk (j6¼k) can be estimated by robotri using the Law of Cosines as,
djk ¼ðd2ijþd2ik  2dijdik cosð
ij 
ikÞÞ1=2.
Using the estimated distancedjk at timeτ, the neighborsrk of the observed robotrj (k6¼j),
in the inner range ([0, 15] cm), and the outer range ((15, 30] cm) are
NiijðtÞfrkjrk 2OiðtÞ^dkj 2½0; 15cmg, andNoijðtÞfrkjrk 2OiðtÞ^dkj 2ð15; 30cmg,
respectively. UtilizingNiijðtÞ andNoijðtÞ, the featuresF1ijðtÞ andF2ijðtÞ of robotrj as observed
byri, are estimated as follows:
F1ijðtÞ¼ 1 if
Pt  Wl
t¼t H½jNiijðtÞj
Wl
> 0:5; otherwise F1ijðtÞ¼ 0 ð1Þ
F2ijðtÞ¼ 1 if
Pt  Wl
t¼t H½jNoijðtÞj
Wl
> 0:5; otherwise F2
j
iðtÞ¼ 0 ð2Þ
wherejNiijðtÞj andjNoijðtÞj are the estimated number of neighbors ofrj as observed byri in the
inner [0, 15] cm, and outer (15, 30] cm range, respectively, at timeτ. Furthermore,H[.] is the
Heaviside step function, defined as 1 if its argument exceeds 0, and 0 otherwise. At timeτ, the
featuresF1ijðtÞ andF2ijðtÞ are set, if the robot has at least one neighbor in range [0, 15] cm and
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 6 / 29
````

## PDF page 7

````text
(15, 30] cm, respectively, for the majority of the past observation time windowWl (parameters
in Table 1).
2. Features on observed robot’s action. The next two featuresF3ijðtÞ andF4ijðtÞ, pertain
to the motor actions of robotrj observed byri.
The featureF3ijðtÞ encodes the distance traversed by the observed robot in the past observa-
tion time windowWl. We here consider the forward kinematics of the robot, a non-holnomic
differential-drive mobile robot. The robot’s local coordinate frame is placed at the center of the
robot’s axle, and its y-axis aligned with the forward driving direction. In the local coordinate
frame, the change in robot position and heading is estimated as follows (details in [25]):
Doi ¼  vlþvrh Dt ð3Þ
Dxi ¼vlþvr2 Dt cosðoiþ Doi=2Þ ð4Þ
Dyi ¼vlþvr2 Dt sinðoiþ Doi=2Þ ð5Þ
where Δωi and (Δxi, Δyi) is the change in headingωi and position (xi,yi), respectively, of robot
ri in the time interval Δt. Additionally,vr andvl are the current linear speeds of the right and
left wheels (in cm/s), respectively, of the robot with inter-wheel distanceh.
Algorithm 2 Subroutine to compute distance Dist[ri, rj, W] traversed by robot rj over time
window W, as estimated by observer robot ri.
1: {Sense the range dij and bearing
ij of rj with respect to ri}
2: {Estimate the initial position ~P1ji of robot rj with respect to ri}
3: ~P1ji  ðdijcosð
ijÞ;dijsinð
ijÞÞ
4: {Initialize heading and displacementvector of observer ri}
5: ωi 0 and~vi  ð0; 0Þ
6: {Iterate over observation time window of W seconds}
7: for t = current to current + W do
8: {Update the heading of the observer robot ri (Eq (3))}
9: ωi ωi + Δωi(t)
10: {Updatethe displacementvectorof the observerrobot ri (Eqs(4) and (5))}
11: ~vi  ~vi þðDxiðtÞ; DyiðtÞÞ
12: end for
13: {Sense the new range dij and bearing
ij of rj with respect to ri}
14: {Estimate final position ~P2ji of robot rj with respect to ri}
15:~P ðdijcosð
ijÞ;dijsinð
ijÞÞ
16: {Transform estimated position to robot ri local frame prior to elapsed
Ws}
17: ~P2ji  ðPxcosðoiÞ  PysinðoiÞ;PxsinðoiÞþPycosðoiÞÞþ~vi
18: Returnjj~P2ji   ~P1jijj
Using the relationship between the robot’s wheel speeds and the change in its position and
heading (Eqs (3)–(5)), the distance traversed byrj as observed byri is estimated with Algorithm
2. Subsequently, the featureF3ijðtÞ of robotrj as observed byri, is estimated as follows:
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 7 / 29
````

## PDF page 8

````text
The featureF3ijðtÞ at timeτ denotes if the robotrj, observed byri over observation time win-
dowWl, is moving. It is estimated as,
F3ijðtÞ ¼ 1 if Dist½ri;rj;Wl> 0:15Wlj~vmaxj; otherwise F3jiðtÞ¼ 0 ð6Þ
where the function Dist[ri,rj,Wl] estimates the distance traversed by robotrj as observed byri
over time windowWl, and with maximum linear speedj~vmaxj. The featureF3ijðtÞ is set at time
τ, if the distance traversed exceeds 15% of the maximum distance that may be traversed by the
robot inWl s. The 15% threshold is set to compensate for odometric noise in estimating the
observed robot position, from the range-and-bearing sensors and motor encoders of the
observer robot.
The second motor-action featureF4ijðtÞ encodes the proportion of observed instances the
robotrj alters its heading during motion, as observed by robotri. For these interactions, a
robot’s motor response corresponding to an alteration in heading during motion, is character-
ized as follows:
MijðtÞ¼ 1; if €!jðtÞ€!max|ﬄ{zﬄ}
proprioception
 Dist½ri;rj;WsWsj~vmaxj|ﬄﬄﬄﬄﬄﬄﬄﬄﬄﬄ{zﬄﬄﬄﬄﬄﬄﬄﬄﬄﬄ}
observation
0
BBB@
1
CCCA> 0:1
0; otherwise
ð7Þ
8
>>>>>><
>>>>>>:
where €!jðtÞ=€!max is the normalized angular acceleration, proprioceptively computed by robot
rj and communicated tori. The Dist½ri;rj;Ws=ðWsj~vmaxjÞ is the normalized distance traversed
byrj and observed byri, over the short time windowWs. This observed distance is used to
robustly assess that the robotrj is indeed moving, and not stuck (e.g., due to wheel slippage)
while still registering a change in heading from its wheel encoders. A motor response for robot
rj is registered byri, asMijðtÞ, if the product of its normalized angular acceleration (propriocep-
tively computed byrj and communicated tori), and distance (observed byri), exceeds 10% of
maximum normalized value of 1. The 10% threshold is set to compensate for odometric noise
in the proprioceptively computed angular acceleration, and in the estimated distance traversed
by the observed robot.
The Bayes estimator is applied to robustly estimate the prevalence of instances an observed
robot registers a motor response during its entire operation. Consider a robotrj that during its
entire operation has a fraction of control cyclesθj, in which it alters its heading during motion.
The robotri with a limited sample of observations ofrj, has to infer the posterior probability
distribution ofθj.
Let the robotri haveDijðtÞ observations ofrj at timeτ,XijðtÞ of which involve an observed
change in the robot’s heading:
DijðtÞ  fMijðtÞjt2f0 . . . tg^rjðtÞ2OiðtÞg
XijðtÞ  fMijðtÞjt2f0 . . . tg^rjðtÞ2OiðtÞ^MijðtÞ¼ 1g ð8Þ
The likelihood functionP(D|θ), i.e. the probability model believed to have generated the
observationsD(τ), can be defined as a binomial distribution jDjjXj
 
yjXjð1  yÞjDj  jXj (robot and
time index notations removed for brevity). The prior probability distributionPðyijÞ is robotri’s
a priori belief on the instances the observed robotrj changes its heading during operation.
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 8 / 29
````

## PDF page 9

````text
With no information onθ it can be defined as a uniform distribution, specified as beta distri-
bution Beta(α0, β0), with α0 and β0 initialized to 1.
Bayes’ theorem states,
PðyijðtÞjDijð0 : tÞÞ/PðyijðtÞjDijð0 : t  1ÞÞPðDijðtÞjyijðtÞÞ ð9Þ
wherePðyijðtÞjDijð0 : tÞÞ is the posterior probability distribution after taking observations into
account.
Since the prior is defined as a beta distribution, and we apply a binomial likelihood func-
tion, the posterior is derived to be a beta distribution (for details see conjugate priors of expo-
nential family [26]), specified as follows:
PðyijðtÞjDijð0 : tÞÞ¼ BetaðaoþjXijðtÞj; b0þjDijðtÞj  jXijðtÞjÞ ð10Þ
Using the closed-form expression of the posterior distribution (Eq (10)) to compute its
expected value, the featureF4ijðtÞ of robotrj as observed byri is set if the expected proportion
of instances the observed robotrj alters its heading exceeds a threshold of 5% to compensate
for stochastic variation in robot behavior.
F4ijðtÞ¼ 1 if EðyjiðtÞjDijð0 : tÞÞ> 0:05; otherwise F4jiðtÞ¼ 0 ð11Þ
where EðyjiðtÞjDijð0 : tÞÞ is the expected value of the posterior distribution at timeτ, defined
for Beta(α, β) as α/(α + β).
3. Features on observed robot’s sensorimotor interactions. The final two features,
F5
j
iðtÞ andF6
j
iðtÞ, pertain to the robotrj sensorimotor interactions, as observed byri. For these
interactions, we define two sensorimotor interaction eventsSm andSn as follows:
SmijðtÞ¼ H½jNiijðtÞ[NoijðtÞj^MijðtÞ ð12Þ
SnijðtÞ¼:H½jNiijðtÞ[NoijðtÞj^MijðtÞ ð13Þ
The above sensorimotor interaction eventSmijðtÞ at timeτ is set if observed robotrj alters
its heading in the presence of sensory input (one or more neighbors in range), and as observed
byri. Similarly,SnijðtÞ is set ifrj alters its heading in the absence of sensory input (no neighbors
in range).
Bayesian inference is applied to estimate the featuresF5 andF6, using the binomial likeli-
hood function and the beta prior and posterior probability distribution specifications. The
observations driving the posterior distributions (PðymjDmÞ forF5, andPðynjDnÞ forF6) are
defined as follows:
DmijðtÞ  fSmijðtÞjt2f0 . . . tg^rjðtÞ2OiðtÞg
XmijðtÞ  fSmijðtÞjt2f0 . . . tg^rjðtÞ2OiðtÞ^SmijðtÞ¼ 1g ð14Þ
DnijðtÞ  fSnijðtÞjt2f0 . . . tg^rjðtÞ2OiðtÞg
XnijðtÞ  fSnijðtÞjt2f0 . . . tg^rjðtÞ2OiðtÞ^SnijðtÞ¼ 1g ð15Þ
where at timeτ,DmijðtÞ andDnijðtÞ comprise the sample of past observations of robotrj as
observed byri, with and without neighbors in range, respectively. Similarly,XmijðtÞ andXnijðtÞ
comprise the sample of past observations ofrj made byri altering its heading, with and without
any neighbors in range, respectively.
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 9 / 29
````

## PDF page 10

````text
Using the data of past observations, and the binomial likelihood function, the posterior dis-
tribution is specified as follows:
PðymijðtÞjDmijð0 : tÞÞ¼ BetaðaoþjXmijðtÞj; b0þjDmijðtÞj  jXmijðtÞjÞ ð16Þ
PðynijðtÞjDnijð0 : tÞÞ¼ BetaðaoþjXnijðtÞj; b0þjDnijðtÞj  jXnijðtÞjÞ ð17Þ
where αo and βo are initialized to 1, specify the prior probability distribution Beta(α0, β0) as a
uniform distribution.
Utilizing Eqs (16) and (17), the featuresF5ijðtÞ andF6ijðtÞ of robotrj as observed byri, is esti-
mated as follows:
F5ijðtÞ¼ 1 if EðymjijDmijð0 : tÞÞ> 0:05; otherwise F5jiðtÞ¼ 0 ð18Þ
F6ijðtÞ¼ 1 if EðynjijDnijð0 : tÞÞ> 0:05; otherwise F6jiðtÞ¼ 0 ð19Þ
where the featuresF5ijðtÞ andF6ijðtÞ are set at timeτ, if the observed robotrj alters its heading
at least 5% of the time, in the presence, and in the absence of sensory input, respectively. For
both the features, the 5% threshold is set to compensate for stochastic variation in robot
behavior.
Voting to improve estimation of behavioral features. We take advantage of the multi-
plicity of robots in large-scale robot swarms to increase the robustness of the estimation of
behavioral features. Robots share behavioral features observed up toWl s in the past with their
neighbors. A voting scheme is then employed by each robot to select the most likely observed
feature value, for each of the six features.
At each simulated time-instanceτ, every robotri of the swarmR observes its neighborsrj2
Oi(τ), to estimate its behavioral feature vectorðF1
j
iðtÞ;F2
j
iðtÞ; . . .;F6
j
iðtÞÞ using Eqs (1)–(19).
Subsequently,ri communicates to all neighboring robotsOi(τ), voter packets comprising the
observed robot identifications (in range [1, |R|]) and their corresponding estimated feature
vectors (data-packet structure, see Fig 2a). The final feature vector for each observed robot is
then updated by a simple majority vote on the most recently received feature-vector informa-
tion in the pastWl s, counting each voter only once. In considering voter information up toWl
s in the past, we assume that the robot behavior does not change within this time.
B. Detection of faulty robots
In the next phase of fault detection (Algorithm 1 Phase B), an instance of the CRM is run on
each robot to classify the observed behavioral feature vectors as normal/abnormal. The behav-
iors in the swarm that are persistent and abundant (performed by most of robots) are to be
treated as normal. By contrast, rare behaviors (exhibited by fewer robot) are to be classified as
abnormal. Below, we outline the CRM and describe its functioning, that are later embodied
distributedly in a multirobot system.
Algorithm 3 Subroutine to classify behavioral feature vectors of observed robots as nor-
mal/abnormal (simulation of a CRM instance).
1: Compute the distributionof estimated feature vectors FVj of the observed
robots.
2: Assign feature vectors to APCs i.e.,8j, Aj = FVj.
3:8j2 {1, 2. . .M}, if Aj > 0, incrementTEj andTRj byIE andIR, respectively.
4: while time S do
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 10 / 29
````

## PDF page 11

````text
5: 8i2 {1, 2. . .M} and Ti > 0, and8j2 {1, 2. . .M} where Aj > 0, compute the number
of conjugated cells Cij in quasi-steadystate.
6: Using the number of conjugated cells, compute the updated number of
effector and regulatory cells with the Euler-Heun adaptive step method
[27].
7: Increment time
8: end while
9: For each feature vector, compute the sum of effector and regulatory cells,
weighted by their affinity.
10: Tolerate the feature vector as normal if total regulatory cells exceeds
effector cells, else interpret it as abnormal.
Crossregulation model. The CRM describes the population dynamics of cells of the adap-
tive immune system, consisting of three mutually interacting cell types: (i) antigen presenting
cells (APCs) that present the antigen on their surface. Individual APCs have a fixed number of
conjugation sites (s) on which effector and regulatory T-cells can form conjugates; (ii) effector
cells TE that can potentially mount immune responses which, depending on receptor specific-
ity, may be directed to foreign pathogens or to body-antigens; and (iii) regulatory cells TR that
suppress proliferation of TE cells with similar specificities. Furthermore, APCs are classified
into different sub-populations of equivalent APCs, with each APC in a sub-population pre-
senting the same antigen on its surface. Similarly, effector and regulatory cells are also classi-
fied into different clones according to their specificity.
A mathematical formulation using ordinary differential equations, of the dynamics of inter-
actions between effector and regulatory cells, with APCs, is detailed in [19]. In this section, we
describe these inter-cellular interactions, introduce the important parameters, followed by the
algorithmic implementation of the model for a multirobot system.
Functioning of the model. The CRM implemented on each robot of the multirobot sys-
tem is as follows. The CRM provides a differential equation governing each of the clonal types
(i) of effector (TEi), and regulatory (TRi) T-cells. The sub-populations of each of these clonal
types is subject to the following: (i) a constant influx of new cells; (ii) growth by proliferation
(division of parent cells to two daughter cells) of their individual activated cells; and (iii)
shrinkage consequent to death of T-cells (see Table 2 for influx, proliferation and death rates
of TE and TR cells). All T-cell clones are generated with similar initial conditions i.e.,8i,
TEið0Þ¼TE0 andTRið0Þ¼TR0.
The density of activated TEi and TRi cells of each clonal typei, is dependent on their
interactions with APCsAj of each sub-populationsj. For example, let us consider the interac-
tions between thei-th T-cell clone and thej-th APC population. The resulting conjugatesCij is
subject to the following: (a) formation of new conjugates by the free T-cells of clonei with
available conjugation sites on APCs of sub-populationj. This conjugation rate is also con-
trolled by the affinity between the T-cells clonei and APCs sub-populationj; and (b) dissocia-
tion of existing conjugated T-cells from APCs (see Table 2 for the conjugation and
deconjugation rates, and the affinity between T-cells and APCs). The conjugation and decon-
jugation of T-cells from APCs are fast processes with respect to the overall T-cell clone dynam-
ics. Consequently, we solve analytically at each time step, the quasi-steady state values of the
conjugates. Finally, the density of activated effector and regulatory cells is computed from the
quasi-steady state densities of the conjugates, utilizing the Euler-Heun adaptive step method
[27]. The conjugated effector cells are activated in the absence of regulatory cells on the same
APC. In contrast, conjugated regulatory cells can only be activated if at least one effector cell is
simultaneously conjugated to the same APC.
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 11 / 29
````

## PDF page 12

````text
In the CRM, at low concentrations of APCs, the system always reaches a globally stable
state consisting solely of TE cells (immune response). By contrast, at higher concentrations of
APCs, the system exhibits bistable behavior, i.e., the system can evolve either into an equilib-
rium state composed predominantly of TE cells (immune response), or into a state consisting
mostly of TR cells (tolerant response). The system evolves into the TR cell dominated state,
provided that the seeding population has sufficient TR cells. The seed T-cell population den-
sity (TE0 andTR0) is chosen to ensure a tolerant response in the bistable parameter regime.
CRM in a multirobot system. In this section, we demonstrate how the CRM is imple-
mented on a distributed embodied multirobot system in order to give the system the capacity
to detect abnormally behaving robots, while maintaining a tolerance towards normal swarm
behavior.
In the model’s implementation, at each control cycle, every robot of the swarm computes
the distribution of estimated feature vectors: the number of its observed neighbors associated
with each its estimated feature vectors (FVj). In the robot’s internal CRM instance, APCs are
then generated corresponding to each of the feature vectors perceived. Each APC presents an
individual feature vector to the T-cells. The number of each type of the APCs generatedAj =
FVj, forj2 {1, . . .,M}, whereM = 26 is the maximum number of different 6-bit feature vectors
perceived by the robot.
The T-cell clones (T1,T2, . . .,TM), each have a different receptor encoded as a binary string,
which determines their affinity to the APC population. The affinity between T-cell clonali and
APC populationj is denoted byθij:
yij ¼ exp   DH½i;jc  ð20Þ
where DH is the Hamming distance between the receptor ofTi and the feature vector pre-
sented byAj, andc is the cross-reactivity between T-cells and APCs. The affinityθij decreases
with an increase in the dissimilarity between the T-cell receptorTi and the feature vector
Table 2. Parameters of the crossregulation model.
Param. Description Value (a.u.)
Aj Density of APCs of sub-population j –
s Maximum number of T-cells that can bind to an APC 3
TE0 Seed density of effector cells 10
TR0 Seed density of regulatory cells 10
TEi Density of effector cells of clone i –
TRi Density of regulatory cells of clone i –
Ti Density of T-cells of clone i TEiþ TRi
Cij Density of conjugates between Ti and Aj –
γ Conjugation and deconjugation rates of T-cells and APCs 10−1
πE Proliferation rate of effector cells 10−3
πR Proliferation rate of regulatory cells 0.7 × 10−3
δ Death rate of effector and regulatory cells 10−6
M Maximum number of different 6-bit feature vectors 26
c Cross-reactivity between T-cells and APCs 0.15
IE Density of new effector cells introduced at each control-cycle 10
IR Density of new regulatory cells introduced at each control-cycle 10
S Time CRM instance is executed, in a single control-cycle 5 × 107
https://doi.org/10.1371/journal.pone.0182058.t002
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 12 / 29
````

## PDF page 13

````text
presented byAj. The sharpness of this decrease in affinity is modulated by the cross-reactivityc
of the system. For instance, a high value ofc would result in all T-cell clones having a high
affinity to all APC populations. By contrast, at lowc, each T-cell cloneTi would have a high
affinity to only one distinct APC populationAj, for whichDH[i,j] = 0 (for details on modeling
the cross-reactive immune response, see [28, 29]).
At the start of the simulation, the number of effector and regulator cells on each robot is ini-
tialized toTE0 andTR0 respectively. Following this, Algorithm 3 (parameters in Table 2) is exe-
cuted by the robots in each control cycle, allowing the robots to run their internal CRM
instance. The robots begin by computing the distribution of estimated feature vectors, and the
corresponding density of APCs. The CRM is then numerically integrated for timeS, allowing
the system to respond to the different APCs. Finally, the robot decides the nature of each
observed feature vectorFVj by first computing the following quantities:
TE ¼
XM
i¼1
yijTEi
TR ¼
XM
i¼1
yijTRi
ð21Þ
and tolerating the feature vector as normal ifTR >TE. By contrast, ifTE >TR, the feature vec-
tor is classified as abnormal.
Detection of abnormally behaving robots. A reliable detection of abnormally behaving
robots is obtained by accumulating the CRM output over a series of consecutive control cycles
instead of classifying the behavioral feature vectors based on the CRM output in a single con-
trol cycle. Depending on the relative cost of tolerating an abnormally behaving robot (false
negatives) and of incorrectly classifying a robot as behaving abnormally (false positives), the
output may be interpreted in one of several ways. A simple scheme involves storing the pastn
outputs of the CRM-based abnormality detector and only detecting a robot as abnormal if its
feature vector has been classified as such for the majority of pastn control cycles. If fault
accommodation is expensive, while the presence of abnormally behaving robots has a relatively
small impact on performance,n could be set to a relatively high value. Conversely, in critical
tasks where abnormal behavior can be catastrophic,n could be set to a relatively low value.
In our implementation,n is set to 90 (corresponding to 9 s), to provide a suitable trade-off
between the latency in the detection of the faulty robot, and the number of false-positive inci-
dents. The robot is detected as behaving abnormally iff its feature vector has been classified as
such for the majority of the pastn control-cycles. Otherwise, the robot is treated as behaving
normally.
C. Distributed coalition formation on detected abnormal behavior
In order to accommodate an abnormally behaving or faulty robot, the robots of the swarm
have to first consolidate their individual decisions on their neighboring robots based on their
respective CRM instances, into a swarm-level decision on the normal/abnormal state of the
robots. Such a swarm-level agreement on the state of individual robots is formed via coalition
formation process, implemented distributedly in a multirobot system, and described below.
At the end of the 9 s interval, individual robots of the swarm accumulate their CRM output
to decide on the normal/abnormal status of their neighboring robots. Following this, Algo-
rithm 1 (Phase C) is executed to form coalitions on the status of individual robots, within the
duration of 1 s. All the robots of the swarm maintain an individual local coalition list of the
identificationi of the robots on which coalition has been formed (i2 [1, |R|]), and the result of
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 13 / 29
````

## PDF page 14

````text
the coalition (swarm’s decision on normal/abnormal status ofi). During the 1 s interval allo-
cated to form coalitions, each robot votes (as normal/abnormal) on the behavioral feature vec-
tors of neighboring robots on which a coalition has not yet been formed, by communicating a
voter data packet (Fig 2b). The neighboring robots accumulate the votes received on the fea-
ture vectors, counting each voter only once. Robots that receive more than five votes (deter-
mined empirically, aiming to reduce false positive rate) on a behavioral feature vector add the
corresponding robot to their local coalition list, along with the results of the vote. The updated
local coalition list is subsequently propagated across the swarm, using coalition data packets
(Fig 2c). Finally, at the end of the allocated 1 s interval, every robot of the swarm clears its local
coalition lists, to allow new coalitions to be formed in response to changes in robot behavior.
Experimental setup
We use a physics-based, discrete-time multirobot simulator named ARGoS [30], designed to
realistically simulate complex experiments involving large swarms of robots. We simulate a
robot swarm composed of 20 e-puck robots [24] situated in an environment with a size of
3 × 3 m2. The e-puck robot has a diameter of 7.5 cm, a maximum speed of 10 cm/s, and a con-
trol cycle of 0.1 s (full list of robot parameters in Table 1). In our experiments, the e-puck
robot model is equipped with eight infrared proximity sensors for obstacle avoidance and two
actuators which control the robots movement speed and direction. Each robot is also equipped
with a range and bearing extension board [31], which enables a robot to estimate the relative
location and orientation of neighboring robots.
A faithful simulation of the physical e-puck is accomplished by adding noise to the values of
the sensor readings, and to the desired actuator speeds of the simulated robot, so as to simulate
the stochasticity inherently associated with real robots (detailed description of employed noise
model in [32]). Infrared proximity sensors on the robot have a limited range of 10 cm, register
a reading between [0, 1], and is subject to additive uniform noise within ±0.1. By contrast, the
range-and-bearing sensors of the robot have a higher range of up to 100 cm, and are simulated
with the addition of a noise vector to the sensor reading. The length of the added vector follows
a Gaussian distribution N[0cm, 1cm], and the angle of the vector is simulated with uniform
noise within ±π radians. The simulated robots motor encoders employ an additive uniform
noise within ±0.1 cm/s, applied on the readings of motor speed of the left and right wheels of
the robot. Finally, the motors driving the two wheels of the robot are simulated with a multipli-
cative noise model following a Gaussian distribution N[0, 0.1], and applied independently on
the desired left and right wheel speeds of the robot.
Swarm behaviors
In our fault-detection system, the behaviors of the robots in a swarm are classified as normal/
abnormal, where abnormalities are consequent to faults in the robot. For our experiments,
fault detection is evaluated for both homogeneous and heterogeneous normal swarm
behaviors.
Homogeneous swarm behaviors
In the homogeneous swarm behaviors, all the robots of the swarm execute an identical swarm
behavior during the entire duration of the simulation. The swarm behaviors simulated are (i)
dispersion, (ii) aggregation, (iii) flocking, and (iv) homing towards a stationary landmark. At
the start of the experiment, the robots are randomly placed in the 3 × 3 m2 environment. The
robot behaviors are implemented using a subsumption architecture [33]. In dispersion, the
robots move in the opposite direction of the center of mass of their neighbors. By contrast, in
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 14 / 29
````

## PDF page 15

````text
aggregation, the robots move towards the center of mass of surrounding neighbors, but dis-
perse away if too close to their neighbors to avoid collisions. Similarly, homing robots move
towards a single pre-specified stationary beacon that serves as a landmark, and move away if
too close to the landmark or to other robots. The position of the beacon for homing is selected
at random at the start of the experiment. Finally, in flocking, the robots continually adjust
their velocity to that of neighboring robots, where the velocity of the neighboring robots is esti-
mated over a time-window ofWs s. The flocking robots aggregate towards and disperse from
neighbors, if they are too far away or close by, respectively (for source code details see Section
A in S1 File).
Heterogeneous swarm behaviors
The heterogeneous swarm behaviors require the robots of the swarm to execute complex (or
composite) behaviors, thus entailing the robots of the swarm to often exhibit distinct behaviors
at any given time of the simulation. In swarm robotics, foraging serves as an metaphor for a
broad range of important problems involving: cooperative exploration, navigation, resource
localisation, and recruitment [34, 35]. Therefore, in our experiments, the heterogeneous
swarm behavior simulated is cooperative foraging, wherein the robots of the swarm have to
locate a randomly placed resource site, gather resources from this site, and return the foraged
resources to a designated nest area (Fig 3a). For successful foraging, the following repertoire of
different behaviors are exhibited by individual robots of the swarm: (i) searching for resource
site; (ii) signaling the presence of new resource; (iii) homing towards signaled resource site;
and (iv) collecting and returning foraged resource to the nest. A finite state machine architec-
ture is employed to control the robot foraging behavior (see Fig 3b). At the start of the experi-
ment, the robot swarm is positioned at a nest site located at one end of the foraging arena. The
robots begin foraging by exploring their environment, employing the dispersion swarm behav-
ior. Upon locating the resource site, and with no existing beacon robots in its vicinity, the dis-
coverer robot transitions into a beacon. The beacon robot transmits a foraging signal utilizing
Fig 3. Foraging experiment setup for heterogeneously behaving swarm of 20-e-puck robots. A: The 9 m2 arena comprising a nest site, and the
foraging space with a randomly placed resource site. B: Finite state machine diagram controlling each and every robot of the swarm.
https://doi.org/10.1371/journal.pone.0182058.g003
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 15 / 29
````

## PDF page 16

````text
its range-and-bearing sensors. Exploring robot in range of the beacon home towards the forag-
ing signal, and upon locating the resource site, simulate the gathering of resources by remain-
ing stationary at the resource site. Once the resources are gathered, the foraging robot returns
to the nest site. At the nest, robots simulate the depositing of resources by remaining stationary
at the nest site. Upon successfully depositing the foraged resources at the nest, the robots
return back to the exploration state.
Faulty behaviors
In our multirobot simulator, faults are simulated directly in the robots sensors and actuators.
Consequently, the resulting faulty behavior of the robot correspond to the actions performed
by its controller, that is either provided with input from faulty sensors, or whose commands to
actuators are not executed correctly by the underlying hardware. The faults simulated in our
experiments are representative of seven different scenarios involving permanent failure in the
e-puck robots sensor and actuator devices (fault types detailed in Table 3).
Infrared proximity sensors. For the infrared proximity sensors, the faults represent sce-
narios involving disconnected proximity sensors (fault type PMIN), obstructions (e.g., a piece
of dust) stuck on the proximity sensors (fault type PMAX), and scenarios in-between these
two extremes such as an obstruction on the proximity sensor is temporarily and partially dis-
lodged as the robot moved about the environment (fault type PRND).
Range-and-bearing sensors. The fault on the range-and-bearing sensors (fault type
PRAB) assumes that all the range-and-bearing receivers of the robot are identically affected by
the fault. Consequent to this fault, the strength of the received signal on the range-and-bearing
receivers is impeded so that objects that are near to the faulty robot appear to be far.
Actuators. The faults in the e-pucks motors occur when one or both motors of the robot
malfunction, or if the tire on the robot’s wheel rim wears out. This fault prevents the robot
from rotating the affected wheel (left wheel LACT, right wheel RACT, both wheels BACT).
Results
In this section, we assess the performance of our fault-detection algorithm in different scenar-
ios. We first evaluate the capacity of a multirobot system to detect robots behaving faulty for
different combinations of normal (homogeneous and heterogeneous) behaviors, and faulty
Table 3. Types of faults, simulated on one robot, selected at random from the swarm.
Fault type Description Fault simulation† Devices affected
Fixed value
sensor faults
One or few sensor fail permanently and
return a fixed value
The faulty sensors return either, the smallest possible sensory
value of 0 (PMIN), the largest possible sensory value of 1 (PMAX),
or a randomly selected value U[0, 1] for each control-cycle the fault
occurs (PRND).
Four frontal IR
proximity sensors of
the e-puck.
Sensor offset
faults
One or few sensor fail permanently and
return a reading offset by a random value
The faulty sensors returns the true reading (undamaged sensor
reading) altered by an additional value, randomly selected U[75
cm, 100 cm] for range and U[−π, π] on bearing for each control-
cycle the fault occurs (ROFS).
Range and bearing
sensors of the e-puck.
Motor faults The motors of the robot malfunction, thus
preventing the robot from rotating the
affected wheel(s).
The desired wheel speed corresponding to the faulty motor is set
to 0 cm/s when the fault occurs (left wheel LACT, right wheel
RACT, both wheels BACT); subsequent commands to change the
wheel speed are ignored.
Left, right, or both the
motors of the e-puck.
† Function U[a, b] returns a randomly selected value from a uniform distribution between a and b.
https://doi.org/10.1371/journal.pone.0182058.t003
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 16 / 29
````

## PDF page 17

````text
behaviors. We then evaluate how frequently normally behaving robots are misclassified as
behaving faulty, and the influence of transitions in normal behavior on performance. Finally,
we assess the importance of the different components of our algorithm for successful fault
detection.
Robot swarm detects almost all injected faults
We ran experiments with a swarm of 20 e-puck robots. In the swarm, 19 of the 20 robots per-
formed one of the normal behaviors, that is, the aggregation, dispersion, flocking, or homing
homogeneous behaviors, or the foraging heterogeneous behavior. The remaining one robot
performed one of the faulty behaviors, PMIN, PMAX, PRND, ROFS, LACT, RACT, and
BACT. We ran 20 replicates for each of the 35 combinations of 5 normal and 7 faulty behav-
iors. Each replicate lasted 6,000 cycles (corresponding to 600 s), and we recorded the propor-
tion of time during which the swarm formed a majority coalition identifying the faulty robot.
The results are presented in the box-plots in Fig 4 for homogeneous swarm behaviors, and
Fig 5 for heterogeneous swarm behaviors, with one box for each combination of normal and
faulty behavior.
Detection of faults injected in homogeneously behaving swarms. The results show that
the median proportion of the time that the faulty robot was detected is above 0.50 in 23 out of
the 28 experimental setups with homogeneous swarm behaviors (see Fig 4). The multirobot
system successfully detected the faulty robot exhibiting fault types PMAX, PRND, LACT,
BACT, and RACT, achieving a mean performance of 0.89±0.14 (across the four homogeneous
swarm behaviors). By contrast, the robots exhibiting fault types PMIN and ROFS were only
detected in 0.55±0.36 and 0.32±0.41 proportion of time, respectively.
The poor fault-detection performance of fault types PMIN and ROFS, for the normal
homogeneous swarm behaviors of aggregation, dispersion, flocking and homing, is ascribed to
the following: (i) the malfunctioning sensor/motor device is unused in the experimental setup,
and thus has not effect on the faulty robots behavior (condition termed UNUSED-DEVICE); (ii)
the normal behaving robots of the swarm compensate for the faulty robots behavior, thus pre-
venting a disruption of the swarms behavior (SWARM-COMPENSATE); and (iii) the initial random
placement and orientations of the robots in some experiment replicates, and the subsequent
interactions between normally behaving robots and the faulty robot, results in their behaviors
being indistinguishable (INITIAL-POSITION).
In Table 4, we explain the situations that caused the poor fault detection performance, in
the context of specific normal swarm behaviors.
Detection of faults injected in heterogeneously behaving swarms. The performance of
our fault-detection algorithm was not affected by the robot swarms performing composite
swarm behaviors (Fig 5). During cooperative foraging, the robots of the swarm spent 64%, 6%,
2%, and 28% of their time assigned to exploration, signaling, retrieval of resources at foraging
site, and returning foraged resource to the nest, respectively (mean across 20 robots, and 6,000
control-cycles). Despite the complexity of the task, the multirobot system successfully detected
the faulty robots exhibiting fault types PMIN, PMAX, PRND, LACT, BACT, and RACT,
achieving a mean performance of 0.84±0.13 (across six fault types). However, for the fault type
ROFS, the multirobot system suffered a poor fault-detection performance, detecting the
abnormally behaving robot only a proportion of 0.01±0.02 of the time.
For the fault type ROFS, the low proportion of time that the faulty robot is detected is con-
sequent to UNUSED-DEVICE. The range-and-bearing sensors are not being used by the foraging
robots during their search for resource sites, and in their return to the nest (explore andreturn
tonest states in Fig 4a). Consequently, malfunctions in the range-and-bearing sensors do not
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 17 / 29
````

## PDF page 18

````text
affect the behavior of the faulty robot, and the faulty robot behavior is indistinguishable by the
swarm, from explorer robots and robots returning to the nest.
Robot swarm correctly tolerates normal swarm behaviors
The success of a fault detection system depends as much on its capacity to avoid false positives
and correctly classify normal swarm behaviors, as its capacity to detect the faulty robots. Con-
sequently, we evaluated our fault detection algorithm in a series of experiments in which all 20
Fig 4. Fault detection for homogeneously behaving robot swarm. Proportion of time the faulty robot is detected across 20 replicates, in each of the 28
distinct combinations of normal (aggregation, dispersion, flocking and homing) homogeneous swarm behaviors, and fault types (PMIN, PMAX, PRND, ROFS,
LACT, RACT, and BACT). On each box, the mid-line marks the median, and the box extends from the lower to upper quartile below and above the median.
Whisker outside the box indicate the maximum and minimum values, except in case of outliers, which are shown as crosses. Outliers are data points outside
of 1.5 times the interquartile range.
https://doi.org/10.1371/journal.pone.0182058.g004
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 18 / 29
````

## PDF page 19

````text
robots behaved normally, performing homogeneous and heterogeneous swarm behaviors. We
measured the proportion of time the robots were correctly classified by the multirobot system
as behaving normally (tolerated). In Fig 6, we have plotted the mean proportion of time that
robots are tolerated in each of 20 replicates of the five normal swarm behaviors (horizontal
axis), and the variation between the 20 robots observed in each replicate calculated as the dif-
ference between the maximum and minimum time tolerated (vertical axis).
The mean proportion of time that normally behaving robots were correctly classified was
high across all experiments, at 0.99±0.01 for aggregation, 0.98±0.01 for dispersion, 0.99±0.01
for flocking, 0.97±0.01 for homing, and 0.98±0.01 for cooperative foraging (Mean±SD). The
variation in time tolerated between the robots of the swarm, in individual replicates, is low
(less than 0.25), in all but two replicates of the robots performing the flocking behavior (see
Fig 5. Fault detection for heterogeneously behaving robot swarm. Proportion of time the faulty robot is detected across 20 replicates, in
each of the seven distinct combinations of normal (cooperative foraging) swarm behavior, and fault types (PMIN, PMAX, PRND, ROFS, LACT,
RACT, and BACT).
https://doi.org/10.1371/journal.pone.0182058.g005
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 19 / 29
````

## PDF page 20

````text
false positiveFP1 andFP2 in Fig 6). In these two replications, the false positives were conse-
quent to one to five robots taking longer to join the flock (the particular robots random walked
between 40 s and 120 s before they encountered the flock; all the other robots had initiated
flocking by 30 s into the experiment). The detected robots thus were, in fact, behaving abnor-
mally, consequent to their initial positions in the swarm, and not because of any faults on the
robots.
Fault detection unaffected by dynamic transitions in robot swarm
behaviors
A principal advantage of our fault-detection algorithm is that the classification of normal/
abnormal behaviors, for the detection of the faulty robots, is continually learned online while
the robots operate in the task environment. Therefore, our fault-detection system has the
capacity to adapt to changes in the normal robot swarm behaviors, while avoiding the misclas-
sification of normal behaviors as faulty. The minimization of false positive incidents is essen-
tial, as the subsequent fault diagnosis and fault accommodation procedures may not only be
costly, but could lead to the exclusion of capable robots from the multirobot system.
We setup a series of experiments to assess our fault-detection system’s capability to avoid
false positives when transitions in normal behavior occurred over time. We conducted 20 rep-
licates in which all robots switched behavior. Each experimental replicate had a duration of
1,500 s. In each replicate, the robots started out by performing a particular normal behavior
for the first 500 s, then gradually switched to a second behavior within the next 500 s, and
finally reverted back to their original behavior within the remaining 500 s of the experiment.
The fault-detection system was evaluated with three different combinations of behaviors: (i)
aggregation to dispersion to aggregation, (ii) dispersion to flocking to dispersion, and (iii)
flocking to homing to flocking. Robots were selected at random (following a uniform distribu-
tion) to switch their behavior, and the time between robots switching behavior was 0 s (behav-
ior transitioned instantaneously across swarm), 12.5 s, and 25.0 s (in three separate and
Table 4. Experiment conditions resulting in false-negative incidents in the detection of faulty robots.
UNUSED-DEVICE
ROFS/dispersion: The dispersing robots do not using the range-and-bearing sensor. Consequently, their
behavior is unaffected by the malfunctioning sensor.
SWARM-COMPENSATE
PMIN/aggregation, flocking: The robot with malfunctioning proximity sensors moves close in proximity to its
neighbors using its range-and-bearing sensors, thus forming part of the robot aggregate. In the aggregate,
the neighboring robots move out of the way of the faulty robot, thus compensating for its abnormal behavior,
and preventing collisions between the robots. Similarly for flocking, as the range-and-bearing sensor is
used to join a flock, and once in a flock the neighboring robots move out of the way to avoid collisions,
flocking continues unhindered. When the abnormally behaving robot suffering from PMIN is temporarily
stuck moving against a wall, out of range of the aggregate, it is detected as faulty.
ROFS/flocking: For faults in robots manifested by introducing an offset in the range-and-bearing sensor
reading (selected at random at the start of each control cycle), due to the large size of the flocking swarm,
as long as the faulty robot heads in the general direction of the flock (control cycles where a small bearing
offset is introduced), it continues to follow in close proximity (approximately 15 cm from nearest neighbour
in flock).
INITIAL-POSITION
ROFS/homing: In the replicates when the homing beacon is positioned close to the arena wall, instead of
having all the robots of the swarm homing around the beacon, we have some dispersing robots continually
moving in and out of range of the beacon. The robot inflicted with the fault type ROFS behaves similarly to
these dispersing robots, and is therefore classified as normal by the swarm.
https://doi.org/10.1371/journal.pone.0182058.t004
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 20 / 29
````

## PDF page 21

````text
independent experimental setups, for each of the behavior combinations). The results, in
terms of the proportion false-positive incidents, for the different behavior combinations and
transition periods are shown in Fig 7.
Our fault-detection system achieved a low number of false-positive incidents for all three
behavior transition combinations evaluated. The mean proportion of reported false-positive
incidents sustained by the multirobot was no more than 0.01 for the aggregation–dispersion,
dispersion–flocking, and flocking–homing behavior transition combinations. Additionally,
the proportion of false-positive incidents incurred by the multirobot was not affected by the
robot swarm behavior switching times (Kruskal-Wallis test: number of false-positive incidents
not significantly different from each other, allp> 0.1).
Fig 6. Tolerance to normal robot swarm behavior. Mean and variation in proportion of time robots tolerated, across the 20 robots of the
multirobot system, in each of 20 replicates, and five normal behaviors: (A) aggregation (circles), (B) dispersion (crosses), (C) homing towards
stationary landmark (pluses), (D) flocking (squares), and (E) cooperative foraging (asterisks).
https://doi.org/10.1371/journal.pone.0182058.g006
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 21 / 29
````

## PDF page 22

````text
Fault detection resilient to perturbations in the robot swarm environment
Our fault-detection system’s capability to avoid false positives was also assessed when normal
behavior transitions were consequent to perturbations of the swarm’s task environment. The
foraging case study (Fig 3) was selected for these experiments, as the robots of the swarm are
required to adapt to changes in their environment. We conducted 20 replicates in which the
foraging environment was perturbed. Each experimental replicate had a duration of 3,000 s,
and comprised of three stages. In Stage 1, the foraging resource site was randomly located in
the 3 × 3 m2 arena (Fig 3a), at least 2 m from the nest site. Subsequently, in Stage 2, the
resource site was removed from the environment, to represent a scarcity of resources. In Stage
3 of the experiment, the resource site was quadrupled in size, and placed no more than 10 cm
from the nest site, to represent an abundance of resources. Each of the three stages lasted for
1000 s, to make sure all the robots of the swarm had adapted their behavior to the perturbed
foraging environment. The number of robots allocated to different foraging behaviors in each
Fig 7. Tolerance to changes in normal robot swarm behavior. Proportion of false-positive incidents across the 20 robots of the multirobot
system, in each of 20 replicates, and two transitions in normal behavior: (A) aggregation to dispersion to aggregation, (B) dispersion to flocking
to dispersion, and (C) flocking to homing to flocking. Robots transitioned between the swarm behaviors in intervals of 0 s (instantaneously
across the swarm), 12.5 s, and 25 s, in three separate and independent experimental setups.
https://doi.org/10.1371/journal.pone.0182058.g007
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 22 / 29
````

## PDF page 23

````text
of the three foraging environments, and the proportion false-positive incidents, are shown in
Fig 8.
In our experiments, perturbations to the foraging environment significantly affected the
number of robots allocated to exploration, signaling, resource retrieval and transportation to
the nest (Kruskal-Wallis test,p< 0.001 for all four behaviors; Fig 8a). The transition to an
environment with an absence of resources (Stage 1 to Stage 2) resulted on average in a 81.5%
increase in the number of explorer robots (searching for resources), a 89.4% decrease in the
number of robots returning foraged resources to the nest, and was accompanied by a complete
absence of robots signaling new resource locations, and retrieving further resources at foraging
sites. The subsequent perturbation to an environment with an abundance of resources (Stage 2
to Stage 3) translated into a 73.2% decrease in explorer robots, and a 12.4% increase in robots
returning foraged resources to the nest. Furthermore, in this environment, 16.7% and 2.8% of
the robots in the swarm exhibited signaling and resource retrieval behaviors, respectively. In
summary, the robots of the swarm allocated themselves to different behavior roles in conse-
quence to the nature of the perturbation in their environment.
Our fault-detection algorithm achieved a low number of false-positive incidents in all three
sequentially evaluated foraging environments (in Stage 1, Stage 2, and Stage 3, mean propor-
tion of false positives no more than 0.01, see Fig 8b). In perturbing the foraging environment
by removing resources (Stage 2), the robots accumulated a slightly higher proportion of false-
positive incidents at 0.03±0.02 (Mean±SD) during the behavior transition time-window
immediately following the perturbation (Kruskal-Wallis test while correcting for size of transi-
tion time-window of 140 s for robots to transport already foraged resources to the nest,
p< 0.001). However, environment perturbations did not always translate to an increase in
false-positive incidents. The subsequent perturbation to an abundant resource environment
(Stage 3) registered a negligible proportion of false-positive incidents at 0.001±0.003 in the
Fig 8. Tolerance to perturbations in the foraging environment. The robots were first perturbed to a foraging environment comprising an absence of
resources (Stage 1 to Stage 2), and subsequently to an environment with an abundance of resources (Stage 2 to Stage 3): (A) Median ± IQR of robots
exhibiting distinct behaviors of exploration, signaling, retrieval of resources at foraging site, and returning foraged resource to the nest, all during cooperative
foraging, and (B) the proportion of false-positive incidents across the 20 robots of the swarm, in each of 20 replicates.
https://doi.org/10.1371/journal.pone.0182058.g008
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 23 / 29
````

## PDF page 24

````text
behavior transition time-window (required to locate the newly introduced abundant resource
site, estimated empirically at 50 s) following perturbation. In summary, our fault-detection sys-
tem is largely resilient to environment changes. While some environment perturbations trans-
late to an increase in false-positives, the number of such incidents remains minuscule—even
during such perturbations.
Importance of different algorithmic components on robot swarm
performance in fault detection
The robot swarm in our experiment relies on the following three distinct algorithmic compo-
nents to perform fault detection: (i) Phase A—robots of the swarm estimate the behavioral fea-
tures of their neighbors, and subsequently employ an inter-robot voting scheme to select the
most popular feature values for each observed robot; (ii) Phase B—every robot detects abnor-
mally behaving neighbors, based on a simple majority on normal/abnormal behavior classifi-
cations of its CRM accumulated over a series of consecutive control cycles; and (iii) Phase C—
the robots form voting coalitions to consolidate their individual-level decisions on the detected
behavioral abnormalities. We assessed the importance of each of these three phase on the
fault-detection performance. Our results, detailed in Section B in S1 File, reveal that all three
phases of our implemented fault-detection system are necessary for the swarm to achieve good
performance. By employing our system, the robot swarm is not only capable of accurately
detecting faulty robots in the swarm, but is also able to avoid false positives in classifying nor-
mal/faulty behaviors, despite changes in normal behavior, and perturbations in the swarm’s
task environment.
Discussion
In this study, we presented a decentralized exogenous fault-detection system for robot swarms.
The process of fault detection follows three phases: (i) behavior observation, wherein robots of
the swarm observe the behaviors of their neighbors over a period of time, subsequently encod-
ing their observations as binary feature vectors; (ii) behavior classification, wherein an instance
of the CRM [19] is run by every robot of the swarm to classify observed behaviors as normal/
abnormal. Abnormalities are a symptom of faults in the observed robot; and (iii) coalition for-
mation, robot consolidate their individual decisions on the classified abnormal behaviors into
a swarm-level decision on the identity of the faulty robots.
Obtaining reliable inter-robot behavior observations in a distributed manner, the first
phase of our fault-detection process, is challenging in large-scale swarms, but crucial for accu-
rate fault detection. Robots observe the behaviors of their neighbors, using noisy sensors with
limited range, essentially constraining the observations to be brief and sporadic. In taking
advantage of the large number of robots in a swarm, multiple independent observation sources
of the robot’s behavior improves the robustness in the estimated behavioral features. In our
experiments, the range-and-bearing sensors onboard the e-puck robot are employed for
behavior observation. The range-and-bearing sensors are readily available on many swarm
robot platforms (e.g., see extension modules for Khepera III [36], eye-bot [37], foot-bot [38]
and e-puck robots [39]). In the absence of a dedicated range-and-bearing sensor, time-divi-
sion-multiplexed IR proximity sensors may provide the robots with equivalent sensor readings
[40]. Alternate observation sensors such as popular onboard camera sensors may also be used
for behavior observations, assisted by fiducial markers [41, 42] tagged on the robots of the
swarm [43].
In the second phase of our fault-detection process, the classification output of the CRM
abnormality detector is accumulated over a series of consecutive control cycles, prior to
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 24 / 29
````

## PDF page 25

````text
consensus formation on the detection of the faulty robot. Our results revealed that an increase
in the length of the accumulation time window always translated into a lower number of false-
positive incidents, accompanied however by a higher latency in the detection of faulty robots.
The cost of accommodating a faulty robot is an important consideration in deciding the length
of this accumulation time window. Scenarios wherein fault accommodation is expensive, and
the immediate detection of faulty robots is not crucial to success of the swarm’s mission, may
benefit from a high time window. By contrast, in critical tasks where faulty robot behavior may
be catastrophic, the length of the accumulation time-window may be set to a relatively low
value. While the fault accommodation cost may be valued based on prior knowledge of the
swarm’s environment [44, 45], the possibility of dynamically costing fault accommodation
remains an open question.
In our simulations, every robot of the swarm is synchronized in their fault-detection cycles.
However, as local synchronization between robots in close proximity is sufficient for our dis-
tributed approach to fault detection, synchronization may easily be enforced in experiments
with real robots (e.g., see synchronous flashing of fireflies [46], and bacterial quorum-sensing
[47] applied to distributedly synchronize robot swarms [13, 48–50]). Furthermore, in our
study, a relatively low degree of desynchronization of the robots internal clock did not severely
impact the swarm’s performance in fault detection. In preliminary experiments (detailed in
Table A in S1 File), a random perturbation of every robots internal clock following N(5s, 2.5s)
resulted in the faulty robot continuing to be detected in most experiment replicates
(Mean ± SD proportion of replicates, Sync.: 0.9±0.2, De-sync.: 0.8±0.2, Kruskal-Wallis test,
p< 0.001), requiring a relatively higher time latency for fault detection (Sync.: 51.4 ± 18 s, De-
sync.: 126.8 ± 35 s,p< 0.001). The impact of a more severe desynchronization of the robots on
the performance of the swarm in fault detection is to be studied further.
A multi-layered approach to fault detection [7] integrates both endogenous [3–6] and exog-
enous fault detection [8–10, 12–14, 18, 51] in their design, consequently benefiting from both
approaches. Robots employing a multi-layered approach can utilize the multitude of robots in
large-scale swarms for exogenous fault detection, while simultaneously relying on endogenous
fault detection when isolated, or in scenarios where a faulty robot’s neighbors may compensate
for its abnormal behavior (see Table 4, SWARM-COMPENSATE fault-negative incidents).
With a robot behavior observation model already in place, our exogenous fault-detection sys-
tem may be easily extended with the inclusion of an endogenous fault-detection component.
Such a component would allow robots to detect faults endogenously by comparing proprio-
ceptively computed behavioral feature vectors, with behavioral feature vectors communicated
by observing neighbors. In utilizing such an approach, false-negatives incidents due to the
robot swarm compensating for abnormally behaving robots, would be avoided.
Conclusions
Robot fault detection and fault tolerance represent two of the most important problems in the
field of multirobot systems. Robot swarms in many real world scenarios, operating in unstruc-
tured environments for instance, require a fault-detection system that can adapt to temporal
variations in the robots behavior and perturbations to the environment [52, 53]. The fault-
detection system presented in this study demonstrates these capabilities. Namely, our fault
detection system provides the following significant contributions for robot swarms:
• Distributed behavior observation model, which is resilient to sensory noise and intermittent
and sporadic robot observations. Unlike previous work (e.g., [7]), our robots do not have to
interrupt their task to observe each other for fault detection.
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 25 / 29
````

## PDF page 26

````text
• Normal/faulty behavior-classification system [19] which can be tuned to balance the trade-
off between latency in faulty detection and the number of false-positive incidents.
• A consensus algorithm to transcend normal/faulty decisions made by individual robots to a
robust swarm-level decision on the status of the robot. Such a robust collective decision is
critical to extend our algorithms to provide fault-recovery strategies for a robot swarm.
• Our resulting behavior-driven fault detection system operates independently of the control-
ler architecture employed to execute the swarm behavior.
While our experiments have been performed in simulation, largely due to the high cost of
individual e-puck robots, noise has been added to simulate the degree of stochasticity inher-
ently associated with real robots. In ongoing work, we are investigating the deployment of our
fault-detection system on a relatively small swarm of real mobile robots, and the potential for
using our fault-detection system in more challenging outdoor scenarios.
Supporting information
S1 File. Electronic supplements of robot swarm simulation souce code and the ablation
analysis of the fault-detection system.
(PDF)
Acknowledgments
D.T. acknowledges support from a Marie Curie Intra-European Fellowship (Project: GiFteD-
MrS, EC Grant No. 623620). A.C. acknowledges support from the Fundac¸ão para a Ciência e a
Tecnologia (FCT) through grant UID/EEA/50008/2013. J.T. acknowledges support from the
EPSRC grant number EP/K040820/1.
Author Contributions
Conceptualization: Danesh Tarapore, Jon Timmis.
Data curation: Danesh Tarapore.
Formal analysis: Danesh Tarapore, Anders Lyhne Christensen.
Funding acquisition: Danesh Tarapore, Jon Timmis.
Investigation: Danesh Tarapore.
Methodology: Danesh Tarapore, Anders Lyhne Christensen.
Project administration: Jon Timmis.
Software: Danesh Tarapore.
Supervision: Danesh Tarapore.
Validation: Danesh Tarapore, Anders Lyhne Christensen.
Visualization: Danesh Tarapore, Anders Lyhne Christensen.
Writing – original draft: Danesh Tarapore, Anders Lyhne Christensen.
Writing – review & editing: Danesh Tarapore, Anders Lyhne Christensen, Jon Timmis.
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 26 / 29
````

## PDF page 27

````text
References
1. Dorigo M, Birattari M, Brambilla M. Swarm robotics. Scholarpedia. 2014; 9(1):1463. https://doi.org/10.
4249/scholarpedia.1463
2. Duan Zh, Cai Zx, Jin-xia Y. Fault diagnosis and fault tolerant control for wheeled mobile robots under
unknown environments: A survey. In: Proceedings of the 2005 IEEE International Conference on
Robotics and Automation (ICRA). IEEE Press, Piscataway, NJ; 2005. p. 3428–3433.
3. Christensen AL, O’Grady R, Birattari M, Dorigo M. Fault Detection in Autonomous Robots Based on
Fault Injection and Learning. Autonomous Robots. 2008; 24(1):49–67. https://doi.org/10.1007/s10514-
007-9060-9
4. Goel P, Dedeoglu G, Roumeliotis SI, Sukhatme GS. Fault detection and identification in a mobile robot
using multiple model estimation and neural network. In: Proceedings of the IEEE International Confer-
ence on Robotics and Automation. vol. 3. Boston, MA: IEEE Press; 2000. p. 2302–2309.
5. Dixon W, Walker ID, Dawson D. Fault detection for wheeled mobile robots with parametric uncertainty.
In: Proceedings of the 2001 IEEE/ASME International Conference on Advanced Intelligent Mechatro-
nics. vol. 2. IEEE Press, Piscataway, NJ; 2001. p. 1245–1250.
6. Amoozgar MH, Chamseddine A, Zhang Y. Experimental test of a two-stage Kalman filter for actuator
fault detection and diagnosis of an unmanned quadrotor helicopter. Journal of Intelligent & Robotic Sys-
tems. 2013; 70(1-4):107–117. https://doi.org/10.1007/s10846-012-9757-7
7. Carrasco RA, Nu´ñez F, Cipriano A. Fault detection and isolation in cooperative mobile robots using mul-
tilayer architecture and dynamic observers. Robotica. 2011; 29(04):555–562. https://doi.org/10.1017/
S0263574710000457
8. Parker L. ALLIANCE: An architecture for fault tolerant multirobot cooperation. IEEE Transactions on
Robotics and Automation. 1998; 14(2):220–240. https://doi.org/10.1109/70.681242
9. Gerkey BP, Matarić MJ. Sold!: Auction methods for multirobot coordination. IEEE Transactions on
Robotics and Automation. 2002; 18(5):758–768. https://doi.org/10.1109/TRA.2002.803462
10. Bernardine Dias M, Zinck M, Zlot R, Stentz A. Robust multirobot coordination in dynamic environments.
In: Proceedings of the IEEE International Conference on Robotics and Automation. vol. 4. IEEE Press,
Piscataway, NJ; 2004. p. 3435–3442.
11. Gerkey BP, Matarić MJ. Pusher-watcher: An approach to fault-tolerant tightly-coupled robot coordina-
tion. In: Proceedings of the IEEE International Conference on Robotics and Automation. IEEE Press,
Piscataway, NJ; 2002. p. 464–469.
12. Ozkan M, Kirlik G, Parlaktuna O, Yufka A, Yazici A. A multi-robot control architecture for fault-tolerant
sensor-based coverage. International Journal of Advanced Robotic Systems. 2010; 7(1):67–74. https://
doi.org/10.5772/7252
13. Christensen AL, O’Grady R, Dorigo M. From Fireflies to Fault Tolerant Swarms of Robots. IEEE Trans-
actions on Evolutionary Computation. 2009; 13(4):754–766. https://doi.org/10.1109/TEVC.2009.
2017516
14. Daigle MJ, Koutsoukos XD, Biswas G. Distributed diagnosis in formations of mobile robots. IEEE Trans-
actions on Robotics. 2007; 23(2):353–369. https://doi.org/10.1109/TRO.2007.895081
15. Mutambara AGO. Decentralized Estimation and Control for Multisensor Systems. Boca Raton, FL:
CRC Press; 1998.
16. Millard AG, Timmis J, Winfield AF. Towards exogenous fault detection in swarm robotic systems. In:
Towards Autonomous Robotic Systems. Berlin Heidelberg: Springer; 2013. p. 429–430.
17. Millard AG, Timmis J, Winfield AF. Run-time detection of faults in autonomous mobile robots based on
the comparison of simulated and real robot behaviour. In: Proceeding of the IEEE/RSJ International
Conference on Intelligent Robots and Systems (IROS). IEEE Press; 2014. p. 3720–3725.
18. Lau H, Bate I, Cairns P, Timmis J. Adaptive data-driven error detection in swarm robotics with statistical
classifiers. Robotics and Autonomous Systems. 2011; 59(12):1021–1035. https://doi.org/10.1016/j.
robot.2011.08.008
19. Tarapore D, Lima PU, Carneiro J, Christensen AL. To err is robotic, to tolerate immunological: fault
detection in multirobot systems. Bioinspiration and Biomimetics. 2015; 10(1):016014. Available from:
http://stacks.iop.org/1748-3190/10/i=1/a=016014 https://doi.org/10.1088/1748-3190/10/1/016014
PMID: 25642825
20. Leon K, Perez P, Lage A, Farob J, Carneiro J. Modelling T-cell-Mediated Suppression Dependent on
Interactions in Multicellular Conjugates. Journal of Theoretical Biology. 2000; 207(2):231–254. https://
doi.org/10.1006/jtbi.2000.2169 PMID: 11034831
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 27 / 29
````

## PDF page 28

````text
21. Leon K, Lage A, Carneiro J. Tolerance and immunity in a mathematical model of T-cell mediated sup-
pression. Journal of Theoretical Biology. 2003; 225:107–126. https://doi.org/10.1016/S0022-5193(03)
00226-1 PMID: 14559064
22. Carneiro J, Leon K, Caramalho I, Van Den Dool C, Gardner R, Oliveira V, et al. When three is not a
crowd: a Crossregulation Model of the dynamics and repertoire selection of regulatory CD4+ T cells.
Immunological Reviews. 2007; 216(1):48–68. https://doi.org/10.1111/j.1600-065X.2007.00487.x
PMID: 17367334
23. Tarapore D, Christensen AL, Timmis J. Abnormality Detection in Robots Exhibiting Composite Swarm
Behaviours. In: Proceedings of the European Conference on Artificial Life (ECAL). Boston, MA: MIT
Press; 2015. p. 406–413.
24. Mondada F, Bonani M, Raemy X, Pugh J, Cianci C, Klaptocz A, et al. The e-puck, a robot designed for
education in engineering. In: Proceedings of the 9th conference on autonomous robot systems and
competitions. vol. 1. IPCB: Instituto Polite´cnico de Castelo Branco; 2009. p. 59–65.
25. Siegwart R, Nourbakhsh IR, Scaramuzza D. Introduction to autonomous mobile robots. MIT press;
2011.
26. Gelman A, Carlin JB, Stern HS, Rubin DB. Bayesian data analysis. vol. 2. Taylor & Francis; 2014.
27. Butcher J. 23. In: Numerical methods for ordinary differential equations. 2nd ed. John Wiley & Sons,
West Sussex, England; 2003.
28. De Castro LN, Timmis J. Artificial immune systems: a new computational intelligence approach.
Springer Science & Business Media; 2002.
29. Flower DR, Timmis J, et al. In silico immunology. Springer; 2007.
30. Pinciroli C, Trianni V, O’Grady R, Pini G, Brutschy A, Brambilla M, et al. ARGoS: a Modular, Parallel,
Multi-Engine Simulator for Multi-Robot Systems. Swarm Intelligence. 2012; 6(4):271–295. https://doi.
org/10.1007/s11721-012-0072-5
31. Gutie´rrez A, Campo A, Dorigo M, Amor D, Magdalena L, Monasterio-Huelin F. An Open Localization
and Local Communication Embodied Sensor. Sensors. 2008; 8(11):7545–7563. https://doi.org/10.
3390/s8117545 PMID: 27873944
32. Garattoni L, Francesca G, Brutschy A, Pinciroli C, Birattari M. Software Infrastructure for E-puck (and
TAM). IRIDIA, Universite´ Libre de Bruxelles; 2015. Tech Report No. TR/IRIDIA/2015-004.
33. Brooks R. A robust layered control system for a mobile robot. IEEE Journal of Robotics and Automation.
1986; 2(1):14–23. https://doi.org/10.1109/JRA.1986.1087032
34. Brambilla M, Ferrante E, Birattari M, Dorigo M. Swarm robotics: a review from the swarm engineering
perspective. 2013; 7(1):1–41.
35. Bayındır L. A review of swarm robotics tasks. 2016; 172(8):292–321.
36. Pugh J, Raemy X, Favre C, Falconi R, Martinoli A. A fast onboard relative positioning module for multiro-
bot systems. IEEE/ASME Transactions on Mechatronics. 2009; 14(2):151–162. https://doi.org/10.
1109/TMECH.2008.2011810
37. Roberts JF, Stirling T, Zufferey JC, Floreano D. 3-D relative positioning sensor for indoor flying robots.
Autonomous Robots. 2012; 33(1-2):5–20. https://doi.org/10.1007/s10514-012-9277-0
38. Roberts JF, Stirling TS, Zufferey JC, Floreano D. 2.5 D infrared range and bearing system for collective
robotics. In: Intelligent Robots and Systems, 2009. IROS 2009. IEEE/RSJ International Conference on.
IEEE; 2009. p. 3659–3664.
39. Gutie´rrez A´ , Campo A, Dorigo M, Donate J, Monasterio-Huelin F, Magdalena L. Open e-puck range &
bearing miniaturized board for local communication in swarm robotics. In: Robotics and Automation,
2009. ICRA’09. IEEE International Conference on. IEEE; 2009. p. 3111–3116.
40. Kelly I, Martinoli A. A scalable, on-board localisation and communication system for indoor multi-robot
experiments. Sensor Review. 2004; 24(2):167–180. https://doi.org/10.1108/02602280410525968
41. Olson E. AprilTag: A robust and flexible visual fiducial system. In: Proceedings of the 2011 IEEE Inter-
national Conference on Robotics and Automation (ICRA). IEEE; 2011. p. 3400–3407.
42. Garrido-Jurado S, Muñoz-SalinasR, Madrid-Cuevas FJ, Marı´n-Jime´nez MJ. Automatic generation and
detection of highly reliable fiducial markers under occlusion. Pattern Recognition. 2014; 47(6):2280–
2292. https://doi.org/10.1016/j.patcog.2014.01.005
43. Olson E, Strom J, Goeddel R, Morton R, Ranganathan P, Richardson A. Exploration and Mapping with
Autonomous Robot Teams. Communications of the ACM. 2013 March; 56(3). Available from: http://doi.
acm.org/10.1145/2428556.2428574 https://doi.org/10.1145/2428556.2428574
44. Varshney PK. Distributed detection and data fusion. Springer Science & Business Media; 2012.
45. Al Hage J, El Najjar ME, Pomorski D. Fault tolerant multi-sensor fusion based on the information gain.
In: Journal of Physics: Conference Series. vol. 783. IOP Publishing; 2017. p. 012011.
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 28 / 29
````

## PDF page 29

````text
46. Buck J, Buck E. Toward a functional interpretation of synchronous flashing by fireflies. The American
Naturalist. 1978; 112(985):471–492. https://doi.org/10.1086/283291
47. Ng WL, Bassler BL. Bacterial quorum-sensing network architectures. Annual Review of Genetics.
2009; 43:197–222. https://doi.org/10.1146/annurev-genet-102108-134304 PMID: 19686078
48. Bechon P, Slotine JJ. Synchronization and quorum sensing in a swarm of humanoid robots. arXiv pre-
print arXiv:12052952. 2012;.
49. Trianni V, Nolfi S. Self-organizing sync in a robotic swarm: a dynamical system view. IEEE Transactions
on Evolutionary Computation. 2009; 13(4):722–741. https://doi.org/10.1109/TEVC.2009.2015577
50. Perez-Diaz F, Zillmer R, Groß R. Firefly-Inspired Synchronization in Swarms of Mobile Agents. In: Pro-
ceedings of the International Conference on Autonomous Agents and Multiagent Systems. IFAAMAS,
Red Hook, NY; 2015. p. 279–286.
51. Heredia G, Caballero F, Maza I, Merino L, Viguria A, Ollero A. Multi-unmanned aerial vehicle (UAV)
cooperative fault detection employing differential global positioning (DGPS), inertial and vision sensors.
Sensors. 2009; 9(9):7566–7579. https://doi.org/10.3390/s90907566 PMID: 22400008
52. Parker LE. Current State of the Art in Distributed Autonomous Mobile Robotics. In: Proceedings of
theInternational Symposium on Distributed Autonomous Robotic Systems. Springer, Berlin, Germany;
2000. p. 3–12.
53. Dunbabin M, Marques L. Robots for Environmental Monitoring: Significant Advancements and Applica-
tions. Robotics Automation Magazine, IEEE. 2012; 19(1):24–39. https://doi.org/10.1109/MRA.2011.
2181683
Fault detection for robot swarms
PLOS ONE | https://doi.org/10.1371/journal.pone.0182058 August 14, 2017 29 / 29
````
