---
source: AUTOSAR_SWS_DiagnosticCommunicationManager.pdf
doc_short: DCM R4.2.2
category: autosar
chapter: 4
title: 4 Constraints and assumptions
pages: 18-18
generated: 2026-06-12
---

# 4 Constraints and assumptions

[Original PDF pages 18-18]


<!-- page 18 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
18 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Constraints and assumptions 
4.1 Applicability to car domains 
The DCM module can be used for all car domains. 
4.2 Applicability to emission-related environments (OBD) 
This DCM SWS is intended to fulfill the emission related requirements given by 
legislator. However, the supplier of the emission related system is responsible to 
fulfill the OBD requirements. 
Certain requirements cannot be fulfilled by the DCM module by itself, but need to be 
considered at the level of the entire ECU or system. Example: During the integration 
of the DCM module within the system, the timing requirements (50ms response time) 
must be fulfilled. 
 
For WWH-OBD only the FunctionalGroupIdentifier 0x33 is currently supported.
