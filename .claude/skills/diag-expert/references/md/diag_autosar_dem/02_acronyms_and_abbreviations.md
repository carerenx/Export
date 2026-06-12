---
source: AUTOSAR_SWS_DiagnosticEventManager.pdf
doc_short: DEM R4.2.2
category: autosar
chapter: 2
title: 2 Acronyms and Abbreviations
pages: 18-21
generated: 2026-06-12
---

# 2 Acronyms and Abbreviations

[Original PDF pages 18-21]


<!-- page 18 -->

| Acronym                            | Description                                                                                                                                                                                                         |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Activation Mode 1                  | Absence of malfunction - The MIL shall blink for one flash.                                                                                                                                                         |
| Activation Mode 2                  | "on-demand-MI" - The MIL shall show blink for two flashes if the OBD system would command an on-demand-MI according to the discriminatory display strategy.                                                         |
| Activation Mode 3                  | "short-MI" - The MIL shall blink for three flashes if the OBD sys- tem would command a short-MI according to the discriminatory display strategy.                                                                   |
| Activation Mode 4                  | "continuous-MI" - The MIL shall remain continuously ON ("continuous-MI") if the OBD system would command a continuous-MI according to the discriminatory display strategy.                                          |
| Aging                              | Unlearning/deleting of a no longer failed event/DTC after a de- fined number of operation cycles from event memory.                                                                                                 |
| Aging Counter                      | The "Aging Counter" or "Aging Cycle Counter" or "DTC Aging Counter" specifies the counter which is used to perform Aging. It counts the number of operation cycles until an event/DTC is removed from event memory. |
| Class B1 counter                   | Number of engine hours during which a Class B1 malfunction has been Confirmed and TestFailed.                                                                                                                       |
| Combined DTC                       | Normal DTC, but referenced by multiple events reported by sev- eral monitors (e.g. ECU Defect, consisting of different HW de- fects).                                                                               |
| Continuous-MI counter              | Hours run by the engine while a continuous MI is commanded.                                                                                                                                                         |
| Cumulative Continuous-MI counter   | Number of engine hours during which MI has been continuously commanded to be on during its lifetime.                                                                                                                |
| Debounce counter                   | Internal counter for counter-based debouncing algorithm(s).                                                                                                                                                         |
| DemComponent / Monitored Component | A monitored component is a part of the system, which is checked for proper operation by one or several monitorings. (see chap- ter 7.5)                                                                             |
| Dem-internal data value            | Some data values (e.g. the occurrence counter) are calculated by the Dem module itself internally.                                                                                                                  |
| Denominator                        | The denominator of a specific monitor m (Denominatorm) is a counter indicating the number of vehicle driving events, taking into account conditions specific to that specific monitor.                              |
| Dependent / Secondary ECUs         | Dependent / Secondary (or dep. / sec. ) ECUs are always related to a Master or a Primary ECU.                                                                                                                       |
| Directed acyclic graph             | Dependency graph without circular dependencies.                                                                                                                                                                     |
| DtcGroupAllDtcs                    | Grouping of all configured DTCS (representation is 0xFFFFFF).                                                                                                                                                       |
| Event combination                  | Event combination is a method to merge several events to one specific combined DTC. It is used to adapt different monitor re- sults to one significant fault, which is clearly evaluable in a service station.      |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Acronyms and Abbreviations
The glossary below includes acronyms and abbreviations relevant to the Dem module
that are not included in the [4, AUTOSAR glossary].
2.1
Acronyms
Acronym
Description
Activation Mode 1
Absence of malfunction - The MIL shall blink for one ﬂash.
Activation Mode 2
"on-demand-MI" - The MIL shall show blink for two ﬂashes if the
OBD system would command an on-demand-MI according to the
discriminatory display strategy.
Activation Mode 3
"short-MI" - The MIL shall blink for three ﬂashes if the OBD sys-
tem would command a short-MI according to the discriminatory
display strategy.
Activation Mode 4
"continuous-MI" - The MIL shall remain continuously ON
("continuous-MI")
if
the
OBD
system
would
command
a
continuous-MI according to the discriminatory display strategy.
Aging
Unlearning/deleting of a no longer failed event/DTC after a de-
ﬁned number of operation cycles from event memory.
Aging Counter
The "Aging Counter" or "Aging Cycle Counter" or "DTC Aging
Counter" speciﬁes the counter which is used to perform Aging.
It counts the number of operation cycles until an event/DTC is
removed from event memory.
Class B1 counter
Number of engine hours during which a Class B1 malfunction has
been Conﬁrmed and TestFailed.
Combined DTC
Normal DTC, but referenced by multiple events reported by sev-
eral monitors (e.g. ECU Defect, consisting of different HW de-
fects).
Continuous-MI counter
Hours run by the engine while a continuous MI is commanded.
Cumulative
Continuous-MI
counter
Number of engine hours during which MI has been continuously
commanded to be on during its lifetime.
Debounce counter
Internal counter for counter-based debouncing algorithm(s).
DemComponent
/
Monitored
Component
A monitored component is a part of the system, which is checked
for proper operation by one or several monitorings. (see chap-
ter 7.5)
Dem-internal data value
Some data values (e.g. the occurrence counter) are calculated
by the Dem module itself internally.
Denominator
The denominator of a speciﬁc monitor m (Denominatorm) is a
counter indicating the number of vehicle driving events, taking
into account conditions speciﬁc to that speciﬁc monitor.
Dependent / Secondary ECUs
Dependent / Secondary (or dep. / sec. ) ECUs are always related
to a Master or a Primary ECU.
Directed acyclic graph
Dependency graph without circular dependencies.
DtcGroupAllDtcs
Grouping of all conﬁgured DTCS (representation is 0xFFFFFF).
Event combination
Event combination is a method to merge several events to one
speciﬁc combined DTC. It is used to adapt different monitor re-
sults to one signiﬁcant fault, which is clearly evaluable in a service
station.
18 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 19 -->

| Acronym                            | Description                                                                                                                                                                                                                                                                                 |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Event debouncing                   | Debouncing is a specific mechanism (e.g. counter-based) to evaluate, if the diagnostic event gets qualified. This works on top of potential signal debouncing and can be done within the SW-C or inside the Dem.                                                                            |
| Event qualification                | A diagnostic event is qualified in case of a passed or a failed result is set (Dem-internal or reported from another BSW module or SW-C).                                                                                                                                                   |
| Event confirmation                 | A diagnostic event is confirmed in case of repeated detection of qualified events over cycles or time evaluated by means of fault confirmation counters. Therefore, also the UDS DTC Status bit 3 (ConfirmedDTC) is set.                                                                    |
| Event memory                       | An event memory (e.g. Primary memory) consists of several event memory entries.                                                                                                                                                                                                             |
| Event memory entry                 | The event memory entry is a single storage container for an event and its event related data. The event memory entry is dynami- cally assigned to specific events.                                                                                                                          |
| Event related data                 | Event related data is additional data, e.g. sensor values or time stamp/mileage, which is stored with an event in an event mem- ory. ISO defines two types of event related data: freeze frames (snapshot records) and extended data.                                                       |
| Event memory overflow indica- tion | The event memory overflow indication indicates, if this specific event memory is full and the next event occurs to be stored in this event memory.                                                                                                                                          |
| Extended data record               | An extended data record is a record to store specific information assigned to a fault.                                                                                                                                                                                                      |
| Failure counter                    | The Failure counter represents the Trip Counter according to ISO14229-1 [1]. The Trip Counter counts the number of oper- ation cycles (driving cycles) where a malfunction occurred. If the counter reaches the threshold (e.g., 2 driving cycles) the con- firmed bit changes from 0 to 1. |
| Fault Detection Counter            | sint8 value as used in ISO and FDC-APIs.                                                                                                                                                                                                                                                    |
| Freeze frame                       | Freeze frame is defined as a record of data (DIDs/PIDs). Freeze frames are the same as SnapShotRecords in ISO-14229-1[1].                                                                                                                                                                   |
| General Denominator                | The general denominator is a counter indicating the number of times a vehicle has been operated, taking into account general conditions.                                                                                                                                                    |
| Healing                            | Switching off the warning indicator including the handling of re- ported passed results over a period of time / several operation cycles                                                                                                                                                    |
| In-Use performance ratio           | The in-use performance ratio (IUPR) of a specific monitor m of the OBD system is: IUPRm = Numeratorm / Denominatorm                                                                                                                                                                         |
| Master ECU                         | As a primary ECU a Master ECU stores “it’s own” and “reported errors” of related dep. / sec ECUs in it’s event memory. Beside this a Master has to fulfill special Master tasks as MIL Master or provision of “general nominator” information.                                              |
| Monitor                            | A diagnostic monitor is a routine entity determining the proper functionality of a component. Alternatively the term “diagnostic function” can be used.                                                                                                                                     |
| Numerator                          | The numerator of a specific monitor m (Numeratorm) is a counter indicating the number of times a vehicle has been operated such that all monitoring conditions necessary for that specific monitor to detect a malfunction have been encountered.                                           |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Acronym
Description
Event debouncing
Debouncing is a speciﬁc mechanism (e.g.
counter-based) to
evaluate, if the diagnostic event gets qualiﬁed. This works on
top of potential signal debouncing and can be done within the
SW-C or inside the Dem.
Event qualiﬁcation
A diagnostic event is qualiﬁed in case of a passed or a failed
result is set (Dem-internal or reported from another BSW module
or SW-C).
Event conﬁrmation
A diagnostic event is conﬁrmed in case of repeated detection of
qualiﬁed events over cycles or time evaluated by means of fault
conﬁrmation counters. Therefore, also the UDS DTC Status bit 3
(ConﬁrmedDTC) is set.
Event memory
An event memory (e.g.
Primary memory) consists of several
event memory entries.
Event memory entry
The event memory entry is a single storage container for an event
and its event related data. The event memory entry is dynami-
cally assigned to speciﬁc events.
Event related data
Event related data is additional data, e.g. sensor values or time
stamp/mileage, which is stored with an event in an event mem-
ory. ISO deﬁnes two types of event related data: freeze frames
(snapshot records) and extended data.
Event memory overﬂow indica-
tion
The event memory overﬂow indication indicates, if this speciﬁc
event memory is full and the next event occurs to be stored in
this event memory.
Extended data record
An extended data record is a record to store speciﬁc information
assigned to a fault.
Failure counter
The Failure counter represents the Trip Counter according to
ISO14229-1 [1]. The Trip Counter counts the number of oper-
ation cycles (driving cycles) where a malfunction occurred. If the
counter reaches the threshold (e.g., 2 driving cycles) the con-
ﬁrmed bit changes from 0 to 1.
Fault Detection Counter
sint8 value as used in ISO and FDC-APIs.
Freeze frame
Freeze frame is deﬁned as a record of data (DIDs/PIDs). Freeze
frames are the same as SnapShotRecords in ISO-14229-1[1].
General Denominator
The general denominator is a counter indicating the number of
times a vehicle has been operated, taking into account general
conditions.
Healing
Switching off the warning indicator including the handling of re-
ported passed results over a period of time / several operation
cycles
In-Use performance ratio
The in-use performance ratio (IUPR) of a speciﬁc monitor m of
the OBD system is: IUPRm = Numeratorm / Denominatorm
Master ECU
As a primary ECU a Master ECU stores “it’s own” and “reported
errors” of related dep. / sec ECUs in it’s event memory. Beside
this a Master has to fulﬁll special Master tasks as MIL Master or
provision of “general nominator” information.
Monitor
A diagnostic monitor is a routine entity determining the proper
functionality of a component. Alternatively the term “diagnostic
function” can be used.
Numerator
The numerator of a speciﬁc monitor m (Numeratorm) is a counter
indicating the number of times a vehicle has been operated such
that all monitoring conditions necessary for that speciﬁc monitor
to detect a malfunction have been encountered.
19 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 20 -->

| Acronym                          | Description                                                                                                                                                                                                                                                                                               |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| NvM is marked for NvM WriteAll _ | The Dem has called NvM SetRamBlockStatus() to set the ac- _ cording NvM Block to be written by NvM WriteAll() _                                                                                                                                                                                           |
| Operating cycle                  | An ‘Operating cycle’ is the base of the event qualifying and also Dem scheduling (e.g. ignition key off-on cycles, driving cycles, etc.)                                                                                                                                                                  |
| OBD                              | On-Board Diagnostics, or OBD is a generic term referring to a vehicle’s self-diagnostic and reporting capability. OBD systems give the vehicle owner or a repair technician access to state of health information for various vehicle sub-systems.                                                        |
| OBD ECUs                         | "In a vehicle there can be 3 different types of OBD ECUs: • Master ECU (one per vehicle) • Primary ECU (several per vehicle) • Dependent / Secondary ECUs (several per vehicle)                                                                                                                           |
| P-Code                           | Power train code                                                                                                                                                                                                                                                                                          |
| PFC cycle                        | Permanent fault code - driving cycle (OBD Term)                                                                                                                                                                                                                                                           |
| Positive Callback from NvM       | The Dem module shall use the APIs NvM WriteBlock and _ NvM GetErrorStatus of the NVRAMManager [5], if there is the _ necessity to store data between Dem Init and Dem Shutdown. _ _ Furthermore the API NvM GetErrorStatus shall wait for positive _ response if writing of block completed successfully. |
| PossibleErrors                   | PossibleErrors means the ApplicationErrors as defined in meta model                                                                                                                                                                                                                                       |
| Primary ECU                      | A primary ECU stores “it’s own” and "reported errors" of related dep. / sec ECUs in it’s event memory                                                                                                                                                                                                     |
| RBM cycle                        | OBD Term: General Nominator / Rate-based monitoring - driving cycle (OBD Term)                                                                                                                                                                                                                            |
| Readiness                        | The readiness refers to the tested bits TestNotCompletedSince- LastClear (bit 4) and TestNotCompleteThisOperationCycle (bit 6) of the UDS DTC Status Byte.                                                                                                                                                |
| Triggered to NvM                 | The Dem module shall use the API NvM WriteBlock of the _ NVRAMManager [5], if there is the necessity to trigger the storage of data between Dem Init and Dem Shutdown. Fur- _ _ thermore the Dem module shall wait for positive response of NvM WriteBlock if request has been accepted. _                |

| Abbreviation | Description                       |
| ------------ | --------------------------------- |
| API          | Application Programming Interface |
| BSW          | Basic Software                    |
| CDD          | Complex Device Driver             |
| CRC          | Cyclic Redundancy Check           |
| Dcm          | Diagnostic Communication Manager  |
| Dem          | Diagnostic Event Manager          |
| Det          | Default Error Tracer              |
| DID          | Data Identifier                   |
| Dlt          | Diagnostic Log and Trace          |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Acronym
Description
NvM is marked for NvM_WriteAll
The Dem has called NvM_SetRamBlockStatus() to set the ac-
cording NvM Block to be written by NvM_WriteAll()
Operating cycle
An ‘Operating cycle’ is the base of the event qualifying and also
Dem scheduling (e.g. ignition key off-on cycles, driving cycles,
etc.)
OBD
On-Board Diagnostics, or OBD is a generic term referring to a
vehicle’s self-diagnostic and reporting capability. OBD systems
give the vehicle owner or a repair technician access to state of
health information for various vehicle sub-systems.
OBD ECUs
"In a vehicle there can be 3 different types of OBD ECUs:
• Master ECU (one per vehicle)
• Primary ECU (several per vehicle)
• Dependent / Secondary ECUs (several per vehicle)
P-Code
Power train code
PFC cycle
Permanent fault code - driving cycle (OBD Term)
Positive Callback from NvM
The Dem module shall use the APIs NvM_WriteBlock and
NvM_GetErrorStatus of the NVRAMManager [5], if there is the
necessity to store data between Dem_Init and Dem_Shutdown.
Furthermore the API NvM_GetErrorStatus shall wait for positive
response if writing of block completed successfully.
PossibleErrors
PossibleErrors means the ApplicationErrors as deﬁned in meta
model
Primary ECU
A primary ECU stores “it’s own” and "reported errors" of related
dep. / sec ECUs in it’s event memory
RBM cycle
OBD Term: General Nominator / Rate-based monitoring - driving
cycle (OBD Term)
Readiness
The readiness refers to the tested bits TestNotCompletedSince-
LastClear (bit 4) and TestNotCompleteThisOperationCycle (bit 6)
of the UDS DTC Status Byte.
Triggered to NvM
The Dem module shall use the API NvM_WriteBlock of the
NVRAMManager [5], if there is the necessity to trigger the
storage of data between Dem_Init and Dem_Shutdown.
Fur-
thermore the Dem module shall wait for positive response of
NvM_WriteBlock if request has been accepted.
2.2
Abbreviations
Abbreviation
Description
API
Application Programming Interface
BSW
Basic Software
CDD
Complex Device Driver
CRC
Cyclic Redundancy Check
Dcm
Diagnostic Communication Manager
Dem
Diagnostic Event Manager
Det
Default Error Tracer
DID
Data Identiﬁer
Dlt
Diagnostic Log and Trace
20 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 21 -->

| Abbreviation | Description                                                 |
| ------------ | ----------------------------------------------------------- |
| DTC          | Diagnostic Trouble Code                                     |
| DTR          | Diagnostic Test Result                                      |
| DYC          | OBD Term: Driving Cycle (OBD Term)                          |
| ECU          | Electronic Control Unit                                     |
| EcuM         | Electronic Control Unit Manager                             |
| FDC          | Fault Detection Counter                                     |
| Fim          | Function Inhibition Manager                                 |
| FMI          | Failure Mode Indicator (SAE J1939)                          |
| FTB          | Failure Type Byte                                           |
| HW           | Hardware                                                    |
| ID           | Identification/Identifier                                   |
| ISO          | International Standardization Organization                  |
| IUMPR        | In Use Monitoring Performance Ratio (OBD Term)              |
| MIL          | Malfunction Indicator Light (SAE J1979) or Lamp (SAE J1939) |
| NVRAM        | Non volatile RAM                                            |
| OBD          | On-Board-Diagnostics                                        |
| OC           | Occurrence Count (SAE J1939)                                |
| OEM          | Original Equipment Manufacturer (Automotive Manufacturer)   |
| OS           | Operating System                                            |
| PID          | Parameter Identification (SAE J1587 or SAE J1979)           |
| PTO          | Power Take Off                                              |
| RAM          | Random Access Memory                                        |
| ROM          | Read-only Memory                                            |
| RTE          | Runtime Environment                                         |
| SPN          | Suspect Parameter Number (SAE J1939)                        |
| SSCP         | synchronous server call point                               |
| SW           | Software                                                    |
| SW-C         | Software Component                                          |
| UDS          | Unified Diagnostic Services                                 |
| VOBD         | Vehicle On-Board-Diagnostic                                 |
| WUC          | OBD Term: Warm up cycle (OBD Term)                          |
| WIR          | Warning Indicator Request                                   |
| WWH-OBD      | World Wide Harmonized On-Board-Diagnostic                   |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Abbreviation
Description
DTC
Diagnostic Trouble Code
DTR
Diagnostic Test Result
DYC
OBD Term: Driving Cycle (OBD Term)
ECU
Electronic Control Unit
EcuM
Electronic Control Unit Manager
FDC
Fault Detection Counter
Fim
Function Inhibition Manager
FMI
Failure Mode Indicator (SAE J1939)
FTB
Failure Type Byte
HW
Hardware
ID
Identiﬁcation/Identiﬁer
ISO
International Standardization Organization
IUMPR
In Use Monitoring Performance Ratio (OBD Term)
MIL
Malfunction Indicator Light (SAE J1979) or Lamp (SAE J1939)
NVRAM
Non volatile RAM
OBD
On-Board-Diagnostics
OC
Occurrence Count (SAE J1939)
OEM
Original Equipment Manufacturer (Automotive Manufacturer)
OS
Operating System
PID
Parameter Identiﬁcation (SAE J1587 or SAE J1979)
PTO
Power Take Off
RAM
Random Access Memory
ROM
Read-only Memory
RTE
Runtime Environment
SPN
Suspect Parameter Number (SAE J1939)
SSCP
synchronous server call point
SW
Software
SW-C
Software Component
UDS
Uniﬁed Diagnostic Services
VOBD
Vehicle On-Board-Diagnostic
WUC
OBD Term: Warm up cycle (OBD Term)
WIR
Warning Indicator Request
WWH-OBD
World Wide Harmonized On-Board-Diagnostic
21 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager
