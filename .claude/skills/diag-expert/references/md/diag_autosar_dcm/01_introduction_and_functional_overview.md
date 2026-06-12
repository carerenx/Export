---
source: AUTOSAR_SWS_DiagnosticCommunicationManager.pdf
doc_short: DCM R4.2.2
category: autosar
chapter: 1
title: 1 Introduction and functional overview
pages: 12-13
generated: 2026-06-12
---

# 1 Introduction and functional overview

[Original PDF pages 12-13]


<!-- page 12 -->

| AUTOSAR Application |     |      |     |     |     |
| ------------------- | --- | ---- | --- | --- | --- |
|                     |     | DCM* |     |     |     |
|                     |     |      |     |     |     |
|                     |     |      |     |     |     |
| Microcontroller (µC |     |      | )   |     |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
12 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Introduction and functional overview 
The DCM SWS describes the functionality, the API, and the configuration of the 
AUTOSAR Basic Software module DCM (Diagnostic Communication Manager).  The 
DCM module provides a common API for diagnostic services. The functionality of the 
DCM module is used by external diagnostic tools during the development, 
manufacturing or service. 
Microcontroller (µC)
DCM*
AUTOSAR Application
Service
Manufacturing
Development
Tool
*DCM: Diagnostic Communication Manager
Offboard
Onboard
 
Figure 1 Overview of the communication between the external diagnostic tools and the 
onboard AUTOSAR Application 
 
The DCM module ensures diagnostic data flow and manages the diagnostic states, 
especially diagnostic sessions and security states. Furthermore, the DCM module 
checks if the diagnostic service request is supported and if the service may be 
executed in the current session according to the diagnostic states.The DCM module 
provides the OSI-Layers 5 to 7 of Table 1: Diagnostic protocols and OSI-Layer. 
 
OSI-
Layer 
Protocols 
UDS-Protocol – ISO14229-1 
Legislated OBD – 
ISO15031-5 
- 
- 
- 
- 
- 
ISO15765-3 
- 
- 
- 
ISO 15765-4 
ISO15765-2 
- 
- 
- 
- 
ISO15765-2 
- 
- 
- 
ISO 15765-4 
CAN-Protocol 
LIN-
Protocol 
FlexRay 
MOST 
ISO 15765-4 
CAN-Protocol 
LIN-
Protocol 
FlexRay 
MOST 
ISO 15765-4 
Table 1: Diagnostic protocols and OSI-Layers

<!-- page 13 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
13 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
At OSI-level 7, the DCM module provides an extensive set of ISO14229-1 [15] 
services.  In addition, the DCM module provides mechanisms to support the OBD 
services $01 - $0A defined in documents [20] and [16]. With these services, Autosar 
OBD functionality is capable of meeting all light duty OBD regulations worldwide 
(California OBDII, EOBD, Japan OBD, and all others). 
At OSI-level 5, the DCM module handles the network-independent sections of the 
following specifications: 
 ISO15765-3 [18]: Implementation of unified diagnostic services (UDS on CAN) 
 ISO15765-4 [19]: Requirements for emission-related systems, Chapter 5 
“Session Layer” 
In the AUTOSAR Architecture the Diagnostic Communication Manager is located in 
the Communication Services (Service Layer). 
 
Figure 2 Position of the DCM module in AUTOSAR Architecture 
The DCM module is network-independent. All network-specific functionality (the 
specifics of networks like CAN, LIN, FlexRay or MOST) is handled outside of the 
DCM module.  The PDU Router (PduR) module provides a network-independent 
interface to the DCM module. 
The DCM module receives a diagnostic message from the PduR module. The DCM 
module processes and checks internally the diagnostic message.  As part of 
processing the requested diagnostic service, the DCM will interact with other BSW 
modules or with SW-Components (through the RTE) to obtain requested data or to 
execute requested commands.  This processing is very service-specific.  Typically, 
the DCM will assemble the gathered information and send a message back through 
the PduR module.
