---
source: AUTOSAR_SWS_DiagnosticCommunicationManager.pdf
doc_short: DCM R4.2.2
category: autosar
chapter: 2
title: 2 Acronyms and abbreviations
pages: 14-15
generated: 2026-06-12
---

# 2 Acronyms and abbreviations

[Original PDF pages 14-15]


<!-- page 14 -->

| Term                     | Description                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Application Layer        | The Application Layer is placed above the RTE. Within the Application Layer the AUTOSAR Software-Components are placed.                                                                                                                                                                                                                                                                                                                      |
| Channel                  | A link at which a data transfer can take place. If there is more than one Channel, there is normally some kind of ID assigned to the Channel.                                                                                                                                                                                                                                                                                                |
| Diagnostic Channel       | A link at which a data transfer between a diagnostic tool and an ECU can take place. Example: An ECU is connected via CAN and the diagnostic channel has an assigned CAN-ID. Diagnostic channels connected to other bus-systems such as MOST, FlexRay, LIN, etc. are also possible.                                                                                                                                                          |
| External Diagnostic Tool | A device which is NOT permanently connected to the vehicle communication network. This External Diagnostic Tool can be connected to the vehicle for various purposes, as e.g. for:  development,  manufacturing, and  service (in a garage). Example External Diagnostic Tools are:  a diagnostic tester,  an OBD scan tool. The External Diagnostic Tool is to be connected by a mechanic to gather information from “inside” the car. |
| Freeze Frame             | A set of the vehicle/system operation conditions at a specific time.                                                                                                                                                                                                                                                                                                                                                                         |
| Functional Addressing    | The diagnostic communication model where a group or all nodes of a specific communication network receive a message from one sending node (1-n communication). This model is also referred to as ‘broadcast’ or ‘multicast’. OBD communication will always be done in the Functional Addressing mode.                                                                                                                                        |
| Internal Diagnostic Tool | A device/ECU which is connected to the vehicle communication network. The Internal Diagnostic Tool can be used for: advanced event tracking, advanced analysis, for service. The behavior of the Internal Diagnostic Tool can be the same as of an External Diagnostic Tool. The notion of “Internal Diagnostic Tool“ does not imply that it is included in each ECU as an AUTOSAR Software-Component.                                       |
| Physical Addressing      | The diagnostic communication model where a node of a specific communication network receives a message from one sending node (1-1 communication). This model is also referred to as ‘unicast’.                                                                                                                                                                                                                                               |
| UDS Service              | this refers to a UDS Service as defined in ISO14229-1 (see [15])                                                                                                                                                                                                                                                                                                                                                                             |
| OBD Service              | This refers to an OBD Service as defined in ISO15031-5 (see [16])                                                                                                                                                                                                                                                                                                                                                                            |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
14 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Acronyms and abbreviations 
2.1 Terms 
Term 
Description 
Application Layer 
The Application Layer is placed above the RTE. Within the 
Application Layer the AUTOSAR Software-Components are placed. 
Channel 
A link at which a data transfer can take place. If there is more than 
one Channel, there is normally some kind of ID assigned to the 
Channel. 
Diagnostic Channel 
A link at which a data transfer between a diagnostic tool and an ECU 
can take place. Example: An ECU is connected via CAN and the 
diagnostic channel has an assigned CAN-ID. Diagnostic channels 
connected to other bus-systems such as MOST, FlexRay, LIN, etc. 
are also possible. 
External Diagnostic 
Tool 
A device which is NOT permanently connected to the vehicle 
communication network. This External Diagnostic Tool can be 
connected to the vehicle for various purposes, as e.g. for: 
 
development,  
 
manufacturing, and 
 
service (in a garage). 
Example External Diagnostic Tools are: 
 
a diagnostic tester, 
 
an OBD scan tool. 
The External Diagnostic Tool is to be connected by a mechanic to 
gather information from “inside” the car. 
Freeze Frame 
A set of the vehicle/system operation conditions at a specific time. 
Functional 
Addressing 
The diagnostic communication model where a group or all nodes of a 
specific communication network receive a message from one sending 
node (1-n communication). This model is also referred to as 
‘broadcast’ or ‘multicast’. OBD communication will always be done in 
the Functional Addressing mode. 
Internal Diagnostic 
Tool 
A device/ECU which is connected to the vehicle communication 
network. The Internal Diagnostic Tool can be used for: 
advanced event tracking, 
advanced analysis, 
for service. 
The behavior of the Internal Diagnostic Tool can be the same as of 
an External Diagnostic Tool. The notion of “Internal Diagnostic Tool“ 
does not imply that it is included in each ECU as an AUTOSAR 
Software-Component. 
Physical Addressing The diagnostic communication model where a node of a specific 
communication network receives a message from one sending node 
(1-1 communication). This model is also referred to as ‘unicast’. 
UDS Service 
this refers to a UDS Service as defined in ISO14229-1 (see [15]) 
OBD Service 
This refers to an OBD Service as defined in ISO15031-5 (see [16])

<!-- page 15 -->

| Term                              | Description                                                                                             |
| --------------------------------- | ------------------------------------------------------------------------------------------------------- |
| AddressAndLengthF ormatIdentifier | Defines the number of bytes used for the memoryAddress and memorySize parameter in the request messages |
| OBD Scan tool                     | see definition External Diagnostic Tool                                                                 |

|      | Abbreviation/ |     | Description:                                                |
| ---- | ------------- | --- | ----------------------------------------------------------- |
|      | Acronym:      |     |                                                             |
| API  |               |     | Application Programming Interface                           |
| CAN  |               |     | Controller Area Network                                     |
| DCM  |               |     | Diagnostic Communication Manager                            |
| DEM  |               |     | Diagnostic Event Manager                                    |
| DET  |               |     | Default Error Tracer                                        |
| DID  |               |     | Data Identifier                                             |
| DSD  |               |     | Diagnostic Service Dispatcher (submodule of the DCM module) |
| DSL  |               |     | Diagnostic Session Layer (submodule of the DCM module)      |
| DSP  |               |     | Diagnostic Service Processing (submodule of the DCM module) |
| DTC  |               |     | Diagnostic Trouble Codes                                    |
| ID   |               |     | Identifier                                                  |
| LIN  |               |     | Local Interconnect Network                                  |
| MCU  |               |     | Micro-Controller Unit                                       |
| MOST |               |     | Media Orientated System Transport                           |
| NRC  |               |     | Negative Response Code                                      |
| OBD  |               |     | On-Board Diagnosis                                          |
| OSI  |               |     | Open Systems Interconnection                                |
| PDU  |               |     | Protocol Data Unit                                          |
| PID  |               |     | Parameter Identifier                                        |
| ROE  |               |     | ResponseOnEvent                                             |
| RTE  |               |     | Runtime Environment                                         |
| SAP  |               |     | Service Access Point                                        |
| SDU  |               |     | Service Data Unit                                           |
| SID  |               |     | Service Identifier                                          |
| SW-C |               |     | Software-Component                                          |
| TP   |               |     | Transport Protocol                                          |
| UDS  |               |     | Unified Diagnostic Services                                 |
| Xxx  |               |     | Placeholder for an API provider                             |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
15 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Term 
Description 
AddressAndLengthF
ormatIdentifier 
Defines the number of bytes used for the memoryAddress and 
memorySize parameter in the request messages 
OBD Scan tool 
see definition External Diagnostic Tool 
 
2.2 Abbreviations 
Abbreviation/ 
Acronym: 
Description: 
API 
Application Programming Interface 
CAN 
Controller Area Network 
DCM 
Diagnostic Communication Manager 
DEM 
Diagnostic Event Manager 
DET 
Default Error Tracer 
DID 
Data Identifier 
DSD 
Diagnostic Service Dispatcher (submodule of the DCM module) 
DSL 
Diagnostic Session Layer (submodule of the DCM module) 
DSP 
Diagnostic Service Processing (submodule of the DCM module) 
DTC 
Diagnostic Trouble Codes 
ID 
Identifier 
LIN 
Local Interconnect Network 
MCU 
Micro-Controller Unit 
MOST 
Media Orientated System Transport 
NRC 
Negative Response Code 
OBD 
On-Board Diagnosis 
OSI 
Open Systems Interconnection 
PDU 
Protocol Data Unit 
PID 
Parameter Identifier 
ROE 
ResponseOnEvent 
RTE 
Runtime Environment 
SAP 
Service Access Point 
SDU 
Service Data Unit 
SID 
Service Identifier 
SW-C 
Software-Component 
TP 
Transport Protocol 
UDS 
Unified Diagnostic Services 
Xxx_ 
Placeholder for an API provider 
 
2.3 Typographical Conventions 
This document uses the following typographical conventions: 
 see configuration parameter myConfigurationParameter: this is a reference 
to a configuration parameter which can be found in Chapter 10. 
 myFunction(): this is a function provided or required by the module as 
defined in Chapter 8.
