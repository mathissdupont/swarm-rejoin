Original authors: Hagen, Martin Slind and Lundqvist, Emil and Phu, Alex and Wang, Yenan and Strandberg, Kim and Schiller, Elad Michael. Source: https://doi.org/10.1016/j.cose.2025.104751. Accessed 2026-11-29. License: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/); rights evidence: https://doi.org/10.1016/j.cose.2025.104751. Automatic format conversion only; preserve original copyright and third-party notices.

# Towards a formal verification of secure vehicle software updates

Automatic full-document text transcription. All source pages are represented below. Page text is preformatted to retain extracted line breaks; equations, columns, tables, and figures must be checked against the unchanged original PDF. This is not a paper review.

## PDF page 1

````text
Contents lists available at ScienceDirect
Computers & Security
journal homepage: www.elsevier.com/locate/cose
Full Length Article
Towards a formal veriﬁcation of secure vehicle software updates 
Martin Slind Hagen a, Emil Lundqvist
 a, Alex Phu a, Yenan Wang
 a, Kim Strandberg
 a,b,∗, 
Elad Michael Schiller
 a
a Computer Science and Engineering, Chalmers University of Technology, Gothenburg, 41296, Sweden
b Department of Research and Development, Volvo Car Corporation, Gothenburg, 40531, Sweden
a r t i c l e  i n f o
Keywords:
Provable security
Vehicular systems
Secure software updates
 a b s t r a c t
With the rise of software-deﬁned vehicles (SDVs), where software governs most vehicle functions alongside 
enhanced connectivity, the need for secure software updates has become increasingly critical. Software vul-
nerabilities can severely impact safety, the economy, and society. In response to this challenge, Strandberg et 
al. [escar Europe, 2021] introduced the Uniﬁed Software Update Framework (UniSUF), designed to provide a 
secure update framework that integrates seamlessly with existing vehicular infrastructures. Although UniSUF 
has previously been evaluated regarding cybersecurity, these assessments have not employed formal veriﬁcation 
methods. To bridge this gap, we perform a formal security analysis of UniSUF. We model UniSUF’s architec-
ture and assumptions to reﬂect real-world automotive systems and develop a ProVerif-based framework that 
formally veriﬁes UniSUF’s compliance with essential security requirements — conﬁdentiality, integrity, authen-
ticity, freshness, order, and liveness —demonstrating their satisﬁability through symbolic execution. Our results 
demonstrate that UniSUF adheres to the speciﬁed security guarantees, ensuring the correctness and reliability of 
its security framework.
1.  Introduction
Connected cars are quickly becoming the norm, with 96 % of 
manufactured cars in 2030 expected to have connectivity features
(Council, 2020). These connected cars feature a multitude of electronic 
control units (ECUs), with more than 100 ECUs per vehicle (Narisawa 
et al., 2022). Maintaining and regularly updating these ECUs is criti-
cal to prevent security vulnerabilities. The massive scale of the auto-
motive industry, with over 70 million cars sold worldwide annually 
(Scotiabank, 2024), makes it a prime target for malicious actors. If 
an attacker compromises the software update process, the result can 
be malware installation, sensitive data leakage, and even vehicle hi-
jacking, leading to devastating ﬁnancial, social, and potentially fatal
consequences.
Despite the importance of secure updates, ensuring the conﬁdential-
ity, integrity, and correct execution of the software update process for 
connected vehicles remains a highly challenging task. In particular, at-
tackers could exploit weaknesses in the update process to install ma-
licious software, eavesdrop on sensitive information, or revert vehicle 
software to an obsolete version containing vulnerabilities. Moreover, 
the sheer number of vehicles and ECUs in each car presents a scalability 
challenge, complicating the implementation of robust security measures 
across the entire ﬂeet.
∗ Corresponding author.
 E-mail addresses: slindm@student.chalmers.se (M.S. Hagen), emilundq@student.chalmers.se (E. Lundqvist), alexp@student.chalmers.se (A. Phu), 
yenan@chalmers.se (Y. Wang), kim.strandberg@volvocars.com (K. Strandberg), elad.schiller@chalmers.se (E.M. Schiller).
1.1.  Existing solutions and their shortcomings
Frameworks have been proposed to address these challenges, in-
cluding the Uniﬁed Software Update Framework (UniSUF) (Strandberg 
et al., 2021a). UniSUF proposes a reference architecture intended to 
serve as input to standards for secure software updates. UniSUF’s spec-
iﬁcations were driven by the following development goals (Strandberg 
et al., 2023).
Conﬁdentiality: To hinder eavesdropping.
G1: Ensure software conﬁdentiality during the software update process.
G2: UniSUF session keys can only be viewed in decrypted format by 
authorized software components.
Integrity and Authenticity: To hinder spooﬁng and tampering.
G3: The software is authentic against a certiﬁcate and remains un-
changed during the update process.
G4: Only authentic resources are processed.
Freshness: To hinder replay attacks.
G5: An adversary should be unable to revert a vehicle’s software to a 
previously installed version.
G6: The system creates unique software distribution ﬁles per software 
update. Each such ﬁle can only be used for a designated vehicle.
https://doi.org/10.1016/j.cose.2025.104751
Received 21 October 2024; Received in revised form 30 September 2025; Accepted 3 November 2025
Computers & Security 161 (2026) 104751 
Available online 11 November 2025 
0167-4048/© 2025 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY license ( http://creativecommons.org/licenses/by/4.0/ ).
````

## PDF page 2

````text
M.S. Hagen et al.
Fig. 1. High-level overview of the UniSUF architecture showing the main entities and update ﬂow. Section 5 details the architecture components, see Figs. 15–31. 
(For interpretation of the references to colour in this ﬁgure legend, the reader is referred to the web version of this article.)
Order: To hinder vulnerabilities that take advantage of running the 
process in an unintended order.
G7: The software update process should follow the correct order.
Liveness: Hinder DoS attacks.
G8: The software update process should eventually terminate, regard-
less of success or error.
Fig. 1 provides a high-level overview of the UniSUF architecture, 
illustrating the main entities involved in the update process: the Pro-
ducer, the Consumer, Software Suppliers, the Software Repository, and 
Electronic Control Units (ECUs). Software update packages, referred to 
as VUUPs, are generated by the Producer based on the latest software 
versions provided by the Software Suppliers, which have also passed in-
ternal testing. The Producer delivers the VUUPs to the Consumer and up-
loads the software to the Software Repository. Upon receiving a VUUP, 
the Consumer processes it and installs the updates on the respective 
ECUs according to the instructions speciﬁed in the VUUP. Section 4 
presents detailed architectures and protocol steps.
UniSUF’s prior evaluations focus primarily on practical deployments 
and lack formal veriﬁcation of its security guarantees. This leaves the 
potential for subtle vulnerabilities that attackers could exploit, notably 
by exposing cryptographic keys or violating the sequence of operations 
during the update process.
Several scientiﬁc challenges are associated with the formal veriﬁ-
cation of systems like UniSUF. These include [1: Conﬁdentiality] en-
suring that the software update process maintains the conﬁdentiality 
of secret information throughout execution; [2: Integrity and Authen-
ticity] verifying that no unauthorized modiﬁcations occur during the 
update process; and [3: Order and Liveness] guaranteeing that the 
update process follows the correct sequence of actions and terminates 
appropriately. These challenges are compounded by the complexity of 
modeling such systems in formal veriﬁcation tools such as ProVerif 
(Blanchet, 2016; Blanchet et al., 2018), which requires a precise rep-
resentation of the security assumptions and the adversary model.
The challenges associated with the formal security of UniSUF raise 
the following research questions.
RQ1: UniSUF has certain secrets, essential for its operation, for exam-
ple, cryptographic keys and disseminated software. The question 
is whether UniSUF’s operation might expose any of its secrets.
RQ2: How can we guarantee that the software that UniSUF disseminates 
is obtained from an authentic source and not manipulated?
RQ3: How can we guarantee that in UniSUF, it is impossible to perform 
a software update with obsolete software versions?
RQ4: Appropriate software updates require a speciﬁed order of actions. 
How can we guarantee that UniSUF’s update operation proceeds 
orderly?
RQ5: How do we know that the software update process always ends?
1.2.  Our contribution
We address the above challenges and research questions by conduct-
ing a formal security analysis using symbolic execution in ProVerif. Our 
key contributions to advancing the state of the art are as follows:
• We model UniSUF’s architecture (Section 4) and assumptions
(Section 3) to reﬂect real-world automotive systems. This model is 
represented in ProVerif (Section 5) to show the formal satisﬁability 
of essential security properties, including conﬁdentiality, integrity, 
authenticity, freshness, order, and liveness.
• We introduce novel techniques (Section 6) to simulate UniSUF in 
a symbolic execution environment within ProVerif, allowing us to 
formally analyze critical aspects, such as software authenticity and 
the correct sequence of operations.
• Through formal proofs and experimental results, we ensure that 
UniSUF’s update process terminates and follows the correct proce-
dural order.
The primary outcomes of our results are as follows.
• A rigorous formulation of UniSUF’s security requirements, empha-
sizing conﬁdentiality, integrity, authenticity, freshness, order, and 
liveness in the software update process.
• An open-source ProVerif-based framework to formally verify 
UniSUF’s compliance with these security guarantees.
• Through ProVerif’s symbolic execution environment, we demon-
strate that UniSUF can satisfy the proposed security requirements 
under realistic adversary models while considering a system archi-
tecture that represents real-world deployment.
Computers & Security 161 (2026) 104751 
2
````

## PDF page 3

````text
M.S. Hagen et al.
Our results show that UniSUF’s architecture eﬀectively prevents 
attacks, such as secret exposure and replay attacks while ensuring 
that software updates proceed in the correct sequence and termi-
nate as expected. This demonstrates that UniSUF’s architecture, as-
sumptions, and security requirements can be formally satisﬁed, pro-
viding strong assurances for its security in real-world deployments
(Section 7).
An important clariﬁcation concerns the notion of computational cost 
and scalability. The eﬀort reported in this paper concerns the formal 
speciﬁcation and veriﬁcation of requirements, rather than the execution 
of update protocols in deployed vehicles. Consequently, any computa-
tional overhead arises exclusively at design time, when symbolic veriﬁ-
cation tools such as ProVerif analyze the model and proof obligations. 
These costs depend on model size and tool runtime, but are incurred 
only once during the veriﬁcation process. They do not translate into 
runtime overhead for the vehicle platform or its backend infrastructure. 
Moreover, symbolic veriﬁcation techniques, including ProVerif, are con-
ceptually scalable in the sense that they reason over unbounded ses-
sions and adversaries. Our approach, therefore, provides strong security 
assurances without introducing performance or scalability penalties in 
production systems. 
To ensure the reproducibility of our results and to encourage further 
development, prospective implementation details to the source code can 
be found in our complementary technical report (Hagen et al., 2025).
2.  Related work
Analyzing the security of a complex system requires consideration 
of potential threats. Strandberg et al. (2021b) proposes a security and 
resilience framework, i.e., Resilient Shield, utilizing a security enhance-
ment methodology (Strandberg et al., 2018) along with mitigation 
mechanisms from Rosenstatter et al. (2020) in light of an analysis of 
attacks targeting vehicles. Based on the identiﬁed attacks, the authors 
establish security goals and specify the directives required to achieve 
them. Strandberg et al. (2023) details speciﬁcations for meeting secu-
rity goals with an emphasis on vehicle software updates. The authors 
provide a detailed threat analysis of UniSUF for diﬀerent threat scenar-
ios, aligned with security goals (Strandberg et al., 2021b), and detailed 
requirements for the UniSUF architecture (Strandberg et al., 2021a).
2.1.  Formal veriﬁcation tools
There are formal veriﬁcation tools that can either assist or automate 
proofs. For instance, we can express systems and their properties as log-
ical formulas and use theorem provers such as Coq (Chlipala, 2013) 
and Isabelle (Wenzel et al., 2008) to either interactively or automat-
ically prove the speciﬁed properties. However, formulating the entire 
implementation of complex systems is tedious and error-prone. Instead, 
it can be more intuitive to verify a system based on a formal model us-
ing model checkers such as Spin (Holzmann, 1997), Uppaal (Behrmann 
et al., 2006), and TLA+ (Lamport, 2002). Model checkers take a for-
mula and a model and then verify whether the formula holds within 
the model. The appropriate model checker can simplify the process of 
deriving a system model. For example, Uppaal is a model-checking en-
vironment that provides both a graphical interface and a modeling lan-
guage to model real-time systems (Behrmann et al., 2006), which makes 
it well suited for time-critical systems.
For our purposes, we also need to model the adversary, to be ex-
plicitly deﬁned in general model checkers. In contrast, cryptographic 
protocol veriﬁers, such as ProVerif (Blanchet et al., 2018), CryptoVerif 
(Blanchet, 2007), and Tamarin Prover (Meier et al., 2013), are designed 
to focus on security and implicitly incorporate the adversary model. 
For instance, these cryptographic protocol veriﬁers verify their mod-
els under the assumption of the Dolev-Yao adversary model (Dolev and 
Yao, 1983). Therefore, cryptographic protocol veriﬁers are more appro-
priate for security properties as they eliminate the need to model an
adversary.
Wang (2024) provides protocols to attest that the manufacturer has 
approved vehicle hardware. These protocols enable the replacement of 
old components with new ones and the attestation of all vehicle compo-
nents during start-up. Wang (2024) used formal methods to prove the 
correctness of his protocols. He deﬁned the system model, assumptions, 
and requirements and used ProVerif (Blanchet et al., 2018) to formally 
verify that his protocols fulﬁll the speciﬁed requirements given the sys-
tem model and assumptions. The work by Wang has been an inspiration 
for our own research in this area.
Basin et al. (2018) used Tamarin Prover to ﬁnd weaknesses in the 
Authentication and Key Agreement protocol used by 5G. Tamarin Prover 
has also been used to analyze WiFi Protected Access 2 (Cremers et al., 
2020) and Transport Layer Security 1.3 (TLS 1.3) (Cremers et al., 2017). 
In Bhargavan et al. (2022), an analysis of TLS 1.3 was performed with 
ProVerif (Blanchet et al., 2018), where they also looked at a privacy 
extension for TLS 1.3 called Encrypted Client Hello.
2.2.  Formal veriﬁcation of automotive and IoT software update protocols
Several formal methods have been applied to analyze the security of 
software update mechanisms in automotive and IoT systems. A signif-
icant body of work has focused on Uptane, which is a widely adopted 
framework for secure automotive software updates, considered by many 
in the industry as a de facto standard. For example, Kirk et al. (2023) de-
velop a Communicating Sequential Processes (CSP) model of the Uptane 
protocol together with an attacker inspired by the Dolev and Yao (1983), 
and use the Failures–Divergences Reﬁnement (FDR4) checker to derive 
exhaustive traces representing potential security violations. These sym-
bolic traces are then translated into executable test cases and run against 
a reference Uptane implementation on a hardware testbed. Their anal-
ysis validated Uptane’s defenses against the modeled threats, but also 
demonstrated that certain attacks, such as freeze or spoof, become feasi-
ble when speciﬁc defenses (e.g., expiration checks) are omitted in prac-
tice. Kirk et al. illustrate how CSP-based reﬁnement and test genera-
tion can reveal both speciﬁcation-level exposures and implementation-
dependent weaknesses.
In a complementary study, Lorch et al. (2024) present a comprehen-
sive automated veriﬁcation of Uptane by combining the Kind 2 inﬁnite-
state model checker with the Tamarin cryptographic protocol veriﬁer 
in an eager combination. Unlike prior Uptane analyses that faced state-
space explosion or termination issues, their workﬂow achieves termi-
nation in most instances while covering ﬁne-grained message struc-
tures. This analysis rediscovered all ﬁve previously known vulnerabili-
ties and identiﬁed six new ones, all of which were acknowledged by the 
Uptane standards body. Their work illustrates how combining model 
checking with cryptographic reasoning can provide both scalability and 
coverage under diverse adversary capabilities, including multiple key-
compromise scenarios.
Another formal analysis of Uptane is provided by Boureanu (2023), 
who used the Tamarin prover to model version 2.0 of the protocol. Build-
ing on the threat model in the Uptane 2.0 standard, this work introduced 
a hierarchical set of attacker tiers, including compromise of primary or 
secondary ECUs and of individual repositories. The authors validated 
a set of security and privacy requirements that go beyond those speci-
ﬁed in the standard, including properties such as agreement and tem-
poral correctness. They identiﬁed several ﬂaws that were responsibly 
disclosed to the Uptane Alliance. While the veriﬁcation required sub-
stantial computational resources, the study demonstrated that symbolic 
analysis of Uptane 2.0 at scale is feasible and can directly inform im-
provements to the evolving standard.
Earlier, Mahmood et al. (2020) introduced the ﬁrst model-based 
security testing approach for automotive over-the-air (OTA) updates, 
targeting the Uptane reference implementation. Their framework com-
bined attack trees for threat modeling with an automated tool that 
Computers & Security 161 (2026) 104751 
3
````

## PDF page 4

````text
M.S. Hagen et al.
generates and executes corresponding test cases. In a proof-of-concept 
demonstration, they showed a simulated attack compromising Uptane 
repositories with malicious ﬁrmware. While this approach provides sys-
tematic coverage of known threats, its reliance on attack trees limits its 
ability to capture zero-day or composite attacks, motivating later ex-
haustive analyses based on formal models.
Not all formal veriﬁcation studies target Uptane; some address 
other software update protocols or diﬀerent aspects of the OTA soft-
ware update process. Ponsard and Darquennes (2021), for instance, ap-
ply the Tamarin prover to an IoT-oriented ﬁrmware update scheme 
called UpKit (Langiu et al., 2019). Their work focuses on proving se-
lected properties, most notably ﬁrmware integrity and the freshness 
of update requests, under a Dolev-Yao adversary. By modeling the 
cryptographic operations and message ﬂows in Tamarin’s rewrite-rule 
framework, they verify that UpKit meets its targeted requirements, 
though the analysis does not cover the full range of software update
properties.
Other researchers have looked at implementation-level assurance. 
Mukherjee et al. (2021) propose an Uptane-based OTA update solu-
tion deployed entirely inside a Trusted Execution Environment (TEE) 
on commercial oﬀ-the-shelf embedded hardware (ARM TrustZone). Us-
ing SAW, the Software Analysis Workbench, they verify code-level se-
curity properties of the Uptane client within OP-TEE and demonstrate 
the approach on a Raspberry Pi 3B. Their threat model assumes that 
the normal-world OS and network may be compromised, while the TEE 
and server remain trusted. This work highlights how hardware-enforced 
isolation can be combined with formal software analysis to strengthen 
OTA software update implementations.
An earlier foundational eﬀort by Pedroza et al. (2011) introduced a 
holistic formal methodology for secure OTA updates in vehicles. Their 
approach extended the AVATAR SysML-based framework to incorpo-
rate both security and safety requirements, and integrated formal ver-
iﬁcation into a model-based development ﬂow. Speciﬁcally, AVATAR 
models of OTA update protocols were translated to ProVerif for sym-
bolic analysis under a Dolev-Yao adversary, while safety aspects were 
veriﬁed using UPPAAL. This allowed properties such as secure authen-
tication, conﬁdentiality, and data integrity of updates to be formally 
checked already at the design stage. The emphasis was on combining 
early requirements engineering with formal security and safety veriﬁca-
tion, thereby demonstrating as early as 2011 the feasibility of security-
by-design for vehicular update systems.
Our work on UniSUF diverges from these studies in both goal and 
approach. Rather than assessing an existing protocol for hidden ﬂaws, 
we focus on formally specifying a new multi-ECU update framework and 
verifying that it satisﬁes a comprehensive set of security requirements by 
design. We encode UniSUF’s update procedures in ProVerif and prove, 
under a standard Dolev–Yao adversary model, that critical properties 
such as authenticity of the update source, integrity of ﬁrmware pay-
loads, conﬁdentiality of sensitive data, and freshness of update com-
mands hold. Ordering is ensured through replay-protection and mono-
tonicity checks, while liveness is argued at the design level rather 
than mechanically proved. Our veriﬁcation approach is requirement-
driven: each high-level requirement is formalized as a ProVerif query, 
and the framework is decomposed into interrelated sub-protocols to 
mirror the modular structure of the UniSUF framework. This decom-
position facilitates scalability and clarity. In positioning, UniSUF ex-
tends the requirements-oriented perspective already seen in early frame-
works such as AVATAR, while diﬀering from vulnerability-focused 
analyses of Uptane and its implementations (e.g., attack-tree testing, 
CSP/FDR model-based testing, or hybrid model checking with crypto-
graphic reasoning). Taken together with Boureanu’s symbolic proof of 
Uptane 2.0 and Mahmood’s attack-tree-based framework, these eﬀorts 
trace the evolution of formal veriﬁcation for software update protocols, 
from semi-formal test generation, through symbolic and hybrid anal-
yses, to requirements-driven veriﬁcation by design for new multi-ECU
frameworks.
3.  Preliminaries
We provide our deﬁnitions, assumptions, and requirements.
3.1.  System settings
The system consists of computing entities that interact through com-
munication channels. We assume the system is synchronous and that all 
entities can access universal time. Every entity has a state, including its 
variables and all messages in its incoming communication channels. The 
entities update their states by taking atomic steps. Each step performs 
an internal computation that takes one time unit. These steps can also 
receive or send messages. An unbounded sequence of atomic steps, 𝑋, 
denotes an execution. For a given entity 𝐸, an execution of 𝐸 is a sub-
sequence of 𝑋 from which all steps not taken by 𝐸 are omitted. Each 
of our studied problems is solved by a distributed algorithm. The sys-
tem entities collectively execute an algorithm by individually running 
a sequence of tasks. Each problem is divided into the sub-problems we 
analyse in Section 5. The last task in each sequence is the halt task.
3.2.  Threat model
Based on the Dolev-Yao model (Dolev and Yao, 1983), the adversary 
has complete control over the communication between entities. In addi-
tion, message interception, injection, and modiﬁcation are also possible. 
The adversary may also delay the delivery of the message by a bounded 
time 𝜂; therefore, communication channels are assumed to be reliable 
but without guarantees of FIFO ordering. This is derived from Wang 
(2024).
3.3.  Cryptographic primitives, notations, and assumptions
We assume access to the standard cryptographic primitives in
Table 1. We emphasize the requirement for an authenticated symmetric 
encryption scheme, such as AES-GCM, which ensures that the encrypted 
data remain conﬁdential and are authenticated to verify the sender (Mc-
Grew and Igoe, 2015, Sec. 1). This is necessary because some secrets 
must be authenticated, such as inputs to the Trusted Execution Envi-
ronment (Strandberg et al., 2023, Tab. 1). To simplify our model, we 
deﬁne a certiﬁcate as valid if it is signed by the root certiﬁcate. For 
simplicity, we omit the explicit notation of these signatures in our cryp-
tographic descriptions, assuming that all valid certiﬁcates are implicitly 
signed. UniSUF operates under the assumption of a trusted root certiﬁ-
cate (Strandberg et al., 2021a, 2023). Consequently, we assume that this 
root certiﬁcate is securely pre-installed in the vehicle.
UniSUF assumes secure and reliable communication between enti-
ties. This can be achieved, for example, by using SSH (Lonvick and 
Ylonen, 2006) or mutual TLS (Rescorla, 2018; Campbell et al., 2020). 
Therefore, adversaries cannot eavesdrop, tamper, or replay messages, 
with the exception of one link (see Section 5.3.5) for which UniSUF uses 
reliable non-FIFO communication without security guarantees. UniSUF 
uses cryptographic materials (see Section 4.1), such as symmetric keys 
and cryptographic signatures.
3.4.  Update rounds
Where applicable, cryptographic materials are assigned to individ-
ual vehicle identiﬁcation numbers (VIN), 𝑣𝑖𝑑 , and must be distributed 
within a speciﬁed deadline, 𝑡𝑒 (expiration time) (Strandberg et al., 2023; 
Strandberg, 2024). The mapping is secured by appending the 𝑣𝑖𝑑 and 𝑡𝑒
to the cryptographic material and signing the resulting data. We use the 
pair (𝑣𝑖𝑑 , 𝑡𝑒) to refer to the software update rounds in UniSUF. We choose 
the term rounds, rather than sessions, to avoid confusion with the term 
sessions used, e.g., for SSH (Gasser et al., 2014, Sec. 2). When no 𝑣𝑖𝑑 can 
be speciﬁed, we omit the VIN from our update round notation and use 
only 𝑡𝑒.
Computers & Security 161 (2026) 104751 
4
````

## PDF page 5

````text
M.S. Hagen et al.
Table 1 
Notations used in the communication schemes. Inspired by Wang (2024, Table 1).
Notation Description
𝑂𝑏𝑗𝐾𝑒𝑦 Symmetric key of type 𝑂𝑏𝑗.
𝐸𝐶𝑒𝑟𝑡 Entity 𝐸’s certiﬁcate is an asymmetric key pair. The key pair’s public key is signed by the 
root certiﬁcate and only 𝐸 knows the private key. The private key is omitted when 𝐸𝐶𝑒𝑟𝑡 is 
included in a data structure or message.
𝐸𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦 The private key belonging to 𝐸𝐶𝑒𝑟𝑡 .
𝐸𝑃 𝑢𝑏𝑙𝑖𝑐𝐾𝑒𝑦 The public key belonging to 𝐸𝐶𝑒𝑟𝑡 .
𝐴𝑠𝑦𝑚𝐸𝑛𝑐 (𝑀𝑒𝑠𝑠𝑎𝑔𝑒, 𝐸 𝑃 𝑢𝑏𝑙𝑖𝑐𝐾𝑒𝑦 ) Asymmetrically encrypts the given 𝑀𝑒𝑠𝑠𝑎𝑔𝑒 with 𝐸𝑃 𝑢𝑏𝑙𝑖𝑐𝐾𝑒𝑦 , thereby creating 𝐶𝑖𝑝ℎ𝑒𝑟𝑇 𝑒𝑥𝑡.
𝐴𝑠𝑦𝑚𝐷𝑒𝑐(𝐶𝑖𝑝ℎ𝑒𝑟𝑇 𝑒𝑥𝑡, 𝐸 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦) Asymmetrically decrypts the given 𝐶𝑖𝑝ℎ𝑒𝑟𝑇 𝑒𝑥𝑡 with the private key 𝐸𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, thereby 
recovering 𝑀𝑒𝑠𝑠𝑎𝑔𝑒 .
𝑆𝑦𝑚𝐸𝑛𝑐 (𝑀𝑒𝑠𝑠𝑎𝑔𝑒, 𝑂𝑏𝑗 𝐾𝑒𝑦 ) Symmetrically encrypts the given 𝑀𝑒𝑠𝑠𝑎𝑔𝑒 with the symmetric key 𝐾𝑒𝑦, thereby creating 
𝐶𝑖𝑝ℎ𝑒𝑟𝑇 𝑒𝑥𝑡.
𝑆𝑦𝑚𝐷𝑒𝑐 (𝐶𝑖𝑝ℎ𝑒𝑟𝑇 𝑒𝑥𝑡, 𝑂𝑏𝑗 𝐾𝑒𝑦 ) Symmetrically decrypts the given 𝐶𝑖𝑝ℎ𝑒𝑟𝑇 𝑒𝑥𝑡 with the symmetric key 𝑂𝑏𝑗𝐾𝑒𝑦 , thereby 
recovering 𝑀𝑒𝑠𝑠𝑎𝑔𝑒 .
𝐴𝑢𝑡ℎ𝑆𝑦𝑚𝐸𝑛𝑐 (𝑀𝑒𝑠𝑠𝑎𝑔𝑒, 𝑂𝑏𝑗 𝐾𝑒𝑦 ) Encrypts the 𝑀𝑒𝑠𝑠𝑎𝑔𝑒 , similar to 𝑆𝑦𝑚𝐸𝑛𝑐 (𝑀𝑒𝑠𝑠𝑎𝑔𝑒, 𝑂𝑏𝑗 𝐾𝑒𝑦 ), but will also include an 
authentication tag that hinders 𝑀𝑒𝑠𝑠𝑎𝑔𝑒 from being changed, and validates if the 𝑂𝑏𝑗𝐾𝑒𝑦 is 
used to encrypt 𝑀𝑒𝑠𝑠𝑎𝑔𝑒 .
𝐴𝑢𝑡ℎ𝑆𝑦𝑚𝐷𝑒𝑐 (𝐶𝑖𝑝ℎ𝑒𝑟𝑇 𝑒𝑥𝑡, 𝑂𝑏𝑗 𝐾𝑒𝑦 ) Decrypts the 𝐶𝑖𝑝ℎ𝑒𝑟𝑇 𝑒𝑥𝑡, similar to 𝑆𝑦𝑚𝐷𝑒𝑐 (𝐶𝑖𝑝ℎ𝑒𝑟𝑇 𝑒𝑥𝑡, 𝑂𝑏𝑗𝐾𝑒𝑦 ), but any change to the 
encrypted message or any message encrypted by 𝑂𝑏𝑗 ′
𝐾𝑒𝑦 ≠ 𝑂𝑏𝑗𝐾𝑒𝑦 will be detected.
𝐻𝑎𝑠ℎ(𝑀𝑒𝑠𝑠𝑎𝑔𝑒 ) Creates a hash 𝐻 of 𝑀𝑒𝑠𝑠𝑎𝑔𝑒 , such that 𝑀𝑒𝑠𝑠𝑎𝑔𝑒 cannot be retrieved from 𝐻.
𝑆𝑖𝑔𝑛 (𝐻, 𝐸 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦) Creates a signature 𝑆 of the hash 𝐻 by encrypting 𝐻 with 𝐸𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, such that decrypting 𝑆
with 𝐸𝑃 𝑢𝑏𝑙𝑖𝑐𝐾𝑒𝑦 returns 𝐻, i.e., 𝐴𝑠𝑦𝑚𝐷𝑒𝑐(𝑆, 𝐸𝑃 𝑢𝑏𝑙𝑖𝑐𝐾𝑒𝑦 ) = 𝐻.
[𝑀𝑒𝑠𝑠𝑎𝑔𝑒 ]𝐸 Represents data that is signed by 𝐸𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦. It is shorthand for 
𝑀𝑒𝑠𝑠𝑎𝑔𝑒 || 𝑆𝑖𝑔𝑛 (𝐻𝑎𝑠ℎ(𝑀𝑒𝑠𝑠𝑎𝑔𝑒 ), 𝐸 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦).
𝐶𝑟𝑒𝑎𝑡𝑒 𝑂𝑏𝑗 (𝑎𝑟𝑔𝑠) A function that creates an object of type Obj. Optional arguments 𝑎𝑟𝑔𝑠 can also be included. 
The creation details may vary with diﬀerent values of 𝑂𝑏𝑗 and 𝑎𝑟𝑔𝑠.
𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑂𝑏𝑗) Creates a ﬂag for requesting an item or functionality of type 𝑂𝑏𝑗. Such ﬂags are used in 
messages to model the various requests sent between entities in UniSUF (see Section 5).
𝑆𝑢𝑐𝑐𝑒𝑠𝑠 (𝑂𝑏𝑗) Creates a ﬂag stating that item of type 𝑂𝑏𝑗 was successfully initiated. Such ﬂags are used in 
messages to model success statuses sent between entities in UniSUF (see Section 5).
𝑖1 || … || 𝑖𝑛 Represents concatenation of multiple items, more speciﬁcally from 𝑖1 to 𝑖𝑛. When the three 
dots operator (…) notation is used at the end of the concatenation, e.g. 𝑖 || …, it indicates 
that additional but unspeciﬁed items are being concatenated after 𝑖. Note that an item can be 
any data.
(𝑖1, … , 𝑖 𝑖, … ) = 𝐼 Items 𝑖1 and up to 𝑖𝑖 are extracted from the set of items 𝐼. The optional dots at the end 
signify that more items left in 𝐼 are ignored.
For a given problem and its algorithm, an execution of an algorithm 
is denoted as an update round execution. We assume that message trans-
missions include an update round identiﬁer. Therefore, entities can learn 
about new update rounds and associate each execution of their task se-
quences with an update round. We denote this execution as an entity’s 
execution of an update round, which is a subsequence of the update 
round execution. We also assume that all entities have a persistent log 
of all received messages. Each message is identiﬁed by the tuple (𝑟, 𝑑), 
where 𝑟 is the update round identiﬁer and 𝑑 is the cryptographic mate-
rial in the message. All entities drop any message that is already in the 
persistent log.
3.5.  Problem deﬁnition
We present our requirements for UniSUF, using the goals derived in 
Section 1.1.
System-level Requirements 3.5.1 to 3.5.6 specify UniSUF at the sys-
tem level. The System-level Requirements 3.5.1 to 3.5.3 and 3.5.5 de-
pend on requirements speciﬁed for each UniSUF sub-problem. These 
requirements are presented in Section 5. Namely, one derives the spec-
iﬁcations of UniSUF sub-problems by specifying the sub-problems’ set 
of secrets (𝑆), the set of cryptographic materials (), the set of procedures
({𝓁1, 𝓁2, … }) that handles cryptographic materials, and the ordering 
constraints on the procedure invocations, which we call the handling 
partial order ((𝓁)).
System-level Requirement 3.5.1  (Conﬁdential Secrets). Let 𝑋 be an 
update round execution and 𝑆 be the set of secrets in 𝑋, which we specify 
per sub-problem (see Section 5). There is no 𝑠𝑖 ∈ 𝑆 such that an adversary 
𝐴 can obtain 𝑠𝑖 during 𝑋.
System-level Requirements 3.5.2 to 3.5.4 consider a set of crypto-
graphic materials , which we specify for each sub-problem in Section 5. 
Each element in  is a pair; the ﬁrst element is the cryptographic ma-
terial itself, and the second element is the material’s designated origin 
entity. As certiﬁcates are pre-existing cryptographic materials, we state 
that the origin entity of each certiﬁcate is the root CA.
System-level Requirement 3.5.2 requires that the adversary must not 
manipulate the cryptographic materials in .
System-level Requirement 3.5.2  (Integrity of Cryptographic Materi-
als). UniSUF only uses cryptographic materials created by their designated 
origin entity, which we specify in Section 5, and is not modiﬁed by any other 
entity.
System-level Requirement 3.5.3 considers procedures that handle 
cryptographic materials, such as material production, sending, receiv-
ing, validation, and software installation. To safeguard the vehicle dur-
ing the most critical part of the update process, the vehicle enters oﬄine 
mode (Strandberg et al., 2021a, 2023; Strandberg, 2024). Additionally, 
the ECUs are normally locked for security reasons, but must be unlocked 
to install new software. Therefore, we also classify ECU unlocking and 
vehicle oﬄine mode activation as handling events.
Let 𝑋 be an execution of update round 𝑟, 𝑑 (documents) a subset of 
cryptographic materials, and 𝓁 a name of a procedure that handles 𝑑 in 
event 𝑒(𝑟, 𝑑, 𝓁) ∈ 𝑋. In Section 5, we list these procedures per task. We 
state that 𝑒(𝑟, 𝑑, 𝓁) is a handling event in 𝑋. Note that 𝑑 ⊆ .
System-level Requirement 3.5.3 speciﬁes that cryptographic materi-
als coupled with their handling procedures and associated with a speciﬁc 
update round are processed only during that update round; i.e., replays 
of round unique cryptographic materials between update rounds are not 
allowed.
System-level Requirement 3.5.3  (Inter-Round Uniqueness). Let 
𝑒(𝑟, 𝑑, 𝓁) and 𝑒(𝑟′, 𝑑′, 𝓁′) be handling events during update round executions 
𝑋 and 𝑋′, respectively. Suppose (𝑑, 𝓁) = ( 𝑑′, 𝓁′). It holds that 𝑟 = 𝑟′.
Computers & Security 161 (2026) 104751 
5
````

## PDF page 6

````text
M.S. Hagen et al.
System-level Requirement 3.5.4 speciﬁes that cryptographic mate-
rials coupled to a speciﬁc update round are only processed once per
procedure during that update round. In other words, replays of materi-
als in an update round are not allowed.
System-level Requirement 3.5.4  (Intra-Round Uniqueness). Let 𝑋 be 
an update round execution and 𝑒(𝑟, 𝑑, 𝓁) ∈ 𝑋 be a handling event. No event 
𝑒′(𝑟, 𝑑, 𝓁) exists in 𝑋.
System-level Requirement 3.5.5 speciﬁes that procedures are exe-
cuted in an order that follows UniSUF’s speciﬁcation.
System-level Requirement 3.5.5  (Integrity of Handling Events). Let 
𝑋 be an update round execution. The occurrences of handling events, 
𝑒(𝑟, 𝑑, 𝓁) ∈ 𝑋, must follow a handling partial order (𝓁), which depends 
only on 𝓁, where (𝓁) is speciﬁed per task (see Section 5).
System-level Requirement 3.5.6 prevents non-termination of update 
rounds, given our system assumptions. The termination is considered 
timely if all UniSUF entities take the halt task before the update round 
expires; if not, it is considered late.
System-level Requirement 3.5.6  (Termination). All executions of up-
date rounds must terminate.
Using the goals speciﬁed in Section 1.1, we discuss how the require-
ments satisfy the goals. Firstly, G1 and G2 are covered by Conﬁdential 
Secrets, as we ensure that both the software and the cryptography keys 
are part of the set of secrets 𝑆. Note that G2 is only partially covered be-
cause ProVerif (Blanchet et al., 2018) can only prove that the adversary 
is unable to learn the secrets and not that each secret is only available to 
a certain set of entities. Secondly, G3 and G4 are fulﬁlled by Integrity of 
Cryptographic Materials because the software and other materials pro-
duced by the origin entities are never modiﬁed throughout the update 
process. Thirdly, Inter-Round Uniqueness and Intra-Round Unique-
ness together satisfy G5 because any update round that processes the 
installation of software cannot be replayed to execute previous versions.
G6 is fulﬁlled because any VUUP can only exist in a single update round, 
and such an update round is directly coupled to a vehicle via the VIN (see 
Section 3.1). Fourthly, G7 is fulﬁlled by Integrity of Handling Events, 
and lastly, G8 is achieved by Termination since this requires that all 
executions terminate, legitimate or illegitimately.
4.  UniSUF architecture
In this section, we detail the UniSUF architecture and its functional-
ities.
4.1.  Cryptographic materials
As detailed in Table 2 and previously mentioned in Section 3.3, 
UniSUF uses diﬀerent cryptographic materials. The signing process is 
shown in Fig. 2.
UniSUF uses Vehicle Unique Update Packages (VUUP) to install ve-
hicle updates. A VUUP is an update package produced by UniSUF for a 
speciﬁc vehicle. It contains all the necessary cryptographic keys, certiﬁ-
cates, and instructions for the software update. The internal structure of 
a VUUP ﬁle is shown in Fig. 3. The VUUP does not contain the actual 
software ﬁles; instead, Download Instructions are included to specify 
where software ﬁles can be downloaded. The speciﬁc implementation 
of Download Instructions is unspeciﬁed but can be seen as URLs to the 
software update ﬁles. Note that the Download Instructions is encrypted 
by a unique session key coupled to its update round. This key is retrieved 
from the Download Instruction Key Manifest (DKM).
As shown in Fig. 4, a key manifest consists of a symmetric session key 
that has been asymmetrically encrypted, accompanied by a policy deﬁn-
ing the key’s usage (see DKM, IKM, and MKM). Note that the UniSUF 
term session is equivalent to update rounds (see Section 3.4). In Ta-
ble 2, none of the key manifests are signed, to remain consistent with 
the notation used by Strandberg et al. (2021a). However, when the key 
manifests are transmitted during tasks (see Section 5), all key manifests 
are signed with the certiﬁcates according to Fig. 2.
Additionally, a VUUP includes Installation Instructions encrypted by 
the session key from the Installation Instruction Key Manifest (IKM). 
The Installation Instructions contains the diagnostic instructions for in-
stalling software, the Master Key Manifest (MKM), and the Secure Key 
Array (SKA), as shown in Table 2. To guide task-speciﬁc requirements 
of Conﬁdential Secrets (see System-level Requirement 3.5.1), we deﬁne 
the notations 𝑀𝐾𝑀 𝐾𝑒𝑦 and 𝑆𝐾𝐴 𝐾𝑒𝑦 to refer to all keys in MKM and 
SKA respectively.
Thus, the DKM and IKM session keys are packaged into key mani-
fests (i.e., a master key plus a policy). In contrast, the MKM can contain 
multiple master keys, whereas the DKM and IKM each contain only one.
Strandberg (2024) deﬁnes encased software as software that under-
goes a multi-layered protection process. Initially, the software is signed 
by the software supplier to ensure its integrity and authenticity. Next, 
as part of UniSUF, it is encrypted to ensure conﬁdentiality. Finally, the 
encrypted software is secured with an additional signature, ensuring 
that the encrypted package can be validated to avoid initiating the de-
cryption process in case of validation failure. The word encased should 
not be mixed up with the term encapsulated used by Strandberg et al. 
(2021a) to represent materials contained in the VUUP ﬁle.
UniSUF uses the term category to classify master keys based on pur-
pose, such as decrypting software ﬁles, or unlocking ECUs to enable 
update capabilities.
The Vehicle Signed Order (VSO) is a readout per vehicle that contains 
detailed information about the vehicle, such as the onboard software 
versions. UniSUF uses this information and the latest available software 
versions to construct a software list containing the software ﬁles and 
conﬁgurations for a speciﬁc and vehicle unique software update. Down-
load Instructions and Installation Instructions are then created based on 
the software list.
The software itself is located in external sources and not present in 
the actual VUUP ﬁle. The software ﬁles are signed by the software sup-
pliers and associated with version numbers to prevent installations of 
older software versions (Strandberg, 2024). UniSUF validates the sup-
plier signature, further encrypts the software, and appends another sig-
nature. Finally, the signed encrypted software is uploaded to the soft-
ware repository.
4.2.  System entities
As shown in Fig. 5, UniSUF consists of three entities: Producer, Con-
sumer, and the Software Repository (Strandberg et al., 2023, Sec. 4). 
Additionally, UniSUF interacts with external entities, such as Software 
Suppliers and ECUs (Strandberg, 2024). UniSUF uses redundant entities 
and interacts with multiple Software Suppliers and vehicles with mul-
tiple ECUs (Strandberg et al., 2021a, 2023). However, for our proof, 
we consider a simpliﬁed system in which each vehicle has exactly one 
Consumer and one ECU. Additionally, all vehicles communicate with ex-
actly one Producer and one Software Repository, and there exists only 
one Software Supplier.
4.2.1.  Software repository
The UniSUF Software Repository is an entity that represents multiple 
distributed repositories (Strandberg et al., 2021a), mainly responsible 
for software storage, where each software ﬁle is associated with a spe-
ciﬁc download URL. However, in oﬄine cases, the software can also be 
stored on Network-Attached Storage (NAS) or a USB stick (Strandberg, 
2024).
4.2.2.  Producer
Strandberg et al. (2021a) deﬁne the Producer as a collection of diﬀer-
ent sub-entities responsible for producing and securing software update 
packages. The Producer is also responsible for disseminating software 
Computers & Security 161 (2026) 104751 
6
````

## PDF page 7

````text
M.S. Hagen et al.
Fig. 2. Diﬀerent cryptographic materials in UniSUF are shown, each with its respective key. Figure derived from Strandberg et al. (2021a, Fig. 3).
Table 2 
UniSUF cryptographic materials, sorted in alphabetical order.
 Cryptographic Material Description
 Certiﬁcate Package 𝑃 𝐷𝐴𝐶𝑒𝑟𝑡 || 𝑃 𝐼𝐴𝐶𝑒𝑟𝑡
 Download Instructions 𝐶𝑟𝑒𝑎𝑡𝑒 𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠 ([𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡]𝑉 𝐶𝑀 )
 Download Instruction Key Manifest (DKM) 𝐴𝑠𝑦𝑚𝐸𝑛𝑐 (𝐷𝐾𝑀 𝐾𝑒𝑦 , 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝑃 𝑢𝑏𝑙𝑖𝑐𝐾𝑒𝑦 )||𝐷𝐾𝑀 𝑃 𝑜𝑙𝑖𝑐𝑦
 Installation Instructions 𝐶𝑟𝑒𝑎𝑡𝑒 𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠 ([𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡]𝑉 𝐶𝑀 || [𝑆𝐾𝐴 ]𝑃 𝑆𝐴|| [𝑀𝐾𝑀 ]𝑃 𝑆𝐴 || || 𝑃 𝑆𝐴𝐶𝑒𝑟𝑡 )
 Installation Instruction Key Manifest (IKM) 𝐴𝑠𝑦𝑚𝐸𝑛𝑐 (𝐼𝐾𝑀 𝐾𝑒𝑦 , 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝑃 𝑢𝑏𝑙𝑖𝑐𝐾𝑒𝑦 )|| 𝐼𝐾𝑀 𝑃 𝑜𝑙𝑖𝑐𝑦
 Master Key Manifest (MKM) 𝑀𝐾𝑀 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 || 𝑀𝐾𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒 || …
𝑀𝐾𝑀 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐴𝑠𝑦𝑚𝐸𝑛𝑐 (𝑀𝐾𝑀 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦
, 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒𝑃 𝑢𝑏𝑙𝑖𝑐𝐾𝑒𝑦 )|| 𝑀𝐾𝑀 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝑃 𝑜𝑙𝑖𝑐𝑦
𝑀𝐾𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒 𝐴𝑠𝑦𝑚𝐸𝑛𝑐 (𝑀𝐾𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦
, 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝑃 𝑢𝑏𝑙𝑖𝑐𝐾𝑒𝑦 )|| 𝑀𝐾𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑃 𝑜𝑙𝑖𝑐𝑦
 Secure Key Array (SKA) 𝑆𝐾𝐴 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 || 𝑆𝐾𝐴 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒 || …
𝑆𝐾𝐴 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐴𝑢𝑡ℎ𝑆𝑦𝑚𝐸𝑛𝑐 (𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦 1
, 𝑀𝐾𝑀 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦
)|| … || 𝐴𝑢𝑡ℎ𝑆𝑦𝑚𝐸𝑛𝑐 (𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦 𝑛
,
𝑀𝐾𝑀 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦
)
𝑆𝐾𝐴 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒 𝐴𝑢𝑡ℎ𝑆𝑦𝑚𝐸𝑛𝑐 (𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 1
, 𝑀𝐾𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦
)|| … || 𝐴𝑢𝑡ℎ𝑆𝑦𝑚𝐸𝑛𝑐 (𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 𝑛
,
𝑀𝐾𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦
)
 Software 𝑉 𝑒𝑟𝑠𝑖𝑜𝑛 || 𝐶𝑜𝑛𝑡𝑒𝑛𝑡
𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 [𝑆𝑦𝑚𝐸𝑛𝑐 ([𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒]𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟 , 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 )]𝑉 𝐶𝑀
 Vehicle Unique Update Package (VUUP) 𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 || [𝑉 𝑈 𝑈 𝑃𝐶𝑜𝑛𝑡𝑒𝑛𝑡 ]𝑉 𝐶𝑀
𝑉 𝑈 𝑈 𝑃𝐶𝑜𝑛𝑡𝑒𝑛𝑡 𝐶𝑒𝑟𝑡𝑖𝑓 𝑖𝑐𝑎𝑡𝑒𝑃 𝑎𝑐𝑘𝑎𝑔𝑒|| [𝑆𝑦𝑚𝐸𝑛𝑐 (𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝐷𝐾𝑀 𝐾𝑒𝑦 )]𝑃 𝐷𝐴|| [𝐷𝐾𝑀 ]𝑃 𝐷𝐴||
[𝑆𝑦𝑚𝐸𝑛𝑐 (𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝐼𝐾𝑀 𝐾𝑒𝑦 )]𝑃 𝐼𝐴 || [𝐼𝐾𝑀 ]𝑃 𝐼𝐴
Fig. 3. Internal structure of a VUUP ﬁle. The blue items are used in the download process, while the green ones are used for the installation process. Note that the 
VUUP content has been signed by 𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 . The ﬁgure is derived from Strandberg et al. (2021a, Fig. 3). (For interpretation of the references to colour in this ﬁgure 
legend, the reader is referred to the web version of this article.)
to diﬀerent storage repositories. As shown in Fig. 6, UniSUF has the 
following 12 producer entities (cf. Strandberg et al., 2021a, Table 1).
• Producer Local Secure Storage – Stores software ﬁles received from 
software suppliers.
• Version Control Manager (VCM) – Coordinates the producer enti-
ties and ﬁnalizes the creation of the VUUP ﬁle for a speciﬁc vehicle.
• Producer Signing Service (PSS) – Produces signatures on behalf of 
other entities.
• Cryptographic Material Storage (CMS) – Securely stores crypto-
graphic materials, such as keys for decrypting software or unlocking 
ECUs, as well as certiﬁcates.
• Producer Security Agent (PSA) – Generates session keys and re-
trieves additional keys from the CMS, such as keys for unlocking 
ECUs, performing privileged diagnostic requests, and decrypting 
software. These additional keys are further encrypted with session 
keys, which are, in turn, encrypted using a vehicle-speciﬁc public 
certiﬁcate.
Computers & Security 161 (2026) 104751 
7
````

## PDF page 8

````text
M.S. Hagen et al.
Fig. 4. Diﬀerent cryptographic materials in UniSUF and how they are encrypted. Figure derived from Strandberg et al. (2021a, Fig. 2).
Fig. 5. Diagram of all the entities and their communication in UniSUF. Dotted arrows denote communication channels between entities from diﬀerent modules. The 
black arrows denote secure communications, while the sole red arrow denotes an insecure communication link. (For interpretation of the references to colour in this 
ﬁgure legend, the reader is referred to the web version of this article.)
• Database – Store URLs to software ﬁles located in software reposi-
tories.
• Order Cloud Service – Stores the Vehicle Signed Order (VSO) in a 
queue and URLs to VUUP ﬁles.
• Order Agent (OA) – Veriﬁes the validity of incoming VSOs and starts 
the updating process by forwarding the request to the Version Con-
trol Manager (VCM).
• Producer Download Agent (PDA) – Creates download instructions 
from the software list received from VCM. Later in the process, the 
download instructions are encrypted, signed, and sent to VCM.
• Producer Installation Agent (PIA) – Creates installation instruc-
tions from the software list received from VCM. The installation 
instructions are bundled with cryptographic material, encrypted, 
signed, and sent to VCM.
• VIN Database (VD) – Stores data about unique vehicles and software 
versions.
• Vehicle Cloud Service – Stores the VUUP ﬁles and VCM certiﬁcates 
that can be downloaded by the Consumer via a VUUP URL.
4.2.3.  Consumer
The Consumer is the Producer’s counterpart and is responsible for 
decapsulating the VUUP and the processing of the download and instal-
lation instructions (Strandberg et al., 2021a, Sec. 4.2). UniSUF has the 
following four Consumer entities as shown in Fig. 7.
• Consumer Local Storage – Stores signed VUUP, and signed and en-
crypted software ﬁles.
• Consumer Download Agent (CDA) – Executes the download in-
structions and retrieves software from software repositories.
• Consumer Security Agent (CSA) – Provides a trusted execution en-
vironment where, e.g., decryption can occur in an isolated and secure 
space.
Computers & Security 161 (2026) 104751 
8
````

## PDF page 9

````text
M.S. Hagen et al.
Fig. 6. The communication ﬂow between the Producer entities. Dotted arrows denote communication channels between a Producer entity and a non-Producer entity. 
(For interpretation of the references to colour in this ﬁgure legend, the reader is referred to the web version of this article.)
Fig. 7. The communication ﬂow between the Consumer entities is denoted by the solid arrows. Dotted arrows denote communication between a Consumer and a 
non-Consumer entity. The red arrow denotes an insecure communication channel. All other channels are secure. (For interpretation of the references to colour in 
this ﬁgure legend, the reader is referred to the web version of this article.)
• Consumer Installation Agent (CIA) – Executes the installation in-
structions and then streams the decrypted software to the unlocked 
ECUs with the help of CSA.
4.2.4.  Software suppliers
Software suppliers create and deliver software to the Producer for 
the installation in diﬀerent vehicles (Strandberg et al., 2021a, Sec. 3.3). 
The software suppliers also sign their software to provide authenticity. 
We assume a simpliﬁed model that considers a single software supplier 
supplying software to a single ECU (see Section 4.2.5).
4.2.5.  The electronic control unit
An Electronic Control Unit (ECU) is a vehicle computer responsi-
ble for various tasks, from simple signal processing to more advanced 
functionality, for instance, an infotainment system running various ap-
plications. For our simpliﬁed model, we assume a system with only one 
ECU. The ECU is ﬁrst unlocked and put in programming mode by using 
security access and a secret key (Strandberg et al., 2021a, Sec. 4.2), to 
allow the ECU to receive and install software with Uniﬁed Diagnostic 
Services (UDS) (Strandberg, 2024; ISO14229, 2020).
4.2.6.  Adversary
As shown in Fig. 8, the adversary is based on the Dolev-Yao model, 
assuming an adversary with access to the communication channels.
The adversary is actively present on all communication links in the 
system. However, most of these links, except the one depicted in red, 
are secure and reliable communication channels; that is, the adversary 
cannot interfere, according to Dolev-Yao. The one exception is the link 
Computers & Security 161 (2026) 104751 
9
````

## PDF page 10

````text
M.S. Hagen et al.
Fig. 8. The illustration depicts the presence of adversaries on the high-level UniSUF architecture shown in Fig. 1, where the adversaries are represented by the red 
devils. (For interpretation of the references to colour in this ﬁgure legend, the reader is referred to the web version of this article.)
Fig. 9. The initial user-invoked task begins an execution of the initiator entity’s tasks. The initiation tasks are marked with the symbol of a hand pressing a button.
between the Consumer and the ECUs, which is a reliable but not a se-
cure communication channel, where the adversary can potentially read, 
modify, delete, or insert messages.
4.3.  Modelling uniSUF
This section explains the modeling of entities and their respective 
executions in UniSUF.
4.3.1.  Execution of system entities
Each system entity runs a sequence of tasks for a given problem. The 
entity running the initial user-invoked task is called the initiator; illus-
trated in Fig. 9. All other entities are listeners (see Fig. 10) since their 
ﬁrst task is the listening task. This task listens for an initiation message 
speciﬁed for each listener. The listening task invokes the next task in se-
quence and a new listening task, enabling concurrent executions of the 
task sequence. We divide listeners into two categories: a passive listener 
that will wait for an initiation message and an active listener that will 
request an initiation message.
4.3.2.  Lifecycle of update rounds
An update round execution begins when the round identiﬁer is cre-
ated during the initiation task. Throughout this round, listener entities 
start executing once their listening task receives a message containing 
the round identiﬁer.
As shown in Figs. 11 and 12, an entity maintains a context for each 
update round. This context contains the update round identiﬁer and the 
cryptographic materials (see Section 4.1) used throughout the execution 
of the round. The context is passed along the task sequence and can be 
updated by each task.
Each update round identiﬁer encodes its expiration time and when 
such expiration occurs, all entities halt their local execution of the up-
date round, by removing the context associated with the round and ig-
noring any further messages related to that round. The update round is 
terminated once all entities have halted their execution of the update 
round.
4.3.3.  Passing contexts across segments of task sequences
We divide the main problems into sub-problems, where each sub-
problem uses a subset of the system entities. In Fig. 13, sub-problem 1
uses the initiator and listener entity 1. Fig. 13 shows that an entity’s task 
sequence can be segmented so that each segment belongs to a single 
sub-problem. For example, listener entity 1’s task 3 and halt task form a 
segment that belongs to sub-problem 2.
When an entity starts working on a sub-problem for an update round, 
it possibly already has an update round context. For instance, if the 
entity has previously participated in other sub-problems for the same 
update round, i.e., it has previously run either the initiation task or lis-
tening task for the same update round.
Computers & Security 161 (2026) 104751 
10
````

## PDF page 11

````text
M.S. Hagen et al.
Fig. 10. The listening task invokes a copy of itself to continue listening on a new execution. It also begins an execution of the listening entity’s tasks. The listening 
tasks are marked with a symbol of an ear.
Fig. 11. The ﬁgure illustrates an example of executing an initiator entity’s task sequence. For each task, we also show what the context can contain.
Fig. 12. The ﬁgure illustrates an example of an execution of a listening entity’s task sequence. For each task, we also show what the context can contain.
Fig. 14 shows that listening entity 2 has a context at the start of the 
sub-problem since it starts on task 2, i.e., it has previously run the lis-
tening task. The other listener, listener entity 1, does not start with any 
context, since it ﬁrst needs to run its listening task at the start of the 
sub-problem.
Once a segment’s execution ﬁnishes, the last context of this segment 
is passed to the next segment as the starting context. Therefore, we iden-
tify which entities have previously executed task segments in the same 
update round for a given sub-problem. For these entities, we specify the 
cryptographic materials present in their starting contexts (see Section 5).
4.3.4.  Well-known addresses of UniSUF entities
We assume that all consumer entities, as deﬁned in Section 4.2.3, 
are aware of the speciﬁc Vehicle Identiﬁcation Number (VIN) of 
the vehicle they occupy. Each vehicle has a pre-stored public vehi-
cle certiﬁcate containing metadata, including VIN-related information
(Strandberg, 2024).
Additionally, we assume that all entities in UniSUF know each other’s 
addresses, e.g., through existing protocols, such as DNSSEC, enabling en-
tities to securely obtain IP addresses from domain names (Van Adrichem 
et al., 2014).
Computers & Security 161 (2026) 104751 
11
````

## PDF page 12

````text
M.S. Hagen et al.
Fig. 13. The execution of an example problem. This problem considers three entities, whereas one is the initiator entity. The problem is divided into three sub-
problems.
Fig. 14. Example of two entities solving a sub-problem together. The ﬁgure also shows how each task in the entities is connected to a context.
5.  Sub-problems
From the UniSUF speciﬁcations (Strandberg et al., 2021a), we anal-
yse two problems: the software preparation and the software update. The 
software preparation process (cf. Section 5.1) involves safeguarding soft-
ware received from suppliers, ensuring the software’s conﬁdentiality 
and authenticity for it to be securely incorporated into future vehi-
cle updates. Additionally, the software update is further divided into 
the encapsulation and the decapsulation stages (cf. Section 5.2 and 5.3) 
emphasizing securely updating vehicular software and conﬁgurations. 
Strandberg et al. (2021a) speciﬁes an additional stage after decapsula-
tion: the post-state. The post-state encompasses installation reports and 
logs, potentially aﬀecting upcoming software updates. However, we do 
not consider the post-state in our simpliﬁed model.
Consequently, the main tasks in UniSUF are dissected into sub-
problems, based on the steps provided by Strandberg et al. (2021a), 
where each sub-problem, has a description, a diagram depicting its al-
gorithm, a communication scheme, and assumptions and requirements.
Computers & Security 161 (2026) 104751 
12
````

## PDF page 13

````text
M.S. Hagen et al.
Fig. 15. An overview derived from Strandberg et al. (2021a, Sec. 3.3) for the communication between all entities involved in the preparation stage further divided 
into two sub-problems.
Table 3 
Communication scheme for the sub-problem Secure Software Files. The 
dashed line represents parallel processes.
 (1.2) 𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟 → 𝑃 𝑟𝑜𝑑𝑢𝑐𝑒𝑟𝐿𝑜𝑐𝑎𝑙𝑆𝑡𝑜𝑟𝑎𝑔𝑒 [𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒]𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟
 (2.1) 𝑉 𝐶𝑀 → 𝑃 𝑟𝑜𝑑𝑢𝑐𝑒𝑟𝐿𝑜𝑐𝑎𝑙𝑆𝑡𝑜𝑟𝑎𝑔𝑒 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒)
 (2.2) 𝑃 𝑟𝑜𝑑𝑢𝑐𝑒𝑟𝐿𝑜𝑐𝑎𝑙𝑆𝑡𝑜𝑟𝑎𝑔𝑒 → 𝑉 𝐶𝑀 [𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒]𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟
 (3.1) 𝑉 𝐶𝑀 → 𝑃 𝑆𝐴 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 )
 (3.2) 𝑃 𝑆𝐴 → 𝑉 𝐶𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦
 (4.2) 𝑉 𝐶𝑀 → 𝑃 𝑆𝑆 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐻𝑎𝑠ℎ
𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐻𝑎𝑠ℎ = 𝐻𝑎𝑠ℎ(
𝑆𝑦𝑚𝐸𝑛𝑐 ([𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒]𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟 ,
𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 ))
 (4.4) 𝑃 𝑆𝑆 → 𝑉 𝐶𝑀 𝑆𝑖𝑔𝑛𝑒𝑑𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐻𝑎𝑠ℎ
𝑆𝑖𝑔𝑛𝑒𝑑𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐻𝑎𝑠ℎ =
𝑆𝑖𝑔𝑛 (𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐻𝑎𝑠ℎ,
𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦)
5.1.  Preparation
An overview of the entities involved in the preparation stage and 
their communication links can be seen in Fig. 15.
In the preparation stage, software supplier ﬁles are processed before 
being used for software updates (Strandberg et al., 2021a). We have 
divided this stage into two sub-problems: the Secure Software Files and 
the Upload Software Files. The focus of the ﬁrst sub-problem is the en-
crypting and signing of the software, whereas the second sub-problem 
handles the software upload and the creation of software URLs.
The preparation stage manages both software ﬁles applicable to mul-
tiple vehicles and unique ﬁles for speciﬁc vehicles (Strandberg, 2024). 
In our model, we assume the case when software is being prepared for 
multiple vehicles and we additionally assume that the update round is 
solely identiﬁed by the expiration time 𝑡𝑒 (see Section 3.4).
5.1.1.  Step 1–4: secure software ﬁles
The initial phase of the update process focuses on securing software 
ﬁles (see Fig. 16 and Table 3). The software supplier signs the software 
ﬁles before sending them to local storage on the producer side. VCM 
validates the signature and encrypts the software using a symmetric 
key obtained from PSA; this key is referred to as 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 . The en-
crypted software is then signed with the VCM certiﬁcate to ﬁnalize the 
𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑝𝑠𝑢𝑎𝑙𝑡𝑒𝑑 assembly.
𝑆 ={𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒, 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒 𝐾𝑒𝑦 , 𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦}
 ={(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒, 𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟 ), (𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 , 𝑃 𝑆𝐴 ), (𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐻𝑎𝑠ℎ, 𝑉 𝐶𝑀 ),
(𝑆𝑖𝑔𝑛𝑒𝑑𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐻𝑎𝑠ℎ, 𝑃 𝑆𝑆 )}
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne 𝑆,  and the partial order 
(𝓁) = 𝓁𝑖 < 𝓁𝑖+1 for 1 ≤ 𝑖 ≤ 4 with the following labels:
Table 4 
Communication scheme for the sub-problem Upload Software 
Files.
 (5.1) 𝑉 𝐶𝑀 → 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑅𝑒𝑝𝑜𝑠𝑖𝑡𝑜𝑟𝑦 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑
 (5.2) 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑅𝑒𝑝𝑜𝑠𝑖𝑡𝑜𝑟𝑦 → 𝑉 𝐶𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑈 𝑅𝐿
 (5.3) 𝑉 𝐶𝑀 → 𝑉 𝐼𝑁𝐷𝑎𝑡𝑎𝑏𝑎𝑠𝑒 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑈 𝑅𝐿
 (5.4) 𝑉 𝐼𝑁𝐷𝑎𝑡𝑎𝑏𝑎𝑠𝑒 → 𝑉 𝐶𝑀 𝑆𝑢𝑐𝑐𝑒𝑠𝑠 (𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑈 𝑅𝐿)
 (6.1) 𝑉 𝐶𝑀 → 𝐶𝑀𝑆 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦
 (6.2) 𝐶𝑀𝑆 → 𝑉 𝐶𝑀 𝑆𝑢𝑐𝑐𝑒𝑠𝑠 (𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 )
𝓁1: The software suppliers upload the software to Producer Local Stor-
age.
𝓁2: PSA generates the software key.
𝓁3: VCM generates a hash of the software.
𝓁4: PSS generates a signature for the software.
𝓁5: VCM assembles 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 .
5.1.2.  Step 5–6: upload software ﬁles
Once the software ﬁle has been encased, it is uploaded into a soft-
ware repository. The repository then generates a URL to the uploaded 
encased software and returns this URL to VCM (see steps 5.1 and 5.2 in 
Fig. 17 and Table 4). Finally, the VCM stores the software URL in the VIN 
database and stores the 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 in CMS; used for the encryption of 
software ﬁles.
Note that VCM has a starting context because its initiation task is 
in a previous sub-problem (see Section 5.1.1). VCM’s starting context 
contains 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 and 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 .
𝑆 ={𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒, 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒 𝐾𝑒𝑦 , 𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦}
 ={(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 , 𝑉 𝐶𝑀 ), (𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 , 𝑃 𝑆𝐴 ),
(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑈 𝑅𝐿, 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑅𝑒𝑝𝑜𝑠𝑖𝑡𝑜𝑟𝑦 )}
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne 𝑆,  and the partial order 
(𝓁) = 𝓁𝑖 < 𝓁𝑖+1 for 1 ≤ 𝑖 ≤ 3 with the following labels:
𝓁1: Software Repository receives the 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 .
𝓁2: VIN Database stores the 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑈 𝑅𝐿.
𝓁3: CMS stores the 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑘𝑒𝑦.
𝓁4: VCM receives status of 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑘𝑒𝑦 being stored in CMS.
5.2.  Encapsulation
The encapsulation stage starts when the Order Agent has received 
an order request from CDA, whereafter producer entities work collabo-
ratively to produce a VUUP (Strandberg et al., 2021a, Sec. 4.1). Fig. 18 
shows a high-level ﬂow diagram of the diﬀerent sub-problems involved 
in the encapsulation stage. In steps 1–2, the encapsulation stage starts 
by producing a VSO, which is later processed to a Software List in step 3. 
Computers & Security 161 (2026) 104751 
13
````

## PDF page 14

````text
M.S. Hagen et al.
Fig. 16. Diagram of the sub-problem Secure Software Files.
Fig. 17. Diagram of the sub-problem Upload Software Files.
Computers & Security 161 (2026) 104751 
14
````

## PDF page 15

````text
M.S. Hagen et al.
Fig. 18. Overview of communications between all entities that are involved in the encapsulation stage.
Table 5 
Communication scheme for the sub-problem Order Initia-
tion.
 (1.3) 𝐶𝐷𝐴 → 𝑂𝑟𝑑𝑒𝑟𝐶𝑙𝑜𝑢𝑑𝑆𝑒𝑟𝑣𝑖𝑐𝑒 [𝑉 𝑆𝑂 ]𝐶𝑜𝑛𝑠𝑢𝑚𝑒𝑟
 (2.1) 𝑂𝑟𝑑𝑒𝑟𝐴𝑔𝑒𝑛𝑡 → 𝑂𝑟𝑑𝑒𝑟𝐶𝑙𝑜𝑢𝑑𝑆𝑒𝑟𝑣𝑖𝑐𝑒 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑉 𝑆𝑂 )
 (2.2) 𝑂𝑟𝑑𝑒𝑟𝐶𝑙𝑜𝑢𝑑𝑆𝑒𝑟𝑣𝑖𝑐𝑒 → 𝑂𝑟𝑑𝑒𝑟𝐴𝑔𝑒𝑛𝑡 [𝑉 𝑆𝑂 ]𝐶𝑜𝑛𝑠𝑢𝑚𝑒𝑟
 (2.4) 𝑂𝑟𝑑𝑒𝑟𝐴𝑔𝑒𝑛𝑡 → 𝑉 𝐶𝑀 [𝑉 𝑆𝑂 ]𝐶𝑜𝑛𝑠𝑢𝑚𝑒𝑟
Furthermore, in steps 4–7, the Software List is sent to PDA, PIA, and PSA 
to generate necessary materials, for instance, download and installation 
instructions. Instructions and other materials are included in a VUUP 
ﬁle (step 8), whereafter the encapsulation stage ﬁnalizes by notifying 
the consumer that updates are available (cf. steps 9–11).
5.2.1.  Step 1–2: order initiation
The encapsulation process begins when the CDA requests an update 
by sending a signed order (denoted as VSO) to the Order Cloud Service 
(see steps 1.1–1.3 in Fig. 19 and Table 5). In step 1.4, Order Cloud Ser-
vice stores the order in a queue, whereafter the Order Agent attempts 
to fetch an order from this queue. If an order is available, Order Cloud 
Service sends a VSO to Order Agent, which veriﬁes the signature and 
initiates VCM using the VSO (steps 2.1–2.4).
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne 𝑆 = {𝐶𝐷𝐴 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦},  =
{(𝑉 𝑆𝑂, 𝐶𝐷𝐴 )}, and the partial order (𝓁) = 𝓁𝑖 < 𝓁𝑖+1 for 1 ≤ 𝑖 ≤ 4 with 
the following labels:
𝓁1: CDA generates a signed VSO.
𝓁2: Order Cloud Service stores the signed VSO in its queue.
𝓁3: Order Agent pulls signed VSO from Order Cloud Service.
𝓁4: Order Agent initiates VCM with the signed VCM.
𝓁5: VCM sends status on initialisation.
Table 6 
Communication scheme for the sub-problem Create Software List.
 (3.2) 𝑉 𝐶𝑀 → 𝑉 𝐼𝑁𝐷𝑎𝑡𝑎𝑏𝑎𝑠𝑒 𝑉 𝐼𝑁
(𝑉 𝐼𝑁, …) = 𝑉 𝑆𝑂
 (3.3) 𝑉 𝐼𝑁𝐷𝑎𝑡𝑎𝑏𝑎𝑠𝑒 → 𝑉 𝐶𝑀 𝑉 𝐼𝑁 𝐷𝑎𝑡𝑎 ‖ 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑉 𝑒𝑟𝑠𝑖𝑜𝑛𝑠
 (3.6) 𝑉 𝐶𝑀 → 𝑃 𝐷𝐴 [𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡]𝑉 𝐶𝑀
𝑉 𝐶𝑀 → 𝑃 𝑆𝐴 [𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡]𝑉 𝐶𝑀
𝑉 𝐶𝑀 → 𝑃 𝐼𝐴 [𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡]𝑉 𝐶𝑀
𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡 = 𝐶𝑟𝑒𝑎𝑡𝑒 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡(
𝑉 𝐼𝑁 𝐷𝑎𝑡𝑎 ‖ 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑉 𝑒𝑟𝑠𝑖𝑜𝑛𝑠)
5.2.2.  Step 3: create software list
Given a VSO, the VCM will produce a software list (see step 3.1–3.5 
in Fig. 20 and Table 6). The software list contains the software to be 
installed in the vehicle. After creating the software list, it is transmitted 
to the PIA, PSA, and PDA for further processing (step 3.6). The software 
list is used to generate the download and installation instructions.
The entity VCM has a starting context because its listening task 
has been included in the previous sub-problem Order Initiation (see
Section 5.2.1). The starting context of VCM contains the signed VSO.
𝑆 ={𝐶𝐷𝐴 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦}
 ={(𝑉 𝑆𝑂, 𝐶𝐷𝐴 ), (𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡, 𝑉 𝐶𝑀 ), (𝑉 𝐼𝑁 𝐷𝑎𝑡𝑎, 𝑉 𝐼𝑁𝐷𝑎𝑡𝑎𝑏𝑎𝑠𝑒 ),
(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑉 𝑒𝑟𝑠𝑖𝑜𝑛𝑠, 𝑉 𝐼𝑁𝐷𝑎𝑡𝑎𝑏𝑎𝑠𝑒 )}
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne 𝑆 and  as seen above, and the 
partial order 𝑃 (𝓁) = { 𝓁1 < 𝓁2, 𝓁2 < 𝓁3, 𝓁2 < 𝓁4, 𝓁2 < 𝓁5, 𝓁3 < 𝓁6, 𝓁4 <
𝓁6, 𝓁5 < 𝓁6}. In other words, 𝓁1 happens before 𝓁2 happens, which then 
precedes 𝓁3, 𝓁4, and 𝓁5 occurring in parallel, and ﬁnally 𝓁6 happens last.
𝓁1: VCM obtains the most up-to-date software versions and vehicle data 
from VIN Database.
𝓁2: VCM creates a signed Software List.
Computers & Security 161 (2026) 104751 
15
````

## PDF page 16

````text
M.S. Hagen et al.
Fig. 19. Diagram of the sub-problem Order Initiation.
Fig. 20. Diagram of the sub-problem Create Software List.
𝓁3: VCM sends the signed Software List to PDA.
𝓁4: VCM sends the signed Software List to PIA.
𝓁5: VCM sends the signed Software List to PSA.
𝓁6: VCM receives status of Software List being sent to PDA, PIA and 
PSA.
5.2.3.  Step 4: create download instructions
Based on the Software List received from the VCM in the previ-
ous sub-problem Create Software List (see Section 5.2.2), PDA creates 
the Download Instructions (see steps 4.1–4.2 in Fig. 21 and Table 7). 
The Download Instructions is encrypted using a generated session key. 
The session key is then used to produce the key manifest DKM (steps 
4.3–4.10). This sub-problem ﬁnishes by signing the Download Instruc-
tions and DKM (steps 4.12–4.16).
The entities PDA and PSA have starting contexts because their lis-
tening tasks have been included in a previous sub-problem (see sub-
problem Create Software List). The starting context of PDA contains the 
signed Software List and 𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 .
𝑆 ={𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡, 𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝐷𝐾𝑀 𝐾𝑒𝑦 , 𝑅𝑜𝑜𝑡 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦,
𝑃 𝐷𝐴𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑉 𝐶𝑀𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦}
 ={(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡, 𝑉 𝐶𝑀 ), (𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝑃 𝐷𝐴 ),
(𝐷𝐾𝑀 𝐾𝑒𝑦 , 𝑃 𝑆𝐴 ), (𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ), (𝑃 𝐷𝐴𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ),
(𝐷𝐾𝑀, 𝑃 𝐷𝐴 )}
Computers & Security 161 (2026) 104751 
16
````

## PDF page 17

````text
M.S. Hagen et al.
Fig. 21. Diagram of the sub-problem Create Download Instructions.
Table 7 
Communication scheme for the sub-problem Create Down-
load Instructions.
 (4.3) 𝑃 𝐷𝐴 → 𝑃 𝑆𝐴 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝐷𝐾𝑀 𝐾𝑒𝑦 )
 (4.4) 𝑃 𝑆𝐴 → 𝑃 𝐷𝐴 𝐷𝐾𝑀 𝐾𝑒𝑦
 (4.6) 𝑃 𝐷𝐴 → 𝐶𝑀𝑆 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡 )
 (4.7) 𝐶𝑀𝑆 → 𝑃 𝐷𝐴 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡
 (4.12) 𝑃 𝐷𝐴 → 𝑃 𝑆𝑆 𝐻𝑎𝑠ℎ(
𝑆𝑦𝑚𝐸𝑛𝑐 (
𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠,
𝐷𝐾𝑀 𝐾𝑒𝑦 ))
 (4.13) 𝑃 𝑆𝑆 → 𝑃 𝐷𝐴 𝑆𝑖𝑔𝑛 (
𝐻𝑎𝑠ℎ(
𝑆𝑦𝑚𝐸𝑛𝑐 (
𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠,
𝐷𝐾𝑀 𝐾𝑒𝑦 )),
𝑃 𝐷𝐴𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦)
 (4.15) 𝑃 𝐷𝐴 → 𝑃 𝑆𝑆 𝐻𝑎𝑠ℎ(𝐷𝐾𝑀 )
 (4.16) 𝑃 𝑆𝑆 → 𝑃 𝐷𝐴 𝑆𝑖𝑔𝑛 (𝐻𝑎𝑠ℎ(𝐷𝐾𝑀 ), 𝑃 𝐷𝐴 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦)
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne the sets 𝑆 and  as seen above, 
and the partial order (𝓁) = 𝓁𝑖 < 𝓁𝑖+1 for 1 ≤ 𝑖 ≤ 10 with the following 
labels:
𝓁1: PDA veriﬁes the Software List.
𝓁2: PDA creates the Download Instructions.
𝓁3: PSA generates 𝐷𝐾𝑀 𝐾𝑒𝑦 .
𝓁4: PSA sends 𝐷𝐾𝑀 𝐾𝑒𝑦 to PDA.
𝓁5: CMS sends 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡 to PDA.
𝓁6: PDA generates DKM.
𝓁7: PSS generates a signature for the Download Instructions.
𝓁8: PSS sends the signed encrypted Download Instructions to PDA.
𝓁9: PSS generates signature for DKM.
𝓁10: PSS sends the signed encrypted DKM to PDA.
5.2.4.  Step 6: generate installation materials
In parallel to the creation of Download Instructions and Installation 
Instructions (see Section 5.2.3 and 5.2.5), the PSA generates and se-
cures cryptographic materials necessary for the installation of software 
updates, e.g., SKA and MKM (see Fig. 22 and Table 8). For instance, ECU 
keys for the unlocking of ECUs, to gain extended privileges.
The entities PSA, PSS, and CMS have starting contexts because their 
listening tasks have been included in previous sub-problems (see sub-
problem Create Download Instructions). PSA’s starting context contains 
the signed Software List and 𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 and CMS’s starting context con-
Table 8 
Communication scheme for the sub-problem Generate Instal-
lation Materials.
 (6.2) 𝑃 𝑆𝐴 → 𝐶𝑀𝑆 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡
 (6.3) 𝐶𝑀𝑆 → 𝑃 𝑆𝐴 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡 ‖ 𝑆𝐾𝐴 𝐾𝑒𝑦
 (6.10) 𝑃 𝑆𝐴 → 𝑃 𝑆𝑆 𝐻𝑎𝑠ℎ(𝑆𝐾𝐴 )
 (6.11) 𝑃 𝑆𝑆 → 𝑃 𝑆𝐴 𝑆𝑖𝑔𝑛 (𝐻𝑎𝑠ℎ(𝑆𝐾𝐴 ), 𝑃 𝑆𝐴𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦)
 (6.13) 𝑃 𝑆𝐴 → 𝑃 𝑆𝑆 𝐻𝑎𝑠ℎ(𝑀𝐾𝑀 )
 (6.14) 𝑃 𝑆𝑆 → 𝑃 𝑆𝐴 𝑆𝑖𝑔𝑛 (𝐻𝑎𝑠ℎ(𝑀𝐾𝑀 ), 𝑃 𝑆𝐴𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦)
tains the 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡 .
𝑆 ={𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡, 𝑀𝐾𝑀 𝐾𝑒𝑦 , 𝑆𝐾𝐴 𝐾𝑒𝑦 , 𝑅𝑜𝑜𝑡 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑃 𝑆𝐴 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦,
𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦}
 ={(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡, 𝑉 𝐶𝑀 ), (𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ), (𝑃 𝑆𝐴𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ),
(𝑀𝐾𝑀, 𝑃 𝑆𝐴 ), (𝑆𝐾𝐴, 𝑃 𝑆𝐴 )}
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne the sets 𝑆 and  as seen above, 
and the partial order (𝓁) = 𝓁𝑖 < 𝓁𝑖+1 for 1 ≤ 𝑖 ≤ 9 with the following 
labels:
𝓁1: PSA veriﬁes the Software List.
𝓁2: CMS sends cryptographic material to PSA.
𝓁3: PSA generates 𝑀𝐾𝑀 𝐸𝐶𝑈 𝐾𝑒𝑦 and 𝑀𝐾𝑀 𝑆𝑊𝐾𝑒𝑦 .
𝓁4: PSA generates MKM.
𝓁5: PSA generates SKA.
𝓁6: PSS generates a signature for the SKA.
𝓁7: PSS sends the signed SKA to PSA.
𝓁8: PSS generates signature for MKM.
𝓁9: PSS sends the signed MKM to PSA.
5.2.5.  Step 5 and 7: create installation instructions
The PIA receives Software List from VCM and creates Installation In-
structions based on the Software List (see steps 5.1–5.2 in Fig. 23 and 
Table 9). Similarly to sub-problem Create Download Installation, the In-
stallation Instructions are encrypted with a generated session key, which 
gives rise to the IKM (see steps 7.1–7.11). The Installation Instructions is 
also appended with the materials generated in the sub-problem Generate 
Installation Materials (steps 7.1–7.3).
The entities PIA, PSA, PSS, and CMS have starting contexts because 
their listening tasks are included in previous sub-problems (see sub-
problems Create Software List and Create Download Instructions). PIA’s 
starting context contains the signed Software List and 𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 , PSA’s 
starting context contains the signed SKA and signed MKM, and CMS’s 
Computers & Security 161 (2026) 104751 
17
````

## PDF page 18

````text
M.S. Hagen et al.
Fig. 22. Diagram of the sub-problem Generate Installation Materials.
Fig. 23. Diagram of the sub-problem Create Installation Instructions.
starting context contains the 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡 .
𝑆 ={𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡, 𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝐼𝐾𝑀 𝐾𝑒𝑦 , 𝑅𝑜𝑜𝑡 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦,
𝑃 𝐼𝐴𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦}
 ={(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐿𝑖𝑠𝑡, 𝑉 𝐶𝑀 ), (𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝑃 𝐼𝐴 ),
(𝐼𝐾𝑀 𝐾𝑒𝑦 , 𝑃 𝑆𝐴 ), (𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ), (𝑃 𝐼𝐴𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ),
(𝑀𝐾𝑀, 𝑃 𝑆𝐴 ), (𝑆𝐾𝐴, 𝑃 𝑆𝐴 )}
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne the sets 𝑆 and  as seen above, 
and the partial order (𝓁) = 𝓁𝑖 < 𝓁𝑖+1 for 1 ≤ 𝑖 ≤ 11 with the following 
labels:
𝓁1: PIA veriﬁes the Software List.
𝓁2: PIA creates the Installation Instructions.
𝓁3: PSA sends [𝑀𝐾𝑀 ]𝑃 𝑆𝐴, and [𝑆𝐾𝐴 ]𝑃 𝑆𝐴, and 𝑃 𝑆𝐴𝐶𝑒𝑟𝑡 .
𝓁4: PSA generates 𝐼𝐾𝑀 𝐾𝑒𝑦 .
𝓁5: PSA sends 𝐼𝐾𝑀 𝐾𝑒𝑦 to PIA.
𝓁6: CMS sends 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡 to PIA.
𝓁7: PIA generates IKM.
𝓁8: PSS generates signature for the Installation Instructions.
𝓁9: PSS sends the signed encrypted Installation Instructions to PIA.
𝓁10: PSS generates signature for IKM.
𝓁11: PSS sends signed encrypted IKM to PIA.
Table 9 
Communication scheme for the sub-problem Create Installa-
tion Instructions.
 (7.1) 𝑃 𝐼𝐴 → 𝑃 𝑆𝐴 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑀𝐾𝑀 ) ‖ 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑆𝐾𝐴 )
 (7.2) 𝑃 𝑆𝐴 → 𝑃 𝐼𝐴 [𝑀𝐾𝑀 ]𝑃 𝑆𝐴 ‖ [𝑆𝐾𝐴 ]𝑃 𝑆𝐴 ‖ 𝑃 𝑆𝐴𝐶𝑒𝑟𝑡
 (7.4) 𝑃 𝐼𝐴 → 𝑃 𝑆𝐴 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝐼𝐾𝑀 𝐾𝑒𝑦 )
 (7.5) 𝑃 𝑆𝐴 → 𝑃 𝐼𝐴 𝐼𝐾𝑀 𝐾𝑒𝑦
 (7.7) 𝑃 𝐼𝐴 → 𝐶𝑀𝑆 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡 )
 (7.8) 𝐶𝑀𝑆 → 𝑃 𝐼𝐴 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡
 (7.13) 𝑃 𝐼𝐴 → 𝑃 𝑆𝑆 𝐻𝑎𝑠ℎ(
𝑆𝑦𝑚𝐸𝑛𝑐 (
𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠,
𝐼𝐾𝑀 𝐾𝑒𝑦 ))
 (7.14) 𝑃 𝑆𝑆 → 𝑃 𝐼𝐴 𝑆𝑖𝑔𝑛 (
𝐻𝑎𝑠ℎ(
𝑆𝑦𝑚𝐸𝑛𝑐 (
𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠,
𝐼𝐾𝑀 𝐾𝑒𝑦 )),
𝑃 𝐼𝐴𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦)
 (7.16) 𝑃 𝐼𝐴 → 𝑃 𝑆𝑆 𝐻𝑎𝑠ℎ(𝐼𝐾𝑀 )
 (7.17) 𝑃 𝑆𝑆 → 𝑃 𝐼𝐴 𝑆𝑖𝑔𝑛 (𝐻𝑎𝑠ℎ(𝐼𝐾𝑀 ), 𝑃 𝐼𝐴𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦)
5.2.6.  Step 8: package the instructions
Once the required materials for software update have been created, 
the materials need to be inserted into the VUUP ﬁle. The procedure starts 
Computers & Security 161 (2026) 104751 
18
````

## PDF page 19

````text
M.S. Hagen et al.
Fig. 24. Diagram of the sub-problem Package the Instructions. Steps marked with * can occur in parallel.
with PDA and PIA sending data to VCM (see steps 8.1–8.2 in Fig. 24 and 
Table 10). Before data is packaged into VUUP content, signatures are 
validated to ensure authenticity (steps 8.3–8.8). The VUUP ﬁle is signed 
by the PSS and later uploaded to the cloud (steps 8.9–8.14).
The entities PDA, PIA, VCM, CMS, and PSS have a starting context be-
cause their listening tasks are included in previous sub-problems Order 
Initiation (see Sections 5.2.2 and 5.2.5). PDA’s starting context contains 
the encrypted and signed Download Instructions and the signed DKM, 
and PIA’s starting context contains the encrypted and signed Installation 
Instructions and the signed IKM.
𝑆 ={𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑅𝑜𝑜𝑡 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑃 𝐷𝐴 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑃 𝐼𝐴 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦,
𝑃 𝑆𝐴𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝐷𝐾𝑀 𝐾𝑒𝑦 , 𝐼𝐾𝑀 𝐾𝑒𝑦 }
 ={(𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿, 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒𝐶𝑙𝑜𝑢𝑑𝑆𝑒𝑟𝑣𝑖𝑐𝑒 ), (𝑉 𝑈 𝑈 𝑃 , 𝑉 𝐶𝑀 ),
(𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝑃 𝐷𝐴 ), (𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝑃 𝐼𝐴 ),
(𝑃 𝐷𝐴𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ), (𝑃 𝐼𝐴𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ), (𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 )}
For any execution of this sub-problem, the entities PDA, PIA, VCM, 
CMS, and PSS are aware of which update round it belongs to since 
these entities have been in the same update round in sub-problems 
Order Initiation and Create Download Instructions. To derive the spe-
ciﬁc sub-problem requirements from the system requirements (see Sec-
tion 3.5), we deﬁne 𝑆 and  as seen above, and the partial order 
(𝓁) = { 𝓁1 < 𝓁3, 𝓁2 < 𝓁3, 𝓁3 < 𝓁4, 𝓁4 < 𝓁5, 𝓁5 < 𝓁6, 𝓁6 < 𝓁7}. In other 
words, 𝓁1 and 𝓁2 happen parallel initially, followed sequentially by the 
remaining handling events, with 𝓁7 happening last.
𝓁1: VCM receives Download Instructions and DKM from PDA.
𝓁2: VCM receives Installation Instructions and IKM from PIA.
𝓁3: VCM retrieves PDA and PIA certiﬁcates from CMS.
𝓁4: VCM assembles the VUUP.
𝓁5: PSS signs the VUUP.
Table 10 
Communication scheme for the sub-problem Package the In-
structions, where 𝑉 𝐶𝑆 is the Vehicle Cloud Service.
 (8.1) 𝑉 𝐶𝑀 → 𝑃 𝐷𝐴 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠 )
‖ 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝐷𝐾𝑀 )
‖ 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑃 𝐷𝐴𝐶𝑒𝑟𝑡 )
𝑉 𝐶𝑀 → 𝑃 𝐼𝐴 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠 )
‖ 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝐼𝐾𝑀 )
‖ 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑃 𝐼𝐴𝐶𝑒𝑟𝑡 )
 (8.2) 𝑃 𝐷𝐴 → 𝑉 𝐶𝑀 [𝑆𝑦𝑚𝐸𝑛𝑐 (𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠,
𝐷𝐾𝑀 𝐾𝑒𝑦 )]𝑃 𝐷𝐴
‖ [𝐷𝐾𝑀 ]𝑃 𝐷𝐴 ‖ 𝑃 𝐷𝐴𝐶𝑒𝑟𝑡
𝑃 𝐼𝐴 → 𝑉 𝐶𝑀 [𝑆𝑦𝑚𝐸𝑛𝑐 (𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠,
𝐼𝐾𝑀 𝐾𝑒𝑦 )]𝑃 𝐼𝐴
‖ [𝐼𝐾𝑀 ]𝑃 𝐼𝐴 ‖ 𝑃 𝐼𝐴𝐶𝑒𝑟𝑡
 (8.3) 𝑉 𝐶𝑀 → 𝐶𝑀𝑆 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑃 𝐷𝐴𝐶𝑒𝑟𝑡 )
‖ 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑃 𝐼𝐴𝐶𝑒𝑟𝑡 )
 (8.4) 𝐶𝑀𝑆 → 𝑉 𝐶𝑀 𝑃 𝐷𝐴𝐶𝑒𝑟𝑡 ‖ 𝑃 𝐼𝐴𝐶𝑒𝑟𝑡
 (8.10) 𝑉 𝐶𝑀 → 𝑃 𝑆𝑆 𝐻𝑎𝑠ℎ(𝑉 𝑈 𝑈 𝑃𝐶𝑜𝑛𝑡𝑒𝑛𝑡 )
 (8.12) 𝑃 𝑆𝑆 → 𝑉 𝐶𝑀 𝑆𝑖𝑔𝑛 (𝐻𝑎𝑠ℎ(𝑉 𝑈 𝑈 𝑃𝐶𝑜𝑛𝑡𝑒𝑛𝑡 ),
𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦)
 (8.13) 𝑉 𝐶𝑀 → 𝑉 𝐶𝑆 𝑉 𝑈 𝑈 𝑃
 (8.14) 𝑉 𝐶𝑆 → 𝑉 𝐶𝑀 𝑆𝑢𝑐𝑐𝑒𝑠𝑠 (𝑉 𝑈 𝑈 𝑃)
𝓁6: VCM uploads the signed VUUP along with the VCM certiﬁcate to 
Vehicle Cloud Service.
𝓁7: Vehicle Cloud Service receives a status of the signed VUUP and 
VCM certiﬁcate being uploaded to Vehicle Cloud Service.
5.2.7.  Step 9–11: notify order ready
When the VUUP has been created, the Order Agent is notiﬁed that 
the order is ready for download (see step 9 in Fig. 25 and Table 11). The 
notiﬁcation consists of a signed URL to the VUUP ﬁle. The signature of 
this URL is validated by the Order Agent before it is uploaded to the 
Order Cloud Service (steps 10.1 and 10.2).
Computers & Security 161 (2026) 104751 
19
````

## PDF page 20

````text
M.S. Hagen et al.
Fig. 25. Diagram of the sub-problem Notify Order Ready.
Table 11 
Communication scheme for the sub-problem Notify Order 
Ready, where 𝑂𝐶𝑆 is the Order Cloud Service.
 (9) 𝑉 𝐶𝑀 → 𝑂𝑟𝑑𝑒𝑟𝐴𝑔𝑒𝑛𝑡 [𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿]𝑉 𝐶𝑀
 (10.2) 𝑂𝑟𝑑𝑒𝑟𝐴𝑔𝑒𝑛𝑡 → 𝑂𝐶𝑆 [𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿]𝑉 𝐶𝑀
 (10.3) 𝑂𝐶𝑆 → 𝑂𝑟𝑑𝑒𝑟𝐴𝑔𝑒𝑛𝑡 𝑆𝑢𝑐𝑐𝑒𝑠𝑠 (𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿)
 (11.1) 𝐶𝐷𝐴 → 𝑂𝐶𝑆 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿)
 (11.2) 𝑂𝐶𝑆 → 𝐶𝐷𝐴 [𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿]𝑉 𝐶𝑀 ‖ 𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡
In step 11 of this sub-problem, CDA will pull the status from Order 
Cloud Service to see if any update is available. We assume updates are 
always available since if no updates are available, there will be an illegit-
imate termination of the update process. The entities CDA, Order Agent, 
Order Cloud Service, and VCM have starting contexts because their lis-
tening tasks are included in a previous sub-problem (see sub-problem 
Order Initiation). VCM’s starting context contains the 𝑉 𝑈 𝑃 𝑃𝑈 𝑅𝐿.
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne 𝑆 = {𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦},  =
{(𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿, 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒𝐶𝑙𝑜𝑢𝑑𝑆𝑒𝑟𝑣𝑖𝑐𝑒 ), (𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 )}, and the partial 
order (𝓁) = 𝓁𝑖 < 𝓁𝑖+1 for 1 ≤ 𝑖 ≤ 4 with the following labels:
𝓁1: VCM sends [𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿]𝑉 𝐶𝑀  to Order Agent.
𝓁2: Order Agent sends [𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿]𝑉 𝐶𝑀  to the Order Cloud Service.
𝓁3: CDA pulls status from the Order Cloud Service.
𝓁4: The Order Cloud Service sends [𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿]𝑉 𝐶𝑀  to CDA.
5.3.  Decapsulation
We summarise the decapsulation stage deﬁned by Strandberg et al. 
(2021a, Sec. 4.2) as follows: CDA retrieves a 𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿 from Order 
Cloud Service, further used to retrieve the VUUP from Vehicle Cloud Ser-
vice. Once CDA has validated the VUUP, CDA uses CSA for the decryp-
tion and plain text retrieval of the Download Instructions. The Download 
Instructions  is used to download software from the Software Repository. 
After that, CIA will use CSA to decrypt and for the plain text retrieval of 
the Installation Instructions, and with the help of CSA, install software 
to the ECUs.
We have divided the decapsulation stage into ﬁve sub-problems. A 
summary of the division can be seen in Fig. 26. In Strandberg et al. 
(2021a, Fig. 4), a more detailed version of the entire decapsulation pro-
cess is presented.
Table 12 
Communication scheme for the sub-problem Download Software Files.
 (1.1) 𝐶𝐷𝐴 → 𝑂𝑟𝑑𝑒𝑟𝐶𝑙𝑜𝑢𝑑𝑆𝑒𝑟𝑣𝑖𝑐𝑒 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿)
 (1.2) 𝑂𝑟𝑑𝑒𝑟𝐶𝑙𝑜𝑢𝑑𝑆𝑒𝑟𝑣𝑖𝑐𝑒 → 𝐶𝐷𝐴 [𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿]𝑉 𝐶𝑀 ‖ 𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡
 (2.1) 𝐶𝐷𝐴 → 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒𝐶𝑙𝑜𝑢𝑑𝑆𝑒𝑟𝑣𝑖𝑐𝑒 𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿
 (2.2) 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒𝐶𝑙𝑜𝑢𝑑𝑆𝑒𝑟𝑣𝑖𝑐𝑒 → 𝐶𝐷𝐴 𝑉 𝑈 𝑈 𝑃
 (2.3) 𝐶𝐷𝐴 → 𝐶𝑜𝑛𝑠𝑢𝑚𝑒𝑟𝐿𝑜𝑐𝑎𝑙𝑆𝑡𝑜𝑟𝑎𝑔𝑒 𝑉 𝑈 𝑈 𝑃
 (2.4) 𝐶𝑜𝑛𝑠𝑢𝑚𝑒𝑟𝐿𝑜𝑐𝑎𝑙𝑆𝑡𝑜𝑟𝑎𝑔𝑒 → 𝐶𝐷𝐴 𝑆𝑢𝑐𝑐𝑒𝑠𝑠 (𝑉 𝑈 𝑈 𝑃)
5.3.1.  Step 1–4: download VUUP
Once the encapsulation is done (see Section 5.2), CDA retrieves the 
𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿, and uses the URL to obtain a valid VUUP (see step 2.2 in 
Fig. 27 and Table 12). CDA also guarantees that the content of the VUUP 
is valid. For this sub-problem, CDA has a starting context because its ini-
tiation task is in a previous sub-problem (see Section 5.2.1). Order Cloud 
Service and the Vehicle Cloud Service also have starting contexts, which 
respectively contain the 𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿 and VUUP for the update round (see 
Section 5.2.6 and 5.2.7). Note that the ﬁrst steps of this sub-problem, 
steps 1.1 and 1.2 in Fig. 27 and Table 12, are the same as the last steps 
for the previous sub-problem (see Section 5.2.7).
𝑆 ={𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿, 𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠,
𝐷𝐾𝑀 𝐾𝑒𝑦 , 𝐼𝐾𝑀 𝐾𝑒𝑦 , 𝑀𝐾𝑀 𝐾𝑒𝑦 , 𝑆𝐾𝐴 𝐾𝑒𝑦 , 𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦,
𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑃 𝐷𝐴 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑃 𝐼𝐴𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑃 𝑆𝐴 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦,
𝑅𝑜𝑜𝑡𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦}
 ={(𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿, 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒𝐶𝑙𝑜𝑢𝑑𝑆𝑒𝑟𝑣𝑖𝑐𝑒 ), (𝑉 𝑈 𝑈 𝑃 , 𝑉 𝐶𝑀 ),
(𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝑃 𝐷𝐴 ), (𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝑃 𝐼𝐴 ),
(𝐷𝐾𝑀, 𝑃 𝐷𝐴 ), (𝐼𝐾𝑀, 𝑃 𝐼𝐴 ), (𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ), (𝑃 𝐷𝐴𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ),
(𝑃 𝐼𝐴𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ), (𝑅𝑜𝑜𝑡𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 )}
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne 𝑆,  and the partial order 
(𝓁) = 𝓁𝑖 < 𝓁𝑖+1 for 1 ≤ 𝑖 ≤ 4 with the following labels:
𝓁1: Order Cloud Service has sent the signed 𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿.
𝓁2: CDA has validated the 𝑉 𝑈 𝑈 𝑃𝑈 𝑅𝐿.
𝓁3: Vehicle Cloud Service has sent the signed VUUP.
𝓁4: Consumer Local Storage has stored the signed VUUP.
𝓁5: CDA has validated Download Instructions, DKM, Installation Instruc-
tions, and IKM.
Computers & Security 161 (2026) 104751 
20
````

## PDF page 21

````text
M.S. Hagen et al.
Fig. 26. Using the speciﬁcations of the decapsulation stage provided by Strandberg et al. (2021a, Sec. 4.2), we present the following division of sub-problems.
Fig. 27. Diagram of the sub-problem Download VUUP.
Computers & Security 161 (2026) 104751 
21
````

## PDF page 22

````text
M.S. Hagen et al.
Fig. 28. Diagram of the sub-problem Download Software Files.
5.3.2.  Step 5–9: download software ﬁles
CDA requests CSA to associate master keys in DKM to speciﬁc trusted 
applications within the Trusted Execution Environment (TEE). This is 
followed by the decryption of the Download Instructions  on behalf of 
CDA. Then CDA uses the download instructions to retrieve the software 
from Software Repository (see step 9.1 in Fig. 28 and Table 13). For 
this sub-problem, CDA and Consumer Local Storage have starting con-
texts because their respective initiation and listening tasks are included 
in previous sub-problems (see Sections 5.2.1 and 5.3.1). CDA’s starting 
context contains the signed DKM, 𝑃 𝐷𝐴𝐶𝑒𝑟𝑡 , 𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 , and the signed 
and encrypted Download Instructions (see Section 5.3.1).
𝑆 ={𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒, 𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝐷𝐾𝑀 𝐾𝑒𝑦 , 𝑆𝐾𝐴 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 ,
𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑃 𝐷𝐴 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦,
𝑅𝑜𝑜𝑡𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦}
 ={(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒, 𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟 ), (𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝑃 𝐷𝐴 ),
(𝐷𝐾𝑀, 𝑃 𝐷𝐴 ), (𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ), (𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ),
(𝑃 𝐷𝐴𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ), (𝑅𝑜𝑜𝑡𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 )}
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne 𝑆, , and the partial order 
(𝓁) = 𝓁𝑖 < 𝓁𝑖+1 for 1 ≤ 𝑖 ≤ 5 with the following labels:
𝓁1: CSA has associated the DKM.
𝓁2: CSA decrypts the Download Instructions.
𝓁3: CDA has received the decrypted Download Instructions.
𝓁4: Software Repository has sent 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 .
𝓁5: Consumer Local Storage has stored 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 .
𝓁6: CDA has validated 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 .
Table 13 
Communication scheme for the sub-problem Download Software 
Files. Note that the 𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 is sent to CSA in step 5, so that CSA 
has access to the certiﬁcate in step 17 (see Section 5.3.5) when it 
needs to validate software signatures (Strandberg, 2024).
 (5) 𝐶𝐷𝐴 → 𝐶𝑆𝐴 [𝐷𝐾𝑀 ]𝑃 𝐷𝐴 ‖ 𝑃 𝐷𝐴𝐶𝑒𝑟𝑡
‖ 𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡
 (6.4) 𝐶𝑆𝐴 → 𝐶𝐷𝐴 𝑆𝑢𝑐𝑐𝑒𝑠𝑠 (𝐷𝐾𝑀 )
 (7) 𝐶𝐷𝐴 → 𝐶𝑆𝐴 [𝑆𝑦𝑚𝐸𝑛𝑐 (
𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠,
𝐷𝐾𝑀 𝐾𝑒𝑦 )]𝑃 𝐷𝐴
 (8.3) 𝐶𝑆𝐴 → 𝐶𝐷𝐴 𝐷𝑜𝑤𝑛𝑙𝑜𝑎𝑑𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠
 (9.1) 𝐶𝐷𝐴 → 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑅𝑒𝑝𝑜𝑠𝑖𝑡𝑜𝑟𝑦 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑈 𝑅𝐿
 (9.2) 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝑅𝑒𝑝𝑜𝑠𝑖𝑡𝑜𝑟𝑦 → 𝐶𝐷𝐴 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑
 (9.3) 𝐶𝐷𝐴 → 𝐶𝑜𝑛𝑠𝑢𝑚𝑒𝑟𝐿𝑜𝑐𝑎𝑙𝑆𝑡𝑜𝑟𝑎𝑔𝑒 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑
 (9.4) 𝐶𝑜𝑛𝑠𝑢𝑚𝑒𝑟𝐿𝑜𝑐𝑎𝑙𝑆𝑡𝑜𝑟𝑎𝑔𝑒 → 𝐶𝐷𝐴 𝑆𝑢𝑐𝑐𝑒𝑠𝑠 (𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒)
5.3.3.  Step 10–14: decrypt installation instructions
On behalf of CIA, CSA initiates the IKM, followed by the decryp-
tion of Installation Instructions (see steps 12.5 and 14.3 in Fig. 29 and 
Table 14). For this sub-problem, CDA and CSA have starting contexts be-
cause their respective initiation and listening tasks are run in previous 
sub-problems (see Section 5.3.1 and 5.3.2). CDA’s starting context con-
tains 𝑃 𝐼𝐴𝐶𝑒𝑟𝑡 , the signed IKM, and the signed and encrypted Installation 
Instructions (see Section 5.3.1).
𝑆 ={𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝐼𝐾𝑀 𝐾𝑒𝑦 , 𝑀𝐾𝑀 𝐾𝑒𝑦 , 𝑆𝐾𝐴 𝐾𝑒𝑦 ,
𝑃 𝐼𝐴𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑃 𝑆𝐴 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑅𝑜𝑜𝑡 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦}
 ={(𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝑃 𝐼𝐴 ), (𝐼𝐾𝑀, 𝑃 𝐼𝐴 ), (𝑃 𝐼𝐴𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ),
(𝑅𝑜𝑜𝑡𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 )}
Computers & Security 161 (2026) 104751 
22
````

## PDF page 23

````text
M.S. Hagen et al.
Fig. 29. Diagram of the sub-problem Decrypt Installation Instructions.
Table 14 
Communication scheme for the sub-problem Decrypt 
Installation Instructions.
 (10) 𝐶𝐷𝐴 → 𝐶𝐼𝐴 [𝑆𝑦𝑚𝐸𝑛𝑐 (
𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠,
𝐼𝐾𝑀 𝐾𝑒𝑦 )]𝑃 𝐼𝐴
‖ [𝐼𝐾𝑀 ]𝑃 𝐼𝐴 ‖ 𝑃 𝐼𝐴𝐶𝑒𝑟𝑡
 (11.6) 𝐶𝐼𝐴 → 𝐶𝑆𝐴 [𝐼𝐾𝑀 ]𝑃 𝐼𝐴 ‖ 𝑃 𝐼𝐴𝐶𝑒𝑟𝑡
 (12.5) 𝐶𝑆𝐴 → 𝐶𝐼𝐴 𝑆𝑢𝑐𝑐𝑒𝑠𝑠 (𝐼𝐾𝑀 )
 (13.1) 𝐶𝐼𝐴 → 𝐶𝑆𝐴 [𝑆𝑦𝑚𝐸𝑛𝑐 (
𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠,
𝐼𝐾𝑀 𝐾𝑒𝑦 )]𝑃 𝐼𝐴
 (14.3) 𝐶𝑆𝐴 → 𝐶𝐼𝐴 𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠
Table 15 
Communication scheme for the sub-problem 
Setup Installation Environment.
 (15.4) 𝐶𝐼𝐴 → 𝐶𝑆𝐴 [𝑀𝐾𝑀 ]𝑃 𝑆𝐴 ‖ 𝑃 𝑆𝐴𝐶𝑒𝑟𝑡
 (16.4) 𝐶𝑆𝐴 → 𝐶𝐼𝐴 𝑆𝑢𝑐𝑐𝑒𝑠𝑠 (𝑀𝐾𝑀 )
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne 𝑆,  and the partial order 
(𝓁) = 𝓁𝑖 < 𝓁𝑖+1 for 1 ≤ 𝑖 ≤ 3 with the following labels:
𝓁1: CIA initiates oﬄine mode.
𝓁2: CSA associates the IKM session key with its policy.
𝓁3: CSA decrypts the Installation Instructions.
𝓁4: CIA receives the decrypted Installation Instructions.
5.3.4.  Step 15–16: setup installation environment
On behalf of CIA (see Step 15.4 in Fig. 30 and Table 15), CSA sets up 
an installation environment using the MKM. Afterwards, CSA is ready 
to decrypt software and unlock the ECUs (see Section 5.3.5). For this 
sub-problem, CSA and CIA have starting contexts because their listen-
ing tasks are run in previous sub-problems (see Section 5.3.2 and 5.3.3 
respectively). CIA’s starting context has access to a set of decrypted In-
stallation Instructions  (see Section 5.3.3).
𝑆 ={𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝑀𝐾𝑀 𝐾𝑒𝑦 , 𝑆𝐾𝐴 𝐾𝑒𝑦 , 𝑃 𝑆𝐴 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦,
𝑅𝑜𝑜𝑡𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦}
 ={(𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛𝐼𝑛𝑠𝑡𝑟𝑢𝑐𝑡𝑖𝑜𝑛𝑠, 𝑃 𝐼𝐴 ), (𝑆𝐾𝐴, 𝑃 𝑆𝐴 ), (𝑀𝐾𝑀, 𝑃 𝑆𝐴 ),
(𝑃 𝑆𝐴𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡), (𝑅𝑜𝑜𝑡𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡)}
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne 𝑆,  and the partial order 
(𝓁) = 𝓁𝑖 < 𝓁𝑖+1 for 1 ≤ 𝑖 ≤ 2 with the following labels:
𝓁1: CIA validates MKM and SKA.
𝓁2: CSA associated the MKM keys with their policy.
𝓁3: CIA receives MKM status from CSA.
5.3.5.  Step 17: stream update to ECU
The goal of this sub-problem is to stream software updates to ECUs. 
This can mainly be divided into two processes; ﬁrst, an ECU needs to be 
unlocked via a challenge-response schema, i.e., security access. The CSA 
solves the unlocking on behalf of CIA (see step 17.1 – 17.9 in Fig. 31 and 
Table 16). Second, the software is transmitted to the ECU from CIA, after 
it has been decrypted by the CSA. The software signature is validated, 
and depending on whether the software was successfully installed or 
not, a status message is sent to CIA (see steps 17.12 – 17.21). These two 
steps are then repeated to install diﬀerent software on diﬀerent ECUs
(Strandberg et al., 2021a, Fig. 4). However, as mentioned in
Section 4.2.5 we only consider the update of one single ECU for one 
occasion.
For this sub-problem, Consumer Local Storage, CSA, and CIA have 
starting contexts because their respective initiation and listening tasks 
are run in previous sub-problems (see Section 5.3.1 to 5.3.3). Consumer 
Local Storage’s starting context contains 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 . CSA’s starting 
context contains 𝑀𝐾𝑀 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦 , 𝑀𝐾𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 and 𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 . 
CIA’s starting context contains 𝑆𝐾𝐴 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦 , 𝑆𝐾𝐴 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 , 
𝑀𝐾𝑀 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦 and 𝑀𝐾𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 .
𝑆 ={𝑆𝐾𝐴 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 , 𝑆𝐾𝐴 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦 , 𝑀𝐾𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 ,
𝑀𝐾𝑀 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦 , 𝑉 𝑒ℎ𝑖𝑐𝑙𝑒 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦,
𝑉 𝐶𝑀 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦, 𝑅𝑜𝑜𝑡 𝑃 𝑟𝑖𝑣𝑎𝑡𝑒𝐾𝑒𝑦}
 ={(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒, 𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟 ), (𝑆𝐾𝐴 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 , 𝑃 𝑆𝐴 ),
(𝑆𝐾𝐴 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦 , 𝑃 𝑆𝐴 ), (𝑀𝐾𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 , 𝑃 𝑆𝐴 ),
(𝑀𝐾𝑀 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦 , 𝑃 𝑆𝐴 ), (𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟 𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ), (𝑉 𝐶𝑀 𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 ),
(𝑅𝑜𝑜𝑡𝐶𝑒𝑟𝑡 , 𝑅𝑜𝑜𝑡 )}
To derive the speciﬁc sub-problem requirements from the system 
requirements (see Section 3.5), we deﬁne 𝑆,  and the partial or-
der (𝓁) = { 𝓁1 < 𝓁2, < 𝓁3 < 𝓁4 < 𝓁9, 𝓁5 < 𝓁6, < 𝓁7 < 𝓁8 < 𝓁9}. In other 
words, both sequences 𝓁1−4 and 𝓁5−8 happen before 𝓁9 but can be exe-
cuted concurrently.
Computers & Security 161 (2026) 104751 
23
````

## PDF page 24

````text
M.S. Hagen et al.
Fig. 30. Diagram of the sub-problem Setup Installation Environment.
Fig. 31. Diagram of the sub-problem Stream Update to ECU.
𝓁1: ECU generates challenge.
𝓁2: CIA forwards the challenge to CSA.
𝓁3: CSA responds to the challenge.
𝓁4: ECU accepts the challenge.
𝓁5: Consumer Local Storage sends 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 to CIA.
𝓁6: CIA receives the 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 from Consumer Local Storage.
𝓁7: CIA sends the 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑 and 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦 to CSA.
𝓁8: CSA decrypts software.
𝓁9: ECU installs software.
6.  Methods
We present the methods for simulating our assumptions and system 
settings (see Section 3) in ProVerif. Furthermore, we outline the methods 
used to model our requirements and provide a summary of the veriﬁ-
cation results. We also formally demonstrate our proofs for intra-round 
uniqueness and termination, i.e., System-level Requirements 3.5.4 and 
3.5.6.
6.1.  Simulation of cryptographic primitives in ProVerif
In this section, the simulation of cryptographic primitives is de-
scribed.
6.1.1.  Unauthenticated symmetric encryption
Blanchet et al. (2018) illustrates an example of unauthenticated 
symmetric encryption, as seen in Listing 6.1, by deﬁning functions 
for symmetric encryption senc and symmetric decryption sdec. Both 
functions take arguments of a bitstring (a built-in type) and a key. 
Note that key is a user-deﬁned type that represents symmetric keys. 
The functions senc and sdec output the ciphertext and plaintext, 
respectively. The equations on lines 4 and 5 describe the relationship 
between the functions senc and sdec, where m is the message and
k is the key. These equations ensure that whenever the algorithm 
decrypts some data, sdec outputs the original plaintext if and only if 
the same key was used during encryption and the ciphertext has not 
been modiﬁed. Otherwise, it outputs some arbitrary data.
Listing 6.1: Unauthenticated symmetric encryption (Blanchet et al., 
2018, Sec. 4.2.2).
6.1.2.  Authenticated symmetric encryption
The authenticated encryption in Listing 6.2 ensures that the same 
key is used for encryption and decryption and that modiﬁed ciphertexts 
Computers & Security 161 (2026) 104751 
24
````

## PDF page 25

````text
M.S. Hagen et al.
Table 16 
Communication scheme for the sub-problem Stream Update to ECU. 
Note that this sub-problem can be repeated (Strandberg et al., 
2021a, Fig.4), and therefore 𝑆𝐾𝐴 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦
, 𝑆𝐾𝐴 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦
 and 
𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒 might refer to diﬀerent keys and software for diﬀerent 
iterations.
 (17.1) 𝐶𝐼𝐴 → 𝐸𝐶𝑈 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝐸𝐶𝑈 )
 (17.3) 𝐸𝐶𝑈 → 𝐶𝐼𝐴 𝐸𝐶𝑈 𝐶ℎ𝑎𝑙𝑙𝑒𝑛𝑔𝑒
 (17.4) 𝐶𝐼𝐴 → 𝐶𝑆𝐴 𝐸𝐶𝑈 𝐶ℎ𝑎𝑙𝑙𝑒𝑛𝑔𝑒
‖ 𝐴𝑢𝑡ℎ𝑆𝑦𝑚𝐸𝑛𝑐 (
𝑆𝐾𝐴 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦
,
𝑀𝐾𝑀 𝑆𝑒𝑐𝑢𝑟𝑖𝑡𝑦𝐴𝑐𝑐𝑒𝑠𝑠 𝐾𝑒𝑦
)
 (17.7) 𝐶𝑆𝐴 → 𝐶𝐼𝐴 𝐸𝐶𝑈 𝐶ℎ𝑎𝑙𝑙𝑒𝑛𝑔𝑒 −𝑅𝑒𝑠𝑝𝑜𝑛𝑠𝑒
 (17.8) 𝐶𝐼𝐴 → 𝐸𝐶𝑈 𝐸𝐶𝑈 𝐶ℎ𝑎𝑙𝑙𝑒𝑛𝑔𝑒 −𝑅𝑒𝑠𝑝𝑜𝑛𝑠𝑒
 (17.9) 𝐸𝐶𝑈 → 𝐶𝐼𝐴 𝐸𝐶𝑈 𝑈 𝑛𝑙𝑜𝑐𝑘𝑒𝑑
 (17.10) 𝐶𝐼𝐴 → 𝐶𝑜𝑛𝑠𝑢𝑚𝑒𝑟𝐿𝑜𝑐𝑎𝑙𝑆𝑡𝑜𝑟𝑎𝑔𝑒 𝑅𝑒𝑞𝑢𝑒𝑠𝑡(𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒)
 (17.11) 𝐶𝑜𝑛𝑠𝑢𝑚𝑒𝑟𝐿𝑜𝑐𝑎𝑙𝑆𝑡𝑜𝑟𝑎𝑔𝑒 → 𝐶𝐼𝐴 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑
 (17.12) 𝐶𝐼𝐴 → 𝐶𝑆𝐴 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐸𝑛𝑐𝑎𝑠𝑒𝑑
‖ 𝐴𝑢𝑡ℎ𝑆𝑦𝑚𝐸𝑛𝑐 (
𝑆𝐾𝐴 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦
,
𝑀𝐾𝑀 𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒𝐾𝑒𝑦
)
 (17.16) 𝐶𝑆𝐴 → 𝐶𝐼𝐴 [𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒]𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟
 (17.17) 𝐶𝐼𝐴 → 𝐸𝐶𝑈 [𝑆𝑜𝑓 𝑡𝑤𝑎𝑟𝑒]𝑆𝑢𝑝𝑝𝑙𝑖𝑒𝑟
 (17.21) 𝐸𝐶𝑈 → 𝐶𝐼𝐴 𝐸𝐶𝑈 𝐼𝑛𝑠𝑡𝑎𝑙𝑙𝑎𝑡𝑖𝑜𝑛 −𝑆𝑡𝑎𝑡𝑢𝑠
are detected. In ProVerif, we model this by deﬁning the decryption as a 
destructor through the reserved word reduc (Blanchet et al., 2018, Sec. 
3.1). If the mentioned abnormalities are detected during the decryption, 
ProVerif blocks. Alternatively, the authSdec: let m = authSdec(c) in 
P else Q syntax can be used, such that process P is run if decryption 
succeeded and Q is run on failure. If else Q is omitted, then the process
P terminates on failure.
To clarify, the behavior of the destructor is speciﬁed through 
reduction rules. These can be expressed with reduc forall, which 
introduces universally quantiﬁed rewrite rules. In particular, the rule 
in Listing 6.2 means: for all keys k and messages m, decrypting a 
ciphertext produced by authSenc(m, k) with the same key k yields the 
original message m. In other words, reduc forall tells ProVerif how to 
symbolically simplify terms when the left-hand side pattern matches. If 
no rule applies (e.g., due to a wrong key or a tampered ciphertext), the 
reduction does not occur, and the process either blocks or executes the 
else branch.
Listing 6.2: Authenticated symmetric encryption (Blanchet et al., 
2018, Sec. 3.1.2).
6.1.3.  Asymmetric encryption
Asymmetric encryption (see Listing 6.3) is similar to authenticated 
symmetric encryption. The main diﬀerence is in the consideration of 
key pairs. In ProVerif, the keypair is modeled such that the public key 
can be retrieved from the private key, but not the other way around 
(Blanchet et al., 2018). Also, a message decrypted with a private key 
must have been encrypted with the corresponding public key.
Listing 6.3: Asymmetric encryption (Blanchet et al., 2018, Sec. 
3.1.2).
6.1.4.  Hash function
The hash function (see Listing 6.4) takes a bitstring as input and 
outputs an arbitrary bitstring, and has no associated destructors or 
equations (Blanchet et al., 2018, Sec. 4.2.5). By excluding destructors 
and equations, the hash function resembles a random oracle model, 
making it impossible to reverse the hash to obtain the original value.
Listing 6.4: Hash function (Blanchet et al., 2018, Sec. 4.2.5).
6.1.5.  Digital signature
The modeling of digital signatures can be more complex in compar-
ison to other cryptographic primitives. Blanchet et al. (2018) describe 
a method to simulate the signing function. It is modeled as a function 
that takes a message of type bitstring and a signing private key of 
type sskey as input and outputs the signed message as a bitstring
(see Listing 6.5). A reducer is used to validate the authenticity of a 
signed message. The reducer is speciﬁed to pattern match on the correct 
private key, similar to how asymmetric encryption is simulated.
Listing 6.5: Digital signatures schema presented in the ProVerif 
manual (Blanchet et al., 2018, Sec. 3.1.2.).
However, UniSUF requires a more complex signing schema, since 
data signing in UniSUF considers multiple steps and messages. There-
fore, the previously stated method of signing function fails to capture 
all our use cases.
We specify a more complex signing schema (see Listing 6.6). This 
schema allows for building a signature step-by-step:
• The sgnHash is used to sign a hash.
• The createSgn function takes the signed hash of a message and ap-
pends it to the message.
• The validateSgn function checks that a properly signed message 
contains the message and the signed hash of the message.
• The equation allows the more traditional sgn signing function to be 
used interchangeably with createSgn.
In summary, sgnHash and createSgn are used to properly model 
the signing process in UniSUF, while sgn serves as a shorthand to 
create signatures.
Listing 6.6: Digital signatures (Blanchet et al., 2018, Sec. 3.1.2).
6.1.6.  Certiﬁcates
For certiﬁcates, we use a simpliﬁed version of the implementation 
presented by Wang (2024, Appendix A.1). On line 2 (see Listing 6.7), 
the createCert function outputs a certiﬁcate from a signing public key 
and a signing private key. We deﬁne two destructors validateCert and
getCert for the function createCert. The destructor validateCert
validates whether the public key corresponds to the entity that issued 
the certiﬁcate, and outputs the holder’s public key if and only if this 
Computers & Security 161 (2026) 104751 
25
````

## PDF page 26

````text
M.S. Hagen et al.
validation passes. The destructor getCert is similar to validateCert, 
except that getCert does not validate the certiﬁcate.
Listing 6.7: Certiﬁcates (Wang, 2024, Appendix A.1).
6.2.  Representing requirements in ProVerif
ProVerif allows assertions of the system properties that the model 
must fulﬁll. All such assertions are declared using the query keyword 
(Blanchet et al., 2018). In this section, we explain our methods for spec-
ifying the security requirements of UniSUF in ProVerif.
6.2.1.  Modeling conﬁdential secrets
One of the main features of ProVerif is the ability to verify the 
secrecy of the variables (Blanchet et al., 2018). For secrecy queries, 
such as query attacker(new x)., ProVerif will attempt to prove that 
there exists no reachable state in which the attacker can access the 
local variable x. This query is a shorthand for not attacker(new 
x)., which means the query will output true if there is no state 
where the attacker can obtain the secret. More complex queries can 
also be created. We use the signature function in Section 6.1.5 as 
an example: query attacker(sgn(new x, new ssk)). This checks 
that x signed with the private key ssk cannot be learned by the
adversary.
6.2.2.  Modeling integrity of handling events
ProVerif allows users to deﬁne events using the keyword event
(Blanchet et al., 2018, Sec. 3.2.2). These user events represent our 
handling events, with the event’s name serving as the label (𝓁). 
Also, data can be associated with user events, as shown in lines 
1–3 in Listing 6.8, thereby representing the cryptographic materials 
(𝑑) in the handling events. The update round identiﬁer (𝑟) is also 
passed in as data to the user events. By using the same 𝑟 for all 
events, we ensure that the execution stays the same during the 
update round. However, 𝑑 is speciﬁed for each handling event in the
execution.
Listing 6.8: Modeling integrity of handling events in ProVerif. Line 
6 asserts that event C is reachable. The nested correspondence assertion 
in line 7 speciﬁes that if the event C has happened, then event B must 
have occurred at an earlier time, and event A must have happened 
before event B.
The integrity of handling events requires that handling events are ex-
ecuted according to a speciﬁed partial order. ProVerif correspondence 
assestions (Blanchet et al., 2018, Sec. 3.2.2) represents this requirement 
because they specify relationships between the events ensuring they 
occur in the desired order. For example, the assertion event(e1) ==> 
event(e2) states that whenever event e1 has occurred, e2 must have 
occurred previously.
Correspondence assertions can be extended to model a chain of 
events by using nested correspondence assertions (Blanchet et al., 2018, 
Sec. 4.3.1). The nested correspondence assertion in Listing 6.8 speciﬁes 
that if event C has occurred, then event B must have occurred previously, 
and event A must have occurred before B. Note that line 6 is a reacha-
bility query that checks if the event C is reachable. If event C is never 
reached, then the entire nested correspondence assertion is vacuously 
true and, therefore, not meaningful. That is, any system will meet the 
requirement as long as it never executes C.
The partial order of handling events can be modeled by creating 
diﬀerent queries for chains of correspondence assertions. Lines 1 and 
2 in Listing 6.9 give an example of two independent sequences that 
can occur concurrently: C must have occurred before B and E must 
have occurred before D. Additionally, line 3 in Listing 6.9 illustrates 
a method for asserting that multiple events have occurred before a 
speciﬁc event (Blanchet et al., 2018, Sec. 4.3.1). By linking the events 
using conjunctions, the listed events must have happened before the 
target event but in no speciﬁc order. This enables modeling concurrent 
events in a sequence of events.
Listing 6.9: Code example of partially ordered events being modeled 
in ProVerif (Blanchet et al., 2018, Sec. 4.3.1). Note that declarations of 
events are excluded to avoid clutter.
6.2.3.  Modeling integrity of cryptographic materials
The integrity of cryptographic materials requires that the materials 
being processed remain the same during a sub-problem (see Section 3.5). 
This can be modelled by extending the approach used for the integrity 
of handling events (see Section 6.2.2). By using correspondence asser-
tions, we model the relationships between cryptographic materials that 
are consumed by diﬀerent handling events. Because we look at relation-
ships, we can verify that the materials remain unchanged even as they 
are involved in various cryptographic transformations.
The code snippet in Listing 6.10 demonstrates this approach. Line 
3 speciﬁes that the cryptographic materials cm have not been modiﬁed 
between the events. Additionally, by looking at the signing function
sgn (see Section 6.1.5) and the private key ssk, we can see that the cm
was signed by a speciﬁc private key. Namely, the key belonging to the 
public key we specify in A and B: pk(ssk).
Listing 6.10: Modeling integrity of cryptographic materials. The 
assertion veriﬁes that if event C occurs (cm is encrypted and then 
signed), then event B must have occurred earlier (cm was encrypted), 
and event A must have happened even earlier (the original unencrypted
cm was available).
Because we divide UniSUF into sub-problems (see Section 5), there 
are assertions where we need cryptographic materials that are not used 
in the sub-problem. For example, some data could have been previously 
signed in another sub-problem. In that case, we need to create the sig-
nature with a private key only available during the system setup (see 
Section 6.3.1), but not for any entities in the sub-problem. We create a 
special event started(r, d). that is executed during the system setup 
and contains cryptographic materials (𝑑) not used in the sub-problem. 
This event allows us to make assertions with these materials.
As explained in Section 6.2.2 and in this section, both integrity re-
quirements can be speciﬁed using nested correspondence assertions. 
Therefore, we use a single nested correspondence assertion to spec-
ify the requirements for both handling events and the cryptographic
materials.
Computers & Security 161 (2026) 104751 
26
````

## PDF page 27

````text
M.S. Hagen et al.
Table 17 
Summary of mapping from system-level requirements to ProVerif speciﬁcations 
and the corresponding veriﬁcation results.
Requirement
(Section 3.5)
ProVerif formulation (Section 6.2.1 to 6.2.4) Result
Conﬁdential 
Secrets (Req. 
3.5.1)
Secrecy queries, e.g., query attacker(new S), for 
all conﬁdential materials S, such as cryptographic 
keys and software updates.
Veriﬁed
Integrity of 
Cryptographic 
Materials (Req. 
3.5.2)
The mapping is similar to that of Integrity of 
Handling Event, but each event is extended with 
parameters specifying the expected cryptographic 
materials, e.g., event(e_i(d_1,…,d_j)), for all 
handling events and cryptographic materials 
{d_1,…,d_j} speciﬁed.
Veriﬁed
Inter-Round 
Uniqueness (Req. 
3.5.3)
Correspondence assertions to check that no two 
distinct rounds produce the same data, e.g.,
event(e_i(r_1, d)) && event(e_i(r_2, d)) 
==> r_1 == r_2, for any pair of rounds r_1 and
r_2, some event e_i, and all produced materials d
in the current sub-problem.
Veriﬁed
Intra-Round 
Uniqueness (Req. 
3.5.4)
Not veriﬁed using ProVerif. See proof in 
Section 6.5.
Proven
Integrity of 
Handling Event
(Req. 3.5.5)
Reachability queries, e.g., event(e_1), and 
correspondence assertions using event queries, 
e.g., event(e_1) ==> … ==> event(e_j), for all 
handling events {e_1,…,e_j} speciﬁed.
Veriﬁed
Termination
(Req. 3.5.6)
Not veriﬁed using ProVerif. See proof in 
Section 6.6.
Proven
6.2.4.  Modeling inter-round uniqueness
Informally, inter-round uniqueness means that no two distinct 
update rounds produce the same data. We can verify this property 
in ProVerif using correspondence assertions, similar to the approach 
used by Wang (2024). Listing 6.11 demonstrates how the inter-round 
uniqueness property is expressed in ProVerif. In this example, line 
2 speciﬁes a precondition that checks whether both instances of the 
event A are reachable. Since both instances of A produce the same data, 
they must originate from the same update round. Consequently, the 
assertion on line 3 requires that if both events are reachable, they must 
have occurred within the same update round.
Listing 6.11: Code example of the inter-round uniqueness query for 
event A.
6.2.5.  Veriﬁcation summary
Table 17 summarizes the mapping between each system-level re-
quirement from Section 3.5 and the corresponding ProVerif artifacts 
used for veriﬁcation, along with the outcomes obtained.
To assess the computational overhead introduced by our formal veri-
ﬁcation model, we measured the veriﬁcation time for each sub-problem 
described in Section 5. The experiments were conducted on a Dell 
Latitude 5450 laptop using ProVerif 2.05. For each sub-problem, we 
recorded the average runtime of the ProVerif process over 50 repeated 
runs, discarding the maximum and minimum values. The resulting veri-
ﬁcation times are summarized in Table 18. Notably, verifying the entire 
set of sub-problems requires about two seconds. As discussed in Sec-
tion 1.2, the formal veriﬁcation overhead occurs exclusively at design 
time and is therefore incurred only once. 
6.3.  Simulation of system settings and assumptions
We describe the techniques for simulating the assumptions listed in 
Section 3.
Table 18 
ProVerif veriﬁcation time in milliseconds for each of the three 
main problems (e.g., preparation, encapsulation, and decapsula-
tion) and their respective sub-problems, see Section 5. As men-
tioned in Section 1.2, the veriﬁcation overhead occurs only at 
design time.
 Task  Sub-problem  Time [ms]  % of Total
 Preparation  Step 1–4 31 ± 1  1.47 %
 Preparation  Step 5–6 21 ± 1  1.00 %
 Preparation Total 52 ± 2  2.47 %
 Encapsulation  Step 1–2 19 ± 1  0.90 %
 Encapsulation  Step 3 58 ± 1  2.76 %
 Encapsulation  Step 4 58 ± 1  2.76 %
 Encapsulation  Step 5 and 7 605 ± 10  28.75 %
 Encapsulation  Step 6 56 ± 2  2.66 %
 Encapsulation  Step 8 497 ± 10  23.62 %
 Encapsulation  Step 9–11 17 ± 1  0.81 %
 Encapsulation Total 1311 ± 27  62.31 %
 Decapsulation  Step 1–4 314 ± 6  14.92 %
 Decapsulation  Step 5–9 129 ± 3  6.13 %
 Decapsulation  Step 10–14 112 ± 2  5.32 %
 Decapsulation  Step 15–16 29 ± 1  1.38 %
 Decapsulation  Step 17 156 ± 3  7.41 %
 Decapsulation Total 741 ± 14  35.22 %
 Total 2104 ± 43  100 %
6.3.1.  Setting up cryptographic materials and starting contexts
As mentioned in Section 4.2, we consider a system with a single 
producer responsible for producing updates for multiple vehicles. Ad-
ditionally, vehicles occasionally need to update their software with the 
latest versions, i.e., each vehicle can be updated multiple times. While 
some of the cryptographic materials we identify in Section 4.1 are used 
for multiple updates, others are ephemeral, i.e., they can only be used 
during their designated update round. Next, we show how to simulate 
the relationships between update rounds and cryptographic materials.
We present the Mapping Tree in Fig. 32, which is a tree consist-
ing of diﬀerent processes. The root process invokes multiple vehicles in 
its child processes setupVehicle, and each vehicle has multiple update 
rounds (invoked in the child process setupUpdateRound). In each pro-
cess, we create cryptographic materials. Because the materials for each 
sub-problem vary, we create a tree for each sub-problem. Additionally, 
the sub-problems related to software preparation (see Section 5.1) do 
not consider vehicles. Therefore, setupVehicle is not included for these 
sub-problems. Instead, process directly invokes setupUpdateRound. More-
over, for Secure Software Files (see Section 5.1.1) and Order Initiation (see 
Section 5.2.1), setupUpdateRound is omitted. This is because these sub-
problems contain the initiation task, meaning the update round of the 
current execution has not been initiated (see Section 4.3).
In the root process, we create the software supplier certiﬁcate and 
all producer certiﬁcates because these are used in all update rounds. 
However, the vehicle certiﬁcate is only used in update rounds for its 
vehicle. Therefore, this certiﬁcate is created in setupVehicle. All other 
cryptographic materials are created in setupUpdateRound because they 
are only used in a single update round.
Each process passes down its cryptographic materials to its children 
processes. Therefore, setupUpdateRound can access cryptographic mate-
rials from setupVehicle and process, while setupVehicle can access materi-
als from the root process.
6.3.2.  Mapping starting contexts to cryptographic materials
As mentioned in Section 4.3, an entity participating in a sub-
problem can have a starting context. This occurs when the entity 
has previously run either the initiation or listening task for another 
sub-problem in the same update round. We, therefore, extend our 
mapping tree from Section 6.3.1 to account for starting contexts
(see Fig. 33).
All producer and software repository entities with no starting con-
text are invoked by process. Therefore, they only have access to the
Computers & Security 161 (2026) 104751 
27
````

## PDF page 28

````text
M.S. Hagen et al.
Fig. 32. Mapping Tree creates multiple update rounds for each vehicle. The tree also ensures that cryptographic materials are used in their assigned update round.
Fig. 33. Extension of the mapping tree in Fig. 32. This tree invokes the starting contexts for entities in the tree’s sub-problem. The entities with starting contexts 
receive them when they are invoked by the tree contexts.
cryptographic materials used in all update rounds, i.e., they cannot ac-
cess materials coupled to a vehicle or update round. Consumer entities 
with no starting context also have access to vehicle-speciﬁc materials 
and are therefore invoked by setupVehicle.
An entity with a starting context is invoked by setupUpdateRound. 
These entities can access the cryptographic materials created for the 
update round. We make sure to specify the materials in accordance with 
Section 5, such that only materials previously created in previous sub-
problems are available.
Note that we create 𝑣𝑖𝑑 and 𝑡𝑒 (see Section 3.4) in setupVehicle and 
setupUpdateRound respectively. This allows us to separate the diﬀerent 
update rounds from each other.
Computers & Security 161 (2026) 104751 
28
````

## PDF page 29

````text
M.S. Hagen et al.
6.3.3.  ProVerif simulation of the mapping tree with update rounds
ProVerif uses a single main process, deﬁned with the reserved word
process, and sub-processes can be deﬁned as macros by using the 
reserved word let (Blanchet et al., 2018, Sec. 3.1). We use these two 
reserved words to implement our mapping tree (see Fig. 33), as seen in 
Listing 6.12. For easier comprehension, the names of the sub-processes 
follow the mapping tree’s structure.
Listing 6.12: Code example of how entities are instantiated with 
their corresponding data, thereby simulating the update round mapping 
tree in Fig. 33.
Note the exclamation operator, !, in the listing, which in ProVerif 
invokes an unbounded number of replications of a process (Blanchet 
et al., 2018, Sec. 3.1.4). This operator corresponds to the arrows we 
mark with Invokes unbounded amount of processes in our tree. By using 
an unbounded amount of invocation per process, we ensure that each 
vehicle receives multiple updates.
To give an execution of an entity access to the cryptographic ma-
terials discussed in Section 6.3.2, we pass the materials as parame-
ters when invoking the execution. In ProVerif, this is achieved by:
entity_1(cryptographicMaterial) (Blanchet et al., 2018, Sec. 3.1).
Since all public cryptographic materials are available to all, the 
adversary is explicitly made aware of them. To simulate this, we send 
the public material out on a channel that the adversary can read on, as 
such (Blanchet et al., 2018, Sec. 3.1):
Note that this is done for all public cryptographic materials created 
in process, setupVehicle and setupUpdateRound. 
6.3.4.  Reliable communication
We simulate reliable communication in which the receiving-side 
messages are delivered according to the order in which the sender 
fetched them. The session identiﬁer and message sequence number 
are included for all messages. The sequence number is incremented 
for each new message. This simulates a connection establishment and 
ensures the correct ordering of messages.
Listing 6.13: Simulation of reliable communication in ProVerif.
Our simulation is illustrated in Listing 6.13. Alice initiates the ses-
sion by sending a message that includes a session identiﬁer, data, and 
sequence number 1 (line 8). The session identiﬁer tracks the session, 
while the hardcoded sequence number orders messages within it.
In line 14, Bob listens to the ﬁrst message of any session by using 
the ProVerif pattern matching operator (=) (Blanchet et al., 2018, Sec. 
3.1.2). When Bob receives such a message, we check if another execution 
of Bob is already in the session. This is because we use an unbounded 
number of processes (see Section 6.3.3), which means that multiple exe-
cutions of Bob can join the session. To prevent another execution of the 
same process from joining the same session, we adapt Wang’s solution 
(Wang, 2024, Sec. 9.3.2).
Speciﬁcally, in line 3, we set up a table to store the session and the 
process identiﬁers. Then, in lines 16–17, we add the session identiﬁer 
and Bob’s process identiﬁer to the table. We then check if another in-
stance of Bob is already in the session, i.e., if there are at least two 
diﬀerent process identiﬁers for the given session. If so, we abort the ses-
sion establishment process. Otherwise, Bob proceeds to join the session. 
Wang (2024, Sec. 9.3.2) states that this solution works because ProVerif 
schedules the processes such that, at most, one execution is allowed to 
proceed for a given session. Furthermore, ProVerif explores all possible 
schedules, including the schedules in which only a single execution is 
permitted to continue.
6.3.5.  Secure and reliable communication
We enhance the reliable communication channel with security guar-
antees. In ProVerif, based on the Dolev-Yao threat model, the adversary 
has full control over the communication channels (Blanchet et al., 2018, 
Ch. 3). They can freely read, update, or insert channel messages. This 
means messages are vulnerable to eavesdropping and tampering by an 
attacker. To prevent the adversary from reading, updating, or inserting 
channel messages, we declare the channel as private (Blanchet et al., 
2018, Sec. 6.7.4): free c: channel[private].
6.3.6.  Update rounds
We describe how we simulate update rounds.
6.3.7.  Replacing session identiﬁers with update round identiﬁers
We include the update round identiﬁer in all messages, as men-
tioned in Section 3.4. The update round identiﬁer provides context to the
Computers & Security 161 (2026) 104751 
29
````

## PDF page 30

````text
M.S. Hagen et al.
cryptographic materials transmitted in our code and removes the need 
for the session identiﬁers discussed in Section 6.3.4. This is because an 
update round encapsulates multiple peer-to-peer sessions. This change 
is simple to implement. Instead of using session identiﬁers (sessionId), 
we use the update round identiﬁer (see Section 3.4), i.e., VIN and the 
expiration time (vin, expirationTime), or just the expiration time 
(expirationTime).
6.3.8.  Simulating the listening task in ProVerif
As mentioned in Section 4.3, the ﬁrst task of all listeners is the listen-
ing task. We simulate this task so that listeners can discover new update 
rounds. As mentioned in Section 6.3.4, we adapt a solution by Wang 
(2024, Sec. 9.3.2), to hinder multiple executions from working on the 
same session. For update rounds, we do the same, but we use a table 
containing update round identiﬁers instead of session identiﬁers.
Listeners that are considered producer and software repository en-
tities are made aware of the round’s VIN and expiration time, as follows:
In contrast, consumer listeners are already aware of the VIN of their 
vehicle (see Section 3.1). Therefore, consumer listeners only learn the 
expiration time:
Moreover, the equals operator (=), which is used for pattern match-
ing in ProVerif (Blanchet et al., 2018, Sec. 3.1.4), ensures that the con-
sumer listeners only work on update rounds intended for their vehicle.
6.3.9.  Unbounded number of processes in ProVerif and considerations
Using unbounded processes running concurrently in ProVerif 
(Blanchet et al., 2018) means that our update rounds can also occur 
concurrently in our model. However, Strandberg (2024) notes that this 
may not accurately represent reality, where update rounds occur se-
quentially for a given vehicle. The strict sequential update rounds could 
be achieved by allowing a vehicle to update only once. Although this 
would simplify the solution, it would also trivialize the problem, as the 
adversary would not be able to replay messages to the same vehicle 
since there would be no other update rounds to target. We believe that 
the use of unbounded concurrent processes is crucial to our proof. We 
argue that the set of all sequential schedules is a subset of the set of all 
concurrent schedules. Therefore, if our proof holds for all concurrent 
schedules, it will also hold for all sequential schedules.
6.3.10.  Well-known addresses
We add a communication channel for each pair of entities commu-
nicating in a task. This allows us to separate the diﬀerent peer-to-peer 
sessions inside an update round from each other. Without multiple chan-
nels, a message from Alice to Bob could end up at Charlie, that is, the 
channels simulate the well-known addresses discussed in Section 3.1. 
Speciﬁcally, channels alone simulate well-known addresses for the pro-
ducer and the software repository. Meanwhile, for the consumer entities 
that belong to a vehicle, the VIN is also needed to simulate well-known 
addresses. The reason is that the VIN separates the multiple vehicles 
considered in our system setup (see Section 6.3.1).
6.4.  ProVerif libraries
ProVerif oﬀers a method to organize frequently used functions and 
macros into a library ﬁle, allowing them to be imported into other ﬁles 
to minimize redundant code (Blanchet et al., 2018, Sec. 6.6). In addition, 
the libraries ensure that the data structures appearing in multiple proofs 
are modeled consistently. We have developed libraries for implementing 
cryptographic primitives, helper functions for setting up cryptographic 
materials, and common message types.
6.5.  Correctness proof for intra-round uniqueness
Lemma 6.1. Consider an entity 𝐸 and a handling 𝑒(𝑟, 𝑑, 𝓁), 𝐸 executes 
𝑒(𝑟, 𝑑, 𝓁) at most once.
Proof.  Consider an entity, 𝐸, and a handling event, 𝑒(𝑟, 𝑑, 𝓁), which 
we denote 𝑒 for brevity. To execute 𝑒, entity 𝐸 must be in the update 
round 𝑟 and have previously generated the cryptographic material 𝑑. 
Then, there can only be two cases: either the generation of 𝑑 depends on 
some cryptographic materials sent to 𝐸 in messages, 𝑚′, or 𝐸 generates 
𝑑 entirely from scratch. For the sake of simplicity, we assume that there 
is only one such message. Note that similar arguments are held when 
multiple messages are held.
In the ﬁrst case, 𝑚′ must contain (𝑟, 𝑑 ′) where all 𝑑′ were used to 
generate 𝑑. To execute the event 𝑒 more than once, 𝐸 must have re-
ceived multiple versions of message 𝑚′ containing (𝑟, 𝑑 ′). However, this 
is impossible because the entities never process duplicate messages, ac-
cording to the assumption in Section 3.4, which speciﬁes that entities 
omit any message already in their logs.
In the second case, 𝑑 is generated from scratch. As we assume perfect 
cryptography and, hereby, randomness is based on a random oracle, two 
generated materials cannot be identical. Therefore, executing 𝑒 with the 
same 𝑑 multiple times is impossible.
Thus, executing 𝑒 multiple times in both cases is impossible. In other 
words, 𝐸 executes 𝑒 at most once.  
From the Lemma 6.1, we derive that the Intra-Round Uniqueness re-
quirement always holds.
Corollary 6.1.1. The System-level Requirement 3.5.4 holds for all tasks.
6.6.  Correctness proof for termination
Lemma 6.2. All entity executions terminate eventually. Each termination 
is either timely or late.
Proof.  Consider an update round; if an entity runs its halt task for this 
update round before the expiration time, it terminates timely by the def-
inition of termination in Section 3.5. Otherwise, it fails to run the halt 
task before the expiration time, and by assumption (see Section 4.3.2), 
the entity halts and terminates late. Therefore, all entity executions al-
ways terminate and each termination is either timely or late.  
From the Lemma 6.2, we derive that the Termination requirement 
always holds because all update rounds must always terminate if all 
entities always terminate.
Corollary 6.2.1. The System-level Requirement 3.5.6 holds for all tasks.
7.  Conclusions
Our work scrutinizes UniSUF’s requirements and our research ques-
tions (see Section 1.1). To validate UniSUF’s requirements and archi-
tecture, we developed a formal model using ProVerif to ensure that the 
ProVerif program satisﬁes the speciﬁed requirements and the techno-
logical assumptions that UniSUF relies on. Furthermore, we divided the 
UniSUF update process into smaller, more manageable sub-problems. 
We analyzed and created speciﬁc requirements for each sub-problem so 
that the requirements of the sub-problems together fulﬁll the System-
level Requirements of UniSUF (see Section 3.5).
Our veriﬁcation results show that our symbolic execution of UniSUF 
in ProVerif fulﬁls all requirements. The system-level requirements estab-
lished for UniSUF collectively address the research questions posed in 
Section 1.1. The Conﬁdential Secrets requirement (System-level Require-
ment 3.5.1) ensures that the system’s secrets, such as cryptographic keys 
and disseminated software, are not exposed to the adversary, addressing
RQ1. The Integrity of Cryptographic Materials requirement (System-level 
Requirement 3.5.2) guarantees that the software obtained and used by 
UniSUF originates from the right source and has not been modiﬁed by 
Computers & Security 161 (2026) 104751 
30
````

## PDF page 31

````text
M.S. Hagen et al.
any other entity, addressing RQ2. The Inter-Round Uniqueness and Intra-
Round Uniqueness (System-level Requirement 3.5.3 and System-level Re-
quirement 3.5.4) collaboratively prevent the use of obsolete software 
versions and the replay of cryptographic materials within and between 
update rounds. This guarantees that UniSUF always performs software 
updates with the correct up-to-date versions, thus addressing RQ3. The 
Integrity of Handling Events (System-level Requirement 3.5.5) ensures 
the operations in the software update process follow the order speci-
ﬁed by UniSUF, thus addressing RQ4. The last requirement, Termina-
tion (System-level Requirement 3.5.6), ensures that the update process 
always terminates, addressing RQ5.
7.1.  Discussion
Although our work proves the UniSUF model in ProVerif to be se-
cure, it does not necessarily guarantee the security of a real-world im-
plementation of UniSUF. There is an inherent discrepancy between the 
latter and our formal model. Namely, formal models are intended to be 
complete, e.g., nothing outside the model’s speciﬁcation can occur, such 
as compromised components. However, in real-world deployments, im-
plementation errors and unexpected events, such as evolving attacker 
capabilities, can aﬀect the system security.
In addition, like any formal analysis, our results depend on the cor-
rectness of the working assumptions and abstractions. Modeling errors 
or oversights could lead to missed vulnerabilities, and alternative at-
tacker models (e.g., beyond the symbolic Dolev-Yao adversary consid-
ered here) may expose other risks that fall outside our current scope. 
Thus, important challenges remain in the area.
This does not imply that our formal veriﬁcation has failed to es-
tablish meaningful security guarantees. On the contrary, our work has 
rigorously demonstrated the security properties of UniSUF in the formal 
model. Our work establishes the provability of UniSUF’s security, which 
can be a starting point for real-world implementations of UniSUF.
However, the security assurances provided by our model do not au-
tomatically transfer to a real-world implementation. Verifying the cor-
rectness of an actual UniSUF implementation requires a substantially 
diﬀerent and more comprehensive analysis that goes beyond the scope 
of our work. Thus, bridging the gap between the formal model and a 
real-world implementation remains an open challenge and requires fur-
ther investigation.
7.2.  Future work
Although UniSUF has been our case study, the methodology itself is 
general: by adapting the modeled roles, message formats, and require-
ments, a similar decomposition and veriﬁcation approach can be applied 
to other software update frameworks in the automotive or IoT domains. 
As additional directions for future work, we propose to extend our ap-
proach to cover multi-ECU and large-scale vehicular networks. The mod-
ular decomposition of UniSUF into sub-problems (Section 5) and the 
requirement mapping in Table 17 naturally support compositional rea-
soning across ECUs, enabling scalability to larger deployments. Prior 
analyses of Uptane that incorporate secondary ECUs Kirk et al. (2023), 
Lorch et al. (2024), Boureanu (2023) highlight both the feasibility and 
the challenges of scaling symbolic veriﬁcation, especially with respect to 
state explosion. We envision that assume-guarantee style reasoning and 
modular lemmas can address these challenges, while preserving strong 
guarantees at the system level.
Acknowledgments
This research was partly supported by the MAGIC project (2024-
03687) funded by VINNOVA, the Swedish Governmental Agency for 
Innovation Systems.
CRediT authorship contribution statement
Martin Slind Hagen: Writing – original draft, Visualization, Val-
idation, Methodology, Investigation, Formal analysis, Conceptualiza-
tion; Emil Lundqvist: Writing – original draft, Visualization, Valida-
tion, Methodology, Investigation, Formal analysis, Conceptualization;
Alex Phu: Writing – original draft, Visualization, Validation, Method-
ology, Investigation, Formal analysis, Conceptualization; Yenan Wang:
Writing – original draft, Visualization, Validation, Methodology, Inves-
tigation, Formal analysis, Conceptualization; Kim Strandberg: Writing 
– review & editing, Writing – original draft, Validation, Supervision, 
Project administration, Methodology, Conceptualization; Elad Michael 
Schiller: Writing – review & editing, Writing – original draft, Validation, 
Supervision, Project administration, Methodology, Conceptualization.
Data availability
To ensure the reproducibility of our results and to encourage further 
development, prospective implementation details to the source code can 
be found in our complementary technical report (Hagen et al., 2025).
Declaration of competing interest
The authors declare that they have no known competing ﬁnancial 
interests or personal relationships that could have appeared to inﬂuence 
the work reported in this paper. 
Computers & Security 161 (2026) 104751 
31
````

## PDF page 32

````text
M.S. Hagen et al.
Appendix A.  Implementations in ProVerif
A.1.  Cryptographic primitives
Listing Appendix A.1: ProVerif library ﬁle cryptography.pvl that contains all our cryptographic primitives.
Computers & Security 161 (2026) 104751 
32
````

## PDF page 33

````text
M.S. Hagen et al.
 Computers & Security 161 (2026) 104751 
33
````

## PDF page 34

````text
M.S. Hagen et al.
A.2.  Utilities
Listing Appendix A.2: ProVerif library ﬁle uniSufHelpers.pvl that contains all helper methods for setting up the cryptographic materials in 
Section 4.1.
Computers & Security 161 (2026) 104751 
34
````

## PDF page 35

````text
M.S. Hagen et al.
 Computers & Security 161 (2026) 104751 
35
````

## PDF page 36

````text
M.S. Hagen et al.
 Computers & Security 161 (2026) 104751 
36
````

## PDF page 37

````text
M.S. Hagen et al.
 Computers & Security 161 (2026) 104751 
37
````

## PDF page 38

````text
M.S. Hagen et al.
A.3.  Message types
Listing Appendix A.3: ProVerif library ﬁle uniSufMessageTypes.pvl that contains all the message types used in our implementation.
Computers & Security 161 (2026) 104751 
38
````

## PDF page 39

````text
M.S. Hagen et al.
References
ISO14229, 2020. Road vehicles - Uniﬁed Diagnostic Services (UDS). ISO 14229.
Basin, D.A., Dreier, J., Hirschi, L., Radomirovic, S., Sasse, R., Stettler, V., 2018. A formal 
analysis of 5g authentication. In: SIGSAC Conference on Computer and Communica-
tions Security, CCS. ACM, pp. 1383–1396.
Behrmann, G., David, A., Larsen, K.G., Håkansson, J., Pettersson, P., Yi, W., Hendriks, M., 
2006. UPPAAL 4.0. In: Third International Conference on the Quantitative Evaluation 
of Systems QEST. IEEE Computer Society, pp. 125–126.
Bhargavan, K., Cheval, V., Wood, C., 2022. A symbolic analysis of privacy for TLS 1.3 
with encrypted client hello. In: Proceedings of the 2022 ACM SIGSAC Conference on 
Computer and Communications Security. Association for Computing Machinery, New 
York, NY, USA, p. 365–379. https://doi.org/10.1145/3548606.3559360
Blanchet, B., 2007. Cryptoverif: computationally sound mechanized prover for crypto-
graphic protocols. In: Dagstuhl Seminar “Formal Protocol Veriﬁcation Applied. Vol. 
117, p. 156.
Blanchet, B., 2016. Modeling and verifying security protocols with the applied pi calculus 
and proverif. Found. Trends® Priv. Secur. 1 (1–2), 1–135.
Blanchet, B., Smyth, B., Cheval, V., Sylvestre, M., 2018. ProVerif 2.00: Automatic Crypto-
graphic Protocol Veriﬁer, User Manual and Tutorial. http://prosecco.gforge.inria.fr/
personal/bblanche/proverif/manual.pdf.
Boureanu, I., 2023. Formally verifying the security and privacy of an adopted standard 
for software-update in cars: verifying uptane 2.0. In: IEEE International Conference on 
Systems, Man, and Cybernetics, SMC. IEEE, pp. 1301–1306.
Campbell, B., Bradley, J., Sakimura, N., Lodderstedt, T., 2020. OAuth 2.0 Mutual-TLS 
Client Authentication and Certiﬁcate-Bound Access Tokens. RFC 8705. https://doi.
org/10.17487/RFC8705
Chlipala, A., 2013. Certiﬁed Programming with Dependent Types: A Pragmatic Introduc-
tion to the Coq Proof Assistant. The MIT Press.
Council, E. P. M.A., 2020. Share of new vehicles shipped worldwide with built-
in connectivity in 2020 and 2030. https://www.statista.com/statistics/1276018/
share-of-connected-cars-in-total-new-car-sales-worldwide/ .
Cremers, C., Horvat, M., Hoyland, J., Scott, S., van der Merwe, T., 2017. A comprehensive 
symbolic analysis of TLS 1.3. In: Proceedings of the 2017 ACM SIGSAC Conference on 
Computer and Communications Security. Association for Computing Machinery, New 
York, NY, USA, p. 1773–1788. https://doi.org/10.1145/3133956.3134063
Cremers, C., Kiesl, B., Medinger, N., 2020. A formal analysis of IEEE 802.11’s WPA2: coun-
tering the kracks caused by cracking the counters. In: 29th USENIX Security Sympo-
sium (USENIX Security 20). USENIX Association, pp. 1–17. https://www.usenix.org/
conference/usenixsecurity20/presentation/cremers.
Dolev, D., Yao, A., 1983. On the security of public key protocols. IEEE Trans. Inf. Theory 
29 (2), 198–208. https://doi.org/10.1109/TIT.1983.1056650
Gasser, O., Holz, R., Carle, G., 2014. A deeper understanding of SSH: results from internet-
wide scans. In: 2014 IEEE Network Operations and Management Symposium (NOMS), 
pp. 1–9. https://doi.org/10.1109/NOMS.2014.6838249
Hagen, M. S., Lundqvist, E., Phu, A., Wang, Y., Strandberg, K., Schiller, E. M., 
2025. Towards a Formal Veriﬁcation of Secure Vehicle Software Updates. arXiv, 
arXiv:2511.15479 [cs.CR].
Holzmann, G.J., 1997. The model checker SPIN. IEEE Trans. Softw. Eng. 23 (5), 279–295. 
https://doi.org/10.1109/32.588521
Kirk, R., Nguyen, H.N., Bryans, J.W., Shaikh, S.A., Wartnaby, C., 2023. A formal frame-
work for security testing of automotive over-the-air update systems. J. Log. Algeb. 
Methods Program. 130, 100812.
Lamport, L., 2002. Specifying Systems: The TLA+ Language and Tools for Hardware and 
Software Engineers. Addison-Wesley.
Langiu, A., Boano, C.A., Schuß, M., Römer, K., 2019. Upkit: an open-source, portable, 
and lightweight update framework for constrained iot devices. In: 2019 IEEE 39th 
International Conference on Distributed Computing Systems (ICDCS), pp. 2101–2112. 
https://doi.org/10.1109/ICDCS.2019.00207
Lonvick, C.M., Ylonen, T., 2006. The Secure Shell (SSH) Transport Layer Protocol. RFC 
4253. https://doi.org/10.17487/RFC4253
Lorch, R., Larraz, D., Tinelli, C., Chowdhury, O., 2024. A comprehensive, automated se-
curity analysis of the uptane automotive over-the-air update framework. In: The 27th 
International Symposium on Research in Attacks, Intrusions and Defenses, RAID. ACM, 
pp. 594–612.
Mahmood, S., Fouillade, A., Nguyen, H.N., Shaikh, S.A., 2020. A model-based security 
testing approach for automotive over-the-air updates. In: 13th IEEE International Con-
ference on Software Testing, Veriﬁcation and Validation Workshops, ICSTW. IEEE, pp. 
6–13.
McGrew, D., Igoe, K., 2015. AES-GCM Authenticated Encryption in the Secure Real-time 
Transport Protocol (SRTP). RFC 7714. https://doi.org/10.17487/RFC7714
Meier, S., Schmidt, B., Cremers, C., Basin, D., 2013. The TAMARIN prover for 
the symbolic analysis of security protocols. In: Sharygina, N., Veith, H. (Eds.), 
Computer Aided Veriﬁcation. Springer Berlin Heidelberg, Berlin, Heidelberg,
pp. 696–701.
Mukherjee, A., Gerdes, R., Chantem, T., 2021. Trusted veriﬁcation of over-the-air (OTA) 
secure software updates on COTS embedded systems. In: Workshop on Automotive 
and Autonomous Vehicle Security (AutoSec). Vol. 2021, p. 25.
Narisawa, F., Asada, Y., Sobue, T., Yano, M., Sakanoue, O., Maeda, K., Saito, M., 2022. 
Vehicle electronic control units for autonomous driving in safety and comfort. Hitachi 
Rev. 71 (1), 78–83.
Pedroza, G., Idrees, M.S., Apvrille, L., Roudier, Y., 2011. A formal methodology applied 
to secure over-the-air automotive applications. In: 2011 IEEE Vehicular Technology 
Conference (VTC Fall), pp. 1–5. https://doi.org/10.1109/VETECF.2011.6093061
Ponsard, C., Darquennes, D., 2021. Towards formal security veriﬁcation of over-the-air 
update protocol: requirements, survey and upkit case study. In: Proceedings of the 
7th International Conference on Information Systems Security and Privacy, ICISSP. 
SCITEPRESS, pp. 800–808.
Rescorla, E., 2018. The Transport Layer Security (TLS) Protocol Version 1.3. RFC 8446. 
https://doi.org/10.17487/RFC8446
Rosenstatter, T., Strandberg, K., Jolak, R., Scandariato, R., Olovsson, T., 2020. Remind: a 
framework for the resilient design of automotive systems. In: 2020 IEEE Secure Devel-
opment (SecDev), pp. 81–95. https://doi.org/10.1109/SecDev45635.2020.00028
Scotiabank, 2024. Number of cars sold worldwide from 2010 to 2023, 
with a 2024 forecast. https://www.statista.com/statistics/200002/
international-car-sales-since-1990/ .
Strandberg, K., 2024. Private communication.
Strandberg, K., Arnljung, U., Olovsson, T., Oka, D.K., 2023. Secure vehicle software 
updates: requirements for a reference architecture. In: 2023 IEEE 97th Vehicu-
lar Technology Conference (VTC2023-Spring), pp. 1–7. https://doi.org/10.1109/
VTC2023-Spring57618.2023.10199410
Strandberg, K., Oka, D.K., Olovsson, T., 2021a. UniSUF: a uniﬁed software update frame-
work for vehicles utilizing isolation techniques and trusted execution environments. 
In: 19th Escar Europe : The World’s Leading Automotive Cyber Security Conference 
(KonferenzverÖﬀentlichung), pp. 86–100. https://doi.org/10.13154/294-8353
Strandberg, K., Olovsson, T., Jonsson, E., 2018. Securing the connected car: a security-
enhancement methodology. IEEE Veh. Technol. Mag. 13 (1), 56–65. https://doi.org/
10.1109/MVT.2017.2758179
Strandberg, K., Rosenstatter, T., Jolak, R., Nowdehi, N., Olovsson, T., 2021b. Resilient 
shield: reinforcing the resilience of vehicles against security threats. In: 2021 IEEE 
93rd Vehicular Technology Conference (VTC2021-Spring), pp. 1–7. https://doi.org/
10.1109/VTC2021-Spring51267.2021.9449029
Van Adrichem, N. L.M., Lua, A.R., Wang, X., Wasif, M., Fatturrahman, F., Kuipers, F.A., 
2014. DNSSEC Misconﬁgurations: how incorrectly conﬁgured security leads to un-
reachability. In: 2014 IEEE Joint Intelligence and Security Informatics Conference, pp. 
9–16. https://doi.org/10.1109/JISIC.2014.12
Wang, J., 2024. Remote Oﬄine Attestation for Seldomly Connected Vehicular Systems. 
Dept. of CSE, Chalmers University of Technology, Sweden. Master’s thesis.
Wenzel, M., Paulson, L.C., Nipkow, T., 2008. The isabelle framework. In: Mohamed, O.A., 
Muñoz, C., Tahar, S. (Eds.), Theorem Proving in Higher Order Logics. Springer Berlin 
Heidelberg, Berlin, Heidelberg, pp. 33–38.
Computers & Security 161 (2026) 104751 
39
````
