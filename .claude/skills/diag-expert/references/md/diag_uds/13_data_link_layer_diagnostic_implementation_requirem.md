---
source: 188-ISO 14229-7 2015 Road vehicles -- Unified diagnostic services (UDS) -- Part 7 UDS on local interconnect network (UDSonLIN).pdf
doc_short: UDSonLIN
category: protocol
chapter: 13
title: 13	Data link layer diagnostic implementation requirements
pages: 19-19
generated: 2026-06-12
---

# 13	Data link layer diagnostic implementation requirements

[Original PDF pages 19-19]


<!-- page 19 -->

| DiagnosticClass.Requirement | Requirement description                                                                                                                                                                                                                                                                                                                                |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Slave DiagClassIII.Req2 _   | Each diagnostic class III LIN slave node shall be assigned a fixed node address (NAD) during system design time. NOTE For LIN clusters using dynamic NAD assignment during network com- munication start-up, this implies that after NAD assignment has finished, all LIN slave nodes have their NADs assigned as specified during system design time. |
| Slave DiagClassIII.Req3 _   | Each diagnostic class III LIN slave node shall support NAD 0x7E as broadcast (functional) address for diagnostic communication on the LIN cluster.                                                                                                                                                                                                     |

| DiagnostisClass.Requirement | Requirement description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Master DiagClassIII.Req1 _  | Each diagnostic class III LIN master node shall implement the network layer requirements as specified in ISO 17987-2.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Master DiagClassIII.Req2 _  | If dynamic NAD assignment is used on a LIN cluster, the LIN master node shall ensure that after communication start-up, all LIN slave nodes have their NADs assigned as specified according to Table 9 Slave II.Req2 and Slave III.Req2. _ _ The start-up configuration time necessary to complete NAD assignment shall be documented in the diagnostic specification of the master node. NOTE This implies that diagnostic communication between external diag- nostic test equipment and a LIN slave node may not be possible until the LIN master node has completed the NAD assignment sequence. |
| Master DiagClassIII.Req3 _  | The LIN clusters connected to the LIN master node shall be assigned the subnet number 0x1, which is used by the diagnostic service Communication- Control.                                                                                                                                                                                                                                                                                                                                                                                                                                           |

﻿
ISO 14229-7:2015(E)
DiagnosticClass.Requirement
Requirement description
Slave_DiagClassIII.Req2
Each diagnostic class III LIN slave node shall be assigned a fixed node address 
(NAD) during system design time.
NOTE   For LIN clusters using dynamic NAD assignment during network com-
munication start-up, this implies that after NAD assignment has finished, all 
LIN slave nodes have their NADs assigned as specified during system design 
time.
Slave_DiagClassIII.Req3
Each diagnostic class III LIN slave node shall support NAD 0x7E as broadcast 
(functional) address for diagnostic communication on the LIN cluster.
In case of multiple UDS LIN slave servers connected to a LIN cluster, it is not possible to retrieve responses 
on a functionally addressed request due to restriction on diagnostic communication over LIN through 
frame identifier 3C16 (60d master request frame).
In case of multiple UDS LIN slave servers connected to a LIN cluster, it is not possible to send parallel 
physical requests due to restriction on diagnostic communication over LIN through frame identifier 
3D16 (61d slave response frame).
12.2	LIN master node network layer requirements
12.2.1	 Network address requirements
This part of ISO 14229 specifies LIN master node network layer requirements (see Table 10).
Table 10 — LIN master node network layer requirements
DiagnostisClass.Requirement
Requirement description
Master_DiagClassIII.Req1
Each diagnostic class III LIN master node shall implement the network layer 
requirements as specified in ISO 17987-2.
Master_DiagClassIII.Req2
If dynamic NAD assignment is used on a LIN cluster, the LIN master node shall 
ensure that after communication start-up, all LIN slave nodes have their NADs 
assigned as specified according to Table 9 Slave_II.Req2 and Slave_III.Req2. 
The start-up configuration time necessary to complete NAD assignment shall 
be documented in the diagnostic specification of the master node.
NOTE   This implies that diagnostic communication between external diag-
nostic test equipment and a LIN slave node may not be possible until the LIN 
master node has completed the NAD assignment sequence.
Master_DiagClassIII.Req3
The LIN clusters connected to the LIN master node shall be assigned the 
subnet number 0x1, which is used by the diagnostic service Communication-
Control.
12.2.2	 Use of functional addressing
Functional addressing is used by the external test equipment (client to master LIN node) if the client 
does not know about the LIN architecture.
13	Data link layer diagnostic implementation requirements
This part of ISO 14229 makes use of the data link layer specification defined in ISO 17987-3 for the 
transmission and reception of diagnostic messages.
﻿
Table 9 (continued)
© ISO 2015 – All rights reserved
--``,`,```,`,`,```,`,,,,`,,``,,-`-`,,`,,`,`,,
