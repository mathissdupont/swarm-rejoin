Original authors: Spanghero, Marco and Zhang, Kewei and Papadimitratos, Panagiotis. Source: https://doi.org/10.33012/2020.17719. Accessed 2026-11-29. License: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/); rights evidence: https://arxiv.org/abs/2202.10838v1. Automatic format conversion only; preserve original copyright and third-party notices.

# Authenticated Time for Detecting GNSS Attacks

Automatic full-document text transcription. All source pages are represented below. Page text is preformatted to retain extracted line breaks; equations, columns, tables, and figures must be checked against the unchanged original PDF. This is not a paper review.

## PDF page 1

````text
Authenticated time for detecting GNSS attacks
Marco Spanghero
Networked Systems Security Group
KTH Royal Institute of Technology
Stockholm, Sweden
marcosp@kth.se
Kewei Zhang
Networked Systems Security Group
KTH Royal Institute of Technology
Stockholm, Sweden
kewei@kth.se
Panagiotis Papadimitratos
Networked Systems Security Group
KTH Royal Institute of Technology
Stockholm, Sweden
papadim@kth.se
Abstract—Information cross-validation can be a powerful tool
to detect manipulated, dubious GNSS data. A promising ap-
proach is to leverage time obtained over networks a mobile device
can connect to, and detect discrepancies between the GNSS-
provided time and the network time. The challenge lies in having
reliably both accurate and trustworthy network time as the basis
for the GNSS attack detection. Here, we provide a concrete
proposal that leverages, together with the network time servers,
the nearly ubiquitous IEEE 802.11 (Wi-Fi) infrastructure. Our
framework supports application-layer, secure and robust real
time broadcasting by Wi-Fi Access Points (APs), based on hash
chains and infrequent digital signatures veriﬁcation to minimize
computational and communication overhead, allowing mobile
nodes to efﬁciently obtain authenticated and rich time infor-
mation as they roam. We pair this method with Network Time
Security (NTS), for enhanced resilience through multiple sources,
available, ideally, simultaneously. We analyze the performance
of our scheme in a dedicated setup, gauging the overhead
for authenticated time data (Wi-Fi timestamped beacons and
NTS). The results show that it is possible to provide security
for the external to GNSS time sources, with minimal overhead
for authentication and integrity, even when the GNSS-equipped
nodes are mobile, and thus have short interactions with the Wi-
Fi infrastructure and possibly intermittent Internet connectivity,
as well as limited resources.
I. I NTRODUCTION
Cost effective, compact, high precision Global Navigation
Satellite Systems (GNSS) receivers enable the integration
of precise location and timing services in diverse, mobile
platforms, ranging from cars to smart-phones to Internet of
Things devices. While bringing extensive beneﬁts to users,
the intrinsic lack of security in GNSS [1] exposes new attack
surfaces. Civilian-grade GPS and GLONASS do not guarantee
the authenticity of the received signals. Even though this prob-
lem is being addressed by GALILEO’s Navigation Message
Authentication (NMA) ([2]–[4]), it will not preclude all the
attacks (e.g., Distance Decreasing [5], [6]). At the same time,
easy accessibility to software-deﬁned radios and open source
software simulators, reduce the cost of platforms capable of
mounting advanced attacks ([7]–[10]). This is a signiﬁcant
threat, successfully demonstrated in simulated attack scenarios
and it can disrupt the availability, accuracy or correctness of
the GNSS information.
This is why defensive methods have been investigated.
Beyond modifying GNSS, e.g. with NMA, various defense
mechanisms can be implemented on the receiver side ([11]–
[15]). Countermeasures based on Inertial Measurement Units
(IMUs) ([16], [17]), signal processing such as Automatic Gain
Control (AGC) monitoring and phase measurements across
multiple antennas, are few examples of defenses based on in-
tegrating external sensors or exploiting physical characteristics
of the signal ([18]–[22]).
Most of the developed defense approaches do not lever-
age the likely network connectivity of the GNSS equipped
platforms. In fact, modern devices can have access to several
sources of information for validating GNSS obtained location
and timing. Such a capability can be valuable as it could
be readily deployed to safeguard GNSS-based position (and
timing). The recent results in [23] exploit the co-existence
of multiple time sources to cross-validate time information
obtained from the GNSS receiver, demonstrating how a com-
bination of different time sources can be used to detect
deviations in GNSS time and detect GNSS attacks that caused
such time deviations. In the context of protecting mobile
phones from spooﬁng, side-information based approaches,
such as time sources, inertial sensors and A-GPS (Assisted
GPS) information [24] are also investigated.
Even though existing approaches, such as [23], raise the
bar, it is paramount to have trustworthy information from
the leveraged alternate sources. If not, in the presence of an
adversary that can attack both the GNSS side (e.g., spooﬁng)
and the Internet side (e.g., impersonating or manipulating the
alternate source of time information), the detection would
fail. Time sources such as the Network Time Protocol (NTP),
3G/4G Radio Base Stations (RBSs) and WiFi Access Points
(APs) can provide accurate timestamps. But they do not
immediately offer protection of the time information, allowing
powerful attackers to feed the victim receiver with tampered
time information. The lack of authentication in NTP frames
and WiFI beacons can be exploited by a malicious actor that
forges messages to arbitrarily skew the time of requesting
clients; it can block legitimate replies and substitute them
with bogus ones [25], aiming to overtake the attack detection
system.
Beyond the aforementioned vulnerability, using NTP and
Internet-based time services assumes the GNSS-equipped de-
vice is able to frequently connect to the remote infrastructure.
In high mobility scenarios, the interaction between different
entities is limited in time by their relative speed; establishing
a link with an AP, ideally a trusted one, might be hard for
highly mobile nodes. Cellular internet access can be more
arXiv:2202.10838v1  [cs.CR]  22 Feb 2022
````

## PDF page 2

````text
effective, yet it can be challenging in dense network areas
or in rural environments. Cellular RBS physical layer can
provide accurate time information (Primary Synchronization
Signals (PSS) [26], [27]), but exploiting this information
comes at a signiﬁcantly higher implementation complexity
for the receiver. Furthermore, as the cellular infrastructure
relies on GNSS to maintain synchronization between RBSs,
an RBS may be under the inﬂuence of an attacker we want
to defend the mobile nodes from. Hence, a connection-less
approach, based on opportunistic information could be less
complex to implement and applicable, particularly in an urban
environment, with dense APS deployment.
It is, of course, critical to authenticate the timing informa-
tion from the time servers and the APs. To address this, we
investigate the use of Network Time Security (RFC 7380 [28])
and we propose an authentication scheme for WiFi beacons,
studying different conﬁgurations for authenticated time broad-
cast. The result is a framework that supports authenticated time
provision to cross-validate GNSS-obtained time, leveraging
mainstream mobile systems. Building on the approach of [23]
and [24], our scheme supports different options to safeguard
time information. In particular, we investigate how to achieve
this with low computation and communication cost, and rea-
sonable credential management complexity. We are interested
in a solution that, while being easy to deploy, remains effective
even with intermittent Internet connectivity. Existing numerous
timing servers, ubiquitous, redundant WiFi APs for resilience
to misbehavior, and low cost cryptographic protection are the
ingredients of our proposal.
The paper is organized as follows: Section II presents
the system and attacker model, Section III discusses how to
safeguard external time information towards detecting GNSS
attacks. Section IV presents implementation details and the
computational overhead of our proposal. Section V discusses
future developments and concludes.
II. S YSTEM AND ATTACK MODEL
We consider a mobile client that interacts with a ﬁxed
terrestrial network and obtains GNSS information through a
GNSS receiver. Clients can access Internet over WiFi APs,
possibly authenticated. Clients receive broadcast messages
from APs within range, without necessarily being associated
with those APs. The APs advertise WiFi networks with 802.11
protocol compliant beacons and in a single hop network, where
all the receivers obtain a wireless broadcast message (beacon)
practically simultaneously.
Typically, GNSS attackers in the literature inﬂuence vic-
tim GNSS receivers. We extend this model and consider an
adversary that can also attack the terrestrial network(s) the
GNSS-enabled devices connect to. The attacker can attempt
to manipulate the alternative sources of information (WiFi
beacons and NTP frames) in a coordinated effort towards
deceiving the GNSS receiver, notably towards defeating the
GNSS cross-validation approach.
We do not limit the capacity and objectives of the attacker
in terms the deviations it can cause to the GNSS Position
Velocity and Timing (PVT) solution. In addition, we do not
presume which speciﬁc methods can be used by the adversary.
Letρ be a n-vector of pseudo-ranges,H be a n x 4 matrix of
receiver state observations and x be the PVT solution for the
corresponding observation, nominally x = [x,y,z,T GN SS],
v, n x 1 vector , be a measurement noise. Let f be an n x
1 vector that corresponds to the adversarial action; then the
following models a generic GNSS receiver under adversarial
inﬂuence:
ρ =H ·x +f +v
Adversaries able to craft f to selectively tamper only with the
location, or only with the velocity, part of the PVT solution,
while intentionally not modifying the time information, cannot
be thwarted by the method considered here or by any other
time-based spooﬁng detection method [29].
The attacker, provided with WiFi and, possibly, other radios,
and Internet access can attempt forging 802.11 beacon frames.
The content of the beacon frames can be either malicious
(containing misleading timing information) or meaningless,
to consume resources of the receiver. The attacker can spoof
or meacon single beacons or sequences of beacons and NTP
frames to mask the misbehavior in the GNSS information.
The attacker and the victim can be subject to the same
propagation delay when receiving messages from an AP.
Furthermore, the adversary may have higher computational
power than the clients and the APs, but she cannot obtain
system credentials and cryptographic keys.
III. S AFEGUARDING TIME -BASED GNSS VERIFICATION
Augmentation information from externally provided time
references can be useful only under the assumption that the ter-
restrial networking infrastructure is secure. Consider Figure 1,
where an adversary controls part of the infrastructure and
can emulate/forge bogus timing information, in a coordinated
effort in parallel to the GNSS attack. Within the attacker’s
inﬂuence area, mobile clients are subject to the GNSS spoofer
actions and they receive a combination of legitimate and
malicious time information, without being able to distinguish
the former from the latter.
Wi-Fi APs can offer secure links to mobile clients in
range and to the Internet, provided that the client has enough
time to establish a connection and that it has the necessary
credentials (i.e., Wi-Fi password, or certiﬁcate). Such a link
can be leveraged to access Internet time services, to cross-
check the GNSS time with that provided by the Network Time
Protocol (NTP) infrastructure. If the attacker can inﬂuence
only the GNSS receiver of the receiver, this approach is valid
and can detect adversaries that tamper with the GNSS, if the
modiﬁcation of the GNSS time is larger than the accuracy
provided by NTP. An advanced attacker that hijacks the NTP
server connection could mask the adversarial action on the
GNSS receiver by forging bogus NTP replies. This is possible
even if the connection between the AP and the mobile client
is secured, assuming the attacker knows which NTP servers
are used by the client and the interaction between the client
````

## PDF page 3

````text
.  1
.  3
.  2
     
 1  2
 3
 ′2
 ′1
 ′3
 1
 3
 2
 1,2
 2,3
 1,3
 1,2,3
         
Fig. 1: Mobile node transversing several AP coverage zones.
One node can be in range of multiple APs at the same time.
The adversarial zone is inﬂuenced by the combined effort of
an attacker spooﬁng GNSS receiver while disseminating bogus
beacon information, or even introducing rogue APs.
and the NTP server is unauthenticated. In case an attacker
is able to tamper with the NTP information, Network Time
Security protocol (NTS) can be used to provide authenticated
NTP frames.
Although this raises the bar for a potential attacker, there
are limitations due to the structure of the Wi-Fi protocol.
As an example, mobile clients are able to connect to only
one AP at the time. There are instances when the mobile
device is not able to connect to any remote time provider.
Clearly, the mobile node can connect to the APs it has valid
credentials for. Furthermore, Wi-Fi associations are slow and
the authentication process introduces latency. Depending on
the mobility of the client, it might be infeasible for it to
establish a secure connection.
In such situations, with limited (secure) access to the
Internet, the Wi-Fi infrastructure can still be useful, in an
opportunistic manner. The client does not connect to the APs
but it exploits the management and advertisement information
distributed by the APs, more speciﬁcally Wi-Fi beacons, which
provide a rich source of timing information. Deﬁned in Section
9.3.3 of the IEEE Wireless LAN MAC Speciﬁcation [30] as
management frames, they are used to advertise networks and
AP capabilities. Additionally, they contain a 64-bit, microsec-
ond resolution timestamp that can be used to synchronize
devices within the range of the AP; providing a precise source
of relative time information.
On the other hand, as beacons are not authenticated, based
on the current standard and deployment status they provide a
source of time of low trustworthiness. It is relatively simple for
an attacker to spoof/meacon existing AP beacons or emulate
new APs with timestamps that can support the adversarial
action on the GNSS side. This would still require a sophis-
ticated adversary to orchestrate a coordinated attack on the
GNSS receiver and the terrestrial infrastructure. Interestingly,
this might be comparably easier than hijacking the connection
to an NTP server. To leverage unauthenticated Wi-Fi beacons
in an attempt to validate the GNSS-provided time, the mobile
client might collect information from a diverse set of APs.
This comes at the cost of elevated overhead and would require
assumptions on the maximum number of APs the adversary is
capable of controlling/emulating. Overall, a scheme difﬁcult
to be effective.
Authenticated timestamps would provide an additional layer
of security for the GNSS attack detection. Several options can
be considered. If the mobile node can associate itself with
the AP, it could use a shared symmetric key to authenticate
beacons. Establishing such a symmetric key can be done in
several standard ways, but it is subject to the latency of
establishing a secure connection with the AP. Moreover, even
so, it would allow any of the mobile nodes to transmit such
beacons.
The APs can authenticate broadcast beacons. A naive solu-
tion would be to use asymmetric/public key cryptography to
digitally sign every message/beacon. The creation and veriﬁ-
cation of a digital signature for each beacon would introduce
signiﬁcant overhead due to the relatively high beacon rate ( ≈
10 beacon s−1). This would be costly for the APs and not
sustainable for constrained mobile devices, enabling clogging
or resource depletion Denial of Service (DoS) attacks [31].
A. Efﬁcient beacon authentication
The approach used here is to predominantly apply sym-
metric key cryptography for broadcast authentication with
the necessary and infrequent use of asymmetric key digi-
tal signatures. An approach such as [32] provides efﬁcient
broadcast authentication. To achieve lightweight authentication
of beacons (and timestamps) here, the hash chain elements
are used as symmetric keys. Each beacon is protected by an
authentication code (MAC n) calculated with the hash chain
element that will be disclosed at the following transmission
cycle, the subsequent beacon. Upon receipt of that latter bea-
con, the mobile nodes in range can authenticate the previous,
sufﬁciently early received, beacon. Beacons very close to (and
trivially after) the key disclosure are rejected, given the single
hop broadcast.
Fig. 2 shows the generation of the hash chain and the order
of the use of its elements. The last element, the anchor, is
digitally signed by the AP, to bind a hash chain to the speciﬁc
AP. This essentially allows any client that moves within the
AP range to obtain a digitally signed anchor for the hash chain
and validate any subsequent beacon authentication code. The
public key that corresponds to the private key, used for digital
signing, is certiﬁed by a trusted third party, a Certiﬁcation
Authority or Public Key Infrastructure (PKI). For simplicity,
here, each AP identity is bound to its public key. The resultant
AP certiﬁcate can either be made available over the Internet
or it can be periodically broadcast by the AP, attached to a
subset of the transmitted beacons (leveraging an idea from
[33], [34]).
````

## PDF page 4

````text
...
Fig. 2: Chain structure and generated payloads. Infrequent
digital signatures are applied to the hash chain elements
The hash chain is pre-computed by the AP and it can
cover long periods of time. Due to the high frequency of
the beacons and given that each hash chain element is used
as a one-time key material (thus requiring one element per
each beacon timestamp), the length of the hash chain can be
signiﬁcant. As mobile clients can join the coverage area of
an AP at any point in time, if the client is provided only
with the initial anchor to the hash chain, it might be forced to
perform a large number of hash calculations before conﬁrming
the validity of any hash chain element and message. The AP
can digitally sign intermediate anchors, to be disclosed by the
AP as the usage of the hash chain progresses. By verifying the
digital signature of the intermediate anchor, the mobile client
calculates a much lower number of hashes initially. Different
strategies are possible to distribute anchors, similarly to the
distribution of the AP certiﬁcates.
We can exploit the regularity of the beacon emission. The
hash chain is generated in advance, alongside with the signed
anchors. MACs are computed and packets are assembled
and scheduled for transmission at precise times, allowing the
AP to execute all the cryptographic operations outside the
transmission critical path.
Finally, a reminder that the scheme does not operate in
isolation but together with possibly less frequent access to
internet time servers. This provides a time reference to mobile
nodes, useful for this broadcast authentication as well as
the ability to detect replays of sequences of authenticated
beacons. To be more effective against such attacks, additional
information on the AP and the network context can be used.
IV. T EST ENVIRONMENT SETUP AND RESULTS
The method described in Section III-A is implemented in
a laboratory test setup. The authentication scheme for the
Wi-Fi beacons allows mobile clients to detect APs, obtain
digitally signed anchors and verify the beacons payload.
Figure 3 presents the implemented system architecture and
the interaction of its components. The authentication scheme
is implemented at the application layer and we evaluate a
deployment of the system with one client, one AP (supporting
our authentication scheme) and several APs without authen-
tication. We pre-install the certiﬁcate of the AP in the client.
This does not affect the generality of the setup, as certiﬁcates
and anchors can be broadcasted.
The test system is composed of the following components:
• Host machine: Intel I7 CPU running a Linux system
whose kernel supports high precision timing
• Host Wi-Fi card: Intel Corporation Wireless-AC 9260
• Host virtual Wi-Fi card: mac80211 hwsim kernel module
• Wi-Fi beacons: from surrounding APs in the test area
• Secure Wi-Fi beacons: dedicated beacon emulator in the
test area
• NTP servers: three servers in Sweden (provided by
Netnod [35])
• NTS servers: three servers in Sweden (provided by
Netnod [35])
• GPS PVT rate: 1 Hz
• Ublox EVK-6T evaluation kit [36]
To emulate a mobility scenario, the client interacts with the
AP by receiving the beacon broadcast information over Wi-Fi,
in a non connected state. Additionally, it communicates with
the NTS/NTP infrastructure, over a wireless link.
GNSS
Receiver
Wi-Fi
Radio
Cellular
Radio
BC decoding
BC authentication
REQ(ANCHOR)
RES(ANCHOR|SIG)
BC veriﬁcation
  1
  2
   
AS
Register HC|ID
Decision System
Additional
validation
sources
BC ﬁltering
Authenticated
timestamp
Secure
Cellular Link
GNSS Validity Decision
Nomadic System Terrestrial Infrastructure
Fig. 3: Framework for secure time broadcasting and Wi-Fi
beacons authentication.
We developed a setup that allows to emulate a beacon
transmitter. We rely on high accuracy software timers to emit
````

## PDF page 5

````text
beacons at a constant rate of 100TU. To transmit custom Wi-Fi
beacon frames, the wireless cards are conﬁgured in ”monitor”
mode. This allows leveraging the packet injection capabilities
of the wireless interface to send raw frames without directly
interacting with the driver. To achieve the highest accuracy,
it would be necessary to modify the hardware driver for the
Wireless interface. To the best of our knowledge, in the current
802.11 implementation in Linux, beacons are conﬁgured in
user space as static templates. The information is received in
the kernel module where channel state information is added
and ultimately it is scheduled for transmission by the driver,
where the ﬁnal timestamp is added. This static structure does
not allow directly supporting our scheme, as information
contained in the Wi-Fi beacons needs to be updated at each
transmission cycle. Nevertheless, there is no limitation with the
current standard to have dynamic beacon payloads, provided
that the compulsory information is included.
To test the concept, the mac80211 hwsim Wi-Fi simulation
driver is used. This kernel module allows setting a virtual Wi-
Fi devices that can either be conﬁgured as a Station (STA) or
Access Point (AP). The virtual Wi-Fi device supports packet
injection and behave like ideal Wi-Fi devices. The major
limitation is that it does not take into account real propagation
medium or coexistence with other wireless networks. The
generation, transmission and detection of the beacons uses
Scapy framework [37] and is Python3.7 based.
The specialized authentication payload is included in the
Wi-Fi beacon structure, at the Vendor Speciﬁc tag ﬁelds.
This is allowed by the protocol, as long as the assembled
packet is smaller than the maximum size (2320 octets [30]).
Timestamps are placed in the dedicated mandatory ﬁeld of
the beacon consisting of 8 octets, corresponding to a 64 bit
microsecond timestamp. All clients that do not support the
Vendor Speciﬁc ﬁelds we deﬁne, simply ignore them; our
implementation can coexist with existing wireless networks
without disrupting their behavior. The implementation does
not depend on a speciﬁc signature method and it could be
extended to support different signatures.
The integration of Wi-Fi APs with authenticated NTS
servers provides a solid basis to detect time-shifting GNSS
spooﬁng attacks and more generally assesses the health of
the GNSS information. We evaluate the potential overhead
introduced by the authentication of the NTP information in
NTS and by our time authentication scheme, to understand
whether the same accuracy as the non authenticated options
is achievable. We expect that authentication causes minimal,
if any, degradation.
A. Evaluation results
No substantial performance degradation was observed while
using NTS for retrieving absolute timestamps from a remote
server over 4G networks when compared to NTP in the same
conditions. Table I shows the results of a 6-hour test against
three NTS servers provided by NetNod in Sweden. Although
there is a small degradation in the offset of the synchronizing
client when using NTS, the standard deviation of RTD and
offset of the two methods are compatible, and so is their
accuracy.
Source RTD Offset
nts.sth2.ntp.se
2a01:3f7:2:202::201
µ : 2.825e−2 µ : 1.228e−3
σ : 7.200e−3 σ : 4.331e−3
nts.sth1.ntp.se
2a01:3f7:2:52::10
µ : 2.765e−2 µ : 9.380e−4
σ : 7.151e−3 σ : 3.309e−3
nts.sth.ntp.se
2a01:3f7:2:62::10
µ : 2.774ee− 2 µ : 1.042e−3
σ : 6.970e−3 σ : 3.131e−3
TABLE I: Performance of NTS over cellular 4G connection
(measurements in seconds ( s))
Source RTD Offset
sth1.ntp.se
2a01:3f7:2:1::1
µ : 2.673e−2 µ : 3.177e−4
σ : 6.512e−3 σ : 3.409e−3
sth2.ntp.se
2a01:3f7:2:2::1
µ : 2.631e−2 µ : 4.223e−4
σ : 5.526e−3 σ : 2.975e−3
npt3.sptime.se
2001:6b0:42:3::123
µ : 3.931e−2 µ :−5.802e−3
σ : 1.375e−3 σ : 6.985e−3
TABLE II: Performance of NTP over cellular 4G connection
(measurements in ( s))
The results presented for NTS and NTP pertain to clients
(mobile nodes) connected to the Internet for extended periods
of time. If only short lived connections are available, the
achievable accuracy depends on the local clock stability.
Intuitively, when a remote time source is not available, the
mobile client can still use its local clock. If a remote time
source is available at any time, it can be used to continuously
correct the local clock to provide a stable reference. If the
remote time source is intermittently available, the local clock
will drift depending on its quality.
The security improvements obtained from NTS come at
an overhead due to the additional operations required by the
NTS protocol. The setup of the cryptographic keys intro-
duces an initial overhead, even if it is a one-time operation.
The Message Authentication Codes computation for each
NTS transaction introduces limited overhead. According to
the analysis in [38], based on a previous version of the
NTS standard, NTS generates approximately six times more
computational load compared to NTP, for the same number
of transmitted and received packages. On the other hand,
only a fraction of this overhead is caused by the additional
authentication (approximately 3%). In the context of this work,
the computational overhead is one of the considered aspects.
The accuracy of NTS compared to NTP and the increased
level of robustness still make NTS a preferable solution for
GNSS spooﬁng detection. Additionally, the polling cycle can
be regulated to limit the overhead caused by the NTS protocol.
Considering the proposed extension for Wi-Fi, the schedul-
ing of the beacons for transmission preserves the time infor-
mation accuracy. To achieve accuracy within the standard’s
tolerance, the beacon scheduling system must be implemented
at the driver level; while the pre-computation and assembly of
the payloads can be performed at the application level.
According to the 802.11 physical layer speciﬁcation, each
beacon is transmitter at a speciﬁc Target Beacon Transmission
````

## PDF page 6

````text
0.00 0.02 0.04 0.06 0.08 0.10 0.12 0.14
Seconds (s)
0
20
40
60
80
100
120Samples
Distribution of Round Trip Delay
2a01:3f7:2:202::202
2a01:3f7:2:52::11
2a01:3f7:2:62::11
(a) Histogram of NTS Round Trip Delay distribution for three NTS
servers in Sweden. Measurement details are provided in Table I
0.02
 0.00 0.02 0.04 0.06 0.08 0.10 0.12
Seconds (s)
0
50
100
150
200
250Samples
Distribution of client to server Offset
2a01:3f7:2:202::202
2a01:3f7:2:52::11
2a01:3f7:2:62::11
(b) Histogram of NTS Offset distribution for three NTS servers in
Sweden. Measurement details are provided in Table I
Fig. 4: NTS performance plots
0.00 0.02 0.04 0.06 0.08 0.10 0.12 0.14 0.16
Seconds (s)
0
20
40
60
80
100
120
140Samples
Distribution of Round Trip Delay
2a01:3f7:2:1::1
2a01:3f7:2:2::1
2001:6b0:42:3::123
(a) Histogram of NTP Round Trip Delay distribution for three NTP
servers in Sweden. Measurement details are provided in Table II
0.06
 0.04
 0.02
 0.00 0.02 0.04 0.06
Seconds (s)
0
50
100
150
200
250
300Samples
Distribution of client to server Offset
2a01:3f7:2:1::1
2a01:3f7:2:2::1
2001:6b0:42:3::123
(b) Histogram of NTP Offset distribution for three NTP servers in
Sweden. Measurement details are provided in Table II
Fig. 5: NTP performance plots
Time (TBTT). If the medium is available at the requested
TBTT (in out case 100TU), the scheduled beacon is transmit-
ted. If the medium is not available at the requested TBTT, it
will be accessed as per the 802.11 physical layer speciﬁcation
(section 11.1.2.1). In this case the beacon may be delayed be-
cause of the Carrier Sense Multiple Access (CSMA) deferral.
All the subsequent beacon transmissions will be scheduled at
the nominal TBTT.
The standard (section 11.1.2.4) mandates a minimum ac-
curacy of the Time Synchronization Function (TSF) timer to
be 100ppm. This limits the accuracy of the synchronization
between STA and AP. Speciﬁcally, for out application, it
limits the accuracy of the timestamps in the beacons. The
synchronization accuracy of ±0.01% over one TBTT of
100TU is within 25 µs, accounting for other delays due to
the transmission in the physical layer.
The current setup is based on a software simulator able to
provide a realistic beacon distribution, with emission interval
(TBTT and TSF synchronization error) standard deviation
comparable to an hardware transmitter. This effect is currently
simulated by adding a 100ppm error to the beacon timestamps.
Nevertheless, the current implementation shows the possibility
of achieving authentication with low overhead, given the
rate of the beacons. Preliminary measurements show that the
results in terms of accuracy (and in terms of effectiveness in
detecting the GNSS attacks) will be very close to the ones
presented in [23], where the implementation had no security
features.
Similarly to the measurements performed in [23], the GNSS
time is modiﬁed by progressively increasing time offsets until
````

## PDF page 7

````text
a total bias on the real GNSS time of 120 ms is obtained
at time t0. After t0, the time bias is kept constant. A de-
tection threshold based on the beacon timestamp accuracy
is deﬁned ( ϵW i−F i = 25.5 µs, obtained from the simulated
beacon transmitter), given by the standard deviation of the
received beacon timestamps. Different observation windows
are identiﬁed, corresponding to increasing beacon intervals
(TW indow = 1, 3, 5s). Figure 6 shows the GNSS spooﬁng
detection capability of the present implementation of the setup,
with different observation windows. Only beacons that pass the
authentication test are used to detect potential attackers.
We brieﬂy discuss the computational cost of the proposed
Wi-Fi augmentation scheme. The cost of an HMAC operation
is low in modern platforms, considerably lower than verifying
a digital signature. For a standard Intel i7 laptop CPU, there
is one order of magnitude difference in the delay between
calculating one HMAC and verifying one signature. The
amortization of the few signature veriﬁcations over a large
number of beacons reduces the cost of veriﬁcation, by reducing
the number of the most computationally expensive operation.
Table III presents the typical delay of each cryptographic
operation, when performed on an Intel i7-8750H mobile CPU.
As cost metric, we consider the time spent by the client to
authenticate the beacons time information. We deﬁne CSIG ,
cost of validating one digital signature, CHM AC, cost of cal-
culating one HMAC and CHASH , cost of computing one hash
element. If the receiver does not have any prior information
on the state of the AP, the cost of the ﬁrst authentication
is calculated as C′ = CSIG +CHM AC +k ·CHASH ; plus
the cost to validate the AP certiﬁcate if needed. The cost of
ﬁrst veriﬁcation increases linearly with the distance k of the
current hash element element from the most recent digitally
signed anchor, but it is bounded by the frequency of the signed
anchors. In the worst case scenario, the client is not able to
retrieve any digitally signed anchor and has to compute the
entirety of the HC. All the subsequent authentications have
a cost C′′ = CHM AC + CHASH ; or multiple CHASH in
case of loss of some beacons. Clients that frequently transition
between coverage areas of different APs are subject to a ﬁrst
veriﬁcation every time they enter a new AP area.
Operation Op # Avg. Delay Total
Signature verify
(RSA1024)
1 52 µs 52 µs
HMAC
(SHA256)
7.67 µs 7.67 µs
HASH
(SHA256)
k 1.64 µs k·1.64 µs
TABLE III: Cost of cryptographic operations for authenticat-
ing Wi-Fi beacons at the receiver. Computations are performed
on an Intel i7 cpu.
For example, consider an urban scenario, with the client
moving at an average speed of 15 km h−1, and a trajectory
of 100 m within the coverage area of an AP. The total transit
time for the AP coverage is 24.03 s and during this period the
total number of beacons a client can receive by one AP is
0
100200300 650
Observations
10−7
10−6
10−5
10−4
Difference (s)
t0
εWiFi
Difference between /uni0394tGPS  anΔ /uni0394tWiFi
(a) Observation window of 1 s
0
100200300 650
Observations
10−6
10−5
10−4
Difference (s)
t0
εWiFi
Difference between /uni0394tGPS  anΔ /uni0394tWiFi
(b) Observation window of 3 s
0
100200300 650
Observations
10−7
10−6
10−5
10−4
Difference (s)
εWiFi
t0
Difference between /uni0394tGPS  anΔ /uni0394tWiFi
(c) Observation window of 5 s
Fig. 6: GNSS spooﬁng detection with authenticated beacon
timestamps. Results based on a simulated transmitter. The
accuracy of the detection system improves with longer ob-
servation windows
````

## PDF page 8

````text
≈ 234beacon. For intermediate signed anchor periods longer
than the travel time of the client within the AP coverage area
(e.g., the signed anchor is updated every 60 s, corresponding
roughly to 600 beacon), the client needs to verify on average
only one anchor for every new AP, with a worst case of k =
599. In this case, the time spent for authenticating the beacons
is ≈ 3.21 ms, corresponding to 0.013% of the transit time.
For APs with hash chains valid for long periods of time
(i.e., one hash chain valid for 24 h), the usage of intermediate
anchors effectively reduce the cost of joining the coverage area
of an AP. Without intermediate anchors, a client joining the
coverage area close to the hash chain expiration time would be
penalized. The distribution of the intermediate anchors can be
performed directly by the AP, at regular intervals, or through
the Internet. The former solution requires larger beacon pay-
loads, while the latter supposes (at least intermittent) network
connectivity.
V. C ONCLUSIONS
Alternative sources of time are beneﬁcial in detecting time-
manipulating GNSS spoofers. Opportunistic time providers,
Wi-Fi beacons, and dedicated timing infrastructures, NTP,
provide largely available, precise sources of time informa-
tion. While proving effective in detecting misbehaving GNSS
receivers, i.e., when the client is able to obtain enough
information, unauthenticated time information can be relied
upon.
Different options to secure augmentation time informa-
tion are investigated, notably Network Time Security (NTS)
and modiﬁed Wi-Fi beacons to support authentication. This
scheme imposes limited overhead, does not disrupt the normal
operation of the Wi-Fi APs and can be deployed readily.
Furthermore, considering NTP and NTS, there is no signif-
icant performance loss due to the authentication of the NTP
frames, making NTS a valid solution to provide GNSS-based
receivers secure Internet time.
VI. A CKNOWLEDGMENT
This work supported by the Swedish Foundation for
Strategic Research (SSF) SURPRISE project and the KAW
Academy Fellowship Trustworthy IoT project. In addition,
we would like to thank Dr. Hongyu Jin for the constructive
feedback and discussion during the development of this work.
REFERENCES
[1] J. V olpe, “Vulnerability assessment of the transportation infrastructure
relying on the global positioning system,” 2001.
[2] The European Union, “Galileo Open Service Signal-In-Space Interface
Control Document (OS SIS ICD), Issue 1.2,” 2015.
[3] I. Fern ´andez-Hern´andez, V . Rijmen, G. Seco-Granados, J. Simon,
I. Rodr ´ıguez, and J. D. Calle, “A navigation message authentication
proposal for the Galileo open service,” NAVIGATION, vol. 63, no. 1,
pp. 85–102, 2016.
[4] P. Walker, V . Rijmen, I. Fernandez-Hernandez, G. Seco-Granados,
J. Sim ´on, J. Calle, and O. Pozzobon, “Galileo open service authentica-
tion: a complete service design and provision analysis,” in Proceedings
of the 28th International Technical Meeting of the Satellite Division of
The Institute of Navigation (ION GNSS+ 2015) , 2015, pp. 3383–3396.
[5] K. Zhang and P. Papadimitratos, “GNSS receiver tracking performance
analysis under distance-decreasing attacks,” in Proceedings of the 2015
International Conference on Location and GNSS (ICL-GNSS 2015) ,
Gothenburg, Sweden, 2015, pp. 1–6.
[6] K. Zhang and P. Papadimitratos, “On the Effects of Distance-decreasing
Attacks on Cryptographically Protected GNSS Signals,” in Proceedings
of the 2019 International Technical Meeting of The Institute of Naviga-
tion (ION ITM 2019) , Reston, Virginia, 2019, pp. 363–372.
[7] K. C. Zeng, S. Liu, Y . Shu, D. Wang, H. Li, Y . Dou, G. Wang, and
Y . Yang, “All your GPS are belong to us: Towards stealthy manipulation
of road navigation systems,” in27th USENIX Security Symposium, 2018,
pp. 1527–1544.
[8] D. Schmidt, K. Radke, S. Camtepe, E. Foo, and M. Ren, “A survey and
analysis of the GNSS spooﬁng threat and countermeasures,” 2016.
[9] K. Zeng, Y . Shu, S. Liu, Y . Dou, and Y . Yang, “A practical GPS location
spooﬁng attack in road navigation scenario,” in HotMobile 2017 -
Proceedings of the 18th International Workshop on Mobile Computing
Systems and Applications. New York, New York, USA: Association for
Computing Machinery, Inc, feb 2017, pp. 85–90. [Online]. Available:
http://dl.acm.org/citation.cfm?doid=3032970.3032983
[10] L. Huang and Q. Yang, “Low-Cost GPS Simulator GPS
Spooﬁng by SDR,” DEFCON’15, 2015. [Online]. Avail-
able: https://www.researchgate.net/publication/286330869 Low-cost
GPS simulator - GPS spooﬁng by SDR
[11] P. Papadimitratos and A. Jovanovic, “Method to secure GNSS based
locations in a device having GNSS receiver,” Apr. 17 2012, US Patent
8,159,391.
[12] M. L. Psiaki and T. E. Humphreys, “GNSS Spooﬁng and Detection,”
Proceedings of the IEEE , vol. 104, no. 6, pp. 1258–1270, 2016.
[13] P. Papadimitratos and A. Jovanovic, “Protection and Fundamental Vul-
nerability of GNSS,” in IEEE International Workshop on Satellite and
Space Communications (IEEE IWSSC), Toulouse, France, October 2008,
pp. 167–171.
[14] K. Zhang and P. Papadimitratos, “Secure Multi-constellation GNSS
Receivers with Clustering-based Solution Separation Algorithm,” in
IEEE Aerospace Conference, Big Sky, MT, USA, March 2019, pp. 1–9.
[15] ——, “Safeguarding NMA Enhanced Galileo OS Signals from Distance-
Decreasing Attacks,” in International Technical Meeting of the Satellite
Division of The Institute of Navigation (ION GNSS+) , Miami, FL, USA,
September 2019, pp. 4041–4052.
[16] J. T. Curran and A. Broumendan, “On the use of low-cost IMUs for
GNSS spooﬁng detection in vehicular applications,” in Proceedings of
the ITSNT, 2017.
[17] S. Khanafseh, N. Roshan, S. Langel, F.-C. Chan, M. Joerger, and
B. Pervan, “GPS spooﬁng detection using RAIM with INS coupling,” in
2014 IEEE/ION Position, Location and Navigation Symposium-PLANS
2014. IEEE, 2014, pp. 1232–1239.
[18] P. Y . Montgomery, T. E. Humphreys, and B. M. Ledvina, “Receiver-
autonomous spooﬁng detection: Experimental results of a multi-antenna
receiver defense against a portable civil GPS spoofer,” in Proceedings
of the ION International Technical Meeting , 2009, pp. 124–130.
[19] M. L. Psiaki, S. P. Powell, and B. W. O’hanlon, “GNSS spooﬁng
detection using high-frequency antenna motion and carrier-phase data,”
in Proceedings of the 2013 International Meeting of the Satellite
Division of The Institute of Navigation (ION GNSS+ 2013) , 2013, pp.
2949–2991.
[20] F. Bastide, D. Akos, C. Macabiau, and B. Roturier, “Automatic gain
control (AGC) as an interference assessment tool,” in ION GPS/GNSS
2003, 16th International Technical Meeting of the Satellite Division of
The Institute of Navigation , 2003, pp. pp–2042.
[21] H. Borowski, O. Isoz, S. Lo, F. Ekl ¨of, and D. Akos, “Detecting false
signals with automatic gain control,” GPS World, vol. 23, no. 4, pp.
38–43, 2012.
[22] M. L. Psiaki, B. W. O’hanlon, S. P. Powell, J. A. Bhatti, K. D. Wesson,
and T. E. Humphreys, “GNSS spooﬁng detection using two-antenna
differential carrier phase,” 2014.
[23] K. Zhang, M. Spanghero, and P. Papadimitratos, “Protecting gnss-
based services using time offset validation,” in 2020 IEEE/ION Position,
Location and Navigation Symposium (PLANS) , 2020, pp. 575–583.
[24] S. Ceccato, F. Formaggio, G. Caparra, N. Laurenti, and S. Tomasin,
“Exploiting side-information for resilient gnss positioning in mobile
phones,” in 2018 IEEE/ION Position, Location and Navigation Sym-
posium (PLANS).
````

## PDF page 9

````text
[25] A. Malhotra, I. E. Cohen, E. Brakke, and S. Goldberg, “Attacking
the Network Time Protocol,” 2017. [Online]. Available: http:
//dx.doi.org/10.14722/ndss.2016.23090
[26] 3GPP, “Radio subsystem synchronization TS 05.10,” https:
//portal.3gpp.org/desktopmodules/Speciﬁcations/SpeciﬁcationDetails.
aspx?speciﬁcationId=265, 2003.
[27] ——, “GSM/EDGE Radio subsystem synchronization TS
45.010,” https://portal.3gpp.org/desktopmodules/Speciﬁcations/
SpeciﬁcationDetails.aspx?speciﬁcationId=2712, 2019.
[28] D. F. Franke, D. Sibold, K. Teichel, M. Dansarie, and R. Sundblad,
“Network Time Security for the Network Time Protocol,” Internet
Engineering Task Force, Internet-Draft draft-ietf-ntp-using-nts-for-
ntp-28, Mar. 2020, work in Progress. [Online]. Available: https:
//datatracker.ietf.org/doc/html/draft-ietf-ntp-using-nts-for-ntp-28
[29] T. Humphreys, J. Bhatti, D. Shepard, and K. Wesson, “The Texas
Spooﬁng Test Battery: Toward a Standard for Evaluating GPS Signal
Authentication Techniques,” Tech. Rep.
[30] IEEE, “Ieee standard for information technology–telecommunications
and information exchange between systems local and metropolitan area
networks–speciﬁc requirements part 11: Wireless lan medium access
control (mac) and physical layer (phy) speciﬁcations,” IEEE Std 802.11-
2012 (Revision of IEEE Std 802.11-2007) , pp. 1–2793, 2012.
[31] H. Jin and P. Papadimitratos, “Dos-resilient cooperative beacon
veriﬁcation for vehicular communication systems,” Ad Hoc Networks ,
vol. 90, p. 101775, November 2019, recent advances on security
and privacy in Intelligent Transportation Systems. [Online]. Available:
http://www.sciencedirect.com/science/article/pii/S1570870518307108
[32] A. Perrig, R. Canetti, D. X. Song, and J. D. Tygar, “Efﬁcient
and Secure Source Authentication for Multicast,” in Proceedings
of the Network and Distributed System Security Symposium,
{NDSS} 2001, San Diego, California, {USA}. The Internet Society,
2001. [Online]. Available: https://www.ndss-symposium.org/ndss2001/
efﬁcient-and-secure-source-authentication-multicast/
[33] G. Calandriello, P. Papadimitratos, J.-P. Hubaux, and A. Lioy, “On
the Performance of Secure Vehicular Communication Systems,” IEEE
Transactions on Dependable and Secure Computing (IEEE TDSC) ,
vol. 8, no. 6, pp. 898–912, November 2011.
[34] H. Jin and P. Papadimitratos, “Proactive Certiﬁcate Validation for
V ANETs,” in IEEE Vehicular Networking Conference (IEEE VNC) ,
Columbus, OH, USA, December 2016.
[35] “Netnod’s NTP service. Keeping Sweden in sync. Guaranteed.” [Online].
Available: https://www.netnod.se/ntp/network-time-protocol-%28ntp%
29-services-?gclid=EAIaIQobChMIjM61o5ep6gIVwYSyCh1qyQK
EAAY ASACEgIL7vDBwE
[36] ublox, “EVK-6 u-blox Evaluation Kits User Guide,”
https://www.u-blox.com/sites/default/ﬁles/products/documents/EVK-6
UserGuide (28GPS.G6-EK-10040).pdf, Accessed 2020-02-01.
[37] Philippe Biondi and the Scapy community, “Scapy,” 2020. [Online].
Available: https://scapy.net/
[38] M. Langer, K. Teichel, D. Sibold, and R. Bermbach, “Time synchro-
nization performance using the network time security protocol,” in 2018
European Frequency and Time Forum (EFTF) , 2018, pp. 138–144.
````
