Original authors: Margaria, Davide and Vesco, Andrea. Source: https://doi.org/10.3390/app11188288. Accessed 2026-11-29. License: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/); rights evidence: https://doi.org/10.3390/app11188288. Automatic format conversion only; preserve original copyright and third-party notices.

# Trusted GNSS-Based Time Synchronization for Industry 4.0 Applications

Automatic full-document text transcription. All source pages are represented below. Page text is preformatted to retain extracted line breaks; equations, columns, tables, and figures must be checked against the unchanged original PDF. This is not a paper review.

## PDF page 1

````text
applied  
sciences 
Article
Trusted GNSS-Based Time Synchronization for Industry
4.0 Applications
Davide Margaria *,†
 and Andrea Vesco †
/gid00030/gid00035/gid00032/gid00030/gid00038/gid00001/gid00033/gid00042/gid00045/gid00001
/gid00048/gid00043/gid00031/gid00028/gid00047/gid00032/gid00046
Citation: Margaria, D.; Vesco, A.
Trusted GNSS-Based Time
Synchronization for Industry 4.0
Applications. Appl. Sci. 2021, 11, 8288.
https://doi.org/10.3390/
app11188288
Academic Editors: Silvio Abrate and
Tiago M. Fernández-Caramés
Received: 28 July 2021
Accepted: 2 September 2021
Published: 7 September 2021
Publisher’s Note:MDPI stays neutral
with regard to jurisdictional claims in
published maps and institutional afﬁl-
iations.
Copyright: © 2021 by the authors.
Licensee MDPI, Basel, Switzerland.
This article is an open access article
distributed under the terms and
conditions of the Creative Commons
Attribution (CC BY) license (https://
creativecommons.org/licenses/by/
4.0/).
LINKS Foundation, 10138 Torino, Italy; andrea.vesco@linksfoundation.com
* Correspondence: davide.margaria@linksfoundation.com
† These authors contributed equally to this work.
Abstract: The protection of satellite-derived timing information is becoming a fundamental require-
ment in Industry 4.0 applications, as well as in a growing number of critical infrastructures. All the
industrial systems where several nodes or devices communicate and/or coordinate their functionali-
ties by means of a communication network need accurate, reliable and trusted time synchronization.
For instance, the correct operation of automation and control systems, measurement and automatic
test systems, power generation, transmission, and distribution typically require a sub-microsecond
time accuracy. This paper analyses the main attack vectors and stresses the need for software integrity
control at network nodes of Industry 4.0 applications to complement existing security solutions that
focus on Global Navigation Satellite System (GNSS) radio-frequency spectrum and Precision Time
Protocol (PTP), also known as IEEE-1588. A real implementation of a Software Integrity Architecture
in accordance with Trusted Computing principles concludes the work, together with the presentation
of promising results obtained with a ﬂexible and reconﬁgurable testbed for hands-on activities.
Keywords: trusted computing; industry 4.0; cyber-physical system; time synchronization; cybersecu-
rity; global navigation satellite system; embedded system
1. Introduction
The cornerstone of Industry 4.0 [1] are cyber-physical systems (CPS), which are closely
connected with computer systems and which can interact and collaborate with other CPS
systems [2]. These concepts represent the basis of decentralization and cooperation between
connected systems: they are closely linked to the Industry 4.0 paradigm and fully enabled
by information and communication technologies [3–5].
Networked environments and Industrial Internet of Things (IIoT) [4] need accurate,
reliable and trusted time synchronization and time distribution [6], with different require-
ments in terms of synchronization accuracy and precision. For instance, the scheduling
and synchronization of multiple factories represents an interesting high level application
of the Industry 4.0 paradigm [5]. Due to rapidly changing market requirements, factories
have shifted from a centralized to a more decentralized structure in many areas of decision
making, including scheduling. Since limited resources make scheduling an important deci-
sion in the production, accurate time synchronization and efﬁcient scheduling solutions
are vital for improving the productivity in a multi-factory production network [7].
Another relevant example is the case of Digital Twins (DTs) in Industry 4.0 [8]: the
underlying idea is that a real product and its virtual counterpart are twins that travel
a parallel journey from design and development to production and service life. A DT
must be always in sync with the corresponding physical asset. Such synchronization is
needed to correctly update and to keep the operational data (i.e., failure and erroneous
data) consistent within the production system.
Nowadays, several Industry 4.0 applications already imply stringent synchroniza-
tion requirements (e.g., sub-microsecond accuracy). Among the others, we consider the
following ones especially relevant:
Appl. Sci. 2021, 11, 8288. https://doi.org/10.3390/app11188288 https://www.mdpi.com/journal/applsci
````

## PDF page 2

````text
Appl. Sci. 2021, 11, 8288 2 of 18
• Automation and control systems[9], that need an accurate common notion of time as well
as a reliable shared communication medium for timely data exchange, for instance to
synchronize multi axis drive systems and subsystems with cyclic operation;
• Measurement and automatic test systems [10], which usually take advantage of ac-
curate time stamping of logged data, for example to correlate acquired values in
decentralized locations;
• Power generation, transmission and distribution systems [11,12], requiring a precise time
synchronization of all the critical points within the power grid to accurately measure
the delivered/consumed power and to predict critical load situations.
In this context, satellite-derived timing information plays a key role in the provisioning
of an absolute time reference to a signiﬁcant number of current and future connected
systems. Global Navigation Satellite System (GNSS) receivers combined with speciﬁc
transport protocols or with distributed synchronization approaches can indeed satisfy the
stringent requirements foreseen in several industrial applications [13].
Figure 1 provides a common scheme of a synchronization network, representative of
a typical time distribution network and highlighting the role of GNSS technologies. In this
scheme, accurate time information is generated by each GNSS satellite and then transmit-
ted by means of properly formatted radio-frequency (RF) signals [14,15]. A Master Clock
node of the network accurately synchronizes its local clock using a GNSS receiver, taking
advantage of the signals received from the GNSS satellites visible at its location [16]. As
illustrated in Figure 1, a distribution network allows us to distribute the timing information
to all the nodes, achieving an accurate synchronization between the Master Clock and
multiple Slave Clocks. The distribution network can take advantage of different protocols
and technologies, depending on the application requirements and constraints. Among the
others, the Precision Time Protocol (PTP) represents a well-known and widely adopted
solution for accurate time distribution in a network of clocks organized in a master–slave hi-
erarchy [16,17]. Such a synchronization protocol, also known as IEEE-1588standard [18,19],
allows for absolute time synchronization in the range of hundreds of nanoseconds through
hardware assistance (SyncE) and, potentially, sub-nanosecond accuracy with the White
Rabbit extension of PTP (WR-PTP) [20,21].
Master Clock
Slave Clock
Slave Clock
Distribution Network
GNSS
GNSS 
Receiver
Figure 1. Simpliﬁed scheme of a Global Navigation Satellite System (GNSS)-based synchronization
distribution network.
Nevertheless, a conscious adoption of the Industry 4.0 paradigm also requires the
introduction of appropriate cybersecurity solutions. In fact, cyberattacks and hacking
of factory industrial control systems are dramatically increasing in recent years. Proper
mitigation measures against these attacks are needed to avoid the emergence of an in-
ternet of insecure industrial things [22]. The same statement is also applicable to all the
grids and telecommunications networks recognized as critical infrastructures [23,24], espe-
cially the upcoming 5G [16,17,25] that is considered as a key enabler for several Industry
````

## PDF page 3

````text
Appl. Sci. 2021, 11, 8288 3 of 18
4.0 applications. In all these cases, possible synchronization inaccuracies can directly result
in a degradation of the quality of service provided by the communication network (e.g.,
reduced throughput, increased latency and jitter) and, in extreme cases, in a complete
disruption of the considered system or application.
Two areas in Figure 1 represent likely targets for potential attacks (i.e., viable attack
vectors) and, thus, need appropriate protection:
1. GNSS RF spectrum, potentially targeted by attacks against the GNSS signals;
2. Time Distribution Network , potentially targeted by attacks to the synchronization
information. We can further divide this category into:
(a) attacks targeting the Precision Time Protocol over the network, and
(b) attacks against the integrity of PTP software (SW) running at each node and
the related conﬁguration ﬁles.
It is worth noting that recent scientiﬁc literature has extensively investigated attacks to
the GNSS RF spectrum (i.e., attack vector 1) and to the PTP protocol and packets over the
network (i.e., 2.a). Proper countermeasures against them are already available (e.g., refer
to [26–28] and references therein). For this reason, the following sections will summarize
these speciﬁc attack vectors, while their experimental assessment is out of the scope of
this paper.
On the other hand, to the best of the authors’ knowledge, previous works have not
widely covered the attacks to the PTP SW integrity within nodes (i.e., 2.b). This category of
attacks is gaining special attention in both scientiﬁc and industrial communities, where
the investigation of possible cybersecurity solutions is an active research topic, stressing
the need for software integrity control at network nodes. For these reasons, we recognize
this category of attacks and related solutions as especially relevant and challenging for
Industry 4.0 applications and, thus, worth of further investigation.
Motivated by this background, the paper has the following objectives:
• An analysis of attack vectors for GNSS-based synchronization distribution networks,
with a special attention to attacks not widely covered in prior work (i.e., 2.b);
• The proposition of a novel solution for PTP nodes augmented with Trusted Computing
technologies to counteract attacks to their integrity, complementing existing security
solutions that focus on GNSS RF Spectrum and PTP protocol only;
• A reference implementation on a testbed, capable to demonstrate the proposed solu-
tion by means of quantitative results.
Our proposed approach differs from other authentication and authorization-based
solutions already available in prior work and suitable to ensure the integrity of the network
protocols and all type of exchanged packets. In fact, our solution leverages the Trusted
Computing principles to achieve a level of trust in the behavior of the synchronization
distribution network. It is capable to ensure the integrity of the software and conﬁguration
of all the nodes and, thus, to avoid the exchange of incorrect synchronization information
over secure protocols. For a more complete view on prior works about SW vulnerabilities
in other domains, interested readers can also refer to [29–31] and the references therein.
In this sense, the contribution of the paper is twofold:
• We present our proposed implementation based on Trusted Computing and capable
of protecting the integrity of the nodes of a synchronization distribution network.
• Next, we propose and describe a new testbed, suitable to emulate the identiﬁed attacks
and to demonstrate the effectiveness of the proposed solution.
After this introduction, the paper is organized as follows. Section 2 provides an
overview of the vulnerabilities and solutions related to the GNSS RF spectrum, while
Section 3 covers the network attack vector. After that, Section 4 discusses the Trusted
Computing paradigm, as a suitable solution to protect the SW integrity of the nodes. Then,
Section 5 describes in detail our implementation and Section 6 presents and discusses the
obtained results. Finally, Section 7 concludes the paper with the main remarks.
````

## PDF page 4

````text
Appl. Sci. 2021, 11, 8288 4 of 18
2. GNSS RF Spectrum Attack Vector
GNSS technologies [14,15] have shown a remarkable growth in the last years, being
nowadays adopted in the most different ﬁelds of applications such as: consumer devices
(e.g., smartphones, cameras, wearable devices, etc.), vehicular applications (e.g., road user
charging, bike sharing, connected and automated driving, etc.), manned and unmanned
aviation (e.g., drones), industrial applications and even in critical infrastructures. Every
system that makes use of GNSS-derived data must trust them before taking decisions,
especially in case of safety-critical or liability-critical applications.
The widespread adoption of GNSS technologies creates incentives for the attackers
that want to impair or fool any system that rely on GNSS to estimate the position, the
velocity and, especially, the time information [26]. GNSS receivers and connected devices
integrating these receivers are all vulnerable to intentional attacks, aiming to affect the
availability and the reliability of the GNSS signals and data. In general, GNSS RF attacks
are classiﬁed in three main categories [24,26,27]:
1. Jamming, that is the blocking of the reception of GNSS signals by intentionally emitting
RF interferences to disrupt the functionalities of the receivers, in order to reduce the
signal-to-noise power level;
2. Meaconing, that corresponds to the rebroadcasting of delayed GNSS signals, without
any distinction between signals received from different satellites;
3. Spooﬁng, that refers to the transmission of counterfeit GNSS-like signals, with the
intent to produce false position and/or time data at the victim receiver.
Each of these three categories can be put in place in different ways, implying a different
complexity and cost at the attacker side. Among the possible attacks, only few can be
considered likely to be deployed in real applications [12,16,24].
Different countermeasures against these attacks are already available and widely dis-
cussed by the GNSS research community [26]. Please note that a comprehensive review of
the state of the art related to GNSS RF attacks and proposed solutions is out of the scope for
this paper. Nonetheless, interested readers can refer to [17,26,27] and the references therein.
Among the most recent solutions, it is worth to point out the on-going effort of
the European Galileo program to gradually add authentication services to its ﬁrst and
second generation of satellites signals, in order to enable authentication functionalities for
future civil receivers [27]. The Galileo Open Service Navigation Message Authentication
(OSNMA) consists in a mechanism that allows the receivers to verify the authenticity
of GNSS information, making sure that the data they receive are indeed from Galileo
satellites and have not been modiﬁed in any way [ 32]. GNSS receivers can take advantage
of such capability for implementing simple but effective detection methods against several
spooﬁng attacks [16,24,33]. The ﬁrst-ever signal-in-space transmission of Galileo OSNMA
started on November 2020, and tests are currently underway in order to consolidate the
service [34].
3. Time Distribution Network Attack Vector
The time distribution network represents a potential target for cyberattacks that can
have an interest on degrading or disrupting the availability, integrity and reliability of the
exchanged timing information.
In fact, several security mechanisms typically have a critical interdependence with
timing synchronization. For instance, security solutions based on signed keys or certiﬁcates
require accurate timing to determine whether they are valid and for how long. In this
sense, accurate time synchronization is needed to establish a valid security system and,
on the other hand, a valid security system is required to conﬁrm the accuracy of the
timestamps [28]. The following paragraphs discuss the network attack vector, focusing on
two sub-categories:
1. attacks against the PTP protocol used on the distribution network, and
````

## PDF page 5

````text
Appl. Sci. 2021, 11, 8288 5 of 18
2. attacks against the PTP SW integrity and PTP conﬁguration ﬁles of each node of
the network.
3.1. Attacks against the PTP Protocol and Packets
Recent scientiﬁc literature report several documented examples of attacks against
timing protocols, including attacks against PTP [28,35,36]. These attacks are usually catego-
rized as Denial-of-Service (DoS) attacks, feasible at various network layers, and Man-In-
The-Middle (MITM), including clock masquerade, replay and ﬁltering attacks [28,35,36].
For instance, Alghamdi and Schukat [ 37] proposed speciﬁc attack strategies and imple-
mentations: packet content manipulation, packet removal, packet delay manipulation,
time source degradation, master spooﬁng, slave spooﬁng, compromised Best Master Clock
Algorithm (BMCA), packet replay, and DoS. In addition, DeCusatis et al. [ 28] recently
proposed and experimentally demonstrated a novel class of insider threats, including two
variants of DoS spamming attacks, capable to incorrectly steer or permanently skew the
slave’s clock, and a master clock takeover attack.
Mitigation techniques and solutions against the previous categories of attacks have
also been proposed and discussed. It is worth mentioning that IEEE-1588-2008 standard [18]
deﬁned an experimental security extension (Annex K) in order to protect a PTP network.
However, a number of weaknesses and drawbacks in this approach have been identiﬁed
and, today, Annex K is deprecated [35]. Further on, a new version of the standard IEEE-
1588-2019 has recently been published. It contains a new security extension in the Annex P ,
based on a multi-pronged approach [19]. Apart this remarkable standardization effort, the
scientiﬁc literature includes other recent solutions. Among the others, it is worth to point
out a proposed extension for PTP of the key management mechanism used in Network
Time Security (NTS) [38] and an identity-based authentication system, i.e., First Packet
Authentication with Transport Access Control [28].
3.2. Attacks against the SW Integrity and Conﬁguration of the Nodes
The protection of the timing information over the GNSS RF spectrum and in transit
over a PTP network against cyberattacks is not enough to ensure trust and rely on the
GNSS precise timing. In fact, even assuming a state-of-the-art distribution network as in
Figure 1, including all the previously cited security solutions, such a system would still be
vulnerable to potential attacks against the software integrity of Master and/or Slave nodes.
Speciﬁc attacks targeting the integrity of the SW stack running within those nodes must
also be considered to avoid nodes that exchange incorrect synchronization information
over secure protocols.
Figure 2 illustrates a possible SW stack running on Master Clock and Slave Clock
nodes. We adopt the simpliﬁed scheme in Figure 2 as a study case, intended to be as gener-
ally as possible and representative of the typical SW modules installed and conﬁgured on
real PTP nodes, but without the ambition to cover all the possible SW conﬁgurations and
different hardware components (e.g., Network Interface Card with or without PTP hard-
ware timestamping, internal clock steering done via SW or with a dedicated FPGA, etc.).
We propose two possible conﬁgurations for the Master node on the left side and on
the central part of Figure 2, respectively. Both these conﬁgurations include a GNSS module
capable to receive the RF signals from one or multiple satellite constellations (e.g., GPS,
Galileo, GLONASS, and/or BeiDou) in order to estimate Position, Velocity, and Time (PVT)
information. The GNSS receiver typically provides two outputs:
1. a textual interface over a serial communication protocol, providing the PVT data
coded as “sentences” according to the National Marine Electronics Association
(NMEA) 0183 standard [39], and
2. the 1 Pulse-Per-Second (1PPS), that is a high precision analog signal having leading
pulse edges synchronous with the beginning of each second of the time scale.
````

## PDF page 6

````text
Appl. Sci. 2021, 11, 8288 6 of 18
Data Flow
Internal clock
1PPS
Master Clock
Configuration #1
Slave Clock
Internal clock
Data Flow
NMEA
GNSS receiver
kernel support
/dev/serial0 /dev/pps0
gpsd
shared memory
127.127.28.0 127.127.28.2
ntpd
ptpd
Network Interface Card (NIC)
Internal clock
1PPS
Master Clock
Configuration #2
NMEA
GNSS receiver
ntpd
ptpd
NIC
kernel support
/dev/gps0 /dev/gpspps0
ptpd
NIC
Figure 2. Possible software stack and conﬁgurations for Master Clock and Slave Clock nodes.
Different SW tools and/or daemons can accept as inputs the NMEA and 1PPS, taking
advantage of the Linux kernel support to make them visible as devices [40].
In the conﬁguration #1, these devices are a serial port for NMEA ( /dev/serial0)
and the Linux Pulse Per Second Application Programming Interface (PPSAPI) for 1PPS
(/dev/pps0) [40]. A service daemon capable to parse the GNSS data (i.e., gpsd [41]) uses
both of them as inputs. We also shared such inputs to ntpd, a daemon implementing the
Network Time Protocol (NTP) version 4 [42], by means of two shared memory segments
(i.e., 127.127.28.0 and 127.127.28.2) properly conﬁgured using the Shared Memory
Driver of ntpd [43]. In this way, ntpd is capable to correctly discipline the internal clock of
the Master node, ensuring its accurate synchronization with respect to the GNSStime scale.
The conﬁguration #2 represents a simpliﬁed alternative without gpsd. In this case, we
directly provide the NMEA and 1PPS outputs of the GNSS receiver to ntpd by means of
two symbolic links to the actual devices (i.e., /dev/gps0 and /dev/gpspps0, respectively).
It is worth noting that ntpd can use these symbolic links as two separate inputs, taking
advantage of two dedicated drivers (i.e., the Generic NMEA GPS Receiver [44] and the PPS
Clock Discipline [45]) or as a single NMEA stream directly disciplined by the 1PPS (i.e.,
by properly setting the fudge flag1 of the Generic NMEA driver to enable the PPS signal
processing [44]). The second option is preferable in order to simplify the conﬁguration of
ntpd, thus we will use it in the following discussion.
Once ntpd has correctly synchronized the internal clock of the Master node, both
the conﬁgurations #1 and #2 adopt the PTP daemon (i.e., ptpd [46]) to distribute the time
synchronization over the network. In accordance to PTP working principles, ptpd can
accurately synchronize multiple Slave nodes to the internal clock of the Master node.
In detail, all the Slave nodes reach the PTP_SLAVE status [18,19], acquire the control and
start correcting their internal clocks. It is known that ptpd can achieve microsecond level
of time coordination, even on limited platforms [46].
The protection of the integrity of the SW stack in Figure 2 is of paramount importance
to avoid that nodes share intentionally modiﬁed timing information over any secure version
of PTP . Aiming to detect possible intentional changes in the work logic of the Master and/or
the Slave node, the next section proposes a software integrity architecture based on Trusted
Computing principles and customized for embedded devices.
4. Trusted Computing
The Trusted Computing paradigm can be implemented in different ways and as a
combination of different approaches and trust decisions to build the Secure Boot and/or
Remote Attestation. The following paragraphs present our implementation for the purpose
````

## PDF page 7

````text
Appl. Sci. 2021, 11, 8288 7 of 18
of protecting the integrity of an embedded system operating as a node of a synchronization
distribution network.
4.1. Trusted Computing Base
Trusted Computing (TC) is used in this paper as per the Trusted Computing Group’s
(TCG) deﬁnition: a set of interoperable technologies to achieve a level of trust in the
behavior of an embedded system. The core element of TC is the hardware Root of Trust
called Trusted Platform Module (TPM). A TPM is a tamper resistant piece of cryptographic
hardware integrated with the system board that implements primitive cryptographic
functions on top of which more complex features can be built in accordance with TCG
speciﬁcation TPM 2.0 [ 47]. The ﬁnal objective for the application of TC in this work is
to enable nodes to measure and prove their integrity cryptographically, i.e., prove that
the software running is the intended one and it has not been tampered with, to the other
nodes involved in the synchronization distribution. Integrity measurement is therefore
the process the nodes adopt to collect and digest the information about the integrity of
their software and conﬁguration for the purpose of being attested/veriﬁed. The three main
hardware Roots of Trust to make the node a Trusted Computing Base (TCB) are:
1. Root of Trust for Measurements(RTM): the Core Root of Trust for Measurements (CRTM)
that act as the Trust Anchor; it is commonly implemented by the initial bootloader
secure code executed at power up or hardware reset;
2. Root of Trust for Storage (RTS): the TPM that provides
(a) a set of Platform Conﬁguration Registers (PCRs) to securely accumulate the
integrity measurements in form of hashes, and
(b) a key hierarchy architecture to securely store objects protected via encryption
by the TPM on the ﬁle system;
3. Root of Trust for Reporting (RTR): the TPM that signs the values of a PCR set using an
Attestation Key bound to the Endorsement Key, i.e., a resident key that represents
the TPM identity and that guarantees the origin and the integrity of the PCR values
shared for the purpose of attestation.
4.2. Chain of Trust
The identiﬁcation of the software components is performed through a Chain of Trust,
i.e., a hierarchy of trust rooted into a Trust Anchor (TA). The TA is an authoritative entity for
which trust is assumed and not derived, i.e., usually a small and carefully designed piece
of ﬁrmware, executed by the system at power up or hardware reset. The TA is responsible
for starting to build the Chain of Trust during bootstrap of the node. Each element of the
chain is a software component that when executed performs its tasks and then identiﬁes,
loads and ﬁnally executes the next software component (see Figure 3).
Component C 
(already verified)
Component D
(to be verified)3. Load and execute
1. Measure [hash()] 
Protected Storage
2. Store measurement
Figure 3. Basic element of a Chain of Trust.
The identiﬁcation of a component is made of two steps: the measurement, i.e., a digest,
calculated over that component and the storage of such measurement in the TPM, i.e., the
accumulation of the measurement via PCR extension operation.
Each PCR can contain one digest value, which is the result of one or more PCR
extension operations: PCRi+1 = PCRi||hash (component ). For instance, the hash function
can be sha1, sha256, or sha384. The Inﬁneon TPM used in our prototype [ 48] implements
sha1 and sha256 thus, for the sake of simplicity, we selected sha1. It is not possible to
store a value directly in a PCR, but the only way to access a PCR for writing is through
````

## PDF page 8

````text
Appl. Sci. 2021, 11, 8288 8 of 18
the PCR extend operation: this guarantees that all measurements are accumulated. By
building on the fact that the Trust Anchor is trusted by deﬁnition and each software
component is considered trusted at least to identify the next component, the identiﬁcation
of all components is trusted as well due to the transitive property of trust. The bootstrap
process enhanced to build the Chain of Trust, i.e., the capability of each software component
to identify and load the next one, is called Authenticated Boot(strap). The Authenticated
Boot goes from the CRTM up to the applications in userspace through bootloader and
Linux kernel.
4.3. Trust Decision
The Trust Decision is about deciding whether a platform can be considered trusted
for an intended purpose or not. It builds upon the Authenticated Boot, can occur (at any
meaningful time) during it of after it and implies the cryptographic veriﬁcation of the
loaded software components to identify them and verify that they are the expected ones.
If the Trust Decision is taken during the bootstrap, the veriﬁcation is performed by the
platform itself (usually using the TPM) over the components loaded until the decision time:
based on the result of the veriﬁcation, the bootstrap process can be stopped. This portion of
the Authenticated Boot(strap) is called Secure Boot(strap). If the veriﬁcation is performed
after the bootstrap completion, it is called Remote Attestation, as it requires a remote entity,
the Attestor, that performs the veriﬁcation with the support of the trusted component on
the platform, i.e., the TPM. In our prototype, we implemented both the Secure Boot and
the Remote Attestation.
4.4. Secure Boot
The Secure Boot portion can be implemented by means of a combination of the (full)
disk encryption with the TPM sealing of the encryption/decryption key to a speciﬁc set
and conﬁguration of the components loaded and executed before mounting the encrypted
partition. Therefore, the availability of the encryption/decryption key is bound to speciﬁc
values of a set of PCRs containing the accumulated measurements of the loaded compo-
nents. If such components (and/or their conﬁgurations) are different from the expected
ones, this is reﬂected into the PCR values different from those stored along with the encryp-
tion/decryption key in a Non-Volatile (NV) storage index. Indeed, it is possible to associate
a set of PCRs and their values representing a speciﬁc conﬁguration to the disk encryp-
tion/decryption key when the data is protected (sealing). The complementary operation
is the unsealing when the TPM checks whether the current PCR values meet the values’
set stored along with the disk encryption/decryption key. If they differ, the TPM does not
release the encryption/decryption key (it does the Trust Decision) and, since the encrypted
partition cannot be mounted, the bootstrap process gets stopped, thus implementing the
Secure Boot. In our prototype, we implemented the Secure Boot using a modiﬁed version of
Cryptsetup [49] that uses a NV storage index to protect the encryption/decryption phase.
4.5. Integrity Measurement Architecture (IMA)
Integrity Measurement Architecture (IMA) [50,51] is a security subsystem of the Linux
kernel. When enabled, it measures all ﬁles that match a given policy (see Appendix A.1)
that are loaded and possibly executed. All measurement records are kept in memory in
the so-called IMA log and an overall integrity checksum is retained using the TPM PCR10.
This is an excerpt of an IMA log for the Linux kernel v.4.19 we used:
PCR template-hash tpl filedata-hash file-pathname
10 03eb317e687cbd21e360e257b4810f8ac711fb4c ima 9797edf8d0eed36b1cf92547816051c8af4e45ee boot_aggregate
10 1110984f14fc70c87f90053612c3feaa068f66d6 ima 339c9d9d10d1fc25731d6f3d00b80e173e35456c /lib/systemd/systemd
10 bc447ab6e2f476455644dbcf9187c922418f02ba ima 369c4027e9b09131c6971ee963bfd37d41dc251c /lib/arm-linux-gnueabihf/ld-2.28.so
10 e359bd4b3a5b64f125dda645958237a123fe9fe7 ima 9e7916b2b9232f7db4cff863a6588e10253c0285 /etc/ld.so.preload
...
````

## PDF page 9

````text
Appl. Sci. 2021, 11, 8288 9 of 18
Each measurement record includes:
IMA-record = PCR-index || template-hash || tpl || filedata-hash || file-pathname ,
where:
• PCR-index is the index of the used PCR, with default value equal to 10, i.e., the PCR
extended, one-by-one, by template-hash;
• tpl is the template name;
• template-hash = sha1( filedata-hash length, filedata-hash, ...
file-pathname length, file-pathname ) ;
• filedata-hash = sha1( filedata ) .
IMA also includes the function Appraisal that together with the Linux Extended
Validation Module (EVM) implements a ﬁne grained Secure Boot process. In our prototype,
to implement the Secure Boot, we selected the approach based on an encrypted partition
and the encryption/decryption key sealed to the TPM and a set of PCR values.
4.6. Remote Attestation
The Trust Decision can also occur when the authenticated bootstrap is completed; with
this option, a remote node, i.e., the Attestor, is responsible for challenging and verifying
the trustworthiness of target nodes with a given periodicity, as depicted in Figure 4.
Master Clock
Slave Clock
Slave Clock
Distribution Network
GNSS 
Receiver
Attestor
GNSS
Figure 4. Illustration of Remote Attestation on the synchronization distribution network.
The Attestor performs a Remote Attestation by asking the TCB to be attested to send
information about the loaded components for the cryptographic veriﬁcation.
In this work, the Remote Attestation is implemented in its easiest form. The Attestor
opens a standard secure channel with mutual authentication by means of TLS [52] with
the target TCB to protect the communication. Then, the Attestor challenges the TCB
and veriﬁes its trustworthiness. To avoid attacks where a malicious node can fool the
Attestor by acting as MITM and acquire the attestation data from a trusted node, the node
implements a soft binding between the TPM identity and the Secure Channel identity.
This is implemented by binding the Attestation Key (AK) used to perform the TPM_Quote
operation over the selected PCRs values and the key used for authentication during secure
channel handshake. More practically, this is done by using the Public Key Certiﬁcate of the
key used for authentication to extend one PCR of the TPM. The TPM_Quote is substantially
a digital signature over a set of relevant PCR values and the nonce sent by the Attestor for
freshness purposes to avoid replay attacks.
Once the TLS channel is established between the two parties that successfully iden-
tiﬁed each other, the Remote Attestation takes place over it according to the following
sequence of actions:
1. The Attestor sends the nonce to the TCB,
2. The TCB executes the TPM_Quote, i.e., it signs the PCRs from 0 to 10 and the nonce
using the Attestation Key (AK), and prepares the IMA log for delivery,
````

## PDF page 10

````text
Appl. Sci. 2021, 11, 8288 10 of 18
3. The Platform sends back to the Attestor the Quote (i.e., the signature over the values
of the PCR from 0 to 10 and the nonce) and the AK certiﬁcate, the PCR values, the
IMA log, and the list of ﬁles measured by the bootloader with their digest; then,
4. The Attestor performs all checks to verify the TCB integrity:
(a) It veriﬁes the validity of the Quote using the public key embedded in the AK
certiﬁcate (previously set as trusted), also including the nonce;
(b) It veriﬁes that the values of “soft PCRs” calculated from the list of ﬁles (and
their digest) measured by the bootloader correspond to the values of PCR 0 to
8 extended as well by the bootloader;
(c) It calculates the digest of the AK certiﬁcate and the value of a “soft PCR” and
veriﬁes that it corresponds to the PCR9 value;
(d) It veriﬁes the integrity of the IMA log by recalculating the value of a “soft PCR”
from the IMA log itself and comparing it with the value of PCR10;
(e) It veriﬁes the ﬁles included in the IMA log with the exception of the ﬁles to be
excluded, (e.g., the log ﬁles) against whitelists/blacklists of digests previously
built and exchanged in a trusted manner. The result of the integrity status
can be: trusted if all ﬁles in the IMA log are found in whitelists; unknown if at
least one ﬁle in the IMA log is not found in whitelists, but no ﬁle is found in
blacklists; and untrusted if at least one ﬁle in the IMA log is found in blacklists
or if any of the checks from (a) to (d) fails.
5. Finally, the Attestor closes the TLS channel and takes the appropriate action(s).
Which are the appropriate action(s) depends on the speciﬁc Industry 4.0 application,
and they are subject to further research.
5. Reference Implementation
The following paragraphs provide a description of our proposed testbed, intended to
be representative of a typical synchronization distribution network. We have implemented
the nodes of the testbed by means of the following components:
• Raspberry Pi® 4 (RPi4) Model B [53], a flexible and high-performance Single Board
Computer with a well-supported set of SW libraries and tools for the Linux environment;
• mosaicHAT [54], an open source hat compatible with RPi4. It is based on the Septen-
trio’s mosaic-X5® receiver [55], a multi-band, multi-constellation GNSS module repre-
sentative of the state of the art and supporting the Galileo signals (i.e., OSNMA-ready);
• Inﬁneon OPTIGA™ TPM SLI 9670 Iridium board [48], an evaluation board with the
widely used TPM2.0 chip.
In detail, Figure 5a shows a picture of a Master node in our testbed, consisting in a
RPi4 with both the mosaicHAT and the TPM stacked on top of it, while Figure 5b presents
a Slave node (i.e., a RPi4 with the TPM only).
(a)
 (b)
Figure 5. Picture of the Master clock node (a) and Slave clock node (b).
These components are instrumental to build a highly ﬂexible and reconﬁgurable
testbed, thus suitable to analyze relevant attack vectors and countermeasures in a con-
````

## PDF page 11

````text
Appl. Sci. 2021, 11, 8288 11 of 18
trolled and legal framework. Our testbed is also scalable, thus we can easily extend it to
emulate different network topologies, potentially including a large number of nodes, but
avoiding the complexities related to the operation of real PTP hardware in a synchroniza-
tion distribution network.
For this purpose, Figure 6 shows a network topology based on ﬁve nodes that we will
adopt in all the tests reported in next section.
Figure 6. Picture of the full testbed, conﬁgured with three Master nodes and two Slave nodes.
The picture presents the following components, clockwise starting from the upper
right corner:
• A professional GNSS antenna (i.e., Tallysman ® VSP6037L VeroStar™ Full GNSS
Precision Antenna plus L-band [56]), placed on the desk for illustration purposes only,
but properly mounted on the rooftop of the building during the tests;
• Three RPi4 conﬁgured as Master nodes (i.e., Master 1, 2, and 3), including both a
GNSS module and a TPM stacked on top of it;
• Two RPi4 conﬁgured as Slave nodes (i.e., Slave 4 and 5), without a GNSS module.
All ﬁve RPi4 nodes in Figure 6 are connected to the power supply and to the same
Local Area Network (LAN) by means of a switch and Ethernet cables. As far as the three
Master nodes are concerned, we connected them to the same GNSS antenna through a signal
splitter. Only the Master 1 is equipped with the mosaicHAT [54], while the other two Master
nodes have low cost GNSS modules (i.e., Uputronics™ Raspberry Pi GPS/RTC Expansion
Board [57] for Master 2, Adafruit Ultimate GPS HAT [ 58] for Master 3). Moreover, the
Master 1 is conﬁgured as the Grand Master clock for the PTP protocol, while the Master 2
acts as backup master clock and the Master 3 (i.e., the white node in the middle of Figure 6)
is used as a monitoring node. In detail, the Master 3 is capable to estimate the relative
synchronization errors of the other nodes on the LAN in real time, taking advantage of the
ntpq utility [59], and to collect detailed log ﬁles, by means of a properly conﬁgured ntpd
daemon [42].
It must be remarked that this setup is potentially suitable to a comparative perfor-
mance assessment of the different GNSS modules and/or for emulating different attacks
against the GNSS RF Spectrum (see Section 2). Nonetheless, as previously highlighted in
Section 1, GNSS RF vulnerabilities are out of the scope for this paper, thus the role of the
GNSS modules in our testbed is just to provide a reliable time synchronization to all the
RPi4 nodes. For these reasons, the experiments presented in following section will focus
only on attacks against the SW integrity and conﬁguration of the nodes.
````

## PDF page 12

````text
Appl. Sci. 2021, 11, 8288 12 of 18
6. Results and Discussion
The testbed introduced in the previous section is suitable to test different SW stacks
and conﬁgurations and to comparatively assess them in terms of performance and robust-
ness. For instance, we can test both the conﬁgurations #1 and #2 as in previous Figure 2
on the Master node. In the ﬁrst case, the gpsmon utility program [60] allows to check the
behavior of gpsd in real-time [41]. On the other hand, the ntpq utility [59] is usable in both
conﬁgurations to monitor the status of ntpd [42] and then to estimate the synchronization
performance of the Master 1 in our testbed.
It is worth recalling that our testbed adopts thentpd daemon to accurately synchronize
the local clock of the Master node to the GNSS time scale, while ptpd distributes the timing
information from the Master to multiple Slave nodes. Typical time distribution networks
can require a remarkable amount of time (e.g., ranging from few minutes up to several
days) to achieve an initial synchronization between multiple nodes. In fact, small frequency
and phase corrections allow to gradually and continuously adjust (i.e., discipline) all the
clocks. The required amount of time for these operations mainly depends on the quality of
the local oscillators of the nodes, on the speciﬁc conﬁguration of ntpd and ptpd, and on the
application requirements in terms of synchronization accuracy and precision.
As an example, Table 1 summarizes the obtained results running both the previous
conﬁgurations #1 and #2 for different time intervals (i.e., from 5 min up to 3 days).In detail,
Table 1 reports offset and jitter values (in milliseconds) estimated by ntpq for both 1PPS
and NMEA outputs in conﬁguration #1, while in conﬁguration #2 such values are available
just for 1PPS.
Table 1. Obtained time offset and jitter values (in ms) in different conﬁgurations.
Obtained Outputs 1PPS NMEA
Duration Conﬁguration Offset Jitter Offset Jitter
5 min #1 −4.224 1.106 −4.477 1.147
#2 −3.636 0.896 - -
10 min #1 0.038 0.022 −0.306 0.135
#2 0.032 0.018 - -
1 h #1 0.001 0.001 0.190 0.130
#2 −0.001 0.001 - -
3 days #1 0.001 0.001 1.287 0.182
#2 −0.001 0.001 - -
The 1PPS columns demonstrate that the conﬁgurations #1 and #2 result in equivalent
performance after 1 h (i.e., a synchronization accuracy of the order of 1 µs). Thus, we select
the conﬁguration #2 in order to simplify the SW stack and to reduce possible vulnerabilities
in the Master nodes, and we will use it in the following tests.
The testbed also provides a playground to test different attacks. For instance, the
network topology shown in Figure 6 is suitable to emulate speciﬁc attacks against the PTP
SW integrity of the nodes, according to the previous discussion in Section 3.2. In detail,
Figure 7 reports the obtained results considering the following attacks:
1. An attack against the SW integrity of the ptpd daemon;
2. An attack against the ptpd conﬁguration ﬁle.
````

## PDF page 13

````text
Appl. Sci. 2021, 11, 8288 13 of 18
-0.5 ms
0.0 ms
0.5 ms
1.0 ms
1.5 ms
2.0 ms
2.5 ms
14:15 14:20 14:25 14:30 14:35 14:40 14:45 14:50 14:55 15:00 15:05 15:10
Offset
Time UTC
Master 1
Master 2
Slave 4
Slave 5
Reference (Master 3)
(a)
-0.5 ms
0.0 ms
0.5 ms
1.0 ms
1.5 ms
2.0 ms
2.5 ms
15:30 15:33 15:36 15:39 15:42 15:45 15:48 15:51 15:54 15:57 16:00
Offset
Time UTC
Master 1
Master 2
Slave 4
Slave 5
Reference (Master 3)
(b)
Figure 7. Obtained results on the testbed during the ﬁrst attack against the software integrity ( a) and
the second attack against the conﬁguration of the Precision Time Protocol (PTP) daemon (b).
The Attack 1 emulates an attacker that has gained access with superuser privileges
to the two Slave nodes. The attack consists in the installation of a maliciously modiﬁed
executable ﬁle on both the nodes, obtained by modifying the original source code of
ptpd [46]. In our test, the modiﬁed SW introduces an instantaneous time bias on all the
time stamps received by each Slave node. We insert such bias in the lowest possible level
of the ptpd source code, as close as possible to the NIC hardware (i.e., by adding 12 lines
of code to the net.c source ﬁle). The instantaneous bias has an initial small magnitude,
intended to be undetectable with conventional measures (e.g., on ptpd statistics and event
logs), and it gradually increases with a consistent sign over the duration of the attack, thus
resulting in a frequency drift. In this way, a sufﬁciently long attack duration can produce
arbitrarily large time offsets on the target nodes, potentially with different relative time
offsets (i.e., different error magnitude and/or sign). As shown in Figure 7a, the ﬁrst test
lasts for approximately one hour and begins with an initial phase in nominal conditions,
where all the ﬁve nodes are correctly synchronized. Then, the attack actually starts to
introduce a time bias at 14:36. In this test, we intentionally introduce a different frequency
drift in the two victim nodes (i.e., 1 µs/s on Slave 4 and 0.5 µs/s on Slave 5) during the
second part of the test. For this reason, the Slave 4 reaches a time synchronization error
larger than 2 ms at the end of the test, while the Slave 5 shows an error larger than 1 ms
with respect to all the other Master nodes.
On the other hand, the Attack 2 emulates a simpler scenario where we assume that
the attacker is only capable to edit the ptpd conﬁguration ﬁle (and not its executable ﬁle).
In practice, the modiﬁed conﬁguration ﬁle on each target Slave node introduces a constant
````

## PDF page 14

````text
Appl. Sci. 2021, 11, 8288 14 of 18
time bias with an arbitrarily large magnitude on all the time stamps received from the
Master node. Such large bias can result in a time step on the victim clocks during the attack
execution, potentially detectable with conventional measures (e.g., on ptpd statistics and
event logs). We emulate this attack on our testbed by setting a wrong value for one of the
parameters in the ptpd conﬁguration ﬁle (i.e., ptpengine:offset_shift). In this way, we
introduce an error of 2 ms and 1 ms for Slave 4 and Slave 5, respectively, thus resulting in
different relative time offsets, as demonstrated in Figure 7b.
Trusted Computing principles enables the mitigation of both these attacks. In fact, the
Remote Attestation is capable to detect the unauthorized replacement of an executable ﬁle
(or a shared library), when the Attestor compares the IMA Log with whitelists/blacklists.
The same consideration applies for an unauthorized modiﬁcation to a conﬁguration ﬁle.
In the following example we ﬁrst measure as good the executable of the ptpd daemon
and its conﬁguration ﬁle, as the measurements in the IMA log coincide with the ones in
whitelist. An excerpt of the output of the command showing the IMA log is as follows:
pi@raspberrypi:~/$ sudo cat /sys/kernel/security/ima/ascii_runtime_measurements
10 03eb317e687cbd21e360e257b4810f8ac711fb4c ima 9797edf8d0eed36b1cf92547816051c8af4e45ee boot_aggregate
10 1110984f14fc70c87f90053612c3feaa068f66d6 ima 339c9d9d10d1fc25731d6f3d00b80e173e35456c /lib/systemd/systemd
10 bc447ab6e2f476455644dbcf9187c922418f02ba ima 369c4027e9b09131c6971ee963bfd37d41dc251c /lib/arm-linux-gnueabihf/ld-2.28.so
10 e359bd4b3a5b64f125dda645958237a123fe9fe7 ima 9e7916b2b9232f7db4cff863a6588e10253c0285 /etc/ld.so.preload
...
10 26bf9166f38fd64c452484ddc48d91c32913b53b ima 77a352d6c2817ef4c6df25512f104e46fcf1d6e0 /usr/local/sbin/ptpd2
10 d52997919ea0fe1cdec53bf2546d3db3076e9f58 ima b526bd78d18255929e2c2d2ccd821c47abc10912 /home/pi/PTPd/ptpd2.slave.conf
...
The last two rows are related to the ptpd executable ﬁle and to its conﬁguration ﬁle
installed in the Slave 4 and Slave 5 nodes, including their full path names.
An excerpt of the whitelist ﬁle is the following:
b526bd78d18255929e2c2d2ccd821c47abc10912 /home/pi/PTPd/ptpd2.slave.conf
77a352d6c2817ef4c6df25512f104e46fcf1d6e0 /usr/local/sbin/ptpd2
01a2ecb8982b43a7e3cd9fb9af2e239def49d073 /usr/local/sbin/tpm2-abrmd
bc595d77c2cea5eb899927d0a26d88292eaa64f5 /usr/local/bin/ima_boot_aggregate
fab6bd62f87f58395c37e470a9c1efd2d6d08f4c /usr/local/bin/ima_measure
a93155873b9f2becbbab6e8641b5a2d566fd678f /usr/local/bin/ima_mmap
20436ac9bbf6eeee3567bcd3fd08b4c845578df0 /usr/local/bin/ra_build_white_list
Looking at the ﬁrst two rows of the whitelist, we can appreciate that the digest values
for both the conﬁguration ﬁle and the ptpd executable are consistent with the corresponding
values of the previous IMA log.
At this point, we simulate the previous Attack 1 (i.e., an unauthorized SW modiﬁ-
cation) by stopping the PTP daemon, replacing the ptpd executable with a maliciously
modiﬁed version, and then running it with the nominal conﬁguration, as follows:
pi@raspberrypi:~/$ sudo killall ptpd2
pi@raspberrypi:~/$ sudo cp ~/PTPdm/ptpd/src/ptpd2 /usr/local/sbin/ptpd2
pi@raspberrypi:~/$ sudo ptpd2 -c /home/pi/PTPd/ptpd2.slave.conf
These commands trigger new IMA measurements, which result in the following
records appended to the IMA log:
10 2e8a62501ac82d1b51f073d019d5e6d41e5999cf ima e1299122fc1dfdb0707a96bf6b879273278c941a /usr/bin/killall
10 c7fbe7019734b0d664c0e0bc8e407923b50d9b03 ima 19e940258bfba6cc25e66c73bb0d7939d9583a1c /home/pi/PTPdm/ptpd/src/ptpd2
10 c57611f6a5a369a0b0f9412dd307f78defc8e725 ima 19e940258bfba6cc25e66c73bb0d7939d9583a1c /usr/local/sbin/ptpd2
By comparing the IMA log and the whitelist, the attack is immediately detected, as
the digest for ptpd in the former is different from the new digest in the latter.
At the end of that test, we restore the original ptpd and reboot both the Slave nodes in
order to return to the nominal synchronization of all the nodes. Then, we can emulate the
Attack 2 (i.e., an unauthorized modiﬁcation on the conﬁguration ﬁle). First, we retrieve the
Process ID (PID) of the running ptpd daemon by watching the content of its status log ﬁle,
then we overwrite the original conﬁguration ﬁle with a maliciously modiﬁed version and,
````

## PDF page 15

````text
Appl. Sci. 2021, 11, 8288 15 of 18
ﬁnally, we send the appropriate signal (i.e., SIGHUP) to ptpd in order to force it to reload its
conﬁguration ﬁle:
pi@raspberrypi:~/$ watch -n 1 cat /var/log/ptpd2.status.log
pi@raspberrypi:~/$ sudo cp ~/PTPd/ptpd2.slave_offset.conf ~/PTPd/ptpd2.slave.conf
pi@raspberrypi:~/$ sudo kill -s SIGHUP <PID>
As in previous attack, these commands trigger new IMA measurements, as follows:
10 e78bbb133849e6ec45dd9e2dd2b87b13eaa8ba14 ima bffac84554ed0fc938387d163dae108d26f80341 /usr/bin/watch
10 06f51b1aee4b32d001ab3a4c905530de203812ea ima 3fd479d4a21b4c7a07df154156b69c8be7c2b5a1 /home/pi/PTPd/ptpd2.slave_offset.conf
10 fc49caa91dadee8af0540791f96b9f4f3483b56a ima 1ea5039520c120ab8c77e870c096e7b7d6908ee4 /bin/kill
10 d67b1554ac31101b987b1dd9537e8c45a659a705 ima 3fd479d4a21b4c7a07df154156b69c8be7c2b5a1 /home/pi/PTPd/ptpd2.slave.conf
In this case, the attack is detectable by comparing the digest of the conﬁguration ﬁle
in the IMA log with the previous value stored in the whitelist.
It is worth clarifying that, for both attacks, the detection by the Attestor can have a
potential delay with respect to the actual attack initiation. Such a delay depends on the
given periodicity at which the Attestor contacts the nodes to attest/verify the integrity of
their software and conﬁguration: a frequent execution of such Remote Attestation protocol
allows a rapid detection of an ongoing attack, but it comes at the price of an increased
computational load and network overhead. In this sense, the periodicity of the attestation
procedure represents an important design parameter to be tailored to each use case in
Industry 4.0 applications, trading-off security versus complexity.
7. Conclusions
This paper has provided a complete analysis of the possible attack vectors to a
GNSS-based Time Distribution Network, shedding light on the importance of deploy-
ing a software integrity architecture in Industry 4.0 applications. We have proposed and
demonstrated a Trusted Computing implementation for embedded devices, together with
a real-world option to make a ﬂexible and scalable testbed for further exploration of threats
and vulnerabilities due to the combination of diverse attack vectors.
Author Contributions: Both authors have contributed equally to this work. Both authors have read
and agreed to the published version of the manuscript.
Funding: This work was developed within the ROOT project (www.gnss-root.eu, accessed on 6
September 2021), funded by the European GNSS Agency under the European Union’s Horizon
2020–G.A. n. 101004261.
Institutional Review Board Statement: Not applicable.
Informed Consent Statement: Not applicable.
Data Availability Statement: No data available online. For further query please contact the corre-
sponding author.
Acknowledgments: The authors would like to thank Gianluca Ramunno for the technical support
provided during the initial part of this work, all the partners of the ROOT project for their useful sug-
gestions and, ﬁnally, the reviewers whose comments helped to improve and clarify this manuscript.
Conﬂicts of Interest: The authors declare no conﬂict of interest.
Appendix A
Appendix A.1. Default IMA Policy
The default IMA policy for the measurement, called ima_tcb, is the following:
dont_measure fsmagic=PROC_SUPER_MAGIC
dont_measure fsmagic=SYSFS_MAGIC
dont_measure fsmagic=DEBUGFS_MAGIC
dont_measure fsmagic=TMPFS_MAGIC
dont_measure fsmagic=SECURITYFS_MAGIC
````

## PDF page 16

````text
Appl. Sci. 2021, 11, 8288 16 of 18
dont_measure fsmagic=SELINUX_MAGIC
measure func=BPRM_CHECK
measure func=FILE_MMAP mask=MAY_EXEC
measure func=PATH_CHECK mask=MAY_READ uid=0
and instructs IMA to measure all ﬁles loaded for execution and all ﬁles read under the
user account root, with the exclusion of all special ﬁle systems. Files that get modiﬁed
during OS run-time are re-measured by IMA and can appear multiple times in the IMA log
with different measurements. In our prototype, the variable ﬁles, like the log ﬁles located
in /var/log, are measured but excluded during the veriﬁcation that takes place with the
Remote Attestation.
References
1. Calia, E.; D’Aprile, D. Industry4.0. In Analytics for the Sharing Economy: Mathematics, Engineering and Business Perspectives ;
Crisostomi, E., Ghaddar, B., Häusler, F., Naoum-Sawaya, J., Russo, G., Shorten, R., Eds.; Springer International Publishing: Cham,
Switzerland, 2020; pp. 309–333. [CrossRef]
2. Morella, P .; Lambán, M.P .; Royo, J.A.; Sánchez, J.C. The Importance of Implementing Cyber Physical Systems to Acquire
Real-Time Data and Indicators. J 2021, 4, 147–153. [CrossRef]
3. Aceto, G.; Persico, V .; Pescapé, A. A Survey on Information and Communication Technologies for Industry 4.0: State-of-the-Art,
Taxonomies, Perspectives, and Challenges. IEEE Commun. Surv. Tutor. 2019, 21, 3467–3501. [CrossRef]
4. Xu, H.; Yu, W.; Grifﬁth, D.; Golmie, N. A Survey on Industrial Internet of Things: A Cyber-Physical Systems Perspective.
IEEE Access 2018, 6, 78238–78259. [CrossRef]
5. Raptis, T.P .; Passarella, A.; Conti, M. Data Management in Industry 4.0: State of the Art and Open Challenges. IEEE Access 2019,
7, 97052–97093. [CrossRef]
6. Puttnies, H.; Danielis, P .; Sharif, A.R.; Timmermann, D. Estimators for Time Synchronization—Survey, Analysis, and Outlook.
IoT 2020, 1, 398–435. [CrossRef]
7. Behnamian, J.; Fatemi Ghomi, S. A survey of multi-factory scheduling. J. Intell. Manuf. 2016, 27, 231–249. [CrossRef]
8. Sahal, R.; Alsamhi, S.H.; Breslin, J.G.; Brown, K.N.; Ali, M.I. Digital Twins Collaboration for Automatic Erratic Operational Data
Detection in Industry 4.0. Appl. Sci. 2021, 11, 3186. [CrossRef]
9. Kerö, N.; Puhm, A.; Kernen, T.; Mroczkowski, A. Performance and Reliability Aspects of Clock Synchronization Techniques for
Industrial Automation. Proc. IEEE 2019, 107, 1011–1026. [CrossRef]
10. Li, M. Clock Synchronization Technology Research for Distributed Automatic Test System. Appl. Mech. Mater. 2014, 644–650,
891–894. [CrossRef]
11. Delle Femine, A.; Gallo, D.; Landi, C.; Luiso, M. The Design of a Low Cost Phasor Measurement Unit. Energies 2019, 12, 2648.
[CrossRef]
12. Pini, M.; Falletti, E.; Nicola, M.; Margaria, D.; Marucco, G. Dependancy of power grids to satellite-derived time: Vulnerabilities
and new protections. In Proceedings of the 2018 IEEE International Telecommunications Energy Conference (INTELEC), Torino,
Italy, 7–11 October 2018; pp. 1–8. [CrossRef]
13. Petrov, D.; Melnik, S.; Hämäläinen, T. Distributed GNSS-based Time Synchronization and applications. In Proceedings of the
2016 8th International Congress on Ultra Modern Telecommunications and Control Systems and Workshops (ICUMT), Lisbon,
Portugal, 18–20 October 2016; pp. 130–134. [CrossRef]
14. Bacci, G.; Falletti, E.; Fernández-Prades, C.; Luise, M.; Margaria, D.; Zanier, F. Chapter 2—Satellite-Based Navigation Systems.
In Satellite and Terrestrial Radio Positioning Techniques; Dardari, D., Falletti, E., Luise, M., Eds.; Academic Press: Oxford, UK, 2012;
pp. 25–74. [CrossRef]
15. Dovis, F.; Margaria, D.; Mulassano, P .; Dominici, F., Overview of Global Positioning Systems. InHandbook of Position Location;
John Wiley and Sons, Ltd.: Hoboken, NJ, USA, 2018; Chapter 20, pp. 655–705. [CrossRef]
16. Pini, M.; Minetto, A.; Vesco, A.; Berbecaru, D.; Contreras Murillo, L.M.; Nemry, P .; De Francesca, I.; Rat, B.; Callewaert, K.
Satellite-derived Time for Enhanced Telecom Networks Synchronization: the ROOT Project. In Proceedings of the 2021 IEEE 8th
International Workshop on Metrology for AeroSpace (MetroAeroSpace), Naples, Italy, 23–25 June 2021; pp. 288–293. [CrossRef]
17. Pini, M.; Minetto, A.; Nemry, P .; Rat, B.; Contreras Murillo, L.M.; De Francesca, I.; Margaria, D.; Vesco, A.; Berbecaru, D.;
Callewaert, K.; et al. Protection of GNSS-based Synchronization in Communication Networks: The ROOT project. In Proceedings
of the European Navigation Conference & International Navigation Conference (Navigation 2021), Virtually, 15–18 November
2021; (accepted).
18. IEEE Standard for a Precision Clock Synchronization Protocol for Networked Measurement and Control Systems; IEEE Std 1588-2008
(Revision of IEEE Std 1588-2002); IEEE: Piscataway, NJ, USA, 2008; pp. 1–300. [CrossRef]
19. IEEE Standard for a Precision Clock Synchronization Protocol for Networked Measurement and Control Systems; IEEE Std 1588-2019
(Revision IEEE Std 1588-2008); IEEE: Piscataway, NJ, USA, 2020; pp. 1–499. [CrossRef]
20. Girela-López, F.; López-Jiménez, J.; Jiménez-López, M.; Rodríguez, R.; Ros, E.; Díaz, J. IEEE 1588 High Accuracy Default Proﬁle:
Applications and Challenges. IEEE Access 2020, 8, 45211–45220. [CrossRef]
````

## PDF page 17

````text
Appl. Sci. 2021, 11, 8288 17 of 18
21. Lipi ´ nski, M.; Włostowski, T.; Serrano, J.; Alvarez, P . White rabbit: A PTP application for robust sub-nanosecond synchronization.
In Proceedings of the 2011 IEEE International Symposium on Precision Clock Synchronization for Measurement, Control and
Communication, Munich, Germany, 12–16 September 2011; pp. 25–30. [CrossRef]
22. Urquhart, L.; McAuley, D. Avoiding the internet of insecure industrial things. Comput. Law Secur. Rev. 2018, 34, 450–466.
[CrossRef]
23. Council of the European Union, Brussels, Belgium. Council Directive 2008/114/EC of 8 December 2008 on the Identiﬁcation and
Designation of European Critical Infrastructures and the Assessment of the Need to Improve Their Protection. [Online]. 2008.
Available online: https://eur-lex.europa.eu/eli/dir/2008/114/oj (accessed on 6 September 2021).
24. Falletti, E.; Margaria, D.; Marucco, G.; Motella, B.; Nicola, M.; Pini, M. Synchronization of Critical Infrastructures Dependent
Upon GNSS: Current Vulnerabilities and Protection Provided by New Signals. IEEE Syst. J. 2019, 13, 2118–2129. [CrossRef]
25. Rufﬁni, S.; Johansson, M.; Pohlman, B.; Sandgren, M. 5G Synchronization Requirements and Solutions. [Online]. 2021.
Available online: https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/5g-synchronization-
requirements-and-solutions (accessed on 6 September 2021).
26. Dovis, F. GNSS Interference Threats and Countermeasures; Artech House: Norwood, MA, USA, 2015; p. 216.
27. Margaria, D.; Motella, B.; Anghileri, M.; Floch, J.; Fernandez-Hernandez, I.; Paonni, M. Signal Structure-Based Authentication for
Civil GNSSs: Recent Solutions and Perspectives. IEEE Signal Process. Mag. 2017, 34, 27–37. [CrossRef]
28. DeCusatis, C.; Lynch, R.M.; Kluge, W.; Houston, J.; Wojciak, P .A.; Guendert, S. Impact of Cyberattacks on Precision Time Protocol.
IEEE Trans. Instrum. Meas. 2020, 69, 2172–2181. [CrossRef]
29. Jurcut, A.D.; Ranaweera, P .; Xu, L. Introduction to IoT Security. InIoT Security: Advances in Authentication; John Wiley and Sons,
Ltd.: Hoboken, NJ, USA, 2020; pp. 27–64. [CrossRef]
30. Nebbione, G.; Calzarossa, M.C. Security of IoT Application Layer Protocols: Challenges and Findings. Future Internet 2020, 12, 55.
[CrossRef]
31. Harbi, Y.; Aliouat, Z.; Refouﬁ, A.; Harous, S. Recent Security Trends in Internet of Things: A Comprehensive Survey. IEEE Access
2021, 9, 113292–113314. [CrossRef]
32. Fernández-Hernández, I.; Rijmen, V .; Seco-Granados, G.; Simon, J.; Rodríguez, I.; Calle, J.D. A Navigation Message Authentication
Proposal for the Galileo Open Service. Navigation 2016, 63, 85–102. [CrossRef]
33. Margaria, D.; Marucco, G.; Nicola, M. A ﬁrst-of-a-kind spooﬁng detection demonstrator exploiting future Galileo E1 OS
authentication. In Proceedings of the 2016 IEEE/ION Position, Location and Navigation Symposium (PLANS), Savannah, GA,
USA, 11–14 April 2016; pp. 442–450. [CrossRef]
34. European Union Agency for the Space Programme. Tests of Galileo OSNMA Underway. [Online]. 2021. Available online:
https://www.euspa.europa.eu/newsroom/news/tests-galileo-osnma-underway (accessed on 6 September 2021).
35. Alghamd, W.; Schukat, M. A Detection Model Against Precision Time Protocol Attacks. In Proceedings of the 2020 3rd
International Conference on Computer Applications Information Security (ICCAIS), Riyadh, Saudi Arabia, 19–21 March 2020;
pp. 1–3. [CrossRef]
36. O’Donoghue, K. Emerging solutions for time protocol security. In Proceedings of the 2016 IEEE International Symposium on
Precision Clock Synchronization for Measurement, Control, and Communication (ISPCS), Stockholm, Sweden, 4–9 September
2016; pp. 1–6. [CrossRef]
37. Alghamdi, W.; Schukat, M. Practical Implementation of Cybersecurity Attacks on PTP Networks. In Proceedings of the 2020
International Timing and Sync Forum (ITSF), Virtual, 3–5 November 2020.
38. Arnold, D.; Langer, M. Adapting NTS to PTP. In Proceedings of the 2020 International Timing and Sync Forum (ITSF), Virtual,
3–5 November 2020.
39. National Marine Electronics Association. NMEA 0183 Interface Standard, Version 4.11. [Online]. 2018. Available online:
https://www.nmea.org/content/STANDARDS/NMEA_0183_Standard (accessed on 6 September 2021).
40. Hiranuma, K.; van Heusden, F. LinuxPPS Wiki. [Online]. 2020. Available online: http://linuxpps.org (accessed on 6
September 2021).
41. The GPSD Project. gpsd(8) Manual Page. [Online]. 2021. Available online: https://gpsd.io/gpsd.html (accessed on 6
September 2021).
42. The NTP (R&D) Project. ntpd—Network Time Protocol (NTP) Daemon. [Online]. 2014. Available online: http://doc.ntp.org/
archives/4.2.8-series/ntpd/ (accessed on 6 September 2021).
43. The NTP (R&D) Project. Shared Memory Driver. [Online]. 2014. Available online: http://doc.ntp.org/archives/drivers/driver2
8/ (accessed on 6 September 2021).
44. The NTP (R&D) Project. Generic NMEA GPS Receiver Driver. [Online]. 2020. Available online: http://doc.ntp.org/archives/
drivers/driver20/ (accessed on 6 September 2021).
45. The NTP (R&D) Project. PPS Clock Discipline Driver. [Online]. 2014. Available online: http://doc.ntp.org/archives/drivers/
driver22/ (accessed on 6 September 2021).
46. Owczarek, W.; Kreuzer, S.; Neville-Neil, G.V . PTPd Ofﬁcial Source—Precision Time Protocol Daemon (1588–2008). [Online]. 2019.
Available online: https://github.com/ptpd/ptpd (accessed on 6 September 2021).
47. Trusted Computing Group (TCG). Trusted Platform Module Library Speciﬁcation, Family 2.0, Level 00, Revision 01.59. [Online].
2019. Available online: https://trustedcomputinggroup.org/resource/tpm-library-speciﬁcation/ (accessed on 6 September 2021).
````

## PDF page 18

````text
Appl. Sci. 2021, 11, 8288 18 of 18
48. Inﬁneon Technologies AG. OPTIGA ™ TPM Application Note. Integration of an OPTIGA ™ TPM SLx 9670 TPM2.0 with SPI
Interface in a Raspberry Pi® 4 Linux Environment. [Online]. 2019. Available online: https://www.inﬁneon.com/dgdl/Inﬁneon-
OPTIGA_SLx_9670_TPM_2.0_Pi_4-ApplicationNotesv07_19-EN.pdf?ﬁleId=5546d4626c1f3dc3016c3d19f43972eb (accessed on 6
September 2021).
49. Fuchs, A. Cryptsetup TPM Incubator. [online]. 2019. Available online: https://github.com/AndreasFuchsSIT/cryptsetup-tpm-
incubator/tree/luks2tpm (accessed on 6 September 2021).
50. Sailer, R.; Zhang, X.; Jaeger, T.; van Doorn, L. Design and Implementation of a TCG-based Integrity Measurement Architecture.
In Proceedings of the 13th USENIX Security Symposium (USENIX Security 04), San Diego, CA, USA, 9–13 August 2004.
51. Kasatkin, D.; Zohar, M. Integrity Measurement Architecture. [Online]. 2017. Available online: https://sourceforge.net/p/linux-
ima/wiki/Home/ (accessed on 6 September 2021).
52. Rescorla, E. The Transport Layer Security (TLS) Protocol Version 1.3, RFC 8446. [Online]. 2018. Available online: https:
//www.rfc-editor.org/info/rfc8446 (accessed on 6 September 2021).
53. Raspberry Pi® Trading Ltd. Raspberry Pi ® 4 Computer Model B, Product Brief. [Online]. 2021. Available online: https:
//datasheets.raspberrypi.org/rpi4/raspberry-pi-4-product-brief.pdf (accessed on 6 September 2021).
54. Sa’d, J. MosaicHAT: An Open Source Raspberry Pi HAT Based on Septentrio’s Mosaic-X5. [Online]. 2020. Available online:
https://github.com/septentrio-gnss/mosaicHAT (accessed on 6 September 2021).
55. Septentrio NV. Mosaic-X5 ®: Compact, Multi-Constellation GNSS Receiver Module. [Online]. 2021. Available online:
https://www.septentrio.com/en/products/gnss-receivers/rover-base-receivers/receivers-module/mosaic (accessed on 6
September 2021).
56. Tallysman®. VSP6037L VeroStar ™ Full GNSS Precision Antenna Plus L-Band. [Online]. 2021. Available online: https:
//www.tallysman.com/product/vsp6037l-verostar-full-gnss-antenna-l-band/ (accessed on 6 September 2021).
57. Uputronics™ . Raspberry Pi GPS/RTC Expansion Board Datasheet, Revision 2.3. [Online]. 2021. Available online:
https://store.uputronics.com/ﬁles/Uputronics%20Raspberry%20Pi%20GPS%20RTC%20Board%20Datasheet.pdf (accessed on 6
September 2021).
58. Adafruit Industries. Ultimate GPS HAT for Raspberry Pi. [Online]. 2018. Available online: https://cdn-learn.adafruit.com/
downloads/pdf/adafruit-ultimate-gps-hat-for-raspberry-pi.pdf?timestamp=1627027424 (accessed on 6 September 2021).
59. The NTP (R&D) Project. ntpq—Standard NTP Query Program. [Online]. 2018. Available online: http://doc.ntp.org/archives/4.
2.8-series/ntpq/ (accessed on 6 September 2021).
60. The GPSD Project. gpsmon(1) Manual Page. [Online]. 2021. Available online: https://gpsd.io/gpsmon.html (accessed on 6
September 2021).
````
