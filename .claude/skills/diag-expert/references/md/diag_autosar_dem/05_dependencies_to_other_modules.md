---
source: AUTOSAR_SWS_DiagnosticEventManager.pdf
doc_short: DEM R4.2.2
category: autosar
chapter: 5
title: 5 Dependencies to other modules
pages: 26-29
generated: 2026-06-12
---

# 5 Dependencies to other modules

[Original PDF pages 26-29]


<!-- page 26 -->

| SW-C SW-C SW-C providing data controlling indicator (used for event memory (e.g. lamps, text message, Filter entries) etc.) Services Monitor (optional) AUTOSAR Software |     |                         |       |     |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --- | ----------------------- | ----- | --- |
|                                                                                                                                                                          |     |                         |       |     |
|                                                                                                                                                                          |     |                         |       |     |
| AU                                                                                                                                                                       | TO  | SAR Runtime Environment | (RTE) |     |
| BSW Filter Services Monitor (optional) System Services Communication Memory Services Services ECU State Manager Dcm NVRAM FiM Dem Manager J1939Dcm Dlt Basic Software    |     |                         |       |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Dependencies to other modules
The AUTOSAR Diagnostic Event Manager (Dem) has interfaces and dependencies
to the following Basic software modules and Software Components:
AUTOSAR Runtime Environment (RTE) 
System Services 
 
 
 
 
 
 
 
 
 
SW-C 
  Memory Services 
 
 
 
 
 
 
 
 
 
Communication 
Services 
 
 
 
 
 
 
 
 
Filter 
Services 
(optional) 
Monitor 
 Software 
Basic Software 
Dcm 
NVRAM 
Manager 
Dlt 
 
BSW 
 
 
 
 
Monitor 
SW-C 
controlling indicator 
(e.g. lamps, text message, 
etc.) 
SW-C 
providing data 
(used for event memory 
entries) 
Filter Services 
(optional) 
ECU State Manager 
FiM 
J1939Dcm 
Dem 
Figure 5.1: Dependencies of the Dem to other software modules
• The Function Inhibition Manager (FiM) (refer to [8, SWS FiM]) stands for the
evaluation and assignment of events to the required actions for Software Compo-
nents (e.g. inhibition of speciﬁc “Monitors”). The Dem informs and updates the
Function Inhibition Manager (FiM) upon changes of the event status in order to
stop or release function entities according to assigned dependencies.
• The Diagnostic Log and Trace (Dlt) (refer to [9, SWS Dlt]) provides a generic
Logging and Tracing functionality for the Dem. The Dem informs and updates the
Diagnostic Log and Trace (Dlt) upon changes of the event status and provides
access on the current event related data in order to log and trace this information.
• The Diagnostic Communication Manager (Dcm) (refer to [10, SWS Dcm]) is in
charge of the UDS and SAE J1979 communication path and execution of diag-
26 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 27 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
nostic service resulting in the processing of diagnostic requests from an external
tester or onboard test system. It forwards requests coming from an external di-
agnostic scan tool and is further responsible for assembly of response messages
(DTC, status information, etc.) which will be transferred to the external diagnostic
scan tool afterwards.
• The Diagnostic Communication Manager for J1939 (J1939Dcm) (refer to [7,
SWS J1939 Dcm]) is in charge of the SAE J1939-73 diagnostics communication
protocol.
• Software-Components (SW-C) and Basic Software (BSW) modules can ac-
cess the Dem to update and/or retrieve current event status information. SW-Cs
and BSW modules can retrieve data from the Dem e.g. to turn the indicator lamps
on or off. The monitor is a sub-component of a SW-C / BSW module.
• Data Provider SW-Cs and/or BSW modules will provide data (i.e. event related
data) required by the Dem, for example, to be able to create event memory
entries.
• The NVRAM Manager (NvM) (refer to [5]) provides mechanisms to store data
blocks in NVRAM. NVRAM blocks (maximum size is a matter of conﬁguration)
are assigned to the Dem and used by the Dem to achieve permanent storage of
event status information and associated data (e.g. over power-on reset).
• The ECU State Manager (EcuM) is responsible for the basic initialization and
de-initialization of basic software components including Dem.
• The RTE implements scheduling mechanisms for BSW, e.g. assigns priority and
memory protection to each BSW module used in an ECU.
5.1
File structure
5.1.1
Code ﬁle structure
For details refer to the chapter 5.1.6 “Code File Structure” in SWS_BSWGeneral[6].
(5.1.6.3 Link time conﬁguration source & 5.1.6.4 Post-build time conﬁguration source)
5.1.2
Header ﬁle structure
[SWS_Dem_00151] ⌈The header-ﬁle structure shall contain the following ﬁles named
(in addition to SWS_BSWGeneral):
• Dem_Dcm.h - for Dem APIs used by the Dcm exclusively
• Dem_Types.h - for Dem data types (not deﬁned in Rte_Dem_Type.h)
• Dcm_Types.h - for all imported Dcm types (refer to chapter 8.1)
27 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 28 -->

| «header» Rte_Type.h     |     |
| ----------------------- | --- |
| «incl                   |     |
| «header» Rte_Dem_Type.h |     |
| «incl                   |     |
| «header» Rte_Dem.h      |     |

| «incl | udes» |           |
| ----- | ----- | --------- |
|       |       | «includes |

| «includes,optional» |                           |
| ------------------- | ------------------------- |
|                     | «header» J1939Dcm_Types.h |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
• J1939Dcm_Types.h - for all imported J1939Dcm types (optional)
• FiM.h - for Function Inhibition Manager symbols (optional)
• Dlt.h - for Diagnostic Log & Trace symbols (optional)
• NvM.h - for NVRAM Manager symbols
• <...>.h - contains all C-callback declarations (refer to DemHeaderFileInclusion in
DemGeneral) conﬁgured for the Dem
⌋(SRS_BSW_00447)
The symbolic names (refer to TPS_ECUC_02108) are generated for conﬁguration con-
tainers containing an identiﬁer parameter, like event Id symbols, operation cycles, indi-
cators, enable/storage conditions, etc.
Note, that also SW-C event Ids are published especially for complex device drivers,
which may access on the status of speciﬁc SW-C events. SW-Cs use different ports to
distinguish between different events.
«header»
Std_Types.h
«header»
Dem.h
«source»
Dem*.c
«header»
SchM_Dem.h
«header»
Dem_Types.h
«source»
Dem_PBcfg.c
«header»
NvM.h
«header»
FiM.h
«header»
Dlt.h
«header»
Rte_Dem.h
«header»
Rte_Dem_Type.h
«header»
Rte_Type.h
«header»
Dcm_Types.h
«header»
Dem_PBcfg.h
«header»
Dem_MemMap.h
«header»
Dem_Dcm.h
«header»
J1939Dcm_Types.h
«includes»
«includes»
«includes»
«includes»
«includes»
«includes»
«includes»
«includes»
«includes»
«includes,optional»
«includes»
«includes»
«includes»
«includes»
«includes»
«includes»
«includes»
«includes»
«includes»
Figure 5.2: Header ﬁle structure
28 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 29 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
5.2
Integration Hints
Due to cross-module communication it is recommend to map the Dem and J1939Dcm
to the same Task to have for the RTE the correct call-context conﬁgured. There might
be other BSW vendor-speciﬁc solutions possible allowing a more ﬂexible mapping (e.g.
by describing this cross-module communication in the BSW internal-behavior or by a
similar mechanism with the Dcm <-> Dem interaction).
29 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager
