Original authors: Radovici, Alexandru and Culic, Ioana and Rosner, Daniel and Oprea, Flavia. Source: https://doi.org/10.3390/s20164393. Accessed 2026-11-29. License: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/); rights evidence: https://doi.org/10.3390/s20164393. Automatic format conversion only; preserve original copyright and third-party notices.

# A Model for the Remote Deployment, Update, and Safe Recovery for Commercial Sensor-Based IoT Systems

Automatic full-document text transcription. All source pages are represented below. Page text is preformatted to retain extracted line breaks; equations, columns, tables, and figures must be checked against the unchanged original PDF. This is not a paper review.

## PDF page 1

````text
sensors
Article
A Model for the Remote Deployment, Update,
and Safe Recovery for Commercial Sensor-Based
IoT Systems
Alexandru Radovici, Ioana Culic, Daniel Rosner * and Flavia Oprea
Computer Science Department, Automatic Control and Computer Science Faculty, University Politehnica
of Bucharest, 060042 Bucharest, Romania; alexandru.radovici@upb.ro (A.R.); ioana_maria.culic@upb.ro (I.C.);
ﬂavia.oprea@upb.ro (F.O.)
* Correspondence: daniel.rosner@upb.ro
Received: 13 July 2020; Accepted: 3 August 2020; Published: 6 August 2020
/gid00030/gid00035/gid00032/gid00030/gid00038/gid00001/gid00033/gid00042/gid00045/gid00001
/gid00048/gid00043/gid00031/gid00028/gid00047/gid00032/gid00046
Abstract: Internet of Things (IoT) systems deployments are becoming both ubiquitous and business
critical in numerous business verticals, both for process automation and data-driven decision-making
based on distributed sensors networks. Beneath the simplicity offered by these solutions, we usually
ﬁnd complex, multi-layer architectures—from hardware sensors up to data analytics systems.
These rely heavily on software running on the on-location gateway devices designed to bridge
the communication between the sensors and the cloud. This will generally require updates
and improvements—raising deployment and maintenance challenges. Especially for large scale
commercial solutions, a secure and fail-safe updating system becomes crucial for a successful IoT
deployment. This paper explores the speciﬁc challenges for infrastructures dedicated to remote
application deployment and management, addresses the management challenges related to IoT
sensors systems, and proposes a mathematical model and a methodology for tackling this. To test the
model’s efﬁciency, we implemented it as a software infrastructure system for complete commercial
IoT products. As proof, we present the deployment of 100 smart soda dispensing machines in
three locations. Each machine relies on sensors monitoring its status and on gateways controlling its
behaviour, each receiving 133 different remote software updates through our solution. In addition,
80% of the machines ran non-interrupted for 250 days, with 20% failing due to external factors; out of
the 80%, 30% experienced temporary update failures due to reduced hardware capabilities and the
system successfully performed automatic rollback of the system, thus recovering in 100% of the
temporary failures
Keywords: internet of things (IoT); application deployment; remote update; embedded software;
sensor; embedded software update; software versioning
1. Introduction
The impact of the Internet of Things (IoT) based systems has grown in the past few years both
in terms of device numbers and application ﬁelds, as well as in scientiﬁc and economic impact.
IoT systems deployments are becoming ubiquitous, with dedicated solutions covering use-cases from
agriculture, smart cities, or industrial applications, to medical wearable devices or smart and connected
home-entertainment devices. Numerous businesses are using IoT based solutions both in various
automatic facilities, and in large scale, IoT based distributed sensors networks deployments, used to
gather real-time data for data-driven decision-making.
Current advancements in IoT infrastructures lead to highly integrated solutions, empowering
businesses to quickly deploy commercial solutions based on IoT devices while masking the complexity
Sensors 2020, 20, 4393; doi:10.3390/s20164393 www.mdpi.com/journal/sensors
````

## PDF page 2

````text
Sensors 2020, 20, 4393 2 of 34
behind the multi-level implementation. However, behind the simplicity offered by these solutions,
complex architectures are usually hidden [ 1], with numerous interconnected components that are
required—from sensors, and hardware platforms, to embedded software, wireless communication
infrastructures, special purpose gateways, networking solutions, cloud storage, and various data
representation models, to ﬁnal processing, data analytic tools, and custom view models. Figure 1
depicts the complexity and variety related to the IoT ecosystem.
All these complex systems rely on data collected or actions performed by the ﬁrst level of
the IoT implementations—the on-site hardware devices. These run custom software that is usually
platform-dependent and has to answer to numerous constraints due to limited hardware capability and
low power-consumption requirements. This software also requires updates and improvements, both
for bug ﬁxing, for new functionalities, as well as for security enhancements. Moreover, numerous IoT
solutions are developed by fast-growing start-ups that lunch new versions frequently, thus requiring
frequent software updates [ 2]. Finally, commercial applications usually have long life cycles for
hardware components, needed to ensure proper amortisation—thus limiting system modiﬁcation to
software-only updates.
Figure 1. The IoT ecosystem.
While software updates for embedded hardware have thus become a critical link in the IoT
ecosystem, many industrial IoT deployments still lack the support for remote software updates—with
all the updates being applied on location, through dedicated hardware interfaces. This generates high
maintenance costs, as for each IoT device deployed in production, a technician needs to physically
access it in order to launch and supervise the update process. On the other hand, plenty of companies
have implemented dedicated Over The Air (OTA) update mechanisms, but many of these are far
from supporting a secure and fail-safe application update process. Various cases of bricked or hacked
devices as a result of a failed update have been reported [ 3,4]. This outlines an obvious need for a
complex and secure remote update solution dedicated to IoT devices that covers all the layers in the
IoT stack. Lately, platforms such as Android Things [5], Ubuntu Core [6], Mender [7], and Balena [8]
(formerly called Resin) have been developed with the aim to support such fail-proof updates, targeting
embedded devices.
In this context, this article aims to provide both an overview of current solutions for remote IoT
software deployment, monitoring, and updating, as well as a novel model for tackling this challenge.
To this end, we propose a generic mathematical model based on which various implementations of
IoT deployment and update infrastructures, adapted to speciﬁc use-cases, can be built. Our model
focuses on deﬁning the key elements of a generic sensor-based application’s update infrastructure
and the relationships between them. Further on, we have applied our model to a speciﬁc sensors
system and we have built a medium scale IoT deployment reﬁned through a considerable number of
software updates.
In order to test the proposed model, we have implemented a remote software deployment system
together with a commercial partner. This partner required 100 smart soda dispenser machines to run
````

## PDF page 3

````text
Sensors 2020, 20, 4393 3 of 34
an embedded custom control and sensing software that undergoes frequent updates, both for bug
ﬁxing and for adding new functionalities. Based on our model, we implemented the software system
that allows for the remote deployment, update, and safe recovery of the custom embedded software,
for the 100 soda dispensers, distributed across three locations. Over a period of 250 days, 133 different
patches and updates were remotely applied, with excellent results in terms of reliability.
The following work is structured as follows. Section 2 explores current adoption challenges
speciﬁc to the IoT ﬁeld with a focus on update systems for IoT applications together with an overview
of available solutions that tackles the updates problem. Section 3 introduces our proposed model, with
an in-depth view of the perceived design constraints and a mathematical model aimed at ensuring
scaleability and robustness. Section 4 introduces the implemented experimental setup, while Section 5
describes how we conducted the tests and obtained results. The remaining section draws the main
conclusions for this work.
2. State of the Art in Remote IoT Software Deployment
In terms of large scale commercial adoption, the Internet of Things is still in its early stages, as
both numerous challenges, as well as practical business constraints are creating a gap between state of
the art and real-world large scale deployments. While the advantages of integrating sensor-based IoT
solutions in speciﬁc ﬁelds such as agriculture, health, smart cities, and even industrial facilities, are
heavily outlined in both the research and the commercial literature [9,10], the actual adoption of these
technologies is still far from reaching its full potential.
According to a 2017 Cisco survey carried out among over 1500 IT companies, 74% of surveyed
organizations have failed with their IoT initiatives [ 11]. A number of surveys [ 12–16] or business
reviews [17] have highlighted the reduced adoption of IoT technologies and the high percentage of
reported failures for IoT deployments. The building consensus is that IoT systems complexity poses
major challenges in terms of development, deployment, and platform management.
2.1. Speciﬁc Challenges Related to Deployment and Updates
IoT systems are designed as autonomous devices, so, in a simplistic manner, they can be described
as mechanisms that retrieve environmental data and respond with speciﬁc actions. As they are widely
integrated into dynamic use-cases that require the system to adapt to changing parameters, their
software demands constant change. Even more, at the hardware level, the IoT infrastructures need to
be expandable and to be able to easily integrate extra sensor nodes in the device network.
An important driver of required updates lies in the way commercial and industrial IoT
applications are developed. As most companies adopt an agile methodology, the product requirements
and speciﬁcations are under constant change. Therefore, many IoT products are released while still
under development, as companies rely on pushing updates to add new product features and to
improve the user experience.
Naturally, this comes in addition to the frequent ﬁrmware and software updates needed to ensure
a proper response to the characteristic volatility related to IoT technologies, as well as the very high
level of security expected of an IoT system. Independent of the employed technology, mitigating
security risks is often described in direct relation with the need of updates that address the latest
attacks and vulnerabilities [18,19].
While large-scale application deployment and updates are considered a signiﬁcant factor in
the commercial IoT development process, they are also looked upon as an important development
challenge [20] and many of the commercial IoT devices currently available on the market lack any
update mechanism [21]. We explore contributing factors next.
2.1.1. The Heterogeneity of the IoT Ecosystem
As the IoT evolved from simple sensors or actuators to complex networks designed to provide
valuable insights for data-driven decisions, with multiple layers of abstractions, it becomes more
````

## PDF page 4

````text
Sensors 2020, 20, 4393 4 of 34
and more complex. A typical IoT stack is depicted in Figure 2 starting from the sensing layer, where
simple micro-controller based sensors and actuators are deployed, followed by the edge layer, where
embedded computers are used to gather data and do primary processing tasks, and concluding with
the cloud layer, where high-performance computers are employed with the purpose of large-scale
data aggregation and analysis. For each level in this stack, a large variety of technologies is available,
from different vendors and with different pros and cons. Furthermore, the total number of devices
employed is very high in comparison with other areas such as smartphones or computers. A Gartner
study predicts that the total number of connected devices by 2021 will be around 25 billion [22].
Figure 2. The IoT stack.
The Singh and Kapoor survey [23] offers an insight on some of the current hardware platforms
available—presenting nine main variants. Of course, each manufacturer also offers numerous sub
versions for its hardware platforms, further optimized for speciﬁc applications, with each sub version
requiring various levels of customization to be integrated into an IoT infrastructure.
2.1.2. Remote Device Diagnostic
Diagnosing a malfunctioning IoT device is a costly process. While for some gadgets that have a
display in their conﬁguration, such as smartwatches, users can report visible error messages, most of
the devices are embedded within a larger system, and visible errors cannot be reported. Therefore, in
the case of a failed or malfunctioning update, diagnosing the device and identifying the problem can
represent a challenge and generate high costs. This is one of the key reasons why many manufacturers
choose to reduce the number of software updates and minimize the risk of failed updates.
2.1.3. Hardware Constraints
IoT systems are designed to integrate into the environment and become seamless technologies
helping us achieve ambient intelligence. Therefore, most of the devices deployed need to integrate into
existing everyday objects and run uninterrupted for long periods. This leads to speciﬁc constraints in
the hardware employed. In general, IoT sensors and gateways are designed as small-size, low-energy
consumption devices. This results in most of the hardware having reduced capabilities, in terms of
processing power and available memory [24].
2.1.4. Security
Security is considered one of the biggest concerns related to IoT, and it is mentioned in all
research and commercial reports focused on IoT challenges and adoption issues [ 14,17]. In the IoT
architecture, sensitive data collected by the endpoints are transmitted and processed at edge level and
further on, stored in the cloud. Therefore, protecting this easily accessible data is of vital importance.
Furthermore, many IoT devices are deployed to control machines such as heating/cooling systems,
home appliances, medical devices, etc. Malicious control over these gadgets can peril human lives and
result in catastrophic damages.
````

## PDF page 5

````text
Sensors 2020, 20, 4393 5 of 34
According to a Gartner 2019 report [ 25], security and privacy are the top two barriers for
companies in achieving success in implementing IoT technologies and the overall lack of trust in
a secure environment governed by ubiquitous IoT technologies is strongly related to the lack of
sufﬁcient updates [19,26].
In order to assure a high level of security and build certiﬁable IoT application update
systems, speciﬁc strategies that make use of cryptographic algorithms [ 27], digital signatures,
and execution policies are implemented [ 28] to handle both application-related deployments and
kernel-related updates.
2.2. Existing Remote IoT Software Deployment Solutions
Research literature and commercial studies propose various models and implementations for
over-the-air software deployment dedicated to constrained devices. Considering the variety of
challenges related to this process, each proposed architecture focuses on a limited subset of the
previously identiﬁed issues.
2.2.1. Data Transmission-Focused Models
These implementations rely on efﬁcient and secure data transmission for the remote
update models.
Thantharate et al. [29] propose two over-the-air update solutions, one using MQTT and the other
CoAP for data transmission, while Park et al. [ 30] propose a different CoAP-centered deployment
system adapted for wireless sensor networks. Their two-phase model uses edge gateways to
disseminate the data coming from the upper layer of the IoT stack and reduce trafﬁc between the
sensors and the external network.
2.2.2. Firmware-Dedicated Solutions
Extensive research has been carried out in terms of ﬁrmware deployment mechanisms.
Considering the extreme constraints related to low-energy and other specialized devices built around
microcontrollers, several efﬁcient and secure ways of over-the-air updates have been modeled
and implemented.
Kerliu et al. [ 31] addressed the challenge related to the increased number of end nodes and
implemented a solution meant to efﬁciently broadcast data into large sensor networks. With the same
purpose, UpKit [32] is an end-to-end deployment infrastructure meant to cover all phases of the update
process from update ﬁrmware generation to data transmission, packet veriﬁcation, and ﬂashing on
the device.
Other ﬁrmware update solutions are modeled based on the challenges related to the speciﬁc
implementation ﬁeld such as automotive [33], smart cities [34], or wearables [35].
2.2.3. Software-Dedicated Solutions
When targeting embedded computers, the implementations are more general when compared
with the previously presented solutions. This is mainly because the hardware layer withstands tasks
that are more processing and memory consuming.
In this context, ThingsStore [36] proposes a marketplace that aggregates devices and applications
that interact via event queries. The platform aims to abstract the heterogeneity of the hardware layer
and acts as a hub for three main actors: devices, applications, and users.
Udoh and Kotonya [ 26] made a review of other existing IoT development tools. Out of the
eight different platforms analyzed, only three implement deployment and maintenance mechanisms:
D-LITe [37], IoTSuite [38], and RapIoT [39]. However, the review outlined that the emphasis is placed
on the development process rather than on the software updates.
````

## PDF page 6

````text
Sensors 2020, 20, 4393 6 of 34
2.2.4. Commercial OTA Update Solutions
Software and ﬁrmware deployments and updates are essential for any IoT solution, but the
overview of existing solutions described above denotes an obvious lack of mature, commercially
usable platforms. This is also because many producers have implemented custom OTA updates
systems designed to integrate with their technologies [40,41]. However, many of these systems are
poorly researched and implemented, exposing the IoT products to security risks and important failures.
A famous example of a software update gone bad is related to the LockState smart locks which
are widely used in Airbnb homes. In 2017, an OTA ﬁrmware update made the built-in keypad
nonfunctional as the devices got locked out of the company’s servers, making another wireless update
impossible [3]. In the automotive industry, Mecedes was affected by a failed update that exposed the
car owner’s information to other users [4].
The aforementioned ﬁrmware and software update solutions, extracted from the research
literature, are still under development and have not been integrated into commercial use-cases.
They are theoretical models tacking speciﬁc challenges but are not designed for commercial and
industrial use.
On the other hand, companies such as Google and Canonical have developed IoT update systems
targeting constrained devices, which have been integrated into various use-cases. The main existing
solutions for OTA updates are Android Things [ 5], Ubuntu Core [ 6], Mender [ 7], and Balena [ 8]
(Table 1).
Table 1. Commercial IoT deployment solutions and their properties.
Solution Update Format Update Type Connection Account Security
Android APK—Similar Differential; Passive—a service Requires Android Based on
Things to Android Full-system—relies asks every few Console account permissions
applications on a dual partition hours for
mechanism to available updates
avoid lockout
Ubuntu Snap package Transactional updates; Passive Requires Ubuntu Based on
Core Single application or One account permissions—
kernel can be updated snap connectors
at once
Mender Mender Artifact Differential; Full Passive—manually Can be installed Each
system or application— conﬁgured polling locally application
dual partition mechanism interval handles its
to avoid lockout isolation
Balena Docker image Full-system and Active—devices Can be installed Based on
differential updates are notiﬁed when locally or sign containers
a new version up with Balena
is available cloud
Android Things [5] is a full-stack software development and deployment solution developed
by Google based on the Android framework. The process of building, deploying, and updating IoT
applications using the Android Things platform is similar to the development of Android smartphone
applications and requires an Android Console account.
Ubuntu Core [6] is an IoT platform based on the Ubuntu Linux [42] distribution that uses the snap
package manager to enable the deployment of applications on IoT devices. Similarly, Mender [7] is an
open source IoT application development and deployment system based on Yocto Linux [43]. For both
Mender and Android Things, updates are made in a robust manner using a dual partition mechanism.
Similar to Mender, Balena [8] uses Yocto Linux distributions to implement software deployment
and update mechanisms for IoT devices. The main difference between the two lies in the
implementation, as Balena uses docker containers [44] for application deployment.
````

## PDF page 7

````text
Sensors 2020, 20, 4393 7 of 34
2.3. Conclusions on Existing OTA Update Solutions
Considering the OTA updates solutions analyzed above, we have identiﬁed that the research
literature lacks mature solutions that can be implemented into commercial and industrial use-cases.
While many platforms dedicated to secure software and ﬁrmware updates are being researched,
the architectures are not completely implemented and lack the speciﬁc use-cases. Furthermore, most
of these solutions focus on efﬁcient data transmission and integrity checks, but lack process isolation
mechanisms that are equally important in ensuring the security of the entire IoT platform.
On the other hand, some commercial solutions that are still undergoing improvements have been
developed by IoT companies, and many of them are developed to address speciﬁc use-cases and are
built on top of proprietary cloud technologies, forcing the vendors to integrate their products with
speciﬁc cloud platforms.
In this context, we identiﬁed a gap related to IoT deployment and update solutions that are built
to address market needs using open technologies, while also modeled on top of a strong theoretical
foundation. To this end, our aim is to propose a solution which is endorsed by a generic mathematical
model, while also suitable for speciﬁc commercial implementations on the vendors’ premises.
3. Proposed Model
3.1. General Characteristics of IoT Update Systems for Commercial Applications
Based on the above-mentioned challenges and concerns affecting the development,
and maintenance of commercial and industrial IoT technologies, we have deﬁned speciﬁc
characteristics we consider essential for an effective IoT deployment and updates system targeting
commercial applications. In the case of commercial products, usually the update is delivered on a
functioning platform that is either in use on the customers’ premises or as a component of a larger
network of sensors and gateway devices as the purpose of the deployment is to deliver new features,
and ﬁx bugs, or security breaches [ 45]. Therefore, we propose the following characteristics for an
update system designed to deploy applications onto varied commercial hardware devices.
Remote Location
Systems integrated with ﬁelds such as agriculture, mobility, and weather monitoring are usually
difﬁcult to reach, making any update process that requires a physical connection to the device
highly resource consuming. Therefore, a key characteristic of the deployment system we aim to
model is to support the remote deployment of updates so data to be ﬂashed on the hardware
platform can be transferred over the air. Such a system can leverage the connectivity characteristic
to all IoT platforms and integrate with the existing infrastructure on top of which data transfers can
be made.
Transactional
The software updates performed on the end-nodes and gateways should be made in a transactional
manner to prevent device failures related to network connectivity issues (e.g., the Internet
connection gets suspended) or faulty data write. In this case of an interrupted or faulty deployment
process, the update changes are not committed and the device continues to run the previous
software version. This way we can preserve the equipment’s functioning in case of an update failure.
Differential Updates
Another characteristic meant to address unstable and limited connectivity issues is to implement
differential updates. By storing distinct software versions in a differential manner, only the
changes between the latest and the preceding software versions will be transferred. This results
in signiﬁcantly fewer data to be transmitted to the devices, compared to the case when an entire
````

## PDF page 8

````text
Sensors 2020, 20, 4393 8 of 34
application or an application bundle is uploaded onto the network. While this increases the
complexity of the deployment system, it preserves bandwidth which in some cases can be limited.
Versioning
Updates pushed on commercial products need to be carefully tracked for several reasons. This is
why versioning is used for any software or hardware equipment available on the market.
Any update management platform needs to be designed so versions can be easily recorded and
managed by the development team.
Rollback
This feature is described in close relation with the previously mentioned characteristic, versioning
the software updates. Once an effective versioning model is in place, it needs to be integrated
with a rollback system that can change the software version running on the IoT infrastructure.
This feature is essential in case major issues related to the software are identiﬁed or certain hardware
equipment is not compatible with the newly deployed software [ 46]. In such an unfortunate
situation, the application can be switched with a previous version for all or for a speciﬁc class
of devices.
Device Lockout and Bricking
A poorly implemented update can result in the lockout or bricking of the IoT devices [ 40].
This makes the product unusable and generates high maintenance costs for the vendor, who will
need to physically access the device for repair or choose to exchange the product. In our deployment
system model, we carefully tackle this issue and design an update method that prevents any
situation that can result in a lockout.
Isolation
In modeling the deployment platform, we ﬁnd it important to create a modular system where
each component runs in a dedicated sandbox. This isolation ensures the device can preserve
partial functionality albeit some of the applications might not be working properly. As long as the
malfunctioning software component does not impact equipment connectivity and the deployment
infrastructure, remote diagnosis and additional updates can be made entirely remotely.
Furthermore, application isolation also brings advantages from the security point of view. In the
unfortunate case of an attack compromising one of the software components, the rest of the system
is not affected.
Security Layer
Another key aspect we need to consider in the deployment system model is security,
more speciﬁcally, we refer to the data transmitted during the deployment process. For remote
updates, the new software version been transmitted is exposed to various data transit attacks.
Therefore, a security layer protecting all the elements in the sensors and gateways network
is required. This needs to implement several security policies capable of authenticating and
authorizing the source and making an integrity check to certify that all the data reaching the
end-nodes and gateways have not been tampered with [46].
3.2. Proposed Development and Deployment Model
In this paper, we propose a system development and deployment model that may be used in
commercial applications. The model aims to aggregate the advantages of all the above-described
technologies to enable robust and fail-safe application updates for complex IoT systems.
In comparison with other existing solutions, our approach aims to stand out as a generic model
that addresses the main aspects related to commercial IoT software deployment and updates in a
````

## PDF page 9

````text
Sensors 2020, 20, 4393 9 of 34
non-speciﬁc manner. Therefore, we start by deﬁning the general requirements as a mathematical
model that can be implemented according to speciﬁc use-cases. Furthermore, we offer a technical
implementation with a twofold purpose: to validate the mathematical model and to offer an open
platform that can be easily integrated and adapted to speciﬁc use-cases. From this point of view, the
proposed solution differs from the other existing commercial platforms by being more generic and by
being entirely developed on top of open technologies without forcing the integrators to comply with
speciﬁc frameworks. In addition, by being generic, our implementation addresses all the software
update requirements identiﬁed in both research and commercial literature.
3.2.1. Design Constraints
In the development of the model, we started from the following constraints:
Design Constraint 1. There is a need to develop and debug applications on real hardware using an environment
as close as possible to the real operating conditions. The software may be developed in the laboratory, but migrating
towards the real hardware and deployment environment is difﬁcult.
Design Constraint 2. After the software development and the debugging stages are complete, there is a need
for beta testing on the actual devices in the real functioning environment. These devices should be identical to the
production devices and located in an environment having similar parameters to the one where they are designed
to be deployed in production.
Design Constraint 3. Once the development and testing are ﬁnalized, the application updates have to be
deployed incrementally, so that errors in the deployment process can be spotted early on.
Design Constraint 4. There is the need for scheduled software deployments so that production devices do not
update during operation times (e.g., do not update a coffee machine while brewing coffee or a vending machine
while it performs a sale).
Design Constraint 5. If the new software version does not start on speciﬁc equipment, it needs to be
automatically rolled back to a safe version bringing the device to the exact state as before the update.
Design Constraint 6. Operators need to have access to a central dashboard where they can monitor the devices
and their behavior, run diagnostics tests, repair the devices remotely, and manually rollback the software on
certain categories of devices.
Design Constraint 7. Device owners have to be able to disable any managed devices.
Design Constraint 8. Devices need to have some way of authentication and be compatible with third-party
Trusted Platform Modules (TPM) [47], such as ARM TrustZone [48] or Software Guard Extensions [49].
Design Constraint 9. Updates should be as fast as possible and require as little as possible bandwidth.
Design Constraint 10. The system should be able to integrate with whatever architecture the vendor has.
To this end, we propose a system model designed to enable the development and remote
deployment of software applications on embedded computers, based on the premises we
identiﬁed above.
3.2.2. Proposed Terminology
The proposed model relies on a central unit orchestrating all the connections, deployment
procedures, and device management related operations. In this process, the system is built upon the
````

## PDF page 10

````text
Sensors 2020, 20, 4393 10 of 34
following key objects: Vendor, User, Product, Cluster, Application, Container, Deployment, Project,
and Event, which are used in relation to other actors. Further on, we detail the terminology used to
describe the model.
• Vendor—The vendor is the entity that uses the system to build and manage hardware devices.
In other words, the vendor is the IoT solution producer, which in this case we identify as the
user of the system. Each vendor owns projects, clusters, products, applications, deployments,
and containers.
• User—Each vendor may deﬁne several users that are allowed to manage objects (described
below).
• Product—A product is a single device. We deﬁne it as a product as it is the actual item that is
being sold by the vendor. Each product has a unique id and a name (that may not be unique) and
is part of a cluster. There are three types of products: development—products that are used during
development and debugging; beta-products that are used for beta testing; production—products
sold by the vendor.
• Cluster—A cluster is a group of products (devices). They usually run the same software and
are located in one geographical area (e.g., a collection of sensors and gateways aggregating
temperature information).
• Application—An application is a piece of information uniquely identifying the software that will
be deployed to a cluster or a product. Each application has a list of available version numbers
and a set of default parameters used to run the deployed piece of software.
• Container—This is the actual software package deployed to a device. It is stored in a repository.
• Deployment—A deployment is a link between a target (may it be a cluster or a product),
an application, a speciﬁc application version number, and a set of run parameters. After creating a
deployment, all target products will make sure that they run the latest version of that application.
When deleting a deployment, all targets will make sure they rollback the application to the
previous version.
• Event—An event is a log of an action that has happened at a certain point in the infrastructure.
Examples of events are login and logout of users, and product updates.
The software update system we propose relies on three main components: the products, the server,
and the deployments, where the products interact with the server and run applications packaged as
deployments. To describe this complete infrastructure, we have developed a mathematical model
that aims to serve as an abstraction for a generic IoT application update solution. Based on it, various
systems addressing particular scenarios and use-cases can be implemented.
To describe the model we propose, we ﬁrst have to deﬁne the following sets that will be used
throughout this section:
• P the set of all possible product ids, the actual value types being deﬁned by each
technical implementation;
• C the set of all possible cluster ids, the actual value types being deﬁned by each
technical implementation;
• K the set of all possible public key infrastructure (PKI), keys, such as RSA [50] or ECC [51];
• Pa the set of all possible additional parameters, the type of values from this set will be deﬁned by
each technical implementation;
• A the set of all possible application ids, the actual value types being deﬁned by each
technical implementation;
• S the set of all possible digital signatures resulted from using the keys from K;
• U a set of unique tokens, used by a product for authentication purposes, the actual value types
being deﬁned by each technical implementation;
````

## PDF page 11

````text
Sensors 2020, 20, 4393 11 of 34
• E a set of errors that can appear, the actual value types being deﬁned by each
technical implementation.
Additionally, we deﬁne the set T consisting of the product types (1) available. We have deﬁned
three types of products: development, used for interactive application development and testing, beta
used for testing applications in an environment similar to the production one, and production that are
the actual devices deployed in the ﬁeld:
T ={development , beta, production} (1)
Using the sets deﬁned above, we have developed a mathematical model deﬁning the key
components of the proposed IoT update infrastructure.
3.3. The Mathematical Model
In the proposed model, the product represents an abstraction of a device. Therefore, we deﬁne
the space M (2) representing all the products. The product vector’sdimensions are its id, its cluster’s id,
its product and cluster private keys, its type, and some additional parameters that are dependent on
each technical implementation:
M = P× C× K× K× T× Pa (2)
A product is represented by a vector− →m (3), also called the manifest:
− →m : M = (id product , idcluster , keycluster , key product , type ) (3)
We deﬁne the following projection functions for M vector space that allows us to obtain the vector
components on each axis: the product function (4) projects− →m onto the id product∈ P, a value uniquely
deﬁning a product; the cluster function (5) projects− →m onto the idcluster ∈ C, a value that uniquely
identiﬁes the cluster to which the product belongs to; the kc (6) and kp functions (7) project− →m onto the
key product∈ K and keycluster∈ K representing the product’s private key and the cluster’s private key;
the type function (8) projects− →m onto the type∈ T representing the product type, and the parameters
function (9) projects− →m onto the parameters ∈ Pa representing other parameters that are speciﬁc to
the implementation:
product (− →m ) : M→ P =− →m× (1, 0, 0, 0, 0, 0)T (4)
cluster (− →m ) : M→ C =− →m× (0, 1, 0, 0, 0, 0)T (5)
kc(− →m ) : M→ K =− →m× (0, 0, 1, 0, 0, 0)T (6)
kp(− →m ) : M→ K =− →m× (0, 0, 0, 1, 0, 0)T (7)
type (− →m ) : M→ T =− →m× (0, 0, 0, 0, 1, 0)T (8)
parameters (− →m ) : M→ Pa =− →m× (0, 0, 0, 0, 0, 1)T (9)
We deﬁne the kT the public key corresponding to the private key k∈ K.
3.3.1. The Deployment Model
A deployment is any version of an application that can be run on one or multiple products.
The deployment is built based on containers, which are the actual elements than get deployed and run
on the products. In this model, we deﬁne the set of all available containers as a repository ( R (10)).
An element of this set identiﬁes an application and ties it to one of its versions.
R⊂ A× N (10)
````

## PDF page 12

````text
Sensors 2020, 20, 4393 12 of 34
To represent all the versions of an application, we deﬁne a function v (11).
v(idapp ) : A→ P(N) =
{
n|(idapp , n)∈ R
}
(11)
Remark 1. As outlined in (11), an application can be deﬁned without having any versions. This means that
there is no code that can be run for that application at the current moment.
Further on, we deﬁne two types of deployments: cluster-bound deployments and product-bound
deployments. A cluster-bound deployment is a mapping between a container of R, a cluster of C,
and a product type of T (12).
DC⊂ R× C× T (12)
A product-bound deployment is a mapping between a container of R, a product of P, and a
product type of T (13):
DP⊂ R× P× T (13)
The list of all containers that have to exist on a product that is part of a cluster-bound deployment
is obtained by using the dc function (14). These containers reside on the product’s storage but are not
necessarily run.
dc(− →m ) : M→ P(R) =
{
(idapp , vapp )|(idapp , vapp , cluster (− →m ), type (− →m )∈ DC
}
(14)
The list of all containers that have to exist on a product in the case of a product-bound deployment
is obtained by using the dp function (15). These containers reside on the product’s storage but are not
necessarily run:
dp(− →m ) : M→ P(R) =
{
(idapp , vapp )|(idapp , vapp , product (− →m ), type (− →m )∈ DP
}
(15)
Remark 2. From (14) and (15), we can infer that a product might store several versions of the same application.
We deﬁne the function d (16) as the union between the set of containers that have to be stored on
a product that is part of a cluster-bound deployment and the set of containers that have to be stored on
a product that is part of a product-bound deployment:
d(− →m ) : M→ P(R) = dc(− →m )∪ dp(− →m ) (16)
Remark 3. From (16), we can infer that a product might store zero or more containers.
Another aspect we consider important in the modelling of this system is the containment of
crashing applications. In this regard, we deﬁne tcrashes as being a threshold of the number of times
an application is allowed to crash (stop with an error) before the system marks it as non functional.
This threshold is necessary as applications might crash for several reasons, some of them not related to
the application itself. We deﬁne run (17) as the function that runs a version of an application using
a product at a time t. The function returns the application’s exit error code. If this error code is 0,
the application has exited successfully. Otherwise, the application is considered to have crashed:
run(− →m , idapp , vapp , t) : M× R× N→ Z (17)
````

## PDF page 13

````text
Sensors 2020, 20, 4393 13 of 34
We also deﬁne the number of crashes (18) as a function dependent on each product, applications,
and version, and it returns the number of times the run function has returned a value different from 0
in the to− t interval:
crashes (− →m , idapp , vapp , t) : M× R× N→ N =
t
∑
n=0
(run(− →m , idapp , vapp , n)̸= 0) (18)
The containers that have to be run at a time t are deﬁned by the function rset (19). The function
takes as arguments the product manifest − →m and the time t and provides a set of R elements.
Each element of R is uniquely identiﬁed by the application id which is linked to the highest version
that is known to run without having crashed more than tcrashes times (the crash threshold). This is in
agreement with design constraint 5, which states that applications should be rolled back to the latest
stable version:
rset (− →m , t) : M× N→ P(R) =
{
(idapp , vapp )| max
({
vapp|crashes (− →m , idapp , vapp , t) < tcrashes
})}
(19)
3.3.2. The Server Model
The server is the component orchestrating the entire system. The server manages the application
deployments and communicates with the connected products to deploy the new software version.
Before describing the manner in which the product and the server exchange messages, we have to
deﬁne the reqs function.
reqs (20) is a function that depends on the time variable t and it returns its value at the time t− 1
increased by one unit:
reqs(t) : N→ N = reqs(t− 1) + 1 (20)
An exchange represents a pair of packets (preq(− →m , n, t), pres(− →m , n, t)) deﬁned by the functions (27)
and (38) that are exchanged between a product− →m and the server at speciﬁc time intervals. Before we
go into the details of an exchange, we have to deﬁne the speciﬁc elements involved.
3.3.3. Token Generation
We have deﬁned above the token as a unique element used for the authentication of the product.
A new token element is generated by the token (21) function, which takes the time t and the product
vector m as arguments:
token (t,− →m ) : N× M→ N =
{
tn, t̸= 0∧∀ to∈ N,∀mo∈ M, tn̸= token (to,− →mo)∧ to̸= t
0, t = 0
(21)
3.3.4. Request/Response Data
We design the communication between the server and the product as request–response pairs,
based on the server–client paradigm. In this context, we deﬁneDreq as the set of all possible request data
that a product may send to the server andDres as the set of all possible response data that the server may
send in reply. The actual request and response values are deﬁned by each technical implementation.
The payload function (22) will collect and provide all the request datareqn generated for the server
since the last successful exchange:
payload (− →m , n, t) : M× N× N→ P(Dreq) =
t⋃
tr∈Q=t−1
{reqn(tr)} (22)
````

## PDF page 14

````text
Sensors 2020, 20, 4393 14 of 34
We deﬁne the Preq (23) set containing all the possible exchange packets that can be sent from the
product to the server and the Pres set containing all the possible exchange packets that can be sent from
the server to the product:
Preq⊂ P× N× N× U× P(Dreq) (23)
3.3.5. Nonce
We deﬁne nonce as a function (24) that receives a natural sequence number as a parameter and
returns a unique number:
nonce (n, t) : N× N→ N = un,∀k∈ N,∀to∈ N∧ k̸= n∧ to̸= t∧ nonce (k, to)̸= un (24)
The nonce element is often used in the context of data-transmission security [ 52]. It is a
cryptography element that is uniquely generated in a non-predictable way, usually using random
number generators, for each transmitted packet to ensure that the same packet is not reused, thus
preventing replay attacks [53]. As many products will report telemetry data whose content might be
predictable, adding a nonce to the packets adds some randomness to it, thus making key inference
harder. In a similar manner, we use thenonce function to make sure duplicate packets are not processed.
Therefore, the server relies on a nonces (25) function that keeps track of the nonce numbers that have
been received from each product before the time t:
nonces p(− →m , t) : M× N× N→ P(N) = nonces p(− →m , t− 1)∪ reqnonce
(
preq(− →m , t)
)
(25)
We also deﬁne a nonces s (26) function that keeps track of the nonce numbers received by a product
from the server:
nonces s(t) : N→ Nn = nonces s(t− 1)∪ nonce s(t) (26)
3.3.6. Sending/Receiving Exchange Packets
The communication between the server and the products is based on exchanges, which we deﬁned
above as pairs of request and response packets.
All the request packets are sent sequentially, each of them having a sequence numbern as attribute.
The function preq (27) describes one request packet. The result of the function contains the id of the
product, a nonce, the sequence number n, the token provided by the server during the connect request,
and the payload:
preq(− →m , n, t) : M× N× N→ Preq =
(
product (− →m ), nonce (n, t), n, token (t,− →m ), payload (n)
)
(27)
The ﬁnal exchange packet is digitally signed using the kp(− →m ) as the signature is added to the
request packet (28), and sent to the server:
exchange req
(
preq(− →m , n, t)
)
: PreqN× N→ Preq× S =
(
preq(− →m , n, t), sign
(
preq(− →m , n, t), kp(− →m )
))
(28)
Further on, we deﬁne the req p function (29) that projects the product id from an exchange packet.
In a similar manner, (30)–(32) project the token , nonce, and sequence number n from a packet:
req p(p) : Preq→ M =− →m , p× (1, 0, 0, .....)T = product (− →m ) (29)
reqtoken (p) : Preq→ N = p× (0, 0, 0, 1, .....)T (30)
reqnonce (p) : Preq→ N = p× (0, 0, 1, 0, .....)T (31)
reqn(p) : Preq→ N = p× (0, 1, 0, 0, .....)T (32)
````

## PDF page 15

````text
Sensors 2020, 20, 4393 15 of 34
We also deﬁne the req payload function (33) that returns the payload vector associated with an
exchange packet:
req payload (p) : Preq→ N = p× (0, 0, 0, 0, 1, 1, 1, 1, 1, .....)T (33)
When received by the server, the packet’s digital signature is checked for authenticity using the
accept (34) function. If the check is successful, the packet is veriﬁed against packet replay [54] using
the nonce and sequence number. If the exchange packet is accepted by the server, it uses the response
function (35), to generate a response packet payload.
We deﬁne the accept p function (34) that the server applies to each received exchange packet to
determine if a packet should be accepted or not:
accept p
(
p, s, t) : Preq× S× N→ B =



1, sign
(
p, kp
(
req p(p)
)T)
= s∧
reqtoken (p) = token
(
t, req p(p)
)
∧
reqnonce (p) /∈ nonces p
(
req p(p), t− 1
)
0, otherwise
(34)
If the packet is accepted by the server, the server will process it and generate a response (35):
response (− →m , n, t, req payload (p)) : M× N× N× P(Dreq)→ Dres ={res1, res2, ...}, (35)
We deﬁne the response packet vector space, containing all the possible packets sent from the
server to the product, as Pres (36):
Pres⊂ P× N× N× (P(Dres)∪ E) (36)
The function pres (38) describes one response packet. The result of the function contains the id of
the product that the response is targeted at and the actual response (37):
pres : Preq× K× N→ Pres (37)
pres (p, s, t) =



(
req p
(
p
)
, nonce s
(
t
)
, n, response
(
req p(p), reqn(n), t, req payload (p)
))
, accept p(p, s, t) = 1
(
req p(p), nonce s(t), n, error∈ E
)
, accept p(p, s, t) = 0
(38)
The exchange packet sent to the product is generated using the exchange res function (39).
This takes as an argument the response packet (38) and the server key, signs the packet, and attaches
the key:
exchange res
(
pres(p, s)
)
: Pres× S→ Pres× S =
(
pres(p, s), sign
(
pres(p), ks
))
(39)
On the product side, when a packet is received, the accept function veriﬁes the packet’s
authenticity using the digital signature and whether it is a retransmitted packet using the
nonce element:
accept s
(
p, s, t) : Pres× S× N→ B =



1, sign
(
p, kT
s
)
= s∧
nonce (p) /∈ nonces s(t− 1)
0, otherwise
(40)
If the packet is accepted, the response data are sent to the product software components that will
process the data. An example of possible data is the deployment set.
````

## PDF page 16

````text
Sensors 2020, 20, 4393 16 of 34
3.3.7. Product Registration
Before a product can exchange packets with the server, it has to register to it. For this, the server
stores a set of known products Pm⊂ M, called manually provisioned products. Additionally, the server
stores a set of known products Ps⊂ M, called self-provisioned products. The union of the two sets
deﬁnes all the registered products (Pall = Pm∪ Ps⊂ M).
A product will use the next p function (41) to determine the next packet’s sequence number.
The function relies on the result of the previous response. If this is an error, the function value is 0,
which means the device has to register with the server before it can send any exchange packets:
next p(− →m , n, t) : M× N× N→ N =
{
0, response
(
pres(p, s, n, t)
)
∈ E
n + 1, otherwise
(41)
Depending on the provisioning type, the product will generate a product private key used
by the register s function (42) to self-register or by the register m function (43) for a manually
provisioned registration.
Each of the register messages is composed out of the product vector m, a nonce value, and a
digital signature.
register s(− →m , t) : M× N→ M× N× S =
(− →m , nonce (t), sign
(− →m , nonce (t), kc(− →m )
))
(42)
register m(− →m , t) : M× N→ M× N× S =
(− →m , nonce (t), sign
(− →m , nonce (t), kp(− →m )
))
(43)
On the server side, the register message is authenticated and veriﬁed against packet replay by
applying the accept register (44) function. If the packet is accepted, the server resets the packet counter n
and generates a regular response packet that contains a product token:
accept register
(− →m , s) : M× N× S→ B =



1,
(
sign
(− →m , kp(− →m )T)
= s∧
nonce (p) /∈ nonces register (t)∧
product (− →m )∈ Pm
)
∪
(
sign
(− →m , kc(cluster (− →m ))T)
=− →m∧ nonce /∈ nonces register
)
0, otherwise
(44)
register r(− →m ) : M→ M× N× S =
(− →m , nonce, token , sign
(
(− →m , nonce, token ), ks
))
(45)
In this section, we have presented a generic mathematical model for a remote deployment system.
This model can be applied in practice to any type of devices, from constrained devices to devices with
more processing power. It provides a theoretical starting point of any remote deployment system.
Most of the existing commercial deployment systems, such as Balena [8] or Mender [7] can apply to
this model.
4. Test Implementation for Model Validation
Using the mathematical model described above, we have designed a reference implementation
called IoTWay [55]. Our main focus, here, lies on using open standards and protocols that are proven
to be safe and secure. Further on, we will describe all the components that we have implemented and
how they relate to the mathematical model.
````

## PDF page 17

````text
Sensors 2020, 20, 4393 17 of 34
4.1. Proposed Architecture
Our implementation has four main functional components, which we detail below: the server, the
repository, the deployer, and the client. These components are depicted in Figure 3.
Figure 3. IoTWay system high-level architecture.
The server handles user and product authentication, cluster, product, application and deployment
management, and event logging. As deﬁned by the design, constraint 10 states that IoTWay should be
able to integrate with any existing environment, the server is designed as a collection of web services
accessed via a REST API interface. Data transfer is done using the HTTPS protocol with data in
JSON [56] format.
The repository is a private air-gaped container repository. It relies on the server for authentication
using a token bearer OAuth [57] method.
The deployer is a piece of software running on each product. It manages the product by handling
container installation and running, ﬁle system mappings for the containers, and event logging.
Optionally, the deployer offers an active (bidirectional) link between the product and the server
used for a shell or a remote connection. This will be described further on.
The client is a pseudo component that allows vendors to interact with the server and the products.
This component is optional, as vendors may choose to directly integrate the IoTWay server into their
existing environment via JSON REST API.
The update mechanism starts with the deployer querying the server for the list of deployments
(application and version) that are scheduled to run on the product. The server authenticates the
product and provides the product deployer a list of deployments together with the set of credentials
associated with the container repository. The deployer downloads the containers from the repository
and manages them.
4.2. Details on the Server
The server is the central information and orchestration point; it is the component that keeps track
of all the products, clusters, applications, deployments, users, and the associated access rights. It has
````

## PDF page 18

````text
Sensors 2020, 20, 4393 18 of 34
several components: the user manager, the product manager, the application manager, the events
manager, and the remote manager.
The user manager is responsible for user authentication. All of the objects, clusters, products,
applications, deployments, and events belong to a user.
4.2.1. User
The user is an object that represents an actual person that uses the system. Users are able to
manage clusters, provision and manage products, deﬁne applications, manage deployments, view
events, and interact with products using a remote connection.
A user is identiﬁed by a universal unique identiﬁer (UUID). This enables users to be ported from
one system to the other. A user owns clusters, products, applications, deployments, and projects.
4.2.2. Cluster
A cluster is a grouping of products. Usually, products in a cluster are similar and run the same
software. Similarly to users, clusters are identiﬁed by a UUID. A cluster has a name, a PKI key pair,
and a list of allowed products (the only products that can connect to the server).
All products in a cluster must run on the same hardware and operating system. This is what we
call the cluster’s platform.
The cluster also deﬁnes the way its products are provisioned: manually or self-provisioning.
The ﬁrst approach implies that the products are provisioned by the user. This can be done via a
REST API call, so vendors might be able to integrate this into their systems. Usually, this method is
used for development and beta products, as there are only a few of them. For production products,
vendors have the option to provision them manually, via the REST API, or use the self-provisioning
option. For the latter, each cluster uses a PKI key pair. Section 4.4.1 will discuss in detail the product
authentication and provisioning.
As products can use different hardware and software platforms, there is no speciﬁc way to deﬁne
how some actions should be performed. This cluster implementation allows the user to deﬁne several
scripts that will be run on the products so the platform can be adapted to the user’s use case.
4.2.3. Product
The product stores information about a device. Each device is identiﬁed by a UUID.
This model allows users to follow the complete product development life cycle. As deﬁned by (1),
there are three types of products:
• Development products have a special deployer installed on them, allowing developers to directly
access the product by using a console and run applications on it. Applications are bundled into
containers and deployed on the products, thus simulating an environment similar to the one
in production.
• Beta products are identical in all aspects to the products deployed in the ﬁeld. The only difference
is a ﬂag that tags them as beta devices. When deploying a new application or new application
version, this is initially deployed onto beta products for testing purposes. When testing is done,
deployments are upgraded into production.
• Production products are the ones deployed in the ﬁeld. These are the products that the customers
interact with.
From the security point of view, each product has a PKI key pair, an access token, and a symmetric
key. The ﬁrst two are used for product authentication as described by (28) and (42), while the symmetric
keys are used for constrained hardware products authentication (where PKI digital signatures are not
available due to technical limitations).
The implementation deﬁnes the following format for the Pa set:
````

## PDF page 19

````text
Sensors 2020, 20, 4393 19 of 34
• serial—a vendor deﬁned string that uniquely identiﬁes a product;
• hardware—a string deﬁning the product’s hardware;
• update—the update schedule;
• restrictUpdate—allows the product to completely disable updates, users might not want to update
their products for several reasons as stated by design constraint 7;
• restrictAccess—allows users to disable remote control the product, vendors may enable this feature
so that they can remotely connect to the product as stated by design constraint 7;
• location—the GPS location of the product.
For situations in which a product is stolen or altered, vendors have the option to disallow any
incoming connections from that product.
4.2.4. Application
The application object represents a set of parameters required to run a piece of software on a
product. Each application is identiﬁed by a fully qualiﬁed domain name (FQDN). The application has
a list of available software versions.
Software pieces are bundled into docker containers, meaning that they are shipped together with
all the libraries required for the software to run. As these containers can become rather large, docker
allows several versions of the same application to share the libraries component. This makes the
deployment process more efﬁcient as it enables differential updates in the way design constraints 3
and 9 state.
4.3. Details on the Repository
The repository is used to store the container images that the products download during the update
process. Our repository implementation uses the ofﬁcial private docker registry [58] deployed using
several kubernetes pods to which we have attached a persistent volume.
4.4. Details on the Deployer
Deployments are a link between an application, a version of an application, a product type, and
a target. The technical implementation deﬁnes an extra set of run parameters that are speciﬁc to the
application environment (e.g., conﬁgure container characteristics).
The deployer is the IoTWay component that handles the launch and management of applications
on products. Besides managing the application containers, the deployer is responsible for collecting
and reporting information about the product and, if needed, it creates a live link between the product
and the vendor.
Figure 4 illustrates the product software stack. The product is running an operating system that
can support containers. As deﬁned by the design constraint 10, the IoTWay should integrate with any
solution that the vendor already has, and any Linux operating system that allows containers should
enable this easy integration.
Container Engine
io.iotway.starter io.iotway.deployer app.id.one app.id.two app.id.three
Operating System
Figure 4. The IoTWay product software stack.
````

## PDF page 20

````text
Sensors 2020, 20, 4393 20 of 34
On top of the operating system, a container engine is running that may be compiled as a static
binary, thus it does not impose any restriction on what version of the Linux operating system it requires.
Any container system whose kernel is capable of meeting the requirements for namespaces, cgroups,
and overlayfs is compatible with the IoTWay model implementation.
All the applications that run on the product are packaged into containers and run by the container
engine. The engine is the only piece of software running outside the container. This implies that the
IoTWay deployer is itself a container. From a more detailed point of view, the deployer is conﬁgured
as two containers: the starter and the actual deployer.
The purpose of the starter is to launch the deployer and make sure that it runs properly.
One drawback of this system is that the starter is not updatable via the normal application update
system. It can be updated only by a full system update.
The deployer, on the other hand, is updated in a similar manner to the applications. Once updated,
the starter ensures that the new version of the deployer starts and keeps running. If the deployer fails
to launch or crashes several times (18) in a row, the starter will classify this version as non-functional
and it will revert the deployer to the previously known working version, while the server will be
notiﬁed about the failure. With this approach, we can ensure reliable updates in the module underlying
the application layer.
When asking for an update, each product will receive a list of deployments that are assigned
to it (16). This consists of the deployments targeting the product’s cluster superposed with the
deployments targeting that speciﬁc product. Further on, products will download all the containers
speciﬁc to the versions of the applications in that list that are not already stored on the product. Next,
the container-speciﬁc to the latest version of each application (19) will be run.
Storing several container versions for each application makes rollback fast and easy, as per design
constraint 5.
In its implementation, the deployer relies on the following components:
• Setup—It is responsible for reading the product conﬁgurations and setting up the deployer;
• Uplink—It is responsible for connecting the product to the server. It uses the keys and (if available)
the TPM to digitally sign exchange packets (28) and send them to the server;
• WebSocket—It is responsible for creating a permanent connection to the server. It is used by
remote control components like Shell or Remote;
• Shell—It uses the WebSocket component and offers the ability to access the shell on the product
remotely. Users are able to directly control the system on the product. This is not recommended
for production environments;
• Remote—It uses the WebSocket component and offers the possibility to tunnel a network connection
from the user to the product;
• Application Manager—It is responsible for managing the software that has to run on the product.
In the scheduled update interval, it connects to the server via Uplink and downloads the new
deployments manifest;
• Container Manager—It is responsible for managing the containers running on the product.
Based on the input from the Application Manager, it downloads, starts, and stops containers.
Figure 5 shows all the components and the relationships between them and their interaction with
the container engine.
````

## PDF page 21

````text
Sensors 2020, 20, 4393 21 of 34
Container Manager
Uplink
Shell Remote
WebSocket
Setup App Manager
IoTWay Server
Container
Repository
Container Engine
io.iotway.starter io.iotway.deployer app.id.one app.id.two app.id.three
Figure 5. The IoTWay architecture components and how they communicate.
4.4.1. Provisioning
Before a product is able to communicate with the server, it has to be provisioned. We deﬁned
two kinds of provisioning: manual provisioning and self-provisioning. While it ﬁrst implies that the user
manually adds the product to a cluster,self-provisioning allows products to register themselves with
the server.
Products are shipped to the customers ﬂashed with the speciﬁc provisioning information under
the form of a provisioning ﬁle. The provisioning ﬁle is the implementation of the − →m vector (3)
described in the mathematical model. It contains the cluster’s private key kc(− →m ) and a product’s
private key kp(− →m ).
In our technical implementation, the provisioning ﬁle has a JSON format storing the
necessary information.
The parameters Pa are represented by several options related to the product interaction with
the server:
• repository —the address of the repository where the containers are stored;
• server —the address of the server;
• shell —whether the device should allow remote access to it via a shell; this is not recommended
for production products;
• access —whether the device should perform any communication with the server;
• update —whether the device should perform updates.
If possible, we recommend the placement of the keys ( kc(− →m ) and kp(− →m )) into the product’s TPM
instead of the provisioning JSON ﬁle.
The ﬁrst time self-provisioned products connect to the server; they have to authenticate with
the cluster’s private key kc(− →m ) and require to be provisioned (42). The server will authenticate the
product with the public key and add the product to the cluster (44). In the technical implementation,
products may be further ﬁltered using a list of self-provisionable products (allow products) set in the
cluster’s properties. Figure 6 describes the process.
````

## PDF page 22

````text
Sensors 2020, 20, 4393 22 of 34
After provisioning, the server will remember the product’s public key and will use it to further
authenticate the product. The product will use its product private keykc to sign the exchange messages
from now on ((28) and (43)).
Self Provisioning
Request
(product id, product
key, ...)
YesNo Message
is signed with 
cluster key?
No
No YesCluster allows
self provisioning?
Provision product
(store product key)Reject
YesNo Product serial 
is in the cluster's 
allow list?
Yes Cluster has an 
allow list?
Figure 6. A ﬂowchart showing the product self provisioning at the server.
4.4.2. Scheduled Updates
To implement a solution suitable also for industrial usage, an important property consists of
scheduled updates. This is important as for some products, such as vending machines, updates should
not be performed during operating hours. This is in accordance with constraint 4.
This characteristic is implemented as a product property that stores a speciﬁc time frame when
any updates should be performed. The deployer always checks this property’s value before querying
the server for a new update. If the vendor does not specify a certain interval, a default interval is
generated during the product provisioning phase.
4.5. Details on the Client
The client is an optional component that enables the interaction with the server and the products.
In our implementation, it provides two management interfaces to the system: a WebUI developed
with Vue.JS [59] and Bootstrap [60], and a command line interface developed in NodeJS.
From the WebUI, users are able to see a dashboard similar to the one in Figure 7, manage clusters,
products, applications, deployments, and system events. For every product, users are able to view its
functioning parameters, such as CPU usage, memory usage, application statuses, and even the display,
according to design constraint 6.
The command line client allows users to perform the same tasks as with the WebUI, but through
a shell. This is useful for writing development and deployment scripts and also for integrating our
systems into other existing platforms. A novel feature provided by the command line client is the
remote connections. This implies tunneling a network connection from a user’s computer to a device via
the IoTWay server. The technology used for this is WebSockets. The client connects using a WebSocket
to the server, while product does the same. Using this technology, we have successfully tunneled a
Remote Framebuffer (RFB) [61] connection to the products, making development much easier.
````

## PDF page 23

````text
Sensors 2020, 20, 4393 23 of 34
Figure 7. IoTWay dashboard.
4.6. Further Details on Server Design and Implementation
We have chosen HTTPS as the protocol for product server communication. The TLS layer of
HTTPS allows the product to authenticate the server without any further implementation required on
the server or product side. HTTPS implements the sign function from the exchange response packets
((39) and (45)).
Remark 4. For full HTTPS security, the server has to provide a valid veriﬁable CA certiﬁcate to the product.
4.6.1. Authentication
A special aspect of the communication between the server and the product is product
authentication. First of all, as this is a production environment, authentication needs to be twofold:
ﬁrst, the product has to authenticate the server and, second, the server has to authenticate the product.
The product uses an HTTPS link to the server and authenticates the server using the CA certiﬁcate
authentication. As long as the public keys stored on the product are kept up to date, there should be
no issue with this method.
The authentication of the product implemented differently. The product communicates with the
server using a series of HTTPS POST messages that may be completely independent of each other
and may be sent using different TCP connections. This series of message exchange is handled by the
product’suplink. As the HTTPS POST requests might be sent at very different time intervals and over
several TCP and SSL connections, the link is susceptible to replay attacks [54]. Usually, this kind of
attack may be stopped using timestamps, but, in our case, the involved devices might not have an RTC
or might have a drifting clock. To prevent this, the connection uses a packet counter calledupFrame
and a nonce. This notion is inspired by the LoRaWAN protocol [62]. The product uses its private key,
usually stored in the TPM, to digitally sign every message (packet) that it sends to the server.
The uplink may be deﬁned in relation to two different product states: unregistered and registered.
Before exchanging any relevant information, a product needs to register with the server to receive an
authentication token and reset the packet counter. The server receives a register request and veriﬁes
the signature. If the signature is valid, it generates a unique, one-time-use, random token, and resets
the packet counter to 0. It then sends the token to the product.
Upon receiving the registration response, the product is now in theregistered state. From this point
on, the product will increase the packet counter upFrame with each packet that it sends. The server will
````

## PDF page 24

````text
Sensors 2020, 20, 4393 24 of 34
ignore any packets that have an upFrame lower than the frame counter it has stored in its database.
When a new valid packet is received, the frame counter is set to that packet’supFrame value.
Figure 8 describes the whole connection ﬂow from the product’s point of view.
Yes
Startup
Yes
NoIs already
registered?
Register
Yes Registration
successful?
store token
upFrame = 0 Wait timeout
No
send exchange
Yes
Yes
Success?
wait timeout
No
No Authentication 
Error?
No
Is provisioned? Self Provision
Figure 8. A ﬂowchart showing the connection sequence between the product and the server.
4.6.2. Exchange
Due to the fact that products might have limited Internet bandwidth, HTTPS POST messages
are sent to the server using an exchange schedule. The deployer’s uplink component will store all the
requests from other components (e.g, shell, application manager) in a queue (22) and bundle them
together in a periodical exchange packet with the server. Each packet p sent to the server is composed
out of the productId, nonce, upFrame, token, and payload.
4.7. Security Policies
In order to ensure the security of the proposed system, we implemented several policies targeting
multiple components of the infrastructure. With this, we aim to reduce the security surface attack and
mitigate various security risks.
The ﬁrst policy relies on authentication. Therefore, product and server authenticate each other
using PKI mechanisms. Products authenticate the server using HTTPS messages, while the server
authenticates the products using the cluster and the product key.
To ensure the security related to the device being exposed to external factors (all devices receive
data from the cloud), we used both nonces and packet counters. This makes reply attacks hard
to employ.
At the device level, isolation policies are implemented based on containers. All applications run
in separate containers that do not have root privileges unless speciﬁcally required. This prevents
````

## PDF page 25

````text
Sensors 2020, 20, 4393 25 of 34
applications from interfering with each other and accessing each other’s data. Real network interfaces
are also hidden from applications unless necessary.
5. Discussion and Results
To assess the functionality of the model and technical implementation presented above,
we implemented a management and update infrastructure on top of which smart soda dispenser
machines were deployed. To evaluate the efﬁciency of the model, at each layer of the IoT stack,
we employed multiple different technologies with a twofold purpose. First, we aim to measure the
impact the update process has on the performance of the rest of the components (e.g., increased energy
consumption, high network load that leads to unstable connections). Secondly, the target is to build a
deployment infrastructure that can be integrated with various heterogeneous systems. Therefore, the
target is to obtain a general, stable, secure, and efﬁcient implementation of the update model presented
in the previous sections.
The use-case consists of multiple soda dispenser machines connected to the cloud with the
purpose of uploading status and consumption data. All machines integrate various sensors measuring
the water ﬁlter status, the quantity of disposed beverage, the machine temperature and energy
consumption. The users interact with the dispenser via a touchscreen that displays selection buttons
for the beverages and a start/stop button to control the liquid ﬂow. Furthermore, the vendors have
access to a management interface where they can manipulate the dispensers, view their status (e.g.,
connected/disconnected, running/not running, expired water ﬁlter) and update the software.
5.1. Technologies Used
In building up the proposed use-case, we tried several approaches with the aim of identifying the
most suitable solutions. Further on, we describe the technologies we used together with the advantages
and the disadvantages we identiﬁed.
5.1.1. Hardware
The hardware integrated into the dispensing machines consists of an embedded computer that is
connected to electromechanical relays controlling the liquid pumps and to a smart ﬁlter that measures
the dispensed liquid quantity. For the embedded computers, we decided to work with two of the most
popular platforms: Raspberry Pi [63] and BeagleBone Black [64].
The Raspberry Pi is one of the most used prototyping embedded computers and is very robust
and resilient to short circuits and current spikes. Although not initially designed for industrial use,
the Raspberry Pi has an industrial version. Vendors provide this version in robust encases exposing
speciﬁc industry-standard connectors. As a result, many commercial and industrial IoT applications
consist of Raspberry Pi devices [65].
The BeagleBone board, on the other hand, is easier to integrate into other devices as it is open
hardware. The BeagleBone schematics are public and any producer can adapt it to their requirements
and build their own device. In regard to the speciﬁc BeagleBone Black device that we used, it has
reduced capabilities compared to the Raspberry Pi, which proved to be unsuitable for this use-case.
This result is dependent on the software’s characteristics, which is detailed in Section 5.4.
5.1.2. Software
For both of the embedded computers, Raspberry Pi and BeagleBone Black, we used the ofﬁcial
operating system distribution promoted by the hardware producers, both Debian-based. Both images
are the stripped-down versions, without the graphical interface.
To implement the containers on top of which the applications run, we used two of the most
common technologies: Docker [44] and Balena [8]. Both of them were statically compiled, resulting in
one single binary. While Balena was speciﬁcally designed for embedded devices, we experienced (at
````

## PDF page 26

````text
Sensors 2020, 20, 4393 26 of 34
the time of implementation, 2019) several container engine crashes. Docker, on the other hand, proved
to be very stable, so the ﬁnal product was shipped with Docker.
5.2. Network Connection
An important parameter in the implementation is the device network connection. As the software
transfer is made from the cloud using the HTTPS protocol, an Internet connection is required. In the
presented use case, we used Ethernet, Wi-Fi, and 4G to connect the dispensers to the cloud. This enabled
us to test the deployment infrastructure over a stable network connection (Ethernet) but also over
connections that had a high rate of packet loss (Wi-Fi and 4G).
The Ethernet connection supported transfers of 100 Mb/s with no transmission errors. The 4G
connection for some of the devices had 10% packet loss. In several cases, the Wi-Fi gateway was placed
in a sub-optimal position by the commercial partner that handled the physical deployment, leading to
poor signal quality and resulting in an approximate rate of 30% packet loss. This enabled us to test the
system’s efﬁciency for devices deployed in remote areas having limited network access.
5.3. Cloud Infrastructure
We have designed our implementation using kuberenetes [ 66] versions 1.7 and 1.12 clusters.
The server is a collection of REST micro-services running on several pods.
A MongoDB [67] distributed database has been used for persistent data storage. We have used
MongoDB Atlas [68] and Azure DocumentDB [69]. While both of them had a very good response time
(less than 1 ms), Document DB proved to be very expensive as it is charged per request. For about
50 devices with under normal functioning, pricing went up to around $2000/month. On the other
hand, MongoDB Atlas proved to be slower in response then Azure Document, having a response time
of around 5 ms. Table 2 shows a comparison of the two.
Table 2. Pricing and average query speed for MongoDB used for 100 devices and 3 users.
Database Pricing (USD/Month) Speed/Query
MongoDB Atlas 50 5 ms
Azure DocumentDB 2000 1 ms
Azure DocumentDB (with redis cache) 100 0.3 ms
As speed for Azure DocumentDB was very good but it was charged per query, we discovered
that most of the queries were due to users logging in and performing actions. To optimize, we used a
Redis [70] High Availability cluster for cashing data. This reduced the cost to around $100/month and
improved the query speed by around 70%.
Remark 5. MongoDB Atlas is charging by data size, not per request. The $50 price was offering 10 GB of
storage out of which IoTWay used less than 500 MB.
We used two cloud providers to deploy the kuberenetes cluster: Azure AKS (preview at the
time) [71] and Amazon EKS. While Azure AKS was easier to set up, the kubernetes control plane
being fully managed by Azure, we had a lot of issues with pods being stuck in Terminating status and
nodes sometimes disconnected. As Azure had no SLA at the time, we had to switch to another cloud
provider and we chose Amazon Web Services.
The Amazon EKS setup was not that straightforward; we had to provision the control plane nodes
more or less manually. After that, everything went pretty smooth. We still experienced some pods
being stuck in Terminating, but much less often than in AKS. Amazon AKS did offer an SLA at the
time, issues were quickly solved. The server infrastructure is described in Figure 9.
````

## PDF page 27

````text
Sensors 2020, 20, 4393 27 of 34
Cloud
MongoDB
Kubernetes Cluster
Server PodServer PodServer Pod
Server Service
Persistent
Storage
IoTWay Server Entry
Server PodServer PodDocker Registry Pod
Repository Service
Redis HA PodRedis HA PodRedis HA Pod
Redis HA Service
Figure 9. IoTWay server infrastructure.
5.4. Deployed Software
During the implementation of this model, we have run several applications on products ranging
from simple data acquiring software to applications that have a display and interact with the users.
The largest deployment of products that we have done is around 100 soda dispenser machines,
running in Romania, India, and the United States. The software running on the products was designed
as an electron [72] application running on top of an Xorg Server [73].
As Table 3 points out, machines built on top of the BeagleBone Black were not able to properly
run the soda dispenser application. The Raspberry Pi, having four cores, was able to perfectly run the
software and performance improved signiﬁcantly when GPU render was active. The load average is
computed as the average CPU usage (in %) ore a time span of 10 min. We ran the same software on the
three devices, and as it can be seen from the numbers, the average load greatly decreases when using
the GPU render. The data conﬁrm what we suspected: that most of the CPU and memory load was the
result of the UI software render.
Due to the high load on the BeagleBone Black, we experienced a high amount of network packet
loss and disconnects. Even in these conditions, we were able to eventually successfully update the
machines, the system being able to recover the machines from several update failures.
Table 3. Machine performance.
Platform CPU Speed RAM Avg Load Avg RAM Load
BeagleBone Black 1.0 GHz 512 MB 150% 100%
Raspberry Pi 3 (no GPU driver) 4 x 1.2 GHz 1 GB 40% 60%
Raspberry Pi 3 (GPU driver) 4 x 1.2 GHz 1 GB 10% 60%
5.5. Updates Performances
To evaluate the model’s performance, we measured the size of the ﬁrst deployment and updates.
These differ as the platform is designed to support differential updates. In this context, during the
ﬁrst iteration, the ﬁrst deployment image size was around 1.2 GB, while the updates ranged between
200 MB and 300 MB. To optimize, we decreased the base container size by creating a more efﬁcient built
system and identifying and dropping unnecessary ﬁles created during the built process. In addition,
we reduced the number of messages being exchanged, resulting in an initial deployment size of 500 MB
and updates size ranging between 50 MB and 100 MB.
````

## PDF page 28

````text
Sensors 2020, 20, 4393 28 of 34
Following the optimization, the update retry rate decreased from 20% to 5% as most of the failed
updates were due to the unreliable network connection. Reducing the trafﬁc resulted in a higher
update success rate.
When considering the update time, the initial deployment time decreased from 1 h to 20–35 min,
while the update time decreased from 10–15 min to 5 min.
These results were obtained using a Raspberry Pi device (Table 4). For the BeagleBone, the update
retry rate and update time are 30% higher due to the hardware limitations.
Table 4. Update performances.
Initial Deployment Update Size Update Retry Initial Deployment Update Time
Size Rate Time
Initial 1.5 GB 500 MB 20% 1 h 10–15 min
Optimized 200–300 MB 50–100 MB 5% 35–20 min 5 min
Once update performances were improved, we used the system for the whole development
process of the soda dispenser machines. In total, for this use-case, we performed 133 software releases
on 100 soda dispensing machines (Table 5). Out of the total number of updates, 20 machines underwent
complete failures, most of them due to faulty hardware storage (SD card failures). In addition, due
to the hardware limitations of the BeagleBone Black devices, 30% of the total software deployments
failed. Most of the failures resulted from faulty disk writes and network packet losses. However, the
system maintained stability as the update infrastructure automatically rolled back all non-functioning
devices to the last working applications version.
Overall, we consider the use-case as a successful implementation of the update system in a
commercial production environment.
Table 5. Update numbers.
Platform Devices Updates Avg. Recovered Avg. Unrecovered Devices with
Devices/Update Devices/Updates Other Failures
BeagleBone Black 80 133 25 2 20
Raspberry Pi 3 30 133 3 0 0
5.6. Comparison of the Presented Model with Other Models
The solution proposed in the paper aims to address all the major aspects related to IoT updates in
sensor networks by providing a mathematical model to characterize a generic OTA update mechanism.
This comes in response to a lack of generic updates platform that we identiﬁed when analyzing other
solutions in both research and commercial literature. Therefore, our aim is to propose a general model
that can be implemented and adapted to any speciﬁc use-case.
However, when designing the proposed model, we took into account other existing solutions and
their proposed approaches. Furthermore, the mathematical model is presented in direct relation to a
technical implementation meant to validate it, which can be compared with other existing platforms.
As the model aims to address commercial use-cases, a comparison with the platforms identiﬁed in
Section 2.2.4 is appropriate.
Besides the characteristic generality of the model we propose, the platform is also built on top of
open technologies and is designed to be easily integrated with any third-party services and deployed
on users’ premises. In contrast, most of the existing solutions are provided as software as a service,
which forces the users to integrate with a speciﬁc account and application store such as Ubuntu One in
the case of Ubuntu Core [6], or Android Console in the case of Android Things [5].
An important aspect about IoT updates is the capability to recover after a failed update, which in
some systems [5,7] relies on A/B partitions. As one of the partitions is active, the other is used for
the update and only if the process succeeds does the latter become the active partition. However,
````

## PDF page 29

````text
Sensors 2020, 20, 4393 29 of 34
this requires the system to reboot for the new version to be in place. In the case of the proposed
solution, the container mechanism ensures the updates are made in a robust manner, without the need
to reboot the system. This is similar to the Balena [8] platform. Furthermore, as all applications run
on top of containers, application security and process isolation are enforced, a more reliable security
mechanism than the ones enforced by platforms relying on permissions [5,6].
In terms of performance, we compared IoTWay, with Balena as we identiﬁed this to be
implementation most similar. To this end, we performed application deployment on both Raspberry
Pi and BeagleBone Black devices using both the proposed platform and Balena, the latter resulting
in an increased number of failures. These results are due to the technical implementation, which
in our case relies on standard docker containers, while Balena uses a custom version of the same
container. Therefore, at the time of our tests, the Balena containers proved to be unstable for ARM
devices, resulting in arbitrary failures (Table 6).
Table 6. Update performance comparison between IoTWay and Balena.
Platform Devices Updates Avg. Recovered Avg. Unrecovered Devices with
Devices/Update Devices/Updates Other Failures
IoTWay 110 133 19 2 20
Balena 110 133 17 10 40
The main difference in the proposed model and the Balena platform consists in a larger number
of unrecovered updates and devices having unrecoverable failures unrelated with any update.
5.7. Limitations and Future Improvements
While proving to be an efﬁcient application updates solution, the proposed model has its
limitations related to kernel updates. The mathematical model was designed to efﬁciently support
robust, fail-safe application updates, but does not handle the update process of the underlying software
(kernel updates). As an important future improvement, the mathematical model and the corresponding
technical implementation need to be adapted to support both application and kernel updates.
Another limitation, which is solely related to the technical implementation of the model, consists
of the container technology used. Currently, the IoTWay platform is compatible with docker
container only, as it can be improved to work with other technologies such as snap [74], ﬂatpack [75],
or rocket [76].
Another important future improvement is to adapt the model for industrial usage. This requires
more focus on the robustness of the model and on making it compliant with necessary certiﬁcations
and security policies.
6. Conclusions
This paper presents a novel model for a remote software update system dedicated to sensor-based
IoT infrastructures, backed-up by an in-depth ﬁeld overview and a mathematical model, and ﬁnally
validated through a real-world deployment of a commercial IoT solution.
The remote software deployment and update architecture proposed for sensors infrastructures
are based on a mathematical model that grants robustness to the approach, while also empowering
other researchers and commercial vendors and system integrators to explore and deploy similar
infrastructures. This is built on top of an in-depth domain overview that offers other developers a
detailed synopsis that can serve as a ground base for further model extensions.
For validation, we used the model to implement a real-world medium-size commercial IoT
deployment—for a commercial partner that required frequent updates for the software running on
multiple soda dispenser machines. The machines were deployed in three geographical locations across
Romania, India, and the United States.
````

## PDF page 30

````text
Sensors 2020, 20, 4393 30 of 34
The deployment covered 100 soda dispensers with integrated sensors and smart controllers that
run the software deployed through our platform. These underwent 133 remote software updates in a
250 day time-frame, with 80% of the machines running uninterrupted, and 20% suffering complete
failure due to hardware faults. Out of the total 13,300 software deployments, 30% failed, resulting in
the automatic rollback of the system. This ensured that all the connected devices continued to function,
resulting in 100% reliability of the implemented use-case.
Thus, our current work provides both researchers and commercial developers with a robust model
that will enable fast, reliable, and secure remote software updates—allowing for agile development,
fast security update response, and reduced deployment cost for isolated locations.
Our current work covered a remote software deployment and update system aimed at commercial
sensor-based IoT deployments. For industrial IoT applications, we aim to further develop our model
for enhanced robustness and certiﬁcation compliance, and test it out in an industrial scenario.
Author Contributions: Conceptualization, A.R. and D.R.; Formal analysis, A.R. and I.C.; Investigation,
I.C.; Methodology, A.R. and D.R.; Project administration, A.R.; Software, A.R. and I.C.; Visualization, F.O.;
Writing—original draft, A.R. and I.C.; Writing—review and editing, D.R. and F.O. All authors have read and
agreed to the published version of the manuscript.
Funding: The research work done by the two post researchers (Alexandru Radovici and Daniel Rosner) is
sustained through the CRC Research Grant awarded through funding inside the CORNET—Provably Correct
Networks ERC grant.
Acknowledgments: The authors would like to acknowledge the support of NXP Romania towards supporting the
PhD studies of Ioana Culic, as well as providing valuable insights regarding trends and priorities for commercial
IoT solutions. The authors would like to extend special thanks for Gheorghe Sârbu, Dan S, tefan Ciocârlan,
and R˘ azvan Rughinis, for their input and help in the review process and Ovidiu Stoica for the help provided
with the graphical representations. The research work was carried out in the CISL41 laboratory inside the
CAMPUS Research Center, UPB (Center for Advanced Research on New Materials, Products and Innovative
Processes—University Politehnica of Bucharest).
Conﬂicts of Interest: The authors declare no conﬂict of interest. The funders had no role in the design of the
study; in the collection, analyses, or interpretation of data; in the writing of the manuscript, or in the decision to
publish the results.
Abbreviations
The following abbreviations are used in this manuscript:
API Application Programming Interface
ARM Advanced RISC Machine
CA Certiﬁcation Authority
CPU Central Processing Unit
CoAP Constrained Application Protocol
DAPS Double Authentication Preventing Signature
FQDN Fully Qualiﬁed Domain Name
IoT Internet of Things
IIoT Industrial Internet of Things
JSON JavaScript Object Notation
MQTT Message Queuing Telemetry Transport
OABS Outsourced Attribute-Based Signature
OTA Over The Air
PKI Public Key Infrastructure
REST Representational State Transfer
RFB Remote Framebuffer
TLS Transport Layer Security
SSH Secure Shell
SGX Software Gurad Extension
TPM Trusted Platform Module
VNC Virtual Network Computing
````

## PDF page 31

````text
Sensors 2020, 20, 4393 31 of 34
References
1. Alreshidi, A.; Ahmed, A. Architecting Software for the Internet of Thing Based Systems. Future Internet
2019, 11, 153, doi:10.3390/ﬁ11070153. [CrossRef]
2. Nguyen-Duc, A.; Khalid, K.; Shahid Bajwa, S.; Lønnestad, T. Minimum Viable Products for Internet of
Things Applications: Common Pitfalls and Practices. Future Internet 2019, 11, 50, doi:10.3390/ﬁ11020050.
[CrossRef]
3. Paganini, P . Faulty ﬁrmware OTA Update Bricked Hundreds of LockState Smart Locks. Available online:
https://securityaffairs.co/wordpress/62043/hacking/smart-locks-faulty-ﬁrmware.html (accessed on 6
June 2020).
4. Whittaker, Z. Mercedes-Benz App Glitch Exposed Car Owners’ Information to Other Users. Available online:
https://techcrunch.com/2019/10/19/mercedes-benz-app-glitch-exposed (accessed on 6 June 2020).
5. Android Things. Available online: https://developer.android.com/things (accessed on 6 June 2020).
6. Ubuntu Core. Available online: https://ubuntu.com/core (accessed on 6 June 2020).
7. Open Source Over-The-Air Software Updates for Linux Devices. Available online: https://mender.io
(accessed on 6 June 2020).
8. Balena—The Complete IoT Fleet Management Platform. Available online: https://www.balena.io (accessed
on 6 June 2020).
9. Suresh, P .; Daniel, J.V .; Parthasarathy, V .; Aswathy, R.H. A state of the art review on the Internet of Things
(IoT) history, technology and ﬁelds of deployment. In Proceedings of the 2014 International Conference on
Science Engineering and Management Research (ICSEMR), Chennai, India, 27–29 November 2014; pp. 1–8.
10. Patel, K.K.; Patel, S.M. Internet of things-IOT: Deﬁnition, characteristics, architecture, enabling technologies,
application & future challenges. Int. J. Eng. Sci. 2016, 6, 6122–6131.
11. Cisco. The Journey to IoT Value: Challenges, Breakthroughs, and Best Practices. Available online: https:
//www.slideshare.net/CiscoBusinessInsights/journey-to-iot-value-76163389 (accessed on 6 June 2020).
12. Khan, W.; Rehman, M.; Zangoti, H.; Afzal, M.; Armi, N.; Salah, K. Industrial internet of things:
Recent advances, enabling technologies and open challenges. Comput. Electr. Eng. 2020, 81,
doi:10.1016/j.compeleceng.2019.106522. [CrossRef]
13. Banafa, A. Three Major Challenges Facing IoT. IEEE IoT Newsletter. 2017. Available online: https:
//iot.ieee.org/newsletter/march-2017/three-major-challenges-facing-iot (accessed on 6 June 2020).
14. Cam-Winget, N.; Sadeghi, A.; Jin, Y. Invited: Can IoT be secured: Emerging challenges in connecting the
unconnected. In Proceedings of the 2016 53nd ACM/EDAC/IEEE Design Automation Conference (DAC),
Austin, TX, USA, 2–10 June 2016; pp. 1–6.
15. Breivold, H.P .; Sandström, K. Internet of Things for Industrial Automation—Challenges and Technical
Solutions. In Proceedings of the 2015 IEEE International Conference on Data Science and Data Intensive
Systems, Sydney, NSW, Australia, 11–13 December 2015; pp. 532–539.
16. Sisinni, E.; Saifullah, A.; Han, S.; Jennehag, U.; Gidlund, M. Industrial Internet of Things: Challenges,
Opportunities, and Directions. IEEE Trans. Ind. Inf. 2018, 14, 4724–4734. [CrossRef]
17. Mudric, M. 4 Reasons Behind Slow Adoption of IoT. Available online: https://readwrite.com/2018/11/26/
4-reasons-behind-slow-adoption-of-iot (accessed on 18 May 2020).
18. Morgner, P .; Freiling, F.; Benenson, Z. Opinion: Security lifetime labels-Overcoming information asymmetry
in security of IoT consumer products. In Proceedings of the 11th ACM Conference on Security & Privacy in
Wireless and Mobile Networks, Stockholm, Sweden, 18–20 June 2018; pp. 208–211.
19. Harper, A. 10 Biggest Security Challenges for IoT. Available online: https://www.peerbits.com/blog/
biggest-iot-security-challenges.html (accessed on 18 May 2020).
20. Patel, P .; Cassou, D. Enabling high-level application development for the Internet of Things.J. Syst. Softw.
2015, 103, 62–84, doi:10.1016/j.jss.2015.01.027. [CrossRef]
21. Stenberg, E. Key Considerations for Software Updates for Embedded Linux and IoT. Linux J. 2017, 2017, 2.
22. Gartner. Gartner Identiﬁes Top 10 Strategic IoT Technologies and Trends. Available online: https://www.
gartner.com/en/newsroom/press-releases (accessed on 6 June 2020).
23. Singh, K.J.; Kapoor, D.S. Create Your Own Internet of Things: A survey of IoT platforms. IEEE CEM 2017,
6, 57–68. [CrossRef]
````

## PDF page 32

````text
Sensors 2020, 20, 4393 32 of 34
24. Tataroiu, R.; Stancu, F.; Tranca, D. Energy Considerations Regarding Transport Layer Security in Wireless
IoT Devices. In Proceedings of the 2019 22nd International Conference on Control Systems and Computer
Science (CSCS), Bucharest, Romania, 28–30 May 2019; pp. 337–341.
25. Wallin, L.O. IoT Opportunities and Challenges in 2019 and Beyond. Available online: https://www.gartner.
com/en/webinars/26641/iot-opportunities-and-challenges-in-2019-and-beyond (accessed on 6 June 2020).
26. Udoh, I.S.; Kotonya, G. Developing IoT applications: Challenges and frameworks. IET CPS Theory Appl.
2018, 3, 65–72. [CrossRef]
27. Stancu, F.A.; Tranc˘ a, C.D.; Chiroiu, M.D.; Rughini¸ s, R. Evaluation of cryptographic primitives on modern
microcontroller platforms. In Proceedings of the 2018 17th RoEduNet Conference: Networking in Education
and Research (RoEduNet), Cluj-Napoca, Romania, 6–8 September 2018; pp. 1–6.
28. Taivalsaari, A.; Mikkonen, T. A Roadmap to the Programmable World: Software Challenges in the IoT Era.
IEEE Softw. 2017, 34, 72–80. [CrossRef]
29. Thantharate, A.; Beard, C.; Kankariya, P . CoAP and MQTT Based Models to Deliver Software and Security
Updates to IoT Devices over the Air. In Proceedings of the 2019 International Conference on Internet of
Things (iThings) and IEEE Green Computing and Communications (GreenCom) and IEEE Cyber, Physical
and Social Computing (CPSCom) and IEEE Smart Data (SmartData), Atlanta, GA, USA, 14–17 July 2019;
pp. 1065–1070.
30. Park, H.; Kim, H.; Kim, S.T.; Mah, P .; Lim, C. Two-Phase Dissemination Scheme for CoAP-Based
Firmware-over-the-Air Update of Wireless Sensor Networks: Demo Abstract. In Proceedings of the
17th Conference on Embedded Networked Sensor Systems, New York, NY, USA, 10–13 November 2019;
Association for Computing Machinery: New York, NY, USA, 2019; pp. 404–405, doi:10.1145/3356250.3361937.
[CrossRef]
31. Kerliu, K.; Ross, A.; Tao, G.; Yun, Z.; Shi, Z.; Han, S.; Zhou, S. Secure Over-The-Air Firmware Updates for
Sensor Networks. In Proceedings of the 2019 IEEE 16th International Conference on Mobile Ad Hoc and
Sensor Systems Workshops (MASSW), Monterey, CA, USA, 4–7 November 2019; pp. 97–100.
32. Langiu, A.; Boano, C.A.; Schuß, M.; Römer, K. UpKit: An Open-Source, Portable, and Lightweight Update
Framework for Constrained IoT Devices. In Proceedings of the 2019 IEEE 39th International Conference on
Distributed Computing Systems (ICDCS), Dallas, TX, USA, 7–10 July 2019; pp. 2101–2112.
33. Nilsson, D.K.; Larson, U.E. Secure Firmware Updates over the Air in Intelligent Vehicles. In Proceedings of
the ICC Workshops—2008 IEEE International Conference on Communications Workshops, Beijing, China,
19–23 May 2008; pp. 380–384.
34. Chandra, H.; Anggadjaja, E.; Wijaya, P .S.; Gunawan, E. Internet of Things: Over-the-Air (OTA) ﬁrmware
update in Lightweight mesh network protocol for smart urban development. In Proceedings of the 2016
22nd Asia-Paciﬁc Conference on Communications (APCC), Yogyakarta, Indonesia, 25–27 Augest 2016;
pp. 115–118.
35. Chen, W.H.; Lin, F.; Lee, Y. Enabling Over-The-Air Provisioning for Wearable Devices. In Proceedings
of the Third International Conference, Taichung, Taiwan, 20–22 September 2017; pp. 194–201,
doi:10.1007/978-3-030-00410-1_23. [CrossRef]
36. Akpinar, K.; Hua, K.A.; Li, K. ThingStore: a platform for internet-of-things application development and
deployment. In Proceedings of the 9th ACM International Conference on Distributed Event-Based Systems,
Oslo, Norway, 29 June–3 July 2015; pp. 162–173.
37. Cherrier, S.; Ghamri-Doudane, Y.; Lohier, S.; Roussel, G. D-LITe: Building Internet of Things Choreographies.
arXiv 2016, arXiv:1612.05975.
38. Soukaras, D.; Patel, P .; Song, H.; Chaudhary, S. IoTSuite: A Tool Suite for Prototyping Internet of Things
Applications. In Proceedings of the 4th Workshop on on Computing and Networking for Internet of Things
(ComNet-IoT 2015), Goa, India, 4–7 January 2015; p. 6.
39. Mora, S.; Gianni, F.; Divitini, M. RapIoT Toolkit: Rapid Prototyping of Collaborative Internet of Things
Applications. In Proceedings of the 2016 International Conference on Collaboration Technologies and
Systems (CTS), Orlando, FL, USA, 1–4 November 2016; pp. 438–445.
40. Lethaby, N. A More Secure and Reliable OTA Update Architecture for IoT Devices. Available online:
https://www.ti.com/lit/wp/sway021/sway021.pdf?&ts=1589732476570 (accessed on 15 June 2020).
````

## PDF page 33

````text
Sensors 2020, 20, 4393 33 of 34
41. Hu, J.W.; Yeh, L.Y.; Liao, S.W.; Yang, C.S. Autonomous and malware-proof blockchain-based ﬁrmware
update platform with efﬁcient batch veriﬁcation for Internet of Things devices. Comput. Secur. 2019,
86, 238–252, doi:10.1016/j.cose.2019.06.008. [CrossRef]
42. The Leading Operating System for PCs, IoT Devices, Servers and the Cloud. Available online: https:
//ubuntu.com (accessed on 6 June 2020).
43. Salvador, O.; Angolini, D. Embedded Linux Development with Yocto Project; Packt Publishing Ltd.: Birmingham,
UK, 2014.
44. Merkel, D. Docker: lightweight linux containers for consistent development and deployment. Linux J. 2014,
2014, 2.
45. Derhamy, H.; Eliasson, J.; Delsing, J.; Priller, P . A survey of commercial frameworks for the Internet of
Things. In Proceedings of the 2015 IEEE 20th Conference on Emerging Technologies Factory Automation
(ETFA), Luxembourg, 8–11 September 2015; pp. 1–8.
46. Bauwens, J.; Ruckebusch, P .; Giannoulis, S.; Moerman, I.; Poorter, E.D. Over-the-Air Software Updates in the
Internet of Things: An Overview of Key Principles. IEEE Commun. Mag. 2020, 58, 35–41. [CrossRef]
47. Kinney, S.L. Trusted Platform Module Basics: Using TPM in Embedded Systems ; Elsevier: Amsterdam,
The Netherlands, 2006.
48. Pinto, S.; Santos, N. Demystifying Arm TrustZone: A Comprehensive Survey. ACM Comput. Surv. 2019, 51,
doi:10.1145/3291047. [CrossRef]
49. Costan, V .; Devadas, S. Intel SGX Explained. IACR Cryptol. ePrint Arch. 2016, 2016, 1–118.
50. Rivest, R.L.; Shamir, A.; Adleman, L. A method for obtaining digital signatures and public-key cryptosystems.
Commun. ACM 1978, 21, 120–126. [CrossRef]
51. Koblitz, N. Elliptic curve cryptosystems. Math. Comput. 1987, 48, 203–209. [CrossRef]
52. Bellare, M.; Rogaway, P . Encode-Then-Encipher Encryption: How to Exploit Nonces or Redundancy in
Plaintexts for Efﬁcient Cryptography. In Advances in Cryptology—ASIACRYPT 2000 ; Okamoto, T., Ed.;
Springer: Berlin/Heidelberg, Germany, 2000; pp. 317–330.
53. Tsai, J.L. Efﬁcient Nonce-based Authentication Scheme for Session Initiation Protocol. IJ Netw. Secur. 2009,
9, 12–16.
54. Feng, Z.; Ning, J.; Broustis, I.; Pelechrinis, K.; Krishnamurthy, S.V .; Faloutsos, M. Coping with packet
replay attacks in wireless networks. In Proceedings of the 2011 8th Annual IEEE Communications Society
Conference on Sensor, Mesh and Ad Hoc Communications and Networks, Salt Lake City, UT, USA, 27–30
June 2011; pp. 368–376.
55. IoTWay—Adapt for the Next Industrial Revolution. Available online: https://iotway.io (accessed on 6 June
2020).
56. Bourhis, P .; Reutter, J.L.; Suárez, F.; Vrgoˇ c, D. JSON: Data model, query languages and schema speciﬁcation.
In Proceedings of the 36th ACM SIGMOD-SIGACT-SIGAI Symposium On Principles of Database Systems,
Chicago, IL, USA, 14–19 May 2017; pp. 123–135.
57. Leiba, B. OAuth Web Authorization Protocol. IEEE Internet Comput. 2012, 16, 74–77. [CrossRef]
58. Deploy a Registry Server. Available online: https://docs.docker.com/registry/deploying (accessed on 19
June 2020).
59. Vue.js. Available online: https://vuejs.org (accessed on 6 June 2020).
60. Bootstrap—The Most Popular HTML, CSS and JS Library in the World. Available online: https://
getbootstrap.com (accessed on 6 June 2020).
61. Richardson, T.; Levine, J. The Remote Framebuffer Protocol; IETF RFC 6143; IETF: Fremont, CA, USA, 2011;
pp. 1–39.
62. Home Page of LoRa Alliance. Available online: https://www.lora-alliance.org (accessed on 6 June 2020)
63. Johnston, S.J.; Cox, S.J. The Raspberry Pi: A Technology Disrupter, and the Enabler of Dreams. Electronics
2017, 6, 51, doi:10.3390/electronics6030051. [CrossRef]
64. He, N.; Qian, Y.; Huang, H. Experience of teaching embedded systems design with BeagleBone Black board.
In Proceedings of the 2016 IEEE International Conference on Electro Information Technology (EIT), Grand
Forks, ND, USA, 19–21 May 2016; pp. 0217–0220.
65. Tayeb, S.; Latiﬁ, S.; Kim, Y. A survey on IoT communication and computation frameworks: An industrial
perspective. In Proceedings of the 2017 IEEE 7th Annual Computing and Communication Workshop and
Conference (CCWC), Las Vegas, NV , USA, 9–11 Januray 2017; pp. 1–6.
````

## PDF page 34

````text
Sensors 2020, 20, 4393 34 of 34
66. Kubernetes. Available online: https://kubernetes.io (accessed on 19 June 2020).
67. Abramova, V .; Bernardino, J. NoSQL Databases: MongoDB vs Cassandra. In Proceedings of the International
C* Conference on Computer Science and Software Engineering, Porto, Portugal, 10–12 July 2013; Association
for Computing Machinery: New York, NY, USA, 2013; pp. 14–22, doi:10.1145/2494444.2494447. [CrossRef]
68. Huang, C.; Cahill, M.; Fekete, A.; Röhm, U. Data Consistency Properties of Document Store as a Service
(DSaaS): Using MongoDB Atlas as an Example. In Performance Evaluation and Benchmarking for the Era of
Artiﬁcial Intelligence; Nambiar, R., Poess, M., Eds.; Springer International Publishing: Cham, Switzerland,
2019; pp. 126–139.
69. Shukla, D.; Thota, S.; Raman, K.; Gajendran, M.; Shah, A.; Ziuzin, S.; Sundaram, K.; Guajardo, M.G.;
Wawrzyniak, A.; Boshra, S.; et al. Schema-Agnostic Indexing with Azure DocumentDB. Proc. VLDB Endow.
2015, 8, 1668–1679, doi:10.14778/2824032.2824065. [CrossRef]
70. Redis. Available online: https://redis.io (accessed on 19 June 2020).
71. Buchanan, S.; Rangama, J.; Bellavance, N. Operating Azure Kubernetes Service. Introducing Azure Kubernetes
Service; Springer: Berlin, Germany, 2020; pp. 101–149.
72. Electron | Build Cross-Platform Desktop Apps with JavaScript, HTML, and CSS. Available online: https:
//www.electronjs.org (accessed on 19 June 2020).
73. X.Org. Available online: https://www.x.org/wiki (accessed on 19 June 2020).
74. Wyngaard, J. Ubuntu Core Snaps for Science. In Proceedings of the AGU Fall Meeting Abstracts,
New Orleans, LA, USA, 11–15 December 2017; p. IN41A–0025.
75. Flatpack-The Future of Application Distribution. Available online: https://ﬂatpak.org (accessed on 30
July 2020).
76. Xie, X.; Wang, P .; Wang, Q. The performance analysis of Docker and rkt based on Kubernetes. In Proceedings
of the 2017 13th International Conference on Natural Computation, Fuzzy Systems and Knowledge Discovery
(ICNC-FSKD), Guilin, China, 2017; pp. 2137–2141.
c⃝ 2020 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access
article distributed under the terms and conditions of the Creative Commons Attribution
(CC BY) license (http://creativecommons.org/licenses/by/4.0/).
````
