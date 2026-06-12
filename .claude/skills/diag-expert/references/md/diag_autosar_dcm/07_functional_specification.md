---
source: AUTOSAR_SWS_DiagnosticCommunicationManager.pdf
doc_short: DCM R4.2.2
category: autosar
chapter: 7
title: 7 Functional specification
pages: 49-195
generated: 2026-06-12
---

# 7 Functional specification

[Original PDF pages 49-195]


<!-- page 49 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
49 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Functional specification 
7.1 General design elements 
7.1.1 Submodules within the DCM module 
To define the functionality of the DCM module, The DCM SWS models the DCM 
module as consisting of the following submodules: 
 Diagnostic Session Layer (DSL) submodule: The DSL submodule ensures 
data flow concerning diagnostic requests and responses, supervises and 
guarantees diagnostic protocol timing and manages diagnostic states 
(especially diagnostic session and security). 
 Diagnostic Service Dispatcher (DSD) submodule: The DSD submodule  
processes a stream of diagnostic data. The submodule: 
 Receives a new diagnostic request over a network and forwards it to a 
data processor. 
 Transmits a diagnostic response over a network when triggered by the 
data processor (e.g. by the DSP submodule). 
 Diagnostic Service Processing (DSP) submodule: The DSP submodule 
handles the actual diagnostic service (respectively subservice) requests. 
The next graphic gives an overview of the interfaces between the submodules DSP, 
DSD, and DSL within the DCM module.

<!-- page 50 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
50 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
Figure 5 Possible interaction between the submodules in the DCM 
Note: The implementation of these submodules and the interfaces between them is 
not mandatory. They are introduced only to improve the readability of the 
specification.  
7.1.2 Negative Response Code (NRC) 
The standards defining the UDS Services and OBD Services define the negative 
response codes (NRCs). 
The DCM SWS uses these NRCs in the interfaces between the DCM and other 
BSW modules and the SW-Cs.  These NRCs are defined in the data type 
Dcm_NegativeResponseCodeType. 
 
[SWS_Dcm_01075]⌈ The order of the transmitted NRC shall be compliant with the 
one described in ISO14229-1 [15]⌋() 
7.1.3 Non-volatile information 
 
Several features of the Dcm require non-volatile information to be initialized. 
AUTOSAR does not describe how this information is accessed or if the information is 
Xxx_ReadDataLength()
PduR_DcmCancelReceive() 
Dcm_StartOfReception()
PduR_DcmTransmit() 
Dcm_TpTxConfirmation(
Dcm_TpRxIndication()
DEM 
PDU Router 
DSL
DSP
Interface DEM
DslInternal_SetSecurityLevel() 
DslInternal_SetSesCtrlType() 
Xxx_GetSeed()
Xxx_CompareKey() 
DsdInternal_StartPagedProcessing() 
DspInternal_DcmUpdatePage() 
DsdInternal_ProcessPage()
<Module>_<DiagnosticService>() 
DspInternal_CancelPagedBufferProcessing()
Xxx_StartProtocol() 
Xxx_StopProtocol() 
Dcm_CopyRxData() 
Dcm_CopyTxData() 
COM 
Dcm_Init()
*1 | see page
*2 | before
PduR_DcmCancelTransmit()
Xxx_ReadData()
Xxx_WriteData()
Xxx_ConditionCheckRead()
Xxx_GetScalingInformation()
Xxx_ReturnControlToECU()
Xxx_ResetToDefault()
Xxx_FreezeCurrentState()
Xxx_ShortTermAdjustment()
Xxx_Start()
Xxx_Stop()
Xxx_RequestResults()
Xxx_RequestControl()
Dcm_GetActiveProtocol()
Dcm_GetSesCtrlTypel(
Dcm_GetSecurityLevel(
Dcm_ResetToDefaultSession() 
_
DEM 
PDU Router 
RTE (Application) 
DSD
DSL
DSP
Data Confirmation functionality 
Data Indication functionality 
Transmit functionality
Service Interpreter calls  
DspInternal_DcmConfirmation()
COM 
Dcm_Init()
Dcm_Init()
*1 | see page
*2 | before
Xxx_GetInfoTypeValue()
Dcm_GetActiveProtocol()
Dcm_GetSesCtrlTypel(
Dcm_GetSecurityLevel(
Dcm_ResetToDefaultSession() 
<Module>_<DiagnosticService>_<SubService>
()
Xxx_IsDidAvailable() 
Xxx_ReadDidData() 
Xxx_WriteDidData() 
Xxx_Indication() 
Xxx_Confirmation() 
External 
module

<!-- page 51 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
51 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
already available when the Dcm is initialized. Therefore the access for the non-
volatile information is implementation specific and has to be ensured during 
integration. 
 
[SWS_Dcm_00870] ⌈The Dcm shall check if the NvM is read out correctly. If the 
non-volatile information could not read out correct the Dcm shall start a default 
reaction. The default reaction is described in the chapter were the usage of the non-
volatile data is described.⌋() 
[SWS_Dcm_01048] ⌈If the Dcm cancels a service with NvM access, it shall call 
NvM_CancelJobs().⌋() 
The service is cancelled either by reaching the maximum number of RCRRP NRCs 
or by protocol preemption. 
7.1.4 Data types 
[SWS_Dcm_00968] ⌈The Dcm shall support the following data types: 
•    boolean 
•    uint8 
•    uint16 
•    uint32 
•    sint8 
•    sint16 
•    sint32 
•    uint8[n] 
The type uint8[n] is mapped to either for fixed or variable data length.⌋() 
[SWS_Dcm_00969] ⌈The Dcm shall treat non-integer data types (e.g. uint8[n]) 
either like integer data types of the matching size or leave their contents 
uninterpreted in case DcmDspDataEndianness is configured to OPAQUE.⌋() 
[SWS_Dcm_00970] ⌈The Dcm module shall interpret opaque data as uint8[n] and 
shall always map it to an n-bytes sized signal.⌋() 
For opaque data endianness, DcmDspDataEndianness has to be configured to 
OPAQUE. 
[SWS_Dcm_00971] ⌈The Dcm shall extend the endianness conversion defined in 
[21] (Chapter 2.4), to signed data types.⌋()

<!-- page 52 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
52 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
In [21] (Chapter 2.4) the endianness conversion is defined for unsigned data 
types. The associated configurations can be found in the configuration 
10.2.29 DcmDspData. 
7.1.4.1 Atomic types overview 
 
 
 
7.1.4.2 Data array types overview 
 
 
 
7.1.4.3 Data types constraints 
[constr_6002] Define the usage of DcmDspDataSize parameter 
⌈DcmDspDataSize is required for array- and bittypes.⌋() 
Note: DcmDspDataSize is not required for primitive datatypes 
[constr_6003] Restrictions on size parameter for 8 Bit arrays ⌈DcmDspDataSize 
shall be a multiple of 8 if the value is greater than 8 and DcmDspDataType is 
UINT8_N, SINT8_N or UINT8_DYN.⌋() 
[constr_6035] Restrictions on size parameter for 16 Bit arrays ⌈DcmDspDataSize 
shall be a multiple of 16 if the value is greater than 16 and DcmDspDataType is 
UINT16_N or SINT16_N.⌋() 
[constr_6036] Restrictions on size parameter for 32 Bit arrays ⌈DcmDspDataSize 
shall be a multiple of 32 if the value is greater than 32 and DcmDspDataType is 
UINT32_N or SINT32_N.⌋()

<!-- page 53 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
53 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[constr_6004] UINT8 shall be used as (implementation) data type for bit lengths 
between 1 and 8 ⌈If DcmDspDataUsePort is of type 
USE_DATA_SENDER_RECEIVER, 
USE_DATA_SENDER_RECEIVER_AS_SERVICE or USE_ECU_SIGNAL and 
DcmDspDataSize is greater than 1 and  less than 8, the DcmDspDataType shall 
use UINT8.⌋() 
[constr_6005] UINT16 shall be used as (implementation) data type for bit lengths 
between 8 and 16 ⌈If DcmDspDataUsePort is of type 
USE_DATA_SENDER_RECEIVER, 
USE_DATA_SENDER_RECEIVER_AS_SERVICE or USE_ECU_SIGNAL and 
DcmDspDataSize is greater than 8 and less than 16 the DcmDspDataType shall 
use UINT16.⌋() 
[constr_6006] Restrictions on bit-wise access ⌈DcmDspDataSize shall be a 
multiple of 8, in case DcmDspDataUsePort is equal to USE_BLOCK_ID || 
USE_DATA_SYNCH_CLIENT_SERVER || 
USE_DATA_ASYNCH_CLIENT_SERVER || 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR || 
USE_DATA_ASYNCH_FNC_ERROR || USE_DATA_SYNCH_FNC || 
USE_DATA_ASYNCH_FNC.⌋() 
[constr_6033] Routine parameter with variable length are always a multiple of 8 ⌈ 
In case of DcmDspRoutineSignalType is equal to VARIABLE_LENGTH, the 
DcmDspRoutineSignalLength value shall be a multiple of 8.⌋() 
[constr_6007] Restrictions on bit-wise placement ⌈DcmDspDidDataPos 
Parameter shall address always a byte boundary, except DcmDspDataType is set to 
BOOLEAN, UINT8 or UINT16 with DcmDspDataSize lower than or equal 16.⌋() 
[constr_6008] Define the usage of DcmDspRoutineSignalLength parameter 
⌈DcmDspRoutineSignalLength is only required if DcmDspRoutineSignalType is 
set to VARIABLE_LENGTH.⌋() 
[constr_6009] Restrictions on bit-wise placement ⌈DcmDspRoutineSignalPos 
parameter shall address always a byte boundary, except 
DcmDspRoutineSignalType is set to BOOLEAN or UINT8.⌋() 
[constr_6010] Restrictions on bit-wise access ⌈DcmDspRoutineSignalLength 
shall not exceed the value of 8 in case of DcmDspRoutineSignalType set to 
UINT8.⌋()

<!-- page 54 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
54 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[constr_6011] Only last parameters in RID may have a variable length 
⌈DcmDspRoutineSignalType with VARIABLE_LENGTH is only valid for the last 
signal.⌋() 
[constr_6012] Define the usage of DcmDspPidDataSize parameter 
⌈DcmDspPidDataSize is required for array- and bittypes .⌋() 
Note: DcmDspPidDataSize is not required for primitive datatypes 
[constr_6013] Restrictions on size parameter for 8 Bit arrays  
⌈DcmDspPidDataSize shall be a multiple of 8 if the value is greater than 8 and 
DcmDspPidDataType is UINT8_N, SINT8_N or UINT8_DYN.⌋() 
[constr_6040] Restrictions on size parameter for 16 Bit arrays 
⌈DcmDspPIDDataSize shall be a multiple of 16 if the value is greater than 16 and 
DcmDspPIDDataType is UINT16_N or SINT16_N.⌋() 
[constr_6041] Restrictions on size parameter for 32 Bit arrays 
⌈DcmDspPIDDataSize shall be a multiple of 32 if the value is greater than 32 and 
DcmDspPIDDataType is UINT32_N or SINT32_N.⌋() 
[constr_6014] UINT8 shall be used as (implementation) data type for bit lengths 
between 1 and 8 ⌈If DcmDspPidDataUsePort is of type 
USE_DATA_SENDER_RECEIVER and DcmDspPidDataSize is greater than 1 and 
less than 8 the DcmDspPidDataType shall use UINT8.⌋() 
[constr_6015] UINT16 shall be used as (implementation) data type for bit lengths 
between 8 and 16 ⌈If DcmDspPidDataUsePort is of type 
USE_DATA_SENDER_RECEIVER and DcmDspPidDataSize is greater than 9 and 
less than 16 the DcmDspPidDataType shall use UINT16.⌋() 
[constr_6016] Restrictions on bit-wise access ⌈DcmDspPidDataSize shall be a 
multiple of 8 and DcmDspPidDataUsePort is of 
USE_DATA_SYNCH_CLIENT_SERVER, USE_DATA_SYNCH_FNC is used.⌋() 
[constr_6017] Restrictions on bit-wise placement ⌈DcmDspPidDataPos 
Parameter shall address always a byte boundary, except DcmDspPidDataType is 
set to BOOLEAN, UINT8 or UINT16 with DcmDspPidDataSize lower than or equal 
16.⌋()

<!-- page 55 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
55 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[constr_6042] UINT8 shall be used as (implementation) data type for Client-Server 
interface ⌈ In case  DcmDspPIDDataUsePort parameter is set to 
{USE_DATA_SYNCH_CLIENT_SERVER }, DcmDspPIDDataType shall use 
UINT8_N or UINT8_DYN .⌋() 
[constr_6043] Restrictions on datatype usage⌈DcmDspPIDDataType shall be 
UINT8_N or UINT8_DYN, in case DcmDspPIDDataUsePort is equal to  
USE_DATA_SYNCH_FNC.⌋() 
[constr_6024] UINT8 shall be used as (implementation) data type for Client-Server 
interface ⌈ In case  DcmDspDataUsePort parameter is set to 
{USE_DATA_SYNCH_CLIENT_SERVER,USE_DATA_ASYNCH_CLIENT_SERVER
, USE_DATA_ASYNCH_CLIENT_SERVER_ERROR}, DcmDspDataType shall use 
UINT8_N or UINT8_DYN.⌋()  
[constr_6037] Restrictions on datatype usage ⌈ DcmDspDataType shall be 
UINT8_N or UINT8_DYN, in case DcmDspDataUsePort is equal to 
USE_DATA_ASYNCH_FNC_ERROR || USE_DATA_SYNCH_FNC || 
USE_DATA_ASYNCH_FNC.⌋() 
[constr_6038] Restrictions on datatype usage ⌈ DcmDspDataType shall be 
UINT8_N, in case DcmDspDataUsePort is equal to USE_BLOCK_ID.⌋() 
[constr_6026] Usage of variable data length in case of S/R communication, NvRam 
access or ECU signal access,⌈ In case DcmDspDataUsePort is set to 
{USE_DATA_SENDER_RECEIVER, 
USE_DATA_SENDER_RECEIVER_AS_SERVICE, USE_BLOCK_ID, 
USE_ECU_SIGNAL}, the usage of variable data length shall be not allowed.⌋()  
Note: Variable data length is only possible with UINT8 arrays with DcmDspDataType 
set to UINT8_DYN. 
7.2 Diagnostic Session Layer (DSL) 
7.2.1 Introduction 
[SWS_Dcm_00030] ⌈ All functional areas of the DSL submodule shall be in 
conformance with the specifications ISO14229-1 [15] and the network-independent 
part of ISO15765-3 [18].⌋(SWS_BSW_04003)  
There is no network-dependent functional area in the DSL submodule. Within the 
configuration, some parameters can be set dependent on the network.

<!-- page 56 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
56 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.2.2 Use cases 
The DSL submodule provides the following functionalities: 
 Session handling (as required by ISO14229-1 [15] and ISO 15765-3 [18]), 
 Application layer timing handling (as required by ISO14229-1 [15] and ISO 
15765-3 [18]), 
 Specific response behavior (as required by ISO14229-1 [15] and ISO 15765-3 
[18]). 
7.2.3 Interaction with other modules 
The DSL has the following interaction with other modules: 
 PduR module 
 PduR module provides data of incoming diagnostic requests. 
 The DSL submodule triggers output of diagnostic responses. 
 DSD submodule 
 The DSL submodule informs the DSD submodule about incoming requests 
and provides the data. 
 The DSD submodule triggers output of diagnostic responses. 
 SW-Cs / DSP submodule. The DSL submodule provides access to security 
and session state. 
 ComM module 
 The DSL submodule guarantees the communication behavior required by 
the ComM module 
 
 
7.2.4  Functional description 
7.2.4.1 Overview 
 
The DSL submodule provides the following functionality: 
Request Handling 
- 
Forward requests from the PduR module to the DSD submodule. 
- 
Concurrent “TesterPresent” (“keep alive logic”). 
Response Handling 
- 
Forward responses from the DSD submodule to the PduR module. 
- 
Guarantee response timing to tester. 
- 
Support of periodic transmission. 
- 
Support of ResponseOnEvent (ROE) transmission. 
- 
Support of segmented response. 
- 
Support of ResponsePending response triggered by the application. 
Security Level Handling 
- 
Manage security level. 
Session State Handling 
- 
Manage session state. 
- 
Keep track of active non-default sessions. 
- 
Allows modifying timings. 
Diagnostic Protocol Handling

<!-- page 57 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
57 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
- 
Handling of different diagnostic protocols. 
- 
Manage resources. 
Communication Mode Handling 
- 
Handling of communication requirements (Full- / Silent- / No Communication). 
- 
Indicating of active / inactive diagnostic. 
- 
Enabling / disabling all kinds of diagnostic transmissions.  
- 
 
7.2.4.2 Forward requests from the PduR module to the DSD submodule 
 
The PduR module indicates the DCM module whenever a reception of new 
diagnostic request content is started on a DcmRxPduId, which is assigned to the 
DCM module. This is done by calling Dcm_StartOfReception(), which inform the 
DCM module of the data size to be received and provides the data of the first frame 
or single frame, and allows the DCM to reject the reception if the data size overflows 
its buffer size, or if the requested service is not available. The further call to 
Dcm_CopyRxData request the DCM module to copy the data from the provided 
buffer to the DCM buffer. 
If the reception of a diagnostic request is finished (when Dcm_StartOfReception 
succeeded) the PduR module will call Dcm_TpRxIndication() to give a receive 
indication to the DCM module. 
The DCM shall be able to use generic connections, where the addressing 
information is provided to DCM by Dcm_StartOfReception()via the MetaData of 
the DcmRxPdu. This addressing information must be stored and used for the 
response and for detection of requests from the same tester. see section 7.2.4.5 
Generic Connection Handling for further details. 
[SWS_Dcm_00111] ⌈ The DSL submodule shall forward received data to the DSD 
submodule only after a call of Dcm_TpRxIndication() with parameter Result = 
E_OK (see SWS_Dcm_00093).⌋()  
[SWS_Dcm_00241] ⌈ As soon as a request message is received (after a call of 
Dcm_TpRxIndication() with parameter Result = E_OK (see SWS_Dcm_00093) 
and until a call to Dcm_TpTxConfirmation() (see SWS_Dcm_00351) for the 
associated Tx-DcmPduId), the DSL submodule shall block the corresponding 
DcmPduId. During the processing of this request, no other request of the same 
DcmDslConnection (e.g. an enhanced session can be ended by a OBD session) can 
be received, until the corresponding response message is sent and the DcmPduId is 
released again (except for concurrent TesterPresent  requests).⌋()  
More descriptions of the APIs (prototype, input/output parameter) can be found in the 
interface description of PduR module (see [2]). 
It is allowed to have different DcmPduIds for different diagnostic communication 
applications. For example: 
 OBD DcmRxPduId: for reception of OBD requests, 
 OBD DcmTxPduId: for transmission of OBD responses, 
 UDS phys DcmRxPduId: for reception of UDS physically addressed requests, 
 UDS func DcmRxPduId: for reception of UDS functionally addressed 
requests, 
 UDS DcmTxPduId: for transmission of UDS responses.

<!-- page 58 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
58 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Address type (physical/functional addressing) is configured per DcmRxPduId (see  
configuration parameter DcmDslProtocolRx). A configuration per DcmRxPduId is 
possible because there will always be different DcmRxPduId values for functional 
and physical receptions, independent of the addressing format of the Transport 
Layer (extended addressing, normal addressing). 
 
7.2.4.3 Concurrent “TesterPresent” (“keep alive logic”) 
 
It is possible, that functional “TesterPresent” commands are sent by the tester in 
parallel to physical requests/responses. This is called “keep alive logic” in ISO14229-
1 [15]. This functional “TesterPresent” will be received on a separate DcmRxPduId 
(UDS func DcmRxPduId) ), which is belonging to the same DcmDslConnection as 
the physical request. A Dcm-internal receive buffer which is not configured explicitly, 
is used in this case. Due to that reason, the functional TesterPresent (and only 
functional TesterPresent without response) is handled in the following way: 
[SWS_Dcm_00112] ⌈ When the PduR module calls Dcm_TpRxIndication() 
with parameter Result=E_OK (see SWS_Dcm_00093) and if the request is a 
“TesterPresent” command with “suppressPosRspMsgIndicationBit” set to TRUE (SID 
equal to 0x3E, subfunction equal to 0x80), the DSL submodule shall reset the 
session timeout timer (S3Server).⌋()  
[SWS_Dcm_00113] ⌈ When the PduR module calls Dcm_TpRxIndication() 
with parameter Result = E_OK (see SWS_Dcm_00093) and if the request is a 
“TesterPresent” command with “suppressPosRspMsgIndicationBit” set to TRUE (SID 
equal to 0x3E, subfunction equal to 0x80), the DSL submodule shall not forward this 
request to the DSD submodule for further interpretation.⌋()  
Rationale for SWS_Dcm_00113: Because of bypassing the functional 
“TesterPresent” in the DSL submodule, the DCM module is able to receive and 
process next physical requests without any delay. 
 
[SWS_Dcm_01168]⌈ The Dcm shall handle a tester present request as concurrent 
request only if it was received on a functional address with 
"suppressPosRspMsgIndicationBit" set to TRUE.⌋() 
 
7.2.4.4 Forward responses from the DSD submodule to the PduR module 
[SWS_Dcm_00114] ⌈ The DSD submodule shall request the DSL submodule for 
transmission of responses.⌋()  
[SWS_Dcm_00115] ⌈When the diagnostic response of a DcmDslMainConnection 
is ready, the DSL submodule shall trigger the transmission of the diagnostic 
response to the PduR module by calling PduR_DcmTransmit() using the 
corresponding DcmDslProtocolTxPduRef parameter as PduId..⌋()

<!-- page 59 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
59 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01072]⌈ In case of PeriodicTransmission, the Dcm shall provide in the 
call to PduR_DcmTransmit() the full payload data and expect no call to 
Dcm_CopyTxData.⌋() 
[SWS_Dcm_01073]⌈ In case of PeriodicTransmission, the Dcm will be called for 
periodic transmission with Dcm_TxConfirmation() to indicate the transmission 
result ⌋() 
Responses are sent with the DcmTxPduId, which is linked in the DCM module 
configuration to the DcmRxPduId, i.e. the ID the request was received with (see 
configuration parameter DcmDslProtocolTx)  
Within PduR_DcmTransmit() only the length information and, for generic 
connections, the addressing information, is given to the PduR module. After the DCM 
module has called successfully PduR_DcmTransmit(), the PduR module will call 
Dcm_CopyTxData() to request the DCM module to provide the data to be 
transmitted and will call Dcm_TpTxConfirmation() after the complete PDU has 
successfully been transmitted or an error occurred. 
see section 7.2.4.5 Generic Connection Handling for further details on address 
information handling within generic connections.” 
[SWS_Dcm_00117] ⌈ If the DSL submodule receives a confirmation after the 
complete DCM PDU has successfully been transmitted or an error occurred by a call 
of Dcm_TpTxConfirmation(), then the DSL submodule shall forward this 
confirmation to the DSD submodule.⌋()  
[SWS_Dcm_00118] ⌈ In case of a failed transmission (failed 
PduR_DcmTransmit() request) or error confirmation 
(Dcm_TpTxConfirmation() with error), the DSD submodule shall not repeat the 
diagnostic response transmission.⌋()  
Note: Dcm_TpTxConfirmation is only expected when PduR_DcmTransmit 
succeeded. 
[SWS_Dcm_01166]⌈ If the Multiplicity of DcmDslProtocolTx is set to "0" the Dcm 
shall process the received diagnostic request without sending a response.⌋() 
More descriptions of the APIs (prototype, input/output parameter) can be found in the 
interface description of the PduR module (see [2]). 
 
7.2.4.5 Generic Connection Handling 
The DCM shall be able to handle generic connections, identified by DcmPdus with a 
MetaDataLength >= 1. These connections carry the actual tester address at run time. 
Generic connections are supported for CAN diagnostics using normal fixed or 
mixed 29 bit addressing formats according to ISO15765-2 [17]. Depending on the 
actual layout of the CAN IDs, generic connections could also be used for extended or 
normal and mixed 11 bit addressing formats. The DCM is not aware of 
the actual addressing format used by CanTp.

<!-- page 60 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
60 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
The configuration parameter DcmDslProtocolRxTesterSourceAddr is not needed 
for generic connections. 
Several connections may reference the same DcmPdus.   
 [constr_6044] ⌈Generic connections shall be consistent. This means that the 
MetaDataLength and PduLength of all referenced PDUs of a DcmDslConnection 
(DcmDslProtocolRxPduRef, DcmDslProtocolTxPduRef, DcmDslPeriodicTxPduRef, 
DcmDslRoeTxPduRef)are identical.⌋() 
 
[SWS_Dcm_00848] ⌈ The source address of diagnostic requests received via a 
generic connection must be stored. It is provided in the first byte of the MetaData 
provided via Dcm_StartOfReception().⌋() 
[SWS_Dcm_00849] ⌈ The stored source address shall be used as target address 
of responses transmitted via a generic connection. It shall be provided in the second 
byte of the MetaData provided to PduR_DcmTransmit().⌋() 
 
7.2.4.6 Guarantee timing to tester by sending busy responses 
[SWS_Dcm_00024] ⌈ If the Application (or the DSP submodule) is able to perform 
a requested diagnostic task, but needs additional time to finish the task and prepare 
the response, then the DSL submodule shall send a negative response with NRC 
0x78 (Response pending) when reaching the response time 
(DcmDspSessionP2ServerMax -DcmTimStrP2ServerAdjust respectively 
DcmDspSessionP2StarServerMax -
DcmTimStrP2StarServerAdjust)⌋(SWS_BSW_04016)  
Rationale for SWS_Dcm_00024: The DSL submodule guarantees the response 
timing to tester. 
[SWS_Dcm_00119] ⌈ The DSL submodule shall send negative responses as 
required in SWS_Dcm_00024 from a separate buffer.⌋()  
Rationale for SWS_Dcm_00119: This is needed in order to avoid overwriting the 
ongoing processing of requests, e.g. the application already prepared response 
contents in the diagnostic buffer. 
The number of negative responses with NRC 0x78 (Response pending) for one 
diagnostic request is limited by the configuration parameter 
DcmDslDiagRespMaxNumRespPend. This avoids deadlocks in the Application. 
[SWS_Dcm_00120] ⌈ If the number of negative responses for a requested 
diagnostic tasks (see SWS_Dcm_00024) reaches the value defined in the 
configuration parameter DcmDslDiagRespMaxNumRespPend, the DCM module 
shall stop processing the active diagnostic request, inform the application or BSW (if 
this diagnostic task implies the call to a SW-C interface or a BSW interface) by 
setting OpStatus parameter, of active port interface, to DCM_CANCEL and shall 
send a negative response with NRC 0x10 (General reject).⌋()

<!-- page 61 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
61 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.2.4.7 Support of periodic transmission 
The UDS service ReadDataByPeriodicIdentifier (0x2A) allows the tester to request 
the periodic transmission of data record values from the ECU identified by one or 
more periodicDataIdentifiers. 
[SWS_Dcm_00122] ⌈ The DCM module shall send responses for periodic 
transmissions using a separate protocol and a separate buffer of configurable 
size.⌋()  
The DcmDslPeriodicTransmissionConRef configuration parameter allows linking  
the protocol used to receive the periodic transmission request / transmit the periodic 
transmission response to the protocol used for the transmission of the periodic 
transmission messages. Note that multiple DcmTxPduIds can be assigned to the 
periodic transmission protocol. 
The DCM module respects several restrictions according to the communication 
mode: 
[SWS_Dcm_00123] ⌈ Periodic transmission communication shall only take place in 
Full Communication Mode.⌋()  
Periodic transmission events can occur when not in Full Communication Mode. So 
the following requirement exists: 
[SWS_Dcm_00125] ⌈ The DCM module shall discard periodic transmission events 
beside Full Communication Mode and shall not queue it for transmission.⌋()  
[SWS_Dcm_00126] ⌈ Periodic transmission events shall not activate the Full 
Communication Mode.⌋()  
 
7.2.4.8 Support of ROE transmission 
With the UDS Service ResponseOnEvent (0x86), a tester requests an ECU to start 
or stop transmission of responses initiated by a specified event. Upon registering an 
event for transmission, the tester also specifies the corresponding service to respond 
to (e.g: UDS Service ReadDataByIdentifier (0x22)). 
 
[SWS_Dcm_00595] ⌈ The ROE functionality is enabled only if the container 
DcmDslResponseOnEvent exists ⌋() 
7.2.4.8.1 ResponseOnEvent StateChart 
[SWS_Dcm_00871] ⌈ The Dcm shall support several RoeEvents. Each RoeEvent 
can have the states “ROE cleared”, “ROE stopped” and “ROE started’’. The 
transitions from state to state are described in the following section. The Labels in 
Figure 6 represents the numbers of the sections.⌋()

<!-- page 62 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
62 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 stm RoeEventStateMachine
Roe cleared
Initial
Roe stopped
Roe started
[1]
[2]
[3]
[4]
[5]
[7]
[9]
[8]
[10]
[6]
 
Figure 6 RoeEvent State Chart 
 
 
 
 
 
 
 
 
7.2.4.8.1.1 Initializing Dcm (1) 
[SWS_Dcm_00872] ⌈The Dcm changes the state of each event to ‘ROE cleared’ 
state during Dcm_Init().⌋() 
7.2.4.8.1.2 Transition from ‚ROE cleared‘ to ‘ROE stopped‘ (2) 
[SWS_Dcm_00873] ⌈By receiving a valid ROE setup request, the RoeEvent which 
is addressed in the request changes to the ‘ROE stopped’ state (see Table 2).⌋() 
[SWS_Dcm_00874] ⌈If the RoeEvent was setup with the StorageState set to 
‘storeEvent’ and no StartResponseOnEvent with StorageState set to ‘storeEvent’ 
and an EventWindowTime which is active over power cycles  or 
clearResponseOnEvent has been received afterwards the Dcm will change to ‘ROE 
stopped’ state as soon as the non-volatile information is available.⌋() 
Note: If an Event is initialized once with StorageState set to ‘StoreEvent’, it will stay 
initialized until it is cleared by a ClearResponseOnEvent request (see also 
SWS_Dcm_00897).

<!-- page 63 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
63 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
[SWS_Dcm_00951] ⌈If for a RoeEvent the configuration parameter 
DcmDspRoeInitialEventStatus is set to DCM_ROE_STOPPED, the Dcm will switch 
to ‘ROE stopped’ state immediatly in the initialisation.⌋() 
Note: DcmDspRoeInitialEventStatus set defines an initialisation of a RoeEvent by 
configuration. 
 
7.2.4.8.1.3 Transition from ‚ROE stopped‘ to ‚ROE cleared' (3) 
[SWS_Dcm_00875] ⌈By receiving a valid ROE request with the sub-function 
clearResponseOnEvent (0x06) the RoeEvents change to the ‘ROE cleared’ state.⌋() 
7.2.4.8.1.4 Transition from ‚ROE stopped‘ to ‚ROE started’ (4) 
[SWS_Dcm_00876] ⌈By receiving a valid ROE request with the sub-function 
startResponseOnEvent (0x05) all stopped RoeEvents change to the ‘ROE started’ 
state.⌋() 
[SWS_Dcm_00902] ⌈All RoeEvents which have been in ‘ROE started’ state when 
leaving the default session shall change back into ‘ROE started’ state when (re-) 
entering the default session.⌋() 
[SWS_Dcm_00965] ⌈If a valid StartResponseOnEvent request is received with a 
storageState set to StoreEvent and the EventWindowTime supports the 
StorageState in a previous power cycle, the RoeEvent shall change from ‘ROE 
stopped’ state to ‘ROE started’ state as soon as the non-volatile data is available. 
(This ROEEvent was set to ‘ROE stopped’ according to SWS_Dcm_00951).⌋() 
 
7.2.4.8.1.5 Transition from ‚ROE started‘ to 'ROE stopped’ (5) 
[SWS_Dcm_00877] ⌈By receiving a valid ROE request with the sub-function 
stopResponseOnEvent (0x00) the stopped RoeEvents change to the ‘ROE stopped’ 
state.⌋() 
[SWS_Dcm_00878] ⌈When the eventWindowTime times out the stopped 
RoeEvents change to the ‘ROE stopped’ state.⌋() 
[SWS_Dcm_00879] ⌈By leaving the current session all started RoeEvents shall 
change to the ‘ROE stopped’ state.⌋() 
Note: RoeEvents are stopped when the current session is left, independent if the 
session changes from a non-default session to the same or a different 
non-default session. By leaving the default session the current active 
RoeEvents are stopped and stored (in order to be re-started as soon the session

<!-- page 64 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
64 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
changes back to the default session (see SWS_Dcm_00902) 
[SWS_Dcm_00952] ⌈If a ROE request is received with the sub-function 
OnDTCStatusChange and the RoeEvent is ‘ROE started’, the RoeEvent for 
OnDTCStatusChange changes to ‘ROE stopped’ state and the ServiceToRespondTo 
shall be triggered by the DTCStatusMask which is set by the new request.⌋() 
7.2.4.8.1.6 Transition from ‚ROE started’ to ‚ROE started’ (6) 
[SWS_Dcm_00880] ⌈By receiving a valid ROE request with the sub-function 
StartResponseOnEvent (0x05) the Dcm answers positively and stays in ‘ROE 
started’ state. ).⌋() 
7.2.4.8.1.7 Transition from ‚ROE started‘ to 'ROE cleared’ (7) 
[SWS_Dcm_00884] ⌈By receiving a valid ROE request with the sub-function 
clearResponseOnEvent (0x06) all started RoeEvents change to the ‘ROE cleared’ 
state. ⌋() 
7.2.4.8.1.8 Transition from ‚ROE cleared‘ to 'ROE cleared’ (8) 
[SWS_Dcm_00885] ⌈If all RoeEvents are in ‘ROE cleared’ state and a valid 
stopResponseOnEvent (0x00) request is received the Dcm shall reject the request 
with a negative Response with NRC 0x24 (requestSequenceError). ⌋() 
[SWS_Dcm_00886] ⌈If all RoeEvents are in ‘ROE cleared’ state and a valid 
StartResponseOnEvent (0x05) request is received the Dcm shall reject the request 
with a negative Response with NRC 0x24 (requestSequenceError). ⌋() 
[SWS_Dcm_00887] ⌈If all RoeEvents are in ‘ROE cleared’ state and a valid 
clearResponseOnEvent (0x06) request is received the Dcm anwers positively and 
the RoeEvents stay in ‘ROEcleared’ state.).⌋() 
[SWS_Dcm_00888] ⌈If the non-volatile data could not be read correctly, all 
RoeEvents in ‘ROE cleared’ state remain in ‘ROE cleared’ state.⌋() 
 
7.2.4.8.1.9 Transition from ‚ROE cleared‘ to 'ROE started’ (9) 
[SWS_Dcm_00889] ⌈If the EventWindowTime is active over power cycles and not 
timed out, the Dcm shall reactivate all RoeEvents which were active in the default 
session during the last power cycle as soon as the non-volatile information is 
available.⌋()

<!-- page 65 -->

| Sub function ID | Sub-function name        | Kind of sub- function | ServiceToR espondTo | Support status |
| --------------- | ------------------------ | --------------------- | ------------------- | -------------- |
| 0x00            | stopResponseOnEvent      | Control               |                     | Supported      |
| 0x01            | onDTCStatusChange        | Setup                 | 0x19, 0x0E          | Supported      |
| 0x02            | onTimerInterrupt         | Setup                 |                     | Not supported  |
| 0x03            | onChangeOfDataIdentifier | Setup                 | 0x22                | Supported      |
| 0x04            | reportActivatedEvents    | Control               |                     | Supported      |
| 0x05            | StartResponseOnEvent     | Control               |                     | Supported      |
| 0x06            | clearResponseOnEvent     | Control               |                     | Supported      |
| 0x07            | onComparisonOfValues     | Setup                 |                     | Not supported  |
| Other           | OEM Specific             | Setup                 |                     | Not supported  |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
65 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00890] ⌈If a valid StartResponseOnEvent request is received with a 
storageState set to StoreEvent and the EventWindowTime supports the 
StorageState in a previous power cycle, the RoeEvent shall change to ‘ROE started’ 
state as soon as the non-volatile data is available. ⌋() 
7.2.4.8.1.10 
Transition from ‘ROE stopped’ to ‘ROE stopped‘ (10) 
[SWS_Dcm_00891] ⌈If a RoeEvent is in ‘ROE stopped’ state and a valid 
stopResponseOnEvent (0x00) request is received the Dcm shall respond positively 
to the request and stay in the ‘ROE stopped’ state.⌋() 
[SWS_Dcm_00953] ⌈If a ROE request is received with the sub-function 
OnDTCStatusChange and the RoeEvent is already ‘ROE stopped’ the RoeEvent for 
OnDTCStatusChange shall stay in ‘ROE stopped’ state but the event logic shall be 
updated with the newly received DTCStatusMask.⌋() 
7.2.4.8.2 ROE sub-functions 
[SWS_Dcm_00892] ⌈The Dcm shall support all ROE sub-functions marked as 
supported in Table 2.⌋() 
 
Sub 
function 
ID 
Sub-function name 
Kind of 
sub-
function 
ServiceToR
espondTo 
Support 
status 
0x00 
stopResponseOnEvent 
Control 
 
Supported 
0x01 
onDTCStatusChange 
Setup 
0x19, 0x0E 
Supported 
0x02 
onTimerInterrupt 
Setup 
 
Not 
supported 
0x03 
onChangeOfDataIdentifier Setup 
0x22 
Supported 
0x04 
reportActivatedEvents 
Control 
 
Supported 
0x05 
StartResponseOnEvent 
Control 
 
Supported 
0x06 
clearResponseOnEvent 
Control 
 
Supported 
0x07 
onComparisonOfValues 
Setup 
 
Not 
supported 
Other 
OEM Specific 
Setup 
 
Not 
supported 
Table 2: Supported sub function of Response on Event (0x86) 
[SWS_Dcm_00893] ⌈For each setup sub function the Dcm shall only support the 
one fixed ServiceToRespondTo. The supported ServiceToRespondTo is listed in 
Table 2⌋() 
7.2.4.8.3 EventWindowTime and StorageState 
 
The EventWindowTime and StorageState are mandatory parameter in every ROE 
request. They can be contradicting between the setup request and the related control 
request.

<!-- page 66 -->

| Value | Name                     | Active over PowerCycles |
| ----- | ------------------------ | ----------------------- |
| 0x02  | Infinity                 | Storage State           |
| 0x03  | CurrentCycle             | No                      |
| 0x04  | CurrentAndFollowingCycle | Yes                     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
66 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00903] ⌈The Dcm shall evaluate the EventWindowTime from the 
setup request.⌋() 
[SWS_Dcm_00894] ⌈The Dcm shall support in general the EventWindowTimes 
defined in Table 3.⌋() 
Value 
Name 
Active over 
PowerCycles 
0x02 
Infinity 
Storage State 
0x03 
CurrentCycle 
No 
0x04 
CurrentAndFollowingCycle 
Yes 
Table 3 Supported ROE EventWindowTime 
[SWS_Dcm_00895] ⌈The configuration parameter DcmDspRoeEventWindowTime 
shall contain a list of all EventWindowTimes supported for this specific Ecu.⌋() 
[SWS_Dcm_00896] ⌈If the Roe request contains a different EventWindowTime 
than configured in DcmDspRoeEventWindowTime the Dcm shall reject the request 
with a negative response with the NRC 0x31 (RequestOutOfRange) .⌋() 
[SWS_Dcm_01076]⌈ If the Roe request has a storageState equal to storeEvent 
and contains an EventWindowTime that is not infinite, the Dcm shall reject the 
request with a negative response with the NRC 0x31 (RequestOutOfRange)⌋() 
[SWS_Dcm_00897] ⌈If a RoeEvent is setup with StorageState set to ‘storeEvent’ 
the initialization shall be stored non-volatile to be restored in every following driving 
cycle until it is cleared (see SWS_Dcm_00874).⌋() 
[SWS_Dcm_00898] ⌈A RoeEvent shall change to ‘ROE started’ state at the 
beginning of  each following power cycle until a stopResponseOnEvent request with 
storage StorageState set to StoreEvent is received if the RoeEvent fulfills all 
following conditions : 
 The RoeEvent was started in default session 
 The StartResponseOnEventRequest has a storageState set to ‘StoreEvent’ 
 The setup request has the EventWindowTime inifinity and the storageState was 
set to ‘StoreEvent’. ⌋() 
[SWS_Dcm_00905] ⌈The EventWindowTime will end at the end of the current 
power cycle if all of the following conditions are fulfilled:

<!-- page 67 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
67 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 The EventWindowTime is set to infinity (0x02) during the setup request 
 The RoeEvent was started in default-session 
 The storageState was not set in the StartResponseOnEvent request⌋() 
[SWS_Dcm_00900] ⌈If ResponseOnEvent started in default session with the 
EventWindowTime CurrentAndFollowingCycle the EventWindowTime shall end at 
the end of the next power cycle or with a 
clearResponseOnEvent/stopResponseOnEvent request.⌋() 
[SWS_Dcm_00901] ⌈If ResponseOnEvent is started in default session with an  
EventWindowTime currentCycle the EventWindowTime will end at the end of this 
power cycle or with a clearResponseOnEvent/stopResponseOnEvent. ⌋() 
[SWS_Dcm_00906] ⌈ If ResponseOnEvent is started in a non-default session, the 
EventWindowTime ends if one of the following conditions is fulfilled: 
 
The power cycle ends 
 
Receiving a clearResponseOnEvent request 
 
Receiving a stopResponseOnEvent request  
 
With any session change.⌋() 
[SWS_Dcm_00907] ⌈If the EventWindowTime times out and the power cycle is not 
ended, the Dcm shall send a final positive Response to the setup request.⌋()  
For the EventWindowTime infinity (0x02), ThisCycle (0x03), ThisAndNextCycle 
(0x04) the Dcm will not send a final response because these EventWindow Times 
will end at the end of an power cycle. There will also no final response if the session 
changes or the service is stopped with a “stopResponseOnEvent” subfunction. 
 
7.2.4.8.4 Pre-configuration of ResponseOnEvent 
[SWS_Dcm_00908] ⌈The Dcm shall only support Roe requests which where pre-
configured in the configuration.⌋() 
Note: The pre-configuration gives the Dcm the freedom to optimized not configured 
requests.

<!-- page 68 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
68 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00909] ⌈The Dcm supports the configuration container DcmDspRoe to 
configure all supported ResponseOnEvent setup requests.⌋() 
[SWS_Dcm_00954] ⌈If DcmDspRoeInitialEventStatus is set to 
DCM_ROE_STOPPED the Dcm shall behave like this RoeEvent was set-up with 
StorageState set to ‘StoreEvent’ and EvetenWindowTime set to infinity.⌋() 
According to SWS_Dcm_00954 and SWS_Dcm_00897, the pre-configuration of 
RoeEvents shall behave the same like received a received setup and start request in 
previous driving cycles. If the storageState is set in the 
start/stop/clearedResponseOnEventRequest the pre configuration will be replaced 
with the newly received request. 
 
7.2.4.8.5 Handling of event-trigger 
7.2.4.8.5.1 ROE event-trigger onDTCStatusChange (0x01) 
 
If a RoeEvent is in ‘ROE started’ state and it is configured to onDTCStatusChange 
(see container DcmDspRoeEvent), the Dcm triggers a ServiceToResponseTo as 
soon as the Dem is reporting a DTCStatusChange which fits to the requested 
DTCStatusMask. According to SWS_Dcm_00909, the Dcm only supports 
preconfigured ROE requests. Therefore the container 
DcmDspRoeOnDTCStatusChange needs to be configured if onDTCStatusChange 
shall be used.  
 
[SWS_Dcm_00912] ⌈If the state of one RoeEvent that is configured for 
onDTCStatusChange changes to ‘ROE started’ the Dcm shall call 
Dem_DcmControlDTCStatusChangedNotification (TRUE) to trigger DTC status 
change reports to the Dcm.⌋() 
[SWS_Dcm_00913] ⌈If the state of the RoeEvent, configured to 
OnDTCStatusChange, leaves ‘ROE started’ the Dcm shall call 
Dem_DcmControlDTCStatusChangedNotification (FALSE) to stop triggering DTC 
status change reports to the Dcm.⌋() 
[SWS_Dcm_00914] ⌈If the state of the RoeEvent is ‘ROE started’ for the sub-
function OnDTCStatusChange shall trigger a serviceToRespondTo if 
Dcm_DemTriggerOnDTCStatus() is called and the DTCStatusNew fits to the 
corresponding DTCStatusMask.⌋() 
[SWS_Dcm_00915] ⌈If an event is trigger for onDTCStatusChange, the Dcm shall 
execute a serviceToResponseTo 0x19 0x0E, if the DTCStatusNew fits to the 
corresponding DTCStatusMask.⌋() 
  
7.2.4.8.5.2 ROE event-trigger onChangeOfDataIdentifier (0x03)

<!-- page 69 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
69 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
If a RoeEvent is in ‘ROE started’ state and it is configured to 
onChangeOfDataIdentifier (see container DcmDspRoeEvent) , the Dcm triggers a 
ServiceToResponseTo as soon as a SWC or a CDD is reporting a change of the  
DID referenced by DcmDspRoeDidRef (SWC or CCD reports DID change by call of 
Dcm_TriggerOnEvent). According to SWS_Dcm_00909, the Dcm only supports 
preconfigured ROE requests. Therefore the Did in the ROE setup request with 
onChangeOfDataIdentifier has to be linked as DcmDspRoeDidRef in the 
onChangeOfDataIdentifier configuration. 
 
[SWS_Dcm_00918] ⌈If a ResponseOnEvent is requested as 
onChangeOfDataIdentifier and the requested Did is not referred as 
DcmDspRoeDidRef for any DcmDspRoeEvent the Dcm shall reject the request with 
a negative response with NRC 0x31 RequestOutOfRange.⌋() 
Note : The Dcm does not directly inform the SW-C about activation of 
ResponseOnEvent. The SW-C has to watch the change of the corresponding 
ModeDeclarationGroup DcmResponseOnEvent_<RoeEventID> and start reporting 
data identifier changes to the Dcm if the Mode is ‘ROE started’ 
[SWS_Dcm_00920] ⌈If Dcm_TriggerOnEvent() is called and the passed RoeEvent 
is active, the Dcm shall trigger an Event for this RoeEvent.⌋() 
[SWS_Dcm_00921] ⌈If an event is triggered for onChangeOfDataIdentifier, the 
Dcm shall execute a serviceToResponseTo 0x22 with the Did which is referred for 
this RoeEvent (DcmDspRoeDidRef) .⌋() 
7.2.4.8.6 Trigger a ServiceToRespondTo 
[SWS_Dcm_00922] ⌈If a ServiceToRespondTo is triggered by a RoeEvent the 
Dcm shall execute the ServiceToRespondTo as normal diagnostic service which is 
executed.⌋() 
[SWS_Dcm_00558] ⌈If a ServiceToRespondTo is triggered while the Dcm is 
already executing a request on a different diagnostic Protocol the Dcm shall 
postpone the ServiceToRespondTo until the execution of the service is finalized.⌋() 
[SWS_Dcm_00923] ⌈The Dcm shall only process the last ServiceToRespondTo. If 
already a ServiceToRespondTo is postponed due to another service execution the 
new respond shall overwrite the previous trigger.⌋() 
[SWS_Dcm_00924] ⌈If a ServiceToRespondTo is executed while a Request on a 
different diagnostic protocol is received the ServiceToRespondTo shall be 
canceled.⌋()

<!-- page 70 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
70 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00925] ⌈If ServiceToRespondTo are pending when the RoeEvent 
changes to the ‘ROE cleared’ state or ‘ROE stopped’ state the pending RoeEvent will 
be removed.⌋() 
[SWS_Dcm_00127] ⌈ If the UDS service ResponseOnEvent (0x86) is received with 
the subservice StartResponseOnEvent, then the DSP sub-module shall store the 
respective configured sourceAddress of the received RxPduId for all RoeEvents 
which will be started until the eventWindowTime times out.⌋()  
[SWS_Dcm_00128] ⌈The DSP submodule shall forward this stored sourceAddress 
as parameter in the DslInternal_ResponseOnOneEvent() function, where it is used to 
trigger a serviceToRespondTo⌋()  
Note: The Dcm stores the sourceAddress of the protocol where the ROE request is 
received, independent if the serviceToResponseTo is send to a same or a different 
TxPduId. The sourceAddress links always the correct TxPduId, because there is only 
one TxPduId for ServiceToRespondTo linked to one protocol (see 
ConfigurationParameter DcmDslROEConnectionRef). If RoeEvents are active over 
power cycles the sourceAddress need to be stored over power cycles. 
 
7.2.4.8.7 Send a ServiceToRespondTo 
The Dcm supports the transmission from ServiceToResponseTo on the same 
TxPduId like the ROE response is send (TYPE 1) or on a different TxPduId (TYPE 
2).  
 
[SWS_Dcm_00131] ⌈ The configured protocol buffer shall be used for transmission 
of the ROE messages (as the reception shall use a separate protocol, a separate 
buffer needs to be used for reception).⌋()  
[SWS_Dcm_00926] ⌈If a ROE request is received on a protocol 
DcmDslMainConnection, the Dcm shall send the ServiceToRespondTo on the 
protocol which is referred as  DcmDslROEConnectionRef. ⌋() 
Note: if the EventWindowTime ist active over more than this power cycle, the Dcm 
has to store the protocol where the event was started.[SWS_Dcm_00927] ⌈If the 
referred Protocol for ResponseOnEvent (DcmDslROEConnectionRef) is configured 
for TYPE1 the Dcm shall send the ServiceToRespondTo to the same TxPduID as 
the ROE response is send to. ⌋() 
[SWS_Dcm_00928] ⌈If the referred Protocol for ResponseOnEvent 
(DcmDslROEConnectionRef) is configured for TYPE2 the Dcm shall send the 
ServiceToRespondTo to the configured TxPduID (see configuration parameter 
DcmDslRoeTxPduRef). ⌋()

<!-- page 71 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
71 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00132] ⌈ The content of the pMsgContext pointer (ROE message) 
shall be copied into the buffer.⌋()  
 [SWS_Dcm_00133] ⌈ ROE communication shall only be performed in Full 
Communication Mode. The Dcm shall check the communication mode of the 
DcmDslProtocolComMChannelRef in the DcmDslMainConnection.⌋()  
[SWS_Dcm_00134] ⌈ ROE events shall be disabled in any other Communication 
Mode except for the Full Communication Mode.⌋()  
[SWS_Dcm_00135] ⌈ ROE events occurring in a communication mode different 
from Full Communication Mode shall be discarded and not queued for later 
transmission. ⌋()  
[SWS_Dcm_00136] ⌈ ROE events requested by the Application shall not activate 
the Full Communication Mode.⌋()  
[constr_6025] Reference to DcmDslResponseOnEvent connection ⌈Only one 
DcmDslROEConnectionRef shall reference DcmDslResponseOnEvent 
connection.⌋()  
 
7.2.4.8.7.1 Roe transmission cycle 
[SWS_Dcm_00601] ⌈ The DCM module shall respect a minimum time between two 
(2) consecutive Roe transmissions (see configuration parameter 
DcmDspRoeInterMessageTime)⌋()  
7.2.4.8.8 ResponseOnEvent in multiple client environments 
[SWS_Dcm_00929] ⌈If at least one RoeEvent is in ‘ROE started’ state the Dcm 
shall always process ROE request with the sub-function clearResponseOnEvent  
independent of the DcmDslProtocol where the request is received.⌋()  
[SWS_Dcm_00930] ⌈If at least one RoeEvent is in ‘ROE started’ state the Dcm 
shall always process ROE request with the sub-function stopResponseOnEvent  
independent of the DcmDslProtocol where the request is received.⌋()  
[SWS_Dcm_00940] ⌈If at least one RoeEvent is in ‘ROE started’ state the Dcm 
shall reject all ROE request received on a different DcmDslProtocol than the protocol 
where the RoeEvents were started with an NRC 0x22 (ConditionsNotCorrect), except 
for SWS_Dcm_00929 and SWS_Dcm_00930.⌋()

<!-- page 72 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
72 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01045] ⌈Only TYPE2 messages will support parallel execution of 
Diagnosis response.⌋()  
7.2.4.9 Support of segmented response (paged-buffer) 
[SWS_Dcm_00028] ⌈ If enabled (DcmPagedBufferEnabled=TRUE), the DCM 
module shall provide a mechanism to send responses larger than the configured and 
allocated diagnostic buffer.⌋(SWS_BSW_04017)  
[SWS_Dcm_01058]⌈ If DcmPagedBufferEnabled == TRUE  and the generated 
Response for a Request is longer than DcmDslProtocolMaximumResponseSize, the 
Dcm shall respond with NRC 0x14 (DCM_E_RESPONSETOOLONG). ⌋()  
[SWS_Dcm_01059]⌈ If DcmPagedBufferEnabled == FALSE and the generated 
Response for a Request is longer than Dcm_MsgContextType structure element 
resMaxDataLen, the Dcm shall respond with NRC 0x14 
(DCM_E_RESPONSETOOLONG) .⌋()  
With paged-buffer handling the ECU is not forced to provide a buffer, which is as 
large as the maximum length of response. 
Please note:  
 paged-buffer handling is for transmit only – no support for reception. 
 paged-buffer handling is not available for the Application (DCM-internal 
use only). 
 
[SWS_Dcm_01186]⌈ The Dcm shall provide the correct amount of Data requested 
by the TP or return BUFREQ_E_BUSY in case the requested amount of data is not 
available.⌋(SRS_Diag_04147) 
Note: In case the requested amount of data is not available, the Dcm should fill up 
the paged buffer immediately. 
 
7.2.4.10 
Support of ResponsePending response triggered by the 
Application 
In some cases, e.g. in case of routine execution, the Application needs to request an 
immediate NRC 0x78 (Response pending), which shall be sent immediately and not 
just before reaching the response time (P2ServerMax respectively P2*ServerMax). 
 
When the DCM module calls an operation and gets an error status 
DCM_E_FORCE_RCRRP, the DSL submodule will trigger the transmission of a 
negative response with NRC 0x78 (Response pending). 
This response needs to be sent from a separate buffer, in order to avoid overwriting 
the ongoing processing of the request. 
7.2.4.11 
Manage security level 
[SWS_Dcm_00020] ⌈ The DSL submodule shall save the level of the current active 
security level.⌋(SWS_BSW_04005)

<!-- page 73 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
73 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
For accessing this level, the DSL submodule provides interfaces to: 
- 
get the current active security level: Dcm_GetSecurityLevel() 
- 
set a new security level: DslInternal_SetSecurityLevel() 
[SWS_Dcm_00033] ⌈ During DCM initialization the security level is set to the value 
0x00 (DCM_SEC_LEV_LOCKED).⌋(SWS_BSW_00101)  
By SWS_Dcm_00033, the ECU is locked. 
[SWS_Dcm_00139] ⌈ The DSL shall reset the security level to the value 0x00 (i.e. 
the security is enabled) under one of the following conditions: 
- if a transition from any diagnostic session other than the defaultSession to another 
session other than the defaultSession (including the currently active diagnostic 
session) is performed or 
- if a transition from any diagnostic session other than the defaultSession to the 
defaultSession (DslInternal_SetSecurityLevel()) (initiated by UDS Service 
DiagnosticSessionControl (0x10) or S3Server timeout) is performed.⌋()  
Only one security level can be active at a time. 
[SWS_Dcm_01154]⌈ The Dcm shall call Xxx_GetSecurityAttemptCounter() 
after initialization to restore the attempt counter values.⌋() 
[SWS_Dcm_01155]⌈ The Dcm shall call Xxx_SetSecurityAttemptCounter() 
when the Dcm has changed the attempt counter to inform the application about the 
counter change.⌋() 
[SWS_Dcm_01156]⌈ If Xxx_GetSecurityAttemptCounter() has returned 
E_NOT_OK the attempt counter shall be assumed as 0.⌋() 
[SWS_Dcm_01157]⌈ If configured (configuration parameter 
DcmDspSecurityAttemptCounterEnabled =TRUE), the Dcm shall provide the 
operations Xxx_GetSecurityAttemptCounter() and 
Xxx_SetSecurityAttemptCounter().⌋() 
 
 
7.2.4.12 
Manage session state 
[SWS_Dcm_00022] ⌈ The DSL submodule shall save the state of the current active 
session.⌋(SWS_BSW_04006)  
For accessing this variable, the DSL submodule provides interfaces to: 
 get the current active session: Dcm_GetSesCtrlType() 
 set a new session:  DslInternal_SetSesCtrlType()

<!-- page 74 -->

| Sub- sequent start | Completion of any final response message or an error indication (Dcm TpTxConfirmation(): confirmation of complete PDU or _ indication of an error) |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
|                    | Completion of the requested action in case no response message (positive and negative) is required / allowed.                                      |
|                    | Indicates an error during the reception of a multi-frame request message. (Dcm TpRxIndication(): indication of an error)                           |
| Sub- sequent stop  | _ Start of a multi-frame request message (Dcm StartOfReception(): indicates start of PDU reception) _                                              |
|                    | Reception of single-frame request message. (Dcm StartOfReception(): indicates start of PDU reception)                                              |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
74 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00034] ⌈ During DCM initialization, the session state is set to the value 
0x01 (“DefaultSession”).⌋(SWS_BSW_101)  
[SWS_Dcm_01062]⌈ The call to Dcm_ResetToDefaultSession() allows the 
application to reset the current session to Default session and invokes the mode 
switch of the ModeDeclarationGroupPrototype DcmDiagnosticSessionControl by 
calling 
SchM_Switch_<bsnp>_DcmDiagnosticSessionControl(RTE_MODE_DcmDiagnostic 
SessionControl_DEFAULT_SESSION).⌋() 
Example: Automatic termination of an extended diagnostic session upon exceeding 
of a speed limit. 
7.2.4.13 
Keep track of active non-default sessions 
[SWS_Dcm_00140] ⌈Whenever a non-default session is active and when the 
session timeout (S3Server) is reached without receiving any diagnostic request, the 
DSL submodule shall reset to the default session state (“DefaultSession”, 0x01) and 
invoke the the mode switch of the ModeDeclarationGroupPrototype  
DcmDiagnosticSessionControl by calling 
SchM_Switch_<bsnp>_DcmDiagnosticSessionControl(RTE_MODE_DcmDiagnostic
SessionControl_DEFAULT_SESSION) .⌋() 
Note: <bsnp> is the BSW Scheduler Name Prefix 
 
According to following table, the start / stop of S3Server timeout timer is processed: 
[SWS_Dcm_00141] ⌈  
Sub- 
sequent 
start 
Completion of any final response message or an error indication  
(Dcm_TpTxConfirmation(): confirmation of complete PDU or 
indication of an error)  
Completion of the requested action in case no response message 
(positive and negative) is required / allowed. 
Indicates an error during the reception of a multi-frame request message. 
(Dcm_TpRxIndication(): indication of an error) 
Sub- 
sequent 
stop 
Start of a multi-frame request message 
(Dcm_StartOfReception(): indicates start of PDU reception) 
Reception of single-frame request message. 
(Dcm_StartOfReception(): indicates start of PDU reception) 
“Start of S3Server” means reset the timer and start counting from the beginning.⌋()  
7.2.4.14 
Allow to modify timings 
[SWS_Dcm_00027] ⌈ The DCM module shall handle the following protocol timing 
parameters in compliance with [18]: P2ServerMin, P2ServerMax, P2*ServerMin, 
P2*ServerMax, S3Server⌋(SWS_BSW_04015)

<!-- page 75 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
75 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00143] ⌈ P2min / P2*min and S3Server shall be set to defined values: 
P2min = 0ms, P2*min = 0ms, S3Server = 5s.⌋(SWS_BSW_04015)  
. 
These protocol timing parameters have influence on the session layer timing (no 
influence on Transport Layer timing). Some of these timing parameters can be 
modified while protocol is active with the following means: 
 UDS Service DiagnosticSessionControl (0x10) 
 UDS Service AccessTimingParameter (0x83) 
The DSL submodule provides the following functionalities to modify the timing 
parameters: 
 Provide the active timing parameters, 
 Set the new timing parameters. Activation of new timing values is only allowed 
after sending the response. 
7.2.4.15 
Handling of different diagnostic protocols 
It is necessary to distinguish between different diagnostic protocols (e.g. OBD, 
enhanced diagnosis ...). 
7.2.4.15.1 Different service tables 
For the different protocols a different set of allowed diagnostic services is valid (e.g. 
the UDS commands for the enhanced diagnosis, the OBD mode services for the 
OBD protocol). It is possible to create different service tables and link them to the 
diagnostic protocol. 
[SWS_Dcm_00035] ⌈ With every protocol initialization, the DSL submodule sets a 
link to the corresponding service table (see configuration parameter 
DcmDslProtocolSIDTable).⌋(SWS_BSW_101)  
The DSD submodule uses this link for further processing of diagnostic requests. 
7.2.4.15.2 Prioritization of protocol 
The configuration parameter DcmDslProtocolPriority makes it possible to give 
each protocol its own relative priority. 
Possible use case: There are ECUs, communicating with a vehicle-internal 
diagnostic tester (running on enhanced diagnosis) and a vehicle-external OBD tester. 
The OBD communication must have a higher priority than the enhanced diagnosis. 
[SWS_Dcm_00015] ⌈ A protocol with higher priority is allowed to preempt the 
already running protocol.⌋(SWS_BSW_04021)  
Differentiation of diagnostic protocols is possible, because of different DcmRxPduId 
values (configured per protocol, see configuration parameter 
DcmDslProtocolRxPduRef) referenced in the protocol configuration. 
 
7.2.4.15.3 Preemption of protocol 
[SWS_Dcm_00459] ⌈ If a running diagnostic request is preempted by a higher 
priority request (of another protocol), the DSL submodule shall call all configured 
Xxx_StopProtocol() functions (see configuration parameter 
DcmDslCallbackDCMRequestService).⌋()

<!-- page 76 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
76 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01144]⌈ Protocol preemption can´t be activated with a concurrent 
TesterPresent of a higher priority protocol (see also [SWS_Dcm_01146]).⌋() 
[SWS_Dcm_00079] ⌈ In order to cancel pending transmission in lower-layer, 
related to the lower priority request, the DCM module shall call 
PduR_DcmCancelTransmit () with the following parameters: 
PduId: the id of the Pdu to be canceled⌋()  
[SWS_Dcm_00460] ⌈ When PduR_DcmCancelTransmit() returns E_NOT_OK, 
the DCM module shall assume that the ongoing transmission cannot be cancelled 
and shall not retry to cancel the transmit request. The current protocol shall be 
stopped and the new one started.⌋()  
[SWS_Dcm_01046] ⌈ If a running diagnostic request is preempted by a higher 
priority request (of another protocol), the DCM shall cancel all external pending 
operations with Dcm_OpStatus set to DCM_CANCEL⌋()  
[SWS_Dcm_01047] ⌈ In case an operation to the Dem is pending and the new 
request also requires an interaction with the Dem, the Dcm shall accept the new 
request and call the corresponding Dem API with the parameters from the new 
request.⌋()  
[SWS_Dcm_00575] ⌈ In order to cancel pending reception in lower-layer, related to 
the lower priority request, the DCM module shall call PduR_DcmCancelReceive 
() with the following parameters: 
PduId: the id of the Pdu to be canceled⌋()  
[SWS_Dcm_00576] ⌈ When PduR_DcmCancelReceive () returns E_NOT_OK, 
the DCM module shall assume that the ongoing reception cannot be cancelled and 
shall not retry to cancel the receiverequest. The current protocol shall be stopped 
and the new one started.⌋()  
[SWS_Dcm_00625] ⌈ A Low-priority or same-priority request can preempt a higher 
priority protocol if this higher priority protocol is  in default session and no active 
request is in execution phase. In this case the DSL submodule shall call all 
configured Xxx_StopProtocol() functions (see configuration parameter 
DcmDslCallbackDCMRequestService).⌋()  
[SWS_Dcm_00728] ⌈The handling of protocols with equal priority shall be 
possible.⌋()

<!-- page 77 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
77 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00727] ⌈If a diagnostic request is already running and a second 
request (ClientB) can not be processed (e.g.due to priority assessment), the 
response behaviour depends on the configuration option parameter 
DcmDslDiagRespOnSecondDeclinedRequest (see SWS_Dcm_00914_Conf). If 
this configuration parameter is TRUE, a negative response with NRC 0x21 
(BusyRepeatRequest) shall be issued for the second request (see 
[SWS_Dcm_00788 and [SWS_Dcm_00789). If the configuration parameter is 
FALSE, no response shall be issued (see [SWS_Dcm_00790).⌋() 
[SWS_Dcm_00729] ⌈In case of multiple clients with different PduIDs which are 
requesting the same protocol, as all the connections of the same protocol are having 
the same priority, a second request (with the different RxPduId) will not be 
processed. If the configuration parameter 
DcmDslDiagRespOnSecondDeclinedRequest is TRUE, a negative response with 
NRC 0x21 (BusyRepeatRequest) shall be issued for the second request. If the 
configuration parameter is FALSE, no response shall be issued.⌋() 
[SWS_Dcm_01050] ⌈ In case of diagnostic parallel requests, with same / lower 
priority than the active request then the ComM APIs (ComM_DCM_ActiveDiagnostic, 
ComM_DCM_InactiveDiagnostic) shall not be called.⌋() 
 
7.2.4.15.4 Detection of protocol start 
[SWS_Dcm_00036] ⌈ With first request of a diagnostic protocol, the DSL 
submodule shall call all configured Xxx_StartProtocol() functions (see 
configuration parameter 
DcmDslCallbackDCMRequestService).⌋(SWS_BSW_00101)  
Inside this function, the Application can examine the environment conditions and 
enable/disable further processing of the protocol. 
[SWS_Dcm_00144] ⌈ After all Xxx_StartProtocol() functions have returned 
E_OK (meaning all components have allowed the start of the protocol), the default 
timing parameters are loaded from the default session configuration (see 
configuration parameter DcmDspSessionRow). ⌋(SWS_BSW_04015)  
[SWS_Dcm_00145] ⌈ After all Xxx_StartProtocol() functions have returned 
E_OK (meaning all components have allowed the start of the protocol), the service 
table is set (see configuration parameter DcmDslProtocolSIDTable).⌋()  
[SWS_Dcm_00146] ⌈ After all Xxx_StartProtocol() functions have returned 
E_OK (meaning all components have allowed the start of the protocol), the security 
state is reset.⌋()

<!-- page 78 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
78 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00147] ⌈After all Xxx_StartProtocol() functions have returned 
E_OK (meaning all components have allowed the start of the protocol), the session 
state is reset to default session. Furthermore the DCM module  shall invoke the the 
mode switch of the ModeDeclarationGroupPrototype DcmDiagnosticSessionControl 
by calling 
SchM_Switch_<bsnp>_DcmDiagnosticSessionControl(RTE_MODE_DcmDiagnostic
SessionControl_DEFAULT_SESSION) .⌋()  
Note: <bsnp> is the BSW Scheduler Name Prefix 
 
[SWS_Dcm_00674] ⌈ If Xxx_StartProtocol() doesn't return E_OK, the Dcm 
shall return NRC 0x22.⌋()  
 
7.2.4.15.5 Protocol stop 
 
A protocol stop can appear only in case of protocol preemption (see chapter 
7.2.4.15.3 Preemption of protocol) 
[SWS_Dcm_00624] ⌈ With the reception of Dcm_TpTxConfirmation() 
connected to the response given by the DSL submodule, the DCM shall not stop the 
current protocol (no call to xxx_StopProtocol).⌋()  
Note: A protocol (e.g. OBD) will be active till reset or other protocol preempts. 
[SWS_Dcm_01190]⌈ If Xxx_StopProtocol() doesn't return E_OK, the Dcm 
shall return NRC 0x22.⌋() 
 
7.2.4.16 
Manage resources 
Due to limited resources, the following points should be considered as hints for the 
design: 
 It is allowed to use and allocate only one diagnostic buffer in the DCM module. 
This buffer is then used for processing the diagnostic requests and responses.  
 Output of NRC 0x78 (Response pending) responses is done with a separate 
buffer. 
 paged-buffer handling (see SWS_Dcm_00028).

<!-- page 79 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
79 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
7.2.4.17 
Communication Mode Handling 
 
Communication Mode Handling is an interface between Dcm and ComM. The ComM 
informs the Dcm about the current communication state of a channel. The Dcm is 
calling the ComM about active Diagnostic which shall prevent an Ecu 
shutdown/sleep. 
 
The status ActiveDiagnostic shows if diagnostic requests shall keep the ECU awake 
(ActiveDiagnostic ==‘DCM_COMM_ACTIVE’) or if diagnostic requests shall not 
prevent an Ecu shutdown/sleep (ActiveDiagnostic ==‘DCM_COMM_NOT_ACTIVE’). 
Application can change the status ActiveDiagnostic regarding to system conditions. 
[constr_6027]⌈ The application will inform the Dcm by calling 
Xxx_SetActiveDiagnostic() about the ActiveDiagnostic status.⌋() 
 [SWS_Dcm_01069]⌈ After Dcm_Init(), the Dcm shall set ActiveDiagnostic to 
‘DCM_COMM_ACTIVE’.⌋() 
[SWS_Dcm_01070]⌈ If Xxx_SetActiveDiagnostic() is called with ‘false’ the 
Dcm set ActiveDiagnostic to ’DCM_COMM_NOT_ACTIVE’.⌋()  
[SWS_Dcm_01071]⌈ If Xxx_SetActiveDiagnostic() is called with ‘true’ the 
Dcm set ActiveDiagnostic to ‘DCM_COMM_ACTIVE’.⌋() 
 
7.2.4.17.1 No Communication 
 
The ComM module will indicate the No Communication Mode to the DCM module by 
calling Dcm_ComM_NoComModeEntered(). In response, the DCM will immediately 
disable all transmissions (see the definition of Dcm_ComM_NoComModeEntered() 
for details). 
 
7.2.4.17.2 Silent Communication 
 
The ComM module will indicate the Silent Communication Mode to the DCM module 
by calling Dcm_ComM_SilentComModeEntered(). In response, the DCM will 
immediately disable all transmissions (see the definition of 
Dcm_ComM_SilentComModeEntered() for details). 
 
7.2.4.17.3 Full Communication 
 
The ComM module will indicate the Full Communication Mode to the DCM module 
by calling Dcm_ComM_FullComModeEntered(). In response, the DCM will enable 
all transmissions (see the definition of Dcm_ComM_FullComModeEntered() for 
details).

<!-- page 80 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
80 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.2.4.17.4 Default Session 
[SWS_Dcm_00163] ⌈ If ActiveDiagnostic is ‘DCM_COMM_ACTIVE’ and the Dcm is 
in default session of a diagnostic protocol the DCM shall call 
ComM_DCM_ActiveDiagnostic(NetworkId),with the networkId associated to 
the received Pdu (see DcmDslProtocolComMChannelRef), with every request, to 
inform the ComM module about the need to stay in Full Communication Mode.⌋()  
[SWS_Dcm_00164] ⌈ With the reception of Dcm_TpTxConfirmation() 
connected to the response given by the DSL submodule, the DCM shall call 
ComM_DCM_InactiveDiagnostic(NetworkId),with the networkId associated to 
the transmitted Pdu (see DcmDslProtocolComMChannelRef), to inform the ComM 
module that Full Communication is not longer needed.⌋()  
[SWS_Dcm_01142]⌈ The Dcm shall wait the Full Communication mode indication 
from the ComM (call to Dcm_ComM_FullComModeEntered()) before initiating the 
transmission of the diagnostic answer. The time to wait should be no longer than the 
P2ServerMax calculated from the moment the request was received.⌋() 
[SWS_Dcm_01143]⌈ In case the Dcm needs to confirm a response pending 
transmission (DCM_E_FORCE_RCRRP), the Dcm shall trigger the DET error 
DCM_E_FORCE_RCRRP_IN_SILENT_COMM.⌋() 
Note : On the reception side a silent communication mode can lead to the lost of the 
request in case of segmented transmission. 
[SWS_Dcm_00165] ⌈ The DCM shall not call 
ComM_DCM_InactiveDiagnostic(NetworkId) for NRC 0x78 (Response 
pending). The DCM shall only call  
ComM_DCM_InactiveDiagnostic(NetworkId) with the very last response 
(positive or negative) connected to the request.⌋()  
[SWS_Dcm_00166] ⌈ If a “suppressPosRspMsgIndicationBit” is indicated and the 
positive response will be suppressed, the DCM shall call 
ComM_DCM_InactiveDiagnostic(NetworkId).⌋()  
[SWS_Dcm_00697] ⌈ If a negative response is suppressed in case of functional 
addressing (see SWS_Dcm_00001), the DCM shall call 
ComM_DCM_InactiveDiagnostic(NetworkId).⌋()  
7.2.4.17.5 Session Transitions

<!-- page 81 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
81 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00167] ⌈ If ActiveDiagnostic is ‘DCM_COMM_ACTIVE’ and the actual 
diagnostic session is changed into a session different than the default session 
(initiated by UDS Service DiagnosticSessionControl), the Dcm shall call 
ComM_DCM_ActiveDiagnostic(NetworkId),with the NetworkId associated to 
the received Pdu, to inform the ComM module about the need to stay in Full 
Communication Mode.⌋()  
 
Note: The calls of ComM_DCM_InactiveDiagnostic(NetworkId) are 
independent of ActiveDiagnostic. 
[SWS_Dcm_00168] ⌈ If the actual diagnostic session is changed from a session 
different than the default into the default session (initiated by UDS Service 
DiagnosticSessionControl or S3Server timeout or protocol preemption), then the 
DCM shall call ComM_DCM_InactiveDiagnostic(NetworkId),with the 
networkId associated to the received Pdu, to inform the ComM module that Full 
Communication is not longer needed.⌋()  
7.2.4.17.6 Non Default Session: 
[SWS_Dcm_00169] ⌈ As long as the server is in a session other than the default 
session, the DCM shall not call ComM_DCM_ActiveDiagnostic(NetworkId),with 
the networkId associated to the received Pdu, when receiving a request from a client 
provided by the PduR module.⌋()  
[SWS_Dcm_00170] ⌈ As long as the server is in a session other than the default 
session, the DCM shall not call 
ComM_DCM_InactiveDiagnostic(NetworkId),with the networkId associated to 
the received Pdu, with the reception of Dcm_TpTxConfirmation() connected to 
the response given by the DSL submodule.⌋()  
 
 
7.3 DSD (Diagnostic Service Dispatcher) 
7.3.1 Introduction 
The DSD submodule is responsible to check the validity of an incoming diagnostic 
request (Verification of Diagnostic Session/Security Access levels/Application 
permission) and keeps track of the progress of a service request execution. 
[SWS_Dcm_00178] ⌈ The DSD submodule shall only process valid requests and 
shall reject invalid ones.⌋()

<!-- page 82 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
82 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.3.2 Use cases 
The following use cases are relevant and are described in detail in the following: 
 Receive a request message and transmit a positive response message 
 Receive a request message and suppress a positive response 
 Receive a request message and suppress a negative response 
 Receive a request message and transmit a negative response message 
 Send a positive response message without corresponding request 
 Segmented Responses 
7.3.2.1 Receive a request message and transmit a positive response message 
This is the standard use case of normal communication („ping-pong”). The server 
receives a diagnostic request message. The DSD submodule ensures the validity of 
the request message. In this use case, the request is valid and the response will be 
positive. The request will be forwarded to the appropriate data processor in the DSP 
submodule. 
When the data processor has finished all actions of data processing, it triggers the 
transmission of the response message by the DSD submodule. 
If the data processor processes the service immediately as part of the request 
indication function, the data processor can trigger the transmission inside this 
indication function (“synchronous”). 
If the processing takes a longer time (e. g. waiting on EEPROM driver), the data 
processor defers some processing (“asynchronous”). The response pending 
mechanism is covered by the DSL submodule. The data processor triggers the 
transmission explicitly, but from within the data processor’s context. 
As soon as a request message is received, the corresponding DcmPduId is blocked 
by the DSL submodule (see SWS_Dcm_00241). During the processing of this 
request, no other request of the same protocol type (e.g. an enhanced session can 
be ended by a OBD session) can be received, until the corresponding response 
message is sent and the DcmPduId is released again. 
7.3.2.2 Receive a request message and suppress a positive response 
This is a sub-use-case of the previous one. 
Within the UDS protocol it is possible to suppress the positive response by setting a 
special bit in the request message (see SWS_Dcm_00200). This special 
suppression handling is completely performed within the DSD submodule. 
7.3.2.3 Receive a request message and suppress a negative response 
In case of functional addressing the DSD submodule shall suppress the negative 
response for NRC 0x11, 0x12, 0x31, 0x7E and 0x7F(see SWS_Dcm_00001) 
7.3.2.4 Receive a request message and transmit a negative response message 
There are a many different reasons why a request message is rejected and a 
negative response is to be sent. 
If a diagnostic request is not valid or if a request may not be executed in the current 
session, the DSD submodule will reject the processing and a negative response will 
be returned. 
But there are even many reasons to reject the execution of a well-formed request 
message, e.g. if the ECU or system state does not allow the execution. In this case, 
the DSP submodule will trigger a negative response including an NRC supplying 
additional information why this request was rejected. 
In case of a request composed of several parameters (e.g. a UDS Service 
ReadDataByIdentifier (0x22) request with more than one identifier to read), each 
parameter is treated separately. And each of these parameters can return an error.

<!-- page 83 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
83 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
This kind of request returns a positive response if at least one of the parameters was 
processed successfully.  
 
[SWS_Dcm_00827] ⌈ The DSD sub-module shall check the received diagnostic 
request in the order given by ISO14229-1. If one of the computations failed the DCM 
shall stop the execution of the NRC check sequence then stop or do not start the 
execution of the received diagnostic request and finally transmit the NRC for which 
the computation failed. ⌋() 
7.3.2.5 Send a positive response message without corresponding request 
There are two services within the UDS protocol, where multiple responses are sent 
for only one request. In general, one service is used to enable (and disable) an 
event- or time-triggered transmission of another service, which again is sent by the 
ECU without a corresponding request (see ISO14229-1 [15]). 
These services are: 
- 
UDS Service ReadDataByPeriodicIdentifier (0x2A). This service allows the 
client to request the periodic transmission of data record values from the 
server identified by one or more periodicDataIdentifiers. 
 
Type 1 = USDT messages on the DcmTxPduId already used for normal 
diagnostic responses (single frames only);  
Type 2 = UUDT message on a separate DcmTxPduId.  
For Type 1, the outgoing messages must be synchronized with “normal 
outgoing messages”, which have a higher priority.  
- 
ResponseOnEvent (0x86). This service requests a server to start or stop 
transmission of responses on a specified event. 
 
Way 1 = USDT messages on the DcmTxPduId already used for normal 
diagnostic responses,  
Way 2 = USDT messages on separate DcmTxPduId. 
For Way 1, the outgoing messages must be synchronized with “normal 
outgoing messages”, which have a higher priority. 
This handling is especially controlled by the DSL submodule. However, the DSD 
submodule also provides the possibility to generate a response without a 
corresponding request. 
7.3.2.6 Segmented Responses (paged-buffer) 
Within the diagnostic protocol, some services allow to exchange a significant amount 
of data, e.g. UDS Service ReadDTCInformation (0x19) and UDS Service 
TransferData (0x36). 
In the conventional approach, the ECU internal buffer must be large enough to keep 
the longest data message which is to be exchanged (worst-case) and the complete 
buffer is filled before the transmission is started. 
RAM memory in an ECU often is a critical resource, especially in smaller micros. In a 
more memory-saving approach, the buffer is filled only partly, transmitted partly and 
then refilled partly – and so on. This paging mechanism requires only a significantly 
reduced amount of memory, but demands a well-defined reaction time for buffer 
refilling. 
The user can decide whether to use the “linear buffer“ or paged-buffer for 
diagnostics.

<!-- page 84 -->

|                                | Direction |     |                                                             | Explanation |     |
| ------------------------------ | --------- | --- | ----------------------------------------------------------- | ----------- | --- |
| Bidirectional                  |           |     | Exchange of the Diagnostic Messages (receive/transmit).     |             |     |
| DSD submodule to DSL submodule |           |     | Obtain latest diagnostic session and latest security level. |             |     |
| DSL submodule to DSD submodule |           |     | Confirmation of transmission of Diagnostic Message.         |             |     |

|                                | Direction |     |                                                                                       | Explanation |     |
| ------------------------------ | --------- | --- | ------------------------------------------------------------------------------------- | ----------- | --- |
| DSD submodule to DSP submodule |           |     | -Delegate processing of request. -Confirmation of transmission of Diagnostic Message. |             |     |
| DSP submodule to DSD submodule |           |     | -Signal that processing is finished.                                                  |             |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
84 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.3.3 Interaction of the DSD with other modules 
The DSD submodule is called by the DSL submodule when receiving a diagnostic 
message and performs the following operations: 
 delegates processing of request to the DSP submodule or external modules 
outside the Dcm 
 keeps track of request processing (Return the status on 
<Module>_<DiagnosticService>() and 
<Module>_<DiagnosticService>_<SubService>() APIs call or 
"Service Interpreter calls") 
 transmits the response of the Application to the DSL submodule (Transmit 
functionality) 
 
7.3.3.1 Interaction of the DSD with the DSL main functionality 
 
Direction 
Explanation 
Bidirectional 
Exchange of the Diagnostic Messages (receive/transmit). 
DSD submodule  
to DSL 
submodule 
Obtain latest diagnostic session and latest security level. 
DSL submodule 
to DSD 
submodule 
Confirmation of transmission of Diagnostic Message. 
Table 4 Interaction between the DSD submodule and the DSL submodule 
7.3.3.2 Interaction of the DSD with the DSP 
 
Direction 
Explanation 
DSD submodule 
to DSP 
submodule 
-Delegate processing of request. 
-Confirmation of transmission of Diagnostic Message. 
DSP submodule 
to DSD 
submodule 
-Signal that processing is finished. 
Table 5 Interaction between the DSD submodule and the DSP submodule 
7.3.4 Functional Description of the DSD 
7.3.4.1 Support checking the diagnostic service identifier and adapting the 
diagnostic message 
The DSD submodule shall be triggered by the DSL submodule if a new diagnostic 
message is recognized. The DSD submodule will start processing by analyzing the 
diagnostic service identifier contained in the received diagnostic message.

<!-- page 85 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
85 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00084] ⌈ If configured (configuration parameter 
DcmRespondAllRequest=FALSE), if the DCM module receives a diagnostic 
request that contains a service ID that is in the range from 0x40 to 0x7F or in the 
range from 0xC0 to 0xFF, the DCM shall not respond to such a request.⌋()  
This range corresponds to the diagnostic response identifier. 
[SWS_Dcm_00192] ⌈ The DSD submodule shall analyze the (incoming) diagnostic 
message for the diagnostic service identifier (based on first byte of the diagnostic 
message) and shall check the supported services with the newly received diagnostic 
service identifier.⌋()  
[SWS_Dcm_00193] ⌈ During this check, the DSD submodule shall search the 
newly received diagnostic service identifier in the “Service Identifier Table”.⌋()  
For performance reasons it might be necessary that the support check is done with a 
“lookup table” functionality. In this “Service Identifier Table” all supported Service IDs 
of the ECU are predefined. 
[SWS_Dcm_00195] ⌈ The DSL submodule shall provide the current “Service 
Identifier Table”⌋()  
Rationale for SWS_Dcm_00195: The “Service Identifier Table” and the information 
about the supported services will be generated out of the configuration. More than 
one Service Identifier Table can be configured for selection. At one time only one 
Service Identifier Table can be active. 
[SWS_Dcm_00196] ⌈For the check, the DSD submodule shall scan the active 
“Service Identifier Table” for a newly received diagnostic service identifier. If this 
service identifier is supported and if the configuration parameter DcmDsdSidTabFnc 
(see ECUC_Dcm_00777) is not empty, the DSD submodule shall call the configured 
service interface (<Module>_<DiagnosticService>). If the configuration parameter is 
empty, the DCM shall call the internally implemented service interface.⌋()  
The diagnostic service identifier is not supported when it is not included in the 
“Service Identifier Table”. 
[SWS_Dcm_00197] ⌈ If the newly received diagnostic service identifier is not 
supported, the DSD submodule shall transmit a negative response with NRC 0x11 
(Service not supported) to the DSL submodule.⌋()  
[SWS_Dcm_00198] ⌈ The DSD submodule shall store the newly received 
diagnostic service identifier for later use.⌋()  
For example: 
WriteDataByIdentifier (for writing VIN number): 
1. A new diagnostic message is received by the DSL submodule. (Diagnostic 
Message WriteDataByIdentifier =

<!-- page 86 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
86 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
0x2E,0xF1,0x90,0x57,0x30,0x4C,0x30,0x30,0x30,0x30,0x34,0x33,0x4D,0x42,0x35,0
x34,0x31,0x33,0x32,0x36) 
2. The DSL submodule indicates a new diagnostic message with the “Data 
Indication” functionality to the DSD submodule. In the diagnostic message buffer the 
diagnostic message is stored (buffer = 0x2E,0xF1,0x90,..). 
3. The DSD submodule executes a check of the supported services with the 
determined service identifier (first byte of buffer 0x2E) on the incoming diagnostic 
message. 
4. The incoming diagnostic message is stored in the DCM variable 
Dcm_MsgContextType. 
 
[constr_6047] ⌈ Id of the Service identifier configured in DcmDsdSidTabServiceId 
shall be unique within one DcmDsdServiceTable.⌋()  
 
 
 
 
 
7.3.4.2 Handling of „suppressPosRspMsgIndicationBit“ 
The “suppressPosRspMsgIndicationBit” is part of the subfunction parameter 
structure (Bit 7 based on second byte of the diagnostic message, see ISO14229-1 
[15] Section 6.5: Server response implementation rules). 
[SWS_Dcm_00200] ⌈ If the “suppressPosRspMsgIndicationBit” is TRUE, the DSD 
submodule shall NOT send a positive response message.⌋(SWS_BSW_04020)  
[SWS_Dcm_00201] ⌈ The DSD submodule shall remove the 
“suppressPosRspMsgIndicationBit” (by masking the Bit) from the diagnostic 
message.⌋()  
[SWS_Dcm_00202] ⌈ The DCM module shall transport the information on a 
suppression of a positive response being active (between the layers) via the 
parameter Dcm_MsgContextType.⌋()  
[SWS_Dcm_00203] ⌈ In case of responsePending the DCM module shall clear the 
“suppressPosRspMsgIndicationBit.”⌋()  
Rationale for SWS_Dcm_00203: In the described case the final response 
(negative/positive) is required. 
[SWS_Dcm_00204] ⌈ The DCM module shall only perform the 
“suppressPosRspMsgIndicationBit” handling when the configuration parameter 
DcmDsdSidTabSubfuncAvail is set for the newly received service identifier⌋()  
Note: The “suppressPosRspMsgIndicationBit” handling needs to be considered 
independent of the processing order in the request (like for RoutineControl service).

<!-- page 87 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
87 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
Rationale for SWS_Dcm_00204: The “suppressPosRspMsgIndicationBit” is only 
available if a service has a subfunction. 
7.3.4.3 Verification functionality 
The DSD submodule will only accept a service, if the following six verifications are 
passed: 
1. Verification of Manufacturer permission (Call of the manufacturer interface 
indication operation) 
2. Verification of the SID 
3. Verification of the Diagnostic Session 
4. Verification of the Service Security Access levels 
5. Verification of the Supplier permission (Call of the Supplier interface 
indication operation) 
6. Verification of the Mode rules for service IDs 
 
[SWS_Dcm_01000] ⌈In case a NRC is generated by DSD, the API 
DspInternal_DcmConfirmation is not called, but only XXX_Confirmation.⌋()  
7.3.4.3.1 Verification of the Diagnostic Session 
The UDS Service DiagnosticSessionControl (0x10) is used to enable different 
diagnostic sessions in the ECU (e.g. Default session, Extended session). A 
diagnostic session enables a specific set of diagnostic services and/or functionality in 
the ECU. It furthermore enables a protocol-depending data set of timing parameters 
applicable to the started session.  
On receiving a service request, the DSD module will obtain the current Diagnostic 
Session with Dcm_GetSesCtrlType() and will verify whether the execution of the 
requested service (NOT the UDS Service DiagnosticSessionControl (0x10)) and sub-
service is allowed in the current diagnostic session or not. 
Note that the handling of the UDS Service DiagnosticSessionControl (0x10) itself is 
not part of the DSD submodule. 
[SWS_Dcm_00211] ⌈ If the newly received diagnostic service is not allowed in the 
current Diagnostic Session (according to the configuration parameter 
DcmDsdSidTabSessionLevelRef), the DSD submodule shall transmit a negative 
response with NRC 0x7F (serviceNotSupportedInActiveSession) to the DSL 
submodule.⌋()  
[SWS_Dcm_00616] ⌈ If the newly received diagnostic service is allowed in the 
current Diagnostic Session ( see SWS_Dcm_00211), but the requested subservice is 
not allowed in the current Diagnostic Session (according to the configuration 
parameter DcmDsdSubServiceSessionLevelRef), the DSD submodule shall 
transmit a negative response with NRC 0x7E 
(subFunctionNotSupportedInActiveSession) to the DSL submodule.⌋()  
 
7.3.4.3.2 Verification of the Service Security Access levels 
The purpose of the Security Access level handling is to provide a possibility to 
access data and/or diagnostic services, which have restricted access for security,

<!-- page 88 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
88 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
emissions, or safety reasons. The DSD submodule shall perform this handling with 
the UDS Service SecurityAccess (0x27). The DSD submodule will perform a 
verification whether the execution of the requested service (NOT the UDS Service 
SecurityAccess (0x27)) is allowed in the current Security level by asking for the 
current security level, using the DSL function Dcm_GetSecurityLevel(). 
The management of the security level is not part of the DSD submodule. 
Note: For some use cases (e.g. UDS Service ReadDataByIdentifier (0x22), where 
some DataIdentifier can be secure) it will be necessary for the Application to call also 
the function Dcm_GetSecurityLevel(). 
[SWS_Dcm_00217] ⌈ If the newly received diagnostic service is not allowed in the 
current Security level (according to the configuration parameter 
DcmDsdSidTabSecurityLevelRef), the DSD submodule shall transmit a negative 
response with NRC 0x33 (Security access denied) to the DSL submodule.⌋()  
[SWS_Dcm_00617] ⌈ If the newly received diagnostic service is allowed in the 
current Security level ( see SWS_Dcm_00217), but the requested subservice is not 
allowed in the current Security level (according to the configuration parameter 
DcmDsdSubServiceSecurityLevelRef), the DSD submodule shall transmit a 
negative response with NRC 0x33 (Security access denied) to the DSL 
submodule.⌋()  
7.3.4.3.3 Verification of the Service mode dependencies 
[SWS_Dcm_00773] ⌈If the newly received diagnostic service is not allowed in the 
current mode condition (according to the configuration parameter 
DcmDsdSidTabModeRuleRef), the DSD submodule shall transmit the calculated 
negative response of the referenced DcmModeRule to the DSL submodule.⌋() 
 
[SWS_Dcm_00774] ⌈If the newly received diagnostic service is allowed in the 
current mode condition ([SWS_Dcm_00773), but the requested subservice is not 
allowed in the current mode condition (according to the configuration parameter 
DcmDsdSubServiceModeRuleRef), the DSD submodule shall transmit the 
calculated negative response of the referenced DcmModeRule to the DSL 
submodule.⌋() 
7.3.4.4 Check format and subfunction support 
The DSD submodule checks whether a specific subfunction is supported before 
executing the requested command. 
[SWS_Dcm_00273] ⌈ The DSD submodule shall trigger a negative response with 
NRC 0x12 (SubFunction not supported), when the analysis of the request message 
results in subfunction not supported. This analysis shall not be done for UDS Service 
RoutineControl (0x31)⌋()

<!-- page 89 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
89 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
The DSD submodule will check for the minimum message length before executing 
the requested command. 
[SWS_Dcm_00696] ⌈ The DSD submodule shall trigger a negative response with 
NRC 0x13 (Incorrect message length or invalid format), if the length of the request is 
inferior to the minimul length of the request.⌋()  
7.3.4.4.1 Verification of the Manufacturer Application environment/permission 
The purpose of this functionality is that, just after receiving the diagnostic request, 
the Manufacturer Application is requested to check permission/environment. 
E.g. in after-run ECU state, it might be not allowed to process OBD requests. 
[SWS_Dcm_00218] ⌈ If configured (configuration parameter 
DcmDsdRequestManufacturerNotificationEnabled=TRUE), the DSD submodule 
shall call the operation Xxx_Indication() on all configured 
ServiceRequestIndication ports (see configuration parameter 
DcmDsdServiceRequestManufacturerNotification).⌋()  
[SWS_Dcm_00462] ⌈ If at least a single Xxx_Indication() function called 
according to SWS_Dcm_00218 returns E_REQUEST_NOT_ACCEPTED, the DSD 
submodule shall give no response.⌋()  
[SWS_Dcm_01172]⌈ In case of [SWS_Dcm_00462, the DSD shall only call 
Xxx_Confirmation but not DspInternal_DcmConfirmation.⌋()  
[SWS_Dcm_00463] ⌈ If at least a single Xxx_Indication() function called 
according to SWS_Dcm_00218 has returned E_NOT_OK and no function has 
returned E_REQUEST_NOT_ACCEPTED, the DSD submodule shall trigger a 
negative response with NRC from the ErrorCode parameter.⌋()  
7.3.4.4.2 Verification of the Supplier Application environment/permission 
The purpose of this functionality is that, right before processing the diagnostic 
message, the Supplier Application is requested to check permission/environment. 
E.g. in after-run ECU state, it might be not allowed to process OBD requests. 
[SWS_Dcm_00516] ⌈ If configured (configuration parameter 
DcmDsdRequestSupplierNotificationEnabled=TRUE), the DSD submodule shall 
call the operation Xxx_Indication() on all configured ServiceRequestIndication 
ports (see configuration parameter 
DcmDsdServiceRequestSupplierNotification).⌋()  
[SWS_Dcm_00517] ⌈ If at least a single Xxx_Indication() function called 
according to SWS_Dcm_00516 returns E_REQUEST_NOT_ACCEPTED, the DSD 
submodule shall give no response.⌋()

<!-- page 90 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
90 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00518] ⌈ If at least a single Xxx_Indication() function called 
according to SWS_Dcm_00516 has returned E_NOT_OK and no function has 
returned E_REQUEST_NOT_ACCEPTED, the DSD submodule shall trigger a 
negative response with NRC from the ErrorCode parameter.⌋()  
7.3.4.5 Distribution of diagnostic message to DSP submodule 
[SWS_Dcm_00221] ⌈ The DSD submodule shall search for the executable 
functionality of the DSP submodule for newly received diagnostic service identifier 
and shall call the corresponding DSP service interpreter.⌋()  
7.3.4.6 Assemble positive or negative response 
[SWS_Dcm_00222] ⌈ When the DSP submodule has finished the execution of the 
requested Diagnostic Service the DSD submodule shall assemble the response.⌋()  
The execution of the DSP service interpreter can have the results: 
- 
positive Result or 
- 
negative Result. 
Following possible Responses can be assembled: 
- 
positive Response, 
- 
negative Response, or 
- 
no Response (in the case of suppression of responses). 
 
7.3.4.6.1 Positive Response 
 [SWS_Dcm_00223] ⌈ The DSD submodule shall add the response service 
identifier and the response data stream (returned by the Application) in the 
parameter “Dcm_MsgContextType”.⌋()  
[SWS_Dcm_00224] ⌈ The DSD submodule shall therefore transfer the 
Dcm_MsgContextType into a (response) buffer and shall add the service identifier at 
the first byte of the buffer.⌋()  
[SWS_Dcm_00225] ⌈ The DSD submodule shall execute the “Initiate transmission” 
functionality in the next execution step⌋()  
7.3.4.6.2 Negative Response 
 
The DSP submodule can trigger the transmission of a negative response with a 
specific NRC to the DSD submodule.  
For the allowed NRC of the executed Service ID please refer to the specification of 
the service in ISO14229-1 [15] (see Section 4.2.4 Response code parameter 
definition Table 12) and ISO15031-5 [16]. The DSP and the Application have to take 
care of the correct use of NRC of the executed Service ID. 
[SWS_Dcm_00228] ⌈ The DSD submodule shall handle all NRCs supported from 
the Application and defined in Dcm_NegativeResponseCodeType.⌋()

<!-- page 91 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
91 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.3.4.6.3 Suppression of response 
[SWS_Dcm_00231] ⌈ In the case that the “suppressPosRspMsgIndicationBit” is 
indicated in the functionality “Handling of suppressPosRspMsgIndicationBit” (stored 
in the Variable Dcm_MsgContextType (Element: Dcm_MsgAddInfo)), the DSD 
submodule shall activate the suppression of Positive Responses.⌋()  
[SWS_Dcm_00001] ⌈ In the case of a Negative Result of the execution and active 
Functional Addressing the DSD submodule shall activate the suppression of the 
following Negative Responses: 
NRC 0x11 (Service not supported), 
NRC 0x12 (SubFunction not supported), 
NRC 0x31 (Request out of range), 
NRC 0x7E (Subfunction not supported in active session), 
NRC 0x7F (Service not supported in active session)⌋(SWS_BSW_04020)  
7.3.4.7 Initiate transmission 
[SWS_Dcm_00232] ⌈ The DSD submodule shall forward the diagnostic (response) 
message (positive or negative response) to the DSL submodule.⌋()  
[SWS_Dcm_00237] ⌈ The DSL submodule shall forward the diagnostic (response) 
message (positive or negative response) further to the PduR module by executing a 
DSL transmit functionality.⌋()  
The DSL submodule will receive a confirmation by the PduR module upon forwarding 
the data. 
[SWS_Dcm_00235] ⌈ The DSL submodule shall forward the received confirmation 
from the PduR module to the DSD submodule.⌋()  
[SWS_Dcm_00236] ⌈ The DSD submodule shall forward the confirmation via the 
internal function DspInternal_DcmConfirmation() to the DSP submodule.⌋()  
[SWS_Dcm_00238] ⌈ In the case that no diagnostic (response) message shall be 
sent (Suppression of Responses) the DSL submodule shall not transmit any 
response.⌋()  
In this case no Data Confirmation is sent from the DSL submodule to the DSD 
submodule but the DSD submodule will still call internal function 
DspInternal_DcmConfirmation(). 
[SWS_Dcm_00240] ⌈In case the request has been fully processed by the Dcm, 
The DSD submodule shall finish the processing of one Diagnostic Message of the 
Diagnostic Service Dispatcher by calling DspInternal_DcmConfirmation().⌋()

<!-- page 92 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
92 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Rationale for SWS_Dcm_00240: The DSP submodule is waiting for the execution of 
the DspInternal_DcmConfirmation() functionality. So it has to be sent, also 
when no Data Confirmation is provided. 
Altogether this means that in any of the following cases: 
 Positive Response, 
 Negative Response, 
 Suppressed Positive Response, and 
 Suppressed Negative Response 
the DSD submodule will finish by calling DspInternal_DcmConfirmation(). 
(Refer to 8.10.3 DspInternal_DcmConfirmation) 
[SWS_Dcm_00741] ⌈The DSD submodule shall call the operation 
Xxx_Confirmation() on all ports using the ServiceRequestNotification interface (see 
configuration parameter DcmDsdServiceRequestManufacturerNotification and 
DcmDsdServiceRequestSupplierNotification) ⌋() 
 
[SWS_Dcm_00742] ⌈The call of Xxx_Confirmation() shall be done right after the 
call of DspInternal_DcmConfirmation()⌋() 
7.4 Diagnostic Service Processing – DSP 
7.4.1 General 
When receiving a function call from the DSD submodule requiring the DSP 
submodule to process a diagnostic service request, the DSP always carries out 
following basic process steps: 
 analyze the received request message, 
 check format and whether the addressed subfunction is supported, 
 acquire data or execute the required function call on the DEM, SW-Cs or other 
BSW modules 
 assemble the response 
The following sections are some general clarifications. 
7.4.1.1 Check format and subfunction support 
The DSP submodule will check for appropriate message length and structure before 
executing the requested command. 
[SWS_Dcm_00272] ⌈ The DSP submodule shall trigger a negative response with 
NRC 0x13 (Incorrect message length or invalid format), when the analysis of the 
request message results in formatting or length failure.⌋()  
Note: It is up to the implementation in which detail the format check might be 
executed and depends on the level of detail the diagnostic data description provides 
at compile time.

<!-- page 93 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
93 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.4.1.2 Assemble response 
[SWS_Dcm_00039] ⌈ The DSP submodule shall assemble the response message 
excluding response service identifier and determine the response message 
length.⌋()  
[SWS_Dcm_00038] ⌈ If the paged-buffer mechanism is used, the DSP submodule 
shall determine the overall response length before any data is passed to the DSD 
submodule or the DSL submodule respectively.⌋(SWS_BSW_04017)  
Requirement SWS_Dcm_00038 is needed because of segmented diagnostic data 
transmission on CAN using ISO15765-2 [17], which requires the provision of the 
overall length of the complete data stream in the very first CAN frame of the 
respective data transmission (please refer to Section 7.2.4.9 for details about the 
paged-buffer mechanism). 
 
7.4.1.3 Additional Negative Response Codes (NRCs) 
[SWS_Dcm_00271] ⌈Unless another particular NRC is specified,the DSP 
submodule shall trigger a negative response with NRC 0x10 (generalReject), when 
the API calls made to execute the service do not return OK.⌋()  
[SWS_Dcm_00275] ⌈ The DSP submodule shall trigger a negative response with 
NRC 0x31 (Request out of range), when the analysis of the request message results 
in other unsupported message parameters.⌋()  
7.4.1.4 Diagnostic mode declaration groups 
[SWS_Dcm_00775] ⌈The DCM shall act as a mode manager for the diagnostic 
modes: 
1) DcmDiagnosticSessionControl (service 0x10) 
2) DcmEcuReset (partly service 0x11) 
 
3) DcmModeRapidPowerShutDown   (partly service 0x11) 
4) DcmCommunicationControl_<symbolic name of ComMChannelId>. (service 0x28) 
5) DcmControlDTCSetting (service 0x85)  
6) DcmResponseOnEvent_<RoeEventID> (service 0x86) 
⌋() 
 
Note: The RTE/SchM will prefix the names with “MODE_”, wherefore the names do 
not include the MODE keyword.

<!-- page 94 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
94 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00776] ⌈The DCM SWS defines the mode of its 
ModeDeclarationGroups.⌋() 
[SWS_Dcm_00778] ⌈ For ModeDeclarationGroup DcmDiagnosticSessionControl, 
the mode declaration shall be identical to the shortname of the container 
DcmDspSessionRow: 
ModeDeclarationGroup DcmDiagnosticSessionControl { 
    {  
    DEFAULT_SESSION, 
    PROGRAMMING_SESSION, 
    EXTENDED_SESSION,  
    etc. 
    } 
initialMode = DEFAULT_SESSION 
};⌋() 
Note: According  [constr_6001] there are standardized mode declaration which are 
part of the standardized AUTOSAR interface. 
Note: Refer [ecuc_sws_2108] defining the symbolic name prefix 
 
[SWS_Dcm_00806] ⌈The DCM shall define the ModeDeclarationGroupPrototype 
DcmDiagnosticSessionControl as provided-ModeGroup based on the 
ModeDeclarationGroup DcmDiagnosticSessionControl. ⌋() 
[SWS_Dcm_00777] ⌈The DCM shall define the ModeDeclarationGroupPrototype 
DcmEcuReset as provided-ModeGroup based on the following 
ModeDeclarationGroup: 
ModeDeclarationGroup DcmEcuReset { 
{  
  NONE, 
 
  HARD 
  KEYONOFF, 
  SOFT, 
  JUMPTOBOOTLOADER, 
  JUMPTOSYSSUPPLIERBOOTLOADER , 
  EXECUTE 
} 
 
initialMode = NONE 
};⌋() 
[SWS_Dcm_00807] ⌈The DCM shall define the ModeDeclarationGroupPrototype 
DcmRapidPowerShutDown  as provided-ModeGroup based on the following 
ModeDeclarationGroup: 
ModeDeclarationGroup DcmModeRapidPowerShutDown  { 
{  
  ENABLE_RAPIDPOWERSHUTDOWN, 
  DISABLE_RAPIDPOWERSHUTDOWN

<!-- page 95 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
95 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
} 
 
initialMode = ENABLE_RAPIDPOWERSHUTDOWN 
};⌋() 
 
[SWS_Dcm_00779] ⌈For ModeDeclarationGroup Dcm_CommunicationControl 
the mode declarations shall be identical to the enumerations of the type 
Dcm_CommunicationModeType. The initial mode shall be set to 
DCM_ENABLE_RX_TX_NORM_NM.⌋() 
 
[SWS_Dcm_00780] ⌈The DCM shall define for each network which is considered in 
the CommunicationControl service a separate ModeDeclarationGroupPrototype 
with the naming convention DcmCommunicationControl_<symbolic name of 
ComMChannelId>.⌋() 
[SWS_Dcm_00781] ⌈The DCM shall define the ModeDeclarationGroupPrototype 
DcmControlDTCSetting as provided-ModeGroup based on the following 
ModeDeclarationGroup: 
ModeDeclarationGroup DcmControlDTCSetting { 
{  
  ENABLEDTCSETTING, 
  DISABLEDTCSETTING 
} 
 
initialMode = ENABLEDTCSETTING 
};⌋() 
[SWS_Dcm_00931] ⌈For the ModeDeclarationGroup 
DcmResponseOnEvent_<RoeEventID>, the mode declaration shall be identical to 
the symbolic names of the state of the state machine of the RoeEvent: 
 
ModeDeclarationGroup DcmResponseOnEvent_<RoeEventID>  { 
{  
  EVENT_STARTED, 
  EVENT_STOPPED, 
  EVENT_CLEARED 
} 
initialMode = EVENT_CLEARED  
}⌋() 
 
[SWS_Dcm_00933] ⌈ModeSwitchInterface 
SchM_Switch_<bsnp>_DcmResponseOnEvent_<RoeEventId> { 
  isService = true; 
  RoeMode currentMode; 
};⌋() 
 
Note: <bsnp> is the BSW Scheduler Name Prefix 
 
The Dcm provides a state machine for each RoeEvent (see Figure 6). The state for a 
RoeEvent is needed by SWC to activate event reporting or report the Roe status to a 
Did. Therefore the Dcm provides for each state of each RoeEvent a

<!-- page 96 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
96 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
ModeDeclarationGroup which reports the current state of the state machine as 
mode. 
 
[SWS_Dcm_00934] ⌈The ModeDeclarationGroup shall represent the current state 
of the ROE state machine for this RoeEvent.⌋() 
 
7.4.1.5 mode dependent request execution  
The execution of a request can be limited depending on mode condition. This 
enables the DCM to formalize environmental checks.  
 
Similar to a session/security check a further check (see [SWS_Dcm_00773 and 
[SWS_Dcm_00774) can be configured to the DCM. The referenced mode rule is 
arbitrating on to several mode declarations of a mode declaration groups in which 
the 
request 
can 
be 
processed. 
Otherwise 
a 
configurable 
NRC 
(see 
[SWS_Dcm_00812) is responded.  
 
 
[SWS_Dcm_00808] ⌈The DcmModeRule shall evaluate all referenced 
DcmModeConditions and/or nested DcmModeRules either by a logical AND in case 
DcmLogicalOperator is set to DCM_AND or by a logical OR in case the 
DcmLogicalOperator is set to DCM_OR. In case only a single DcmModeCondition 
or DcmModeRule is referenced the DcmLogicalOperator shall not be present and 
therefore not be used.⌋() 
 
[constr_6028] ⌈DcmModeCondition shall either have a DcmBswModeRef or a 
DcmSwcModeRef or a DcmSwcSRDataElementRef as external reference.⌋() 
 
[SWS_Dcm_00810] ⌈The DcmSwcModeRef and DcmBswModeRef of 
DcmModeConditions shall evaluate if the referenced Mode-Declaration is set in case 
of DcmConditionType is set to DCM_EQUALS or is not set in case of 
DcmConditionType is set to DCM_EQUALS_NOT.⌋() 
 
[SWS_Dcm_01119]⌈ The DcmSwcSRDataElementRef of DcmModeCondition 
shall be evaluated if the referenced data element (by 
DcmDspExternalSRDataElementClass): 
 
 is equal to the value represented by the reference 
DcmSwcSRDataElementValueRef in case of DcmConditionType is set to 
DCM_EQUALS  
 is unequal to the value represented by the reference 
DcmSwcSRDataElementValueRef in case of DcmConditionType is set to 
DCM_EQUALS_NOT  
 is greater than the value represented by the reference 
DcmSwcSRDataElementValueRef in case of DcmConditionType is set to 
DCM_GREATER_THAN 
 is greater or equal than the value represented by the reference 
DcmSwcSRDataElementValueRef in case of DcmConditionType is set to 
DCM_GREATER_OR_EQUAL

<!-- page 97 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
97 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 is less than the value represented by the reference 
DcmSwcSRDataElementValueRef in case of DcmConditionType is set to 
DCM_LESS_THAN 
 is less or equal than the value represented by the reference 
DcmSwcSRDataElementValueRef in case of DcmConditionType is set to 
DCM_LESS_OR_EQUAL⌋() 
 
[constr_6029] ⌈The values DCM_GREATER_THAN, 
DCM_GREATER_OR_EQUAL, DCM_LESS_OR_EQUAL and DCM_LESS_THAN 
shall not used with a Mode reference (DcmBswModeRef or DcmSwcModeRef) 
.⌋() 
 
Note: The current mode of the referenced ModeDeclarationGroupPrototypes 
could be read by either the API SchM_Mode (in case of DcmBswModeRef) or by the 
API Rte_Mode (in case of DcmSwcModeRef). 
 
[SWS_Dcm_00811] ⌈In case multiple DcmModeConditions are referenced within a 
DcmModeRule they shall be evaluated in order of the index attributes of the 
EcucReferenceValues for DcmArgumentRef. ⌋() 
 
Note: This implies the priority of NRCs 
 
[SWS_Dcm_00782] ⌈The DcmModeRule shall have an optional parameter 
DcmModeRuleNrcValue to define the NegativeResponseCode which is sent in case 
the service execution is prohibited due to the DcmModeRule.⌋() 
[SWS_Dcm_00812] ⌈In case a nested DcmModeRule contains also a 
DcmModeRuleNrcValue parameter, this NRC shall be used prior the higher-level 
NRC.⌋() 
[SWS_Dcm_00813] ⌈In case DcmLogicalOperator is set to DCM_AND, the first 
failed DcmModeRule with an explicit configured NRC (DcmModeRuleNrcValue) shall 
be used to define the NRC for the response message. ⌋() 
[SWS_Dcm_00814] ⌈In case DcmLogicalOperator is set to DCM_OR, the last 
DcmModeRule with an explicit configured NRC (DcmModeRuleNrcValue)shall be 
used to define the NRC for the response message.⌋() 
Note: The difference in the AND and OR logical operation is to allow an optimized 
implementation. 
 
 
[SWS_Dcm_00815] ⌈In case the complete evaluation result in no specific NRC the 
NRC 0x22 (ConditionsNotCorrect) shall be used.⌋()

<!-- page 98 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
98 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00942] ⌈The DCM shall create for commonly used 
ModeDeclarationGroupPrototype of each DcmSwcModeRef of DcmModeConditions 
a required mode switch port referencing this ModeDeclarationGroupPrototype. The 
name pattern of this port prototype shall be 
DcmModeUser_<ModeDeclarationGroupPrototype>" in case the 
ModeDeclarationGroupPrototype shortname is unique. Otherwise the name pattern 
is implementation specific, except the required prefix "DcmModeUser_".⌋() 
 
Note: ModeDeclarationGroupPrototypes are not necessarily unique, wherefore the 
exception is required to avoid name clashes in the DCM Service-SWC. 
 
Examples on using mode dependent request execution: 
 
General assumptions:  
1) DcmModeRule1 consists of DcmModeCondition1, DcmModeRule2 and 
DcmModeRule3 
2) DcmModeRule1 defines NRC 0x22 
3) DcmModeRule2 and DcmModeRule3 do not have any sub-rules 
4) DcmModeRule2 defines NRC 0x72 
5) DcmModeRule3 does not define a NRC value 
 
Example 1: 
1) DcmModeRule1 uses an OR combination (DcmModeCondition1 OR 
DcmModeRule2 OR DcmModeRule3) 
a) DcmModeCondition1 is failing 
  --> NRC 0x22 is returned 
b) DcmModeRule2 is failing 
  --> NRC 0x72 is returned 
c) DcmModeRule3 is failing 
  --> NRC 0x22 is returned 
d) DcmModeCondition1, DcmModeRule2 and DcmModeRule3 are failing 
  --> NRC 0x72 is returned 
e) DcmModeCondition1 and DcmModeRule3 are failing 
  --> NRC 0x22 is returned 
 
Example 2: 
1) DcmModeRule1 uses an AND combination  (DcmModeCondition1 AND 
DcmModeRule2 AND DcmModeRule3) 
a) DcmModeCondition1 is failing 
  --> NRC 0x22 is returned 
b) DcmModeRule2 is failing 
  --> NRC 0x72 is returned 
c) DcmModeRule3 is failing 
  --> NRC 0x22 is returned 
d) DcmModeCondition1, DcmModeRule2 and DcmModeRule3 are failing 
  --> NRC 0x22 is returned 
e) DcmModeCondition1 and DcmModeRule3 are failing 
  --> NRC 0x22 is returned 
e) DcmModeRule2 and DcmModeRule3 are failing 
  --> NRC 0x72 is returned

<!-- page 99 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
99 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
7.4.1.6 Sender/Receiver Communication 
[SWS_Dcm_00962] ⌈The Dcm shall create for each configured DcmDspData 
element having a sender/receiver interface (if parameter DcmDspDataUsePort is 
set to USE_DATA_SENDER_RECEIVER or to 
USE_DATA_SENDER_RECEIVER_AS_SERVICE)  which is read 
(DcmDspDidRead) a corresponding R-Port DataInterface with one data element 
having an ImplementationDataType of type DcmDspDataType. ⌋() 
[SWS_Dcm_00963] ⌈The Dcm shall create for each configured DcmDspData 
element having a sender/reciever (if parameter DcmDspDataUsePort is set to 
USE_DATA_SENDER_RECEIVER or to 
USE_DATA_SENDER_RECEIVER_AS_SERVICE) which is written 
(DcmDspDidWrite) a corresponding P-Port with one data element DataInterface 
having an ImplementationDataType of type DcmDspDataType. ⌋() 
[SWS_Dcm_00964] ⌈The created ports of SWS_Dcm_00962 and 
SWS_Dcm_00963 shall derive the CompuMethod from the 
DcmDspDiagnosisScaling container (if present) and add them to the DataType in the 
port interface.⌋(SRS_Rte_00182) 
 
 
7.4.2 UDS Services 
[SWS_Dcm_00442] ⌈ The DCM module shall implement the services of UDS 
according to the following table: 
SID 
Service 
Subfunction 
Supported 
0x10 DiagnosticSessionControl 
 
Supported 
0x11 ECUReset 
 
Supported 
0x14 ClearDiagnosticInformation 
 
Supported 
0x19 ReadDTCInformation 
 
Supported 
0x22 ReadDataByIdentifier 
 
Supported 
0x23 ReadMemoryByAddress 
 
Supported (callout) 
0x24 ReadScalingDataByIdentifier 
 
Supported 
0x27 SecurityAccess 
 
Supported 
0x28 CommunicationControl 
 
Supported 
0x2A ReadDataByPeriodicIdentifier 
 
Supported 
0x2C DynamicallyDefineDataIdentifie  
Supported 
0x2E WriteDataByIdentifier 
 
Supported 
0x2F InputOutputControlByIdentifier 
 
Supported 
0x31 RoutineControl 
 
Supported 
0x34 RequestDownload 
 
Supported (callout)

<!-- page 100 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
100 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
0x35 RequestUpload 
 
Supported (callout) 
0x36 TransferData 
 
Supported  
0x37 RequestTransferExit 
 
Supported  
0x38 
RequestFileTransfer 
 
Supported (callout) 
 
0x3D WriteMemoryByAddress 
 
Supported (callout) 
 
0x3E TesterPresent 
 
Supported 
0x83 AccessTimingParameter 
 
NRC “ServiceNotSupported” 
0x84 SecuredDataTransmission 
 
NRC “ServiceNotSupported” 
0x85 ControlDTCSetting 
On, off 
Supported 
0x86 ResponseOnEvent 
All excepted 
onComparisionOf
Values and 
OnTimerInterrupt 
Supported 
0x87 LinkControl 
 
User optional 
 
Table 6: Support of UDS Services⌋() 
7.4.2.1 General behavior using DEM interfaces 
[SWS_Dcm_00007] ⌈The Dcm module shall retrieve the 
DTCStatusAvailabilityMask by using the function 
Dem_DcmGetDTCStatusAvailabilityMask().⌋(SRS_Diag_04010)  
The mask DTCStatusAvailabilityMask reflects the status bits supported by the ECU. 
 
Note : Masking is performed in the module Dem and does not need to be done on 
Dcm side (see SWS_Dem_00657 in [7] ) 
[SWS_Dcm_00371] ⌈ To avoid updating data values while reading out extended 
data records, the DCM module shall call the following API sequence: first lock 
updates by calling Dem_DcmDisableDTCRecordUpdate() (which is an exclusive 
area function concerning to SWS_BSW_00434) then call 
Dem_DcmGetSizeOfExtendedDataRecordByDTC(), then 
Dem_DcmGetExtendedDataRecordByDTC(RecNum) and finally shall re-enable 
updates by calling Dem_DcmEnableDTCRecordUpdate().⌋()  
[SWS_Dcm_00372] ⌈ To avoid updating data values while reading out freeze frame 
records, the DCM module shall call the following API sequence: first lock updates by 
calling Dem_DcmDisableDTCRecordUpdate() (which is an exclusive area function 
concerning to SWS_BSW_00434) then call 
Dem_DcmGetSizeOfFreezeFrameByDTC(RecNum), then 
Dem_DcmGetFreezeFrameDataByDTC(RecNum) and finally shall re-enable 
updates by calling Dem_DcmEnableDTCRecordUpdate().⌋()

<!-- page 101 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
101 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00702] ⌈ If function Dem_DcmDisableDTCRecordUpdate() returns 
DEM_DISABLE_DTCRECUP_PENDING, the DCM shall retry to get the lock in the 
next Dcm_MainFunction().⌋()  
Note: A timeout or maximum counter is not necessary, because the DEM guarantees 
not to lock the DTC for longer time. 
[SWS_Dcm_00700] ⌈ When the Dcm module receives a request with the 
DTCStatusMask set to 0x00, it shall send positive response and shall not use the 
Dem interface Dem_DcmSetDTCFilter().⌋()  
Note: The parameter DTCFormat  of the functions Dem_DcmClearDTC(), 
Dem_DcmSetDTCFilter(), Dem_DcmSetFreezeFrameRecordFilter() and 
Dem_DcmGetNextFilteredDTCAndFDC() defines the output-format of the requested 
DTC values for the sub-sequent API calls.  
For the 2-byte ISO15031-6 DTC format, the DTCFormat  parameter shall be equal to 
DEM_DTC_FORMAT_OBD. For the 2-byte ISO14229-1 DTC format, the 
DTCFormat  parameter shall be equal to DEM_DTC_FORMAT_UDS.  
[SWS_Dcm_01160]⌈ When the Dcm module receives a request with the 
DTCSeverityMask set to 0x00, it shall send a positive response as specified in 
ISO14229 and shall not use the Dem interface Dem_SetDTCFilter() ⌋() 
[SWS_Dcm_00835] ⌈The Dcm shall call Dem_DcmSetDTCFilter prior to 
Dem_DcmGetNumberOfFilteredDTC, any sequence of 
Dem_DcmGetNextFilteredDTC, any sequence of 
Dem_DcmGetNextFilteredDTCAndFDC, as well as any sequence of 
Dem_DcmGetNextFilteredDTCAndSeverity.⌋() 
[SWS_Dcm_00836] ⌈The Dcm shall call Dem_DcmSetFreezeFrameRecordFilter 
prior to any sequence of Dem_DcmGetNextFilteredRecord.⌋() 
[SWS_Dcm_01127]⌈ The Dcm module shall retrieve the 
DTCSeverityAvailabilityMask by using the function 
Dem_DcmGetDTCSeverityAvailabilityMask()⌋(SRS_Diag_04010) 
Note: The mask DTCSeverityAvailabilityMask reflects the severity bits supported by 
the ECU. 
[SWS_Dcm_01212]⌈ If Dem_DcmDisableDTCRecordUpdate() returns 
DEM_DISABLE_DTCRECUP_WRONG_DTC, the Dcm shall send a NRC 0x31 
(Request out of Range).⌋() 
[SWS_Dcm_01213]⌈ If Dem_DcmDisableDTCRecordUpdate() returns 
DEM_DISABLE_DTCRECUP_WRONG_DTCORIGIN, the Dcm shall send a NRC 
0x31 (Request out of Range).⌋()

<!-- page 102 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
102 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01231]⌈ If Dem_DcmGetNextFilteredDTC() returns 
DEM_FILTERED_PENDING, the Dcm shall call again 
Dem_DcmGetNextFilteredDTC() API in next Dcm_MainFunction() call.⌋() 
[SWS_Dcm_01234]⌈ If Dem_DcmGetNextFilteredDTCAndSeverity() returns 
DEM_FILTERED_NO_MATCHING_ELEMENT and at least one matching element 
could be retrieved before, the Dcm shall send a positive response including these 
data elements.⌋() 
[SWS_Dcm_01235]⌈ If Dem_DcmGetNextFilteredDTCAndSeverity() returns 
DEM_FILTERED_NO_MATCHING_ELEMENT and no matching element could be 
retrieved before, the Dcm shall send a positive response only for service, subservice 
and mandatory data specified in ISO 14229.⌋() 
[SWS_Dcm_01236]⌈ If Dem_DcmGetNextFilteredDTCAndSeverity() returns 
DEM_FILTERED_PENDING, the Dcm shall call again 
Dem_DcmGetNextFilteredDTCAndSeverity()  API in next 
Dcm_MainFunction() call.⌋() 
[SWS_Dcm_01239]⌈ If Dem_DcmGetNumberOfFilteredDTC() returns 
DEM_NUMBER_PENDING, the Dcm shall call again 
Dem_DcmGetNumberOfFilteredDTC()  API in next Dcm_MainFunction() 
call⌋() 
[SWS_Dcm_01242]⌈ If Dem_DcmGetSizeOfExtendedDataRecordByDTC()  
returns DEM_GETSIZEBYDTC_WRONG_DTC, the Dcm  shall send a NRC 0x31 
(Request out of Range)⌋() 
[SWS_Dcm_01243]⌈ If Dem_DcmGetSizeOfExtendedDataRecordByDTC()  
returns DEM_GETSIZEBYDTC_WRONG_DTCORIGIN, the Dcm  shall send a NRC 
0x31 (Request out of Range)⌋() 
[SWS_Dcm_01244]⌈ If Dem_DcmGetSizeOfExtendedDataRecordByDTC() 
returns DEM_GETSIZEBYDTC_WRONG_RECNUM, the Dcm shall send a NRC 
0x31 (Request out of Range).⌋() 
[SWS_Dcm_01245]⌈ If Dem_DcmGetSizeOfExtendedDataRecordByDTC()  
returns DEM_GETSIZEBYDTC_PENDING, the Dcm shall call again 
Dem_DcmGetSizeOfExtendedDataRecordByDTC() API in next 
Dcm_MainFunction() call.⌋()

<!-- page 103 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
103 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01250]⌈ If Dem_DcmGetStatusOfDTC()  returns 
DEM_STATUS_WRONG_DTC, the Dcm shall send a NRC 0x31 (Request out of 
Range).⌋() 
[SWS_Dcm_01251]⌈ If Dem_DcmGetStatusOfDTC()  returns 
DEM_STATUS_WRONG_DTCORIGIN, the Dcm shall send a NRC 0x31 (Request 
out of Range).⌋() 
[SWS_Dcm_01255]⌈ If Dem_DcmSetDTCFilter() returns 
DEM_WRONG_FILTER, the Dcm shall send a NRC 0x31 (Request out of 
Range).⌋() 
 
7.4.2.2 Service 0x10 – Diagnostic Session Control 
UDS Service 0x10 allows an external tester to enable different diagnostic sessions in 
the server. A diagnostic session enables a specific set of diagnostic services and/or 
functionality in the server. The service request contains the parameter: 
 diagnosticSessionType 
[SWS_Dcm_00250] ⌈ The DCM module shall implement the UDS Service 
0x10⌋(SWS_BSW_04006)  
[SWS_Dcm_00307] ⌈ When responding to UDS Service 0x10, if the requested 
subfunction value is not configured in the ECU (configuration parameter 
DcmDspSessionLevel), the DSP submodule shall trigger a negative response with 
NRC 0x12 (SubFunction not supported).⌋()  
If the requested subfunction value is configured, the following steps are processed 
even if the requested session type is equal to the already running session type (see 
ISO14229-1 [15] Section 9.2). 
 
 
 [SWS_Dcm_00311] ⌈The send confirmation function shall set the new diagnostic 
session type with DslInternal_SetSesCtrlType() and shall set the new timing 
parameters (P2ServerMax, P2ServerMax*) (see configuration parameters 
DcmDspSessionP2ServerMax and DcmDspSessionP2StarServerMax) and do 
the mode switch of the ModeDeclarationGroupPrototype 
DcmDiagnosticSessionControl by calling 
SchM_Switch_<bsnp>_DcmDiagnosticSessionControl() with the new diagnostic 
session type (see SWS_Dcm_00778).⌋( SWS_BSW_04015)  
[SWS_Dcm_00085] ⌈ The DSP submodule shall manage internally a read access 
for the dataIdentifier 0xF186 (ActiveDiagnosticSessionDataIdentifier) defined in 
ISO14229-1 [15].⌋()

<!-- page 104 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
104 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
7.4.2.3 Service 0x11 - ECUReset 
UDS Service ECUReset (0x11) allows an external tester to request a server reset. 
The service request contains parameter: 
 resetType 
[SWS_Dcm_00260] ⌈ The DCM module shall implement the UDS Service 
ECUReset (0x11) ⌋() 
[SWS_Dcm_00373] ⌈On reception of a request for UDS Service 0x11 with the sub 
functions other than enableRapidPowerShutDown (0x04) or 
disableRapidPowerShutDown (0x05), the DCM module shall trigger the mode switch 
of ModeDeclarationGroupPrototype DcmEcuReset equal to the received resetType. 
After the mode switch is requested the DCM shall trigger the start of the positive 
response message transmission. 
Sub function hardReset (0x01) to HARD  
Sub function keyOffOnReset (0x02) to KEYONOFF, 
Sub function softReset (0x03) to SOFT⌋() 
Note: By this mode switch the Dcm informs the BswM to carry out necessary actions 
for the handling of this individual reset type. These actions can be configured within 
the BswM action list corresponding to the requested reset type. Here the integrator 
can also define if an ECU reset will finally be performed or not. 
 [SWS_Dcm_00594] ⌈On the transmit confirmation (call to Dcm_TpTxConfirmation) 
of the positive response, the DCM module shall trigger the mode switch of 
ModeDeclarationGroupPrototype DcmEcuReset to the mode EXECUTE (via 
SchM_Switch_<bsnp>_DcmEcuReset(RTE_MODE_DcmEcuReset_EXECUTE)).⌋() 
Note: By this mode switch the Dcm requests the BswM to perform the final 
processing on the reset type according to the configured action list. 
[SWS_Dcm_00818] ⌈On reception of a request for UDS Service 0x11 with the sub 
functions enableRapidPowerShutdown (0x04) or disableRapidPowerShutdown 
(0x05), the DCM module shall trigger the mode switch of 
ModeDeclarationGroupPrototype DcmRapidPowerShutDown: 
Sub function enableRapidPowerShutDown (0x04) to 
ENABLE_RAPIDPOWERSHUTDOWN, 
Sub function disableRapidPowerShutDown (0x05) to 
DISABLE_RAPIDPOWERSHUTDOWN⌋() 
Note: If EnableRapidPowerShutdown is enabled, the ECU should shorten its 
powerdown time.

<!-- page 105 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
105 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00589] ⌈ In case the parameter DcmDspPowerDownTime is present, 
the DCM shall set the powerDownTime in positive response to sub-service 
enableRapidPowerShutDown with value set in DcmDspPowerDownTime.⌋() 
[SWS_Dcm_00834] ⌈After sending the positive response of EcuReset (call of 
Dcm_TpTxConfirmation) the DCM shall ignore all further requests during reset-
processing.⌋() 
 
7.4.2.4 Service 0x14 - Clear Diagnostic Information 
UDS Service ClearDiagnosticInformation (0x14) requests an ECU to clear the error 
memory. The service request contains the parameter: 
 groupOfDTC. 
 
[SWS_Dcm_00247] ⌈ The DCM module shall implement UDS Service 
0x14.⌋(SRS_Diag_04010)  
[SWS_Dcm_01263]⌈ Upon reception of a UDS Service ClearDiagnosticInformation 
(0x14) request with parameter groupOfDTC, the Dcm module shall call the API  
Dem_DcmCheckClearParameter() with the following parameter values:  
DTC: groupOfDTC from the service request 
DTCFormat: DEM_DTC_FORMAT_UDS 
DTCOrigin: DEM_DTC_ORIGIN_PRIMARY_MEMORY ⌋(SRS_Diag_04010, 
SWS_BSW_04058, SWS_BSW_04065) 
[SWS_Dcm_01264]⌈ In case Dem_DcmCheckClearParameter() returns 
DEM_CLEAR_PENDING, the Dcm shall invoke 
Dem_DcmCheckClearParameter() on next Dcm_MainFunction() call again. It 
is up to the Dcm to send NRC 0x78 to respect the response behaviour⌋() 
[SWS_Dcm_01265]⌈ In case Dem_DcmCheckClearParameter() returns 
DEM_CLEAR_WRONG_DTC, the Dcm shall send a NRC 0x31 (Request out of 
range).⌋() 
 [SWS_Dcm_01267]⌈ In case Dem_DcmCheckClearParameter()returns 
DEM_CLEAR_FAILED, the Dcm shall send a NRC 0x22 (Conditions not correct).⌋() 
[SWS_Dcm_01268]⌈ In case Dem_DcmCheckClearParameter() returns 
DEM_CLEAR_OK, the Dcm module shall check if application allows to clear the DTC 
(according to the configuration parameter DcmDspClearDTCCheckFnc). If not, the 
Dcm module shall send a negative response with NRC set to value from the 
parameter “ErrorCode”.⌋()

<!-- page 106 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
106 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01269]⌈ In case application allows to clear the DTC, the Dcm module 
shall check if the DTC can be cleared in the current mode condition (according to the 
configuration parameter DcmDspClearDTCModeRuleRef). If not, the Dcm module 
shall send the calculated negative response code of the referenced 
DcmModeRule.⌋() 
[SWS_Dcm_00005] ⌈ If the condition checks are successfully done, the Dcm 
module shall call the operation DcmClearDTC with the following parameter values: 
DTC: groupOfDTC from the service request 
DTCFormat: DEM_DTC_FORMAT_UDS 
DTCOrigin: DEM_DTC_ORIGIN_PRIMARY_MEMORY⌋(SRS_Diag_04010, 
SWS_BSW_04058, SWS_BSW_04065)  
[SWS_Dcm_00705] ⌈ In case Dem_DcmClearDTC() returns DEM_CLEAR_OK, 
the DCM module shall send a positive response.⌋()  
[SWS_Dcm_00706] ⌈ In case Dem_DcmClearDTC() returns 
DEM_CLEAR_PENDING, the DCM shall invoke Dem_DcmClearDTC() on next 
Dcm_MainFunction call again. It is up to the DCM to send NRC 78 to respect the 
response behaviour⌋()  
[SWS_Dcm_00707] ⌈ In case Dem_DcmClearDTC() returns 
DEM_CLEAR_FAILED, the DCM shall send a negative response 0x22 – 
conditionsNotCorrect.⌋()  
[SWS_Dcm_00708] ⌈ In case Dem_DcmClearDTC() returns 
DEM_CLEAR_WRONG_DTC, the DCM shall send a negative response 0x31 – 
requestOutOfRange.⌋()  
[SWS_Dcm_00966] ⌈ In case Dem_DcmClearDTC() returns DEM_CLEAR_BUSY, 
the DCM shall send a negative response 0x22 – ConditionsNotCorrect.⌋()  
 
Note: Dem_DcmClearDTC typically triggers further callbacks through the RTE. To 
indicate the respective call-tree for these runnables, a work-around is used: The Dcm 
triggers the DTC deletion using the Dem interface DcmIf (operation DcmClearDTC, 
refer to chapter 8.7.3.1) instead of a direct C call. 
[SWS_Dcm_01060]⌈ In case Dem_DcmClearDTC()returns 
DEM_CLEAR_MEMORY_ERROR, the Dcm shall trigger a negative response with 
NRC 0x72 (GeneralProgrammingFailure).⌋()

<!-- page 107 -->

| Parameter name            | Value                                             |
| ------------------------- | ------------------------------------------------- |
| DTCStatusAvailabilityMask | DTCStatusAvailabilityMask (see SWS Dcm 00007)     |
| DTCFormatIdentifier       | _ _ value returned by Dem DcmGetTranslationType() |
| DTCCount                  | _ value calculated according to SWS Dcm 00293     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
107 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.4.2.5 Service 0x19 – Read DTC Information 
[SWS_Dcm_00248] ⌈ The DCM module shall implement the UDS Service 
0x19.⌋(SRS_Diag_04010)  
[SWS_Dcm_00739] ⌈If a DEM_STATUS_PENDING value is returned from 
Dem_DcmGetStatusOfDTC, the Dcm shall call the API (at least on each 
Dcm_MainFunction cycle) again as long as DEM_STATUS_PENDING is 
returned⌋() 
[SWS_Dcm_00740] ⌈If a DEM_FILTERED_PENDING value is returned from 
Dem_DcmGetNextFilteredRecord or Dem_DcmGetNextFilteredDTCAndFDC, the 
DCM shall call the API (at least on each Dcm_MainFunction cycle) again as long as 
DEM_FILTERED_PENDING is returned⌋() 
[SWS_Dcm_01043] ⌈If DEM_WRONG_FILTER value is returned from 
Dem_ReturnSetFilterType, the Dcm module shall send a negative response with 
NRC 0x31 (Request out of range).⌋()  
 
7.4.2.5.1 Subfunctions 0x01, 0x07, 0x11 and 0x12 
 
UDS Service 0x19 with subfunctions 0x01, 0x11 or 0x12 requests the ECU to report 
the number of DTCs matching tester-defined criteria. The service request contains 
the parameter: 
 DTCStatusMask 
UDS Service 0x19 with subfunction 0x07 requests the ECU to report the number of 
DTCs matching tester-defined criteria. The service request contains the parameters: 
 DTCSeverityMask 
 DTCStatusMask 
[SWS_Dcm_00376] ⌈ When sending a positive response to UDS Service 0x19 with 
subfunction 0x01, 0x07, 0x11 or 0x12, the DCM module shall use the following data 
in the response message:⌋(SRS_Diag_04010)  
Parameter name 
Value 
DTCStatusAvailabilityMask 
DTCStatusAvailabilityMask (see SWS_Dcm_00007) 
DTCFormatIdentifier 
value returned by Dem_DcmGetTranslationType() 
DTCCount 
value calculated according to SWS_Dcm_00293 
[SWS_Dcm_00293] ⌈ When responding to UDS Service 0x19 with subfunction 
0x01, 0x07, 0x11 or 0x12, the DCM module shall calculate the number of DTCs 
using Dem_DcmGetNumberOfFilteredDTC() after having set the DEM-filter with 
Dem_DcmSetDTCFilter() using the parameter values of the following table:

<!-- page 108 -->

|                                 | reportNumber OfDTCByStat usMask                      | reportNumber OfDTCBySever ityMaskRecord              | reportNumber OfMirrorMemo ryDTCByStatu sMask         | reportNumberOfE missionsRelated OBDDTCByStatus Mask |
| ------------------------------- | ---------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------- | --------------------------------------------------- |
|                                 | 0x01                                                 | 0x07                                                 | 0x11                                                 | 0x12                                                |
| DTCStatusMask                   | DTCStatusMas k from request (see SWS Dcm 00 _ _ 700) | DTCStatusMas k from request (see SWS Dcm 007 _ _ 00) | DTCStatusMas k from request (see SWS Dcm 00 _ _ 700) | DTCStatusMask from request (see SWS Dcm 00700) _ _  |
| DTCKind                         | DEM DTC KI _ _ ND ALL DTC _ _ S                      | DEM DTC KIN _ _ D ALL DTCS _ _                       | DEM DTC KIN _ _ D ALL DTCS _ _                       | DEM DTC KIND _ _ _ EMISSION REL _ _ DTCS            |
| DTCFormat                       | DEM DTC FO _ _ RMAT UDS                              | DEM DTC FO _ _ RMAT UDS                              | DEM DTC FO _ _ RMAT UDS                              | DEM DTC FORM _ _ AT UDS                             |
| DTCOrigin                       | _ PRIMARY ME _ MORY                                  | _ PRIMARY ME _ MORY                                  | _ MIRROR MEM _ ORY                                   | _ PRIMARY MEMO _ RY                                 |
| FilterWithSeverity              | NO                                                   | YES                                                  | NO                                                   | NO                                                  |
| DTCSeverityMask                 | Not relevant                                         | DTCSeverityMa sk from request                        | Not relevant                                         | Not relevant                                        |
| FilterForFaultDete ctionCounter | NO                                                   | NO                                                   | NO                                                   | NO                                                  |

| Parameter name                         | Value                                             |
| -------------------------------------- | ------------------------------------------------- |
| DTCStatusAvailabilityMask              | DTCStatusAvailabilityMask (see SWS Dcm 00007)     |
| DTCAndStatusRecord                     | _ _ As defined in SWS Dcm 00008 and SWS Dcm 00378 |
| MemorySelection (subservice 0x17 only) | _ _ _ _ From request                              |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
108 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
reportNumber
OfDTCByStat
usMask 
reportNumber
OfDTCBySever
ityMaskRecord 
reportNumber
OfMirrorMemo
ryDTCByStatu
sMask 
reportNumberOfE
missionsRelated
OBDDTCByStatus
Mask 
 
0x01 
0x07 
0x11 
0x12 
DTCStatusMask 
DTCStatusMas
k from request 
(see 
SWS_Dcm_00
700) 
DTCStatusMas
k from request 
(see 
SWS_Dcm_007
00) 
DTCStatusMas
k from request 
(see 
SWS_Dcm_00
700) 
DTCStatusMask 
from request (see 
SWS_Dcm_00700) 
DTCKind 
DEM_DTC_KI
ND_ALL_DTC
S 
DEM_DTC_KIN
D_ALL_DTCS 
DEM_DTC_KIN
D_ALL_DTCS 
DEM_DTC_KIND_
EMISSION_REL_
DTCS 
DTCFormat 
DEM_DTC_FO
RMAT_UDS 
DEM_DTC_FO
RMAT_UDS 
DEM_DTC_FO
RMAT_UDS 
DEM_DTC_FORM
AT_UDS 
DTCOrigin 
PRIMARY_ME
MORY 
PRIMARY_ME
MORY 
MIRROR_MEM
ORY 
PRIMARY_MEMO
RY 
FilterWithSeverity 
NO 
YES 
NO 
NO 
DTCSeverityMask 
Not relevant 
DTCSeverityMa
sk from request 
Not relevant 
Not relevant 
FilterForFaultDete
ctionCounter 
NO 
NO 
NO 
NO 
⌋(SRS_Diag_04010, SWS_BSW_04058, SWS_BSW_04067) 
7.4.2.5.2 Subfunctions 0x02, 0x0A, 0x0F, 0x13, 0x15 and 0x17 
 
UDS Service 0x19 with subfunctions 0x02, 0x0F or 0x13 requests the DTCs (and 
their associated status) that match certain conditions.  The service request contains 
the parameter: 
 DTCStatusMask 
UDS Service 0x19 with subfunction 0x0A requests all supported DTCs and their 
associated status. UDS Service 0x19 with subfunction 0x15 requests all DTCs with 
permanent status. 
[SWS_Dcm_00377] ⌈ When sending a positive response to UDS Service 0x19 with 
subfunction 0x02, 0x0A, 0x0F, 0x13, 0x15 or 0x17, the Dcm module shall use the 
following data in the response message:  
Parameter name 
Value 
DTCStatusAvailabilityMask 
DTCStatusAvailabilityMask (see SWS_Dcm_00007) 
DTCAndStatusRecord 
As defined in SWS_Dcm_00008 and SWS_Dcm_00378 
MemorySelection (subservice 
0x17 only) 
From request 
⌋() 
[SWS_Dcm_00008] ⌈ On reception of a UDS Service 0x19 request with 
subfunction 0x02, 0x0F and 0x13 and if the result of the bitwise AND operation 
between the DTCStatusMask  received within the request message and the 
DTCStatusAvailabilityMask reported by the DEM is equal to 0, the Dcm module shall 
answer positively with 0 DTC.⌋()

<!-- page 109 -->

|                                  | reportDTC ByStatusM ask                             | reportSupp ortedDTCs          | reportMir rorMemo ryDTCBy StatusMa sk                | reportEmi ssionsRel atedOBDD TCByStatu sMask        | reportDT CWithPer manentSt atus | reportUs erDefMe moryDT CByStat usMask                |
| -------------------------------- | --------------------------------------------------- | ----------------------------- | ---------------------------------------------------- | --------------------------------------------------- | ------------------------------- | ----------------------------------------------------- |
|                                  | 0x02                                                | 0x0A                          | 0x0F                                                 | 0x13                                                | 0x15                            | 0x17                                                  |
| DTCStatusM ask                   | DTCStatus Mask from request (see SWS Dcm _ _ 00700) | 0x00                          | DTCStatu sMask from request (see SWS Dc _ m 00700) _ | DTCStatus Mask from request (see SWS Dcm _ 00700) _ | 0x00                            | DTCStatu sMask from request (see SWS Dc _ m 00700 _ ) |
| DTCKind                          | DEM DTC _ _ KIND ALL _ _ DTCS                       | DEM DTC _ _ KIND ALL _ _ DTCS | DEM DT _ C KIND _ _ ALL DTC _ S                      | DEM DTC _ KIND EM _ _ ISSION R _ EL DTCS            | DEM DT _ C KIND _ _ ALL DTC _ S | DEM DT _ C KIND _ _ ALL DTC _ S                       |
| DTCFormat                        | DEM DTC _ _ FORMAT U _ DS                           | DEM DTC _ _ FORMAT U _ DS     | DEM DT _ C FORM _ AT UDS                             | _ DEM DTC _ FORMAT _ UDS                            | DEM DT _ C FORM _ AT UDS        | DEM DT _ C FORM _ AT UDS                              |
| DTCOrigin                        | PRIMARY _ MEMORY                                    | PRIMARY _ MEMORY              | _ MIRROR MEMOR _ Y                                   | _ PRIMARY _ MEMORY                                  | _ PERMAN ENT ME _ MORY          | _ Memory Selection from request                       |
| FilterWithSe verity              | NO                                                  | NO                            | NO                                                   | NO                                                  | NO                              | NO                                                    |
| DTCSeverity Mask                 | Not relevant                                        | Not relevant                  | Not relevant                                         | Not relevant                                        | Not relevant                    | Not relevant                                          |
| FilterForFaul tDetectionC ounter | NO                                                  | NO                            | NO                                                   | NO                                                  | NO                              | NO                                                    |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
109 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00378]  ⌈ When responding to UDS Service 0x19 with subfunctions 
0x02, 0x0A, 0x0F, 0x13, 0x15 or 0x17, the Dcm module shall obtain the records with 
DTCs (and their associated status) by repeatedly calling 
Dem_DcmGetNextFilteredDTC() after having configured the filter with 
Dem_DcmSetDTCFilter() using the parameter values of the following table:  
 
reportDTC
ByStatusM
ask 
reportSupp
ortedDTCs 
reportMir
rorMemo
ryDTCBy
StatusMa
sk 
reportEmi
ssionsRel
atedOBDD
TCByStatu
sMask 
reportDT
CWithPer
manentSt
atus 
reportUs
erDefMe
moryDT
CByStat
usMask 
 
0x02 
0x0A 
0x0F 
0x13 
0x15 
0x17 
DTCStatusM
ask 
DTCStatus
Mask from 
request 
(see 
SWS_Dcm_
00700) 
0x00 
DTCStatu
sMask 
from 
request 
(see 
SWS_Dc
m_00700) 
DTCStatus
Mask from 
request 
(see 
SWS_Dcm
_00700) 
0x00 
DTCStatu
sMask 
from 
request 
(see 
SWS_Dc
m_00700
) 
DTCKind 
DEM_DTC_
KIND_ALL_
DTCS 
DEM_DTC_
KIND_ALL_
DTCS 
DEM_DT
C_KIND_
ALL_DTC
S 
DEM_DTC
_KIND_EM
ISSION_R
EL_DTCS 
DEM_DT
C_KIND_
ALL_DTC
S 
DEM_DT
C_KIND_
ALL_DTC
S 
DTCFormat 
DEM_DTC_
FORMAT_U
DS 
DEM_DTC_
FORMAT_U
DS 
DEM_DT
C_FORM
AT_UDS 
DEM_DTC
_FORMAT
_UDS 
DEM_DT
C_FORM
AT_UDS 
DEM_DT
C_FORM
AT_UDS 
DTCOrigin 
PRIMARY_
MEMORY 
PRIMARY_
MEMORY 
MIRROR
_MEMOR
Y 
PRIMARY_
MEMORY 
PERMAN
ENT_ME
MORY 
Memory 
Selection 
from 
request 
FilterWithSe
verity 
NO 
NO 
NO 
NO 
NO 
NO 
DTCSeverity
Mask 
Not relevant 
Not relevant 
Not 
relevant 
Not 
relevant 
Not 
relevant 
Not 
relevant 
FilterForFaul
tDetectionC
ounter 
NO 
NO 
NO 
NO 
NO 
NO 
⌋(SRS_Diag_04010, SWS_BSW_04058, SWS_BSW_04067)  
Note: 
 The DCM module can get an indication of the number of records that will be 
found using Dem_DcmGetNextFilteredDTC() by using 
Dem_DcmGetNumberOfFilteredDTC(). This allows the implementation to 
calculate the total size of the response before cycling through the DTCs. 
 The value 0x00 used as DTCStatusMask for the subfunctions 0x0A and 0x15 
disables the status byte filtering in Dem_DcmSetDTCFilter(). 
[SWS_Dcm_00828] ⌈ In case of paged buffer support is disabled, the Dcm module 
shall not insert zero-padded DTCs to the response of UDS Service 0x19 with 
subfunctions 0x02, 0x0A, 0x0F, 0x13, 0x15 or 0x17.⌋()

<!-- page 110 -->

| Parameter name            | Value                                         |
| ------------------------- | --------------------------------------------- |
| DTCStatusAvailabilityMask | DTCStatusAvailabilityMask (see SWS Dcm 00007) |
| DTCAndSeverityRecord      | _ _ As defined in ⌋() [SWS Dcm 00380 _ _      |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
110 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
When using paged buffer mechanism, in some case, it’s possible that the number of 
DTC matching the filter change between the calculation of the total size, needed for 
the first page transmission, and the sending of the further pages. For this reason, the 
following requirement apply : 
[SWS_Dcm_00587] ⌈In case of paged buffer support is enabled, The DCM shall 
limit the response size to the size calculated when sending the first page. If more 
DTCs match the filter after this sending, the additional DTCs shall not be 
considered.⌋()  
[SWS_Dcm_00588] ⌈In case of paged buffer support is enabled,The DCM shall 
pad the response with the size calculated when sending the first page. If less DTC 
match the filter after this sending, the missing DTCs shall be padded with 0 value as 
defined in 15031-6.⌋()  
[SWS_Dcm_01229]⌈ If Dem_DcmGetNextFilteredDTC() returns 
DEM_FILTERED_NO_MATCHING_ELEMENT and at least one matching element 
could be retrieved before, the Dcm shall send a positive response including these 
data elements.⌋() 
[SWS_Dcm_01230]⌈ If Dem_DcmGetNextFilteredDTC() returns 
DEM_FILTERED_NO_MATCHING_ELEMENT and at no matching element could be 
retrieved before, the Dcm shall send a positive response only for service and 
subservice and additional parameters required within a positive response.⌋() 
 
7.4.2.5.3 Subfunction 0x08  
 
UDS Service 0x19 with subfunction 0x08 requests the DTCs and the associated 
status that match a tester-defined severity mask record.  The service request 
contains the following parameters: 
 DTCSeverityMask 
 DTCStatusMask 
[SWS_Dcm_00379]   ⌈ When sending a positive response to UDS Service 0x19 
with subfunction 0x08, the DCM module shall use the following data in the response 
message:  
Parameter name 
Value 
DTCStatusAvailabilityMask 
DTCStatusAvailabilityMask (see SWS_Dcm_00007) 
DTCAndSeverityRecord 
As defined in ⌋() 
[SWS_Dcm_00380

<!-- page 111 -->

|                                | reportDTCBySeverityMaskRecord                  |
| ------------------------------ | ---------------------------------------------- |
| DTCStatusMask                  | DTCStatusMask from request (see SWS DCM 00700) |
| DTCKind                        | _ _ DEM DTC KIND ALL DTCS                      |
| DTCFormat                      | _ _ _ _ DEM DTC FORMAT UDS                     |
| DTCOrigin                      | _ _ _ PRIMARY MEMORY                           |
| FilterWithSeverity             | _ YES                                          |
| DTCSeverityMask                | DTCSeverityMask from request                   |
| FilterForFaultDetectionCounter | NO                                             |

| Parameter name            | Value                                                                                                                                                                                                                                                                                       |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| DTCStatusAvailabilityMask | DTCStatusAvailabilityMask (see SWS Dcm 00007)                                                                                                                                                                                                                                               |
| DTCAndSeverityRecord      | _ _ DTCSeverityMask : use Dem DcmGetSeverityOfDTC() _ DTCFunctionalUnit : use Dem DcmGetFunctionalUnitOfDTC() _ DTCxxx : the given DTC of the request statusOfDTC : use Dem DcmGetStatusOfDTC() with _ parameters value: DTC: DTC from the request DTCOrigin: DEM DTC ORIGIN PRIMARY MEMORY |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
111 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
⌋() 
[SWS_Dcm_00380]  ⌈ When responding to UDS Service 0x19 with subfunction 
0x08, the DCM module shall obtain the DTCAndSeverityRecords by repeatedly 
calling Dem_DcmGetNextFilteredDTCAndSeverity() after having configured 
the filter with Dem_DcmSetDTCFilter() using the parameter values of the 
following table:  
 
 
 
 
 
 
 
 
 
 
 
 
 
⌋(SRS_Di
ag_04010)  
 
Note: The DCM module can get an indication of the number of records that will be 
found using Dem_DcmGetNextFilteredDTCAndSeverity() by using 
Dem_DcmGetNumberOfFilteredDTC(). 
 
7.4.2.5.4 Subfunction 0x09  
 
UDS Service 0x19 with subfunction 0x09 requests the severity information of a DTC.  
The service request contains the parameter: 
 DTCMaskRecord 
[SWS_Dcm_00381] ⌈ When sending a positive response to UDS Service 0x19 with 
subfunction 0x09, the DCM module shall use the following data in the response 
message: 
Parameter name 
Value 
DTCStatusAvailabilityMask 
DTCStatusAvailabilityMask (see SWS_Dcm_00007) 
DTCAndSeverityRecord 
DTCSeverityMask : use Dem_DcmGetSeverityOfDTC() 
DTCFunctionalUnit : use 
Dem_DcmGetFunctionalUnitOfDTC() 
DTCxxx : the given DTC of the request 
statusOfDTC : use Dem_DcmGetStatusOfDTC() with 
parameters value: 
DTC: DTC from the request 
DTCOrigin: DEM_DTC_ORIGIN_PRIMARY_MEMORY 
⌋(SRS_Diag_04010)  
 
 
reportDTCBySeverityMaskRecord 
DTCStatusMask 
DTCStatusMask from request (see 
SWS_DCM_00700) 
DTCKind 
DEM_DTC_KIND_ALL_DTCS 
DTCFormat 
DEM_DTC_FORMAT_UDS 
DTCOrigin 
PRIMARY_MEMORY 
FilterWithSeverity 
YES 
DTCSeverityMask 
DTCSeverityMask from request 
FilterForFaultDetectionCounter 
NO

<!-- page 112 -->

| Parameter name                          | Value                 |
| --------------------------------------- | --------------------- |
| DTCAndStatusRecord                      | see SWS Dcm 00295     |
| DTCExtendedDataRecordNumber             | _ _ see SWS Dcm 00296 |
| DTCExtendedDataRecord                   | _ _ see SWS Dcm 00296 |
| MemorySelection (subfunction 0x19 only) | _ _ From request      |

|            | reportDTCExtendedDataR ecordByDTCNumber | reportMirrorMemoryDT CExtendedDataRecord ByDTCNumber | reportUserDefMemoryD TCExtDataRecordByDT CNumber |
| ---------- | --------------------------------------- | ---------------------------------------------------- | ------------------------------------------------ |
|            | 0x06                                    | 0x10                                                 | 0x19                                             |
| DTC        | DTCMaskRecord from request              | DTCMaskRecord from request                           | DTCMaskRecord from request                       |
| DTCOrigi n | PRIMARY MEMORY _                        | MIRROR MEMORY _                                      | Memory Selection from request                    |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
112 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01226]⌈ If Dem_DcmGetFunctionalUnitOfDTC() returns 
DEM_GET_FUNCTIONALUNITOFDTC_WRONG_DTC, the Dcm shall send a NRC 
0x31 (Request out of Range).⌋() 
[SWS_Dcm_01240]⌈ If Dem_DcmGetSeverityOfDTC() returns 
DEM_GET_SEVERITYOFDTC_WRONG_DTC, the Dcm shall send a NRC 0x31 
(Request out of Range)⌋() 
[SWS_Dcm_01241]⌈ If Dem_DcmGetSeverityOfDTC()   returns 
DEM_GET_SEVERITYOFDTC_PENDING, the Dcm shall call again 
Dem_DcmGetSeverityOfDTC() API in next Dcm_MainFunction() call.⌋() 
 
7.4.2.5.5 Subfunctions 0x06/0x10/0x19 
 
7.4.2.5.5.1 Subfunctions Extended record 0xFF 
 
UDS Service 0x19 with subfunction 0x06, 0x10 or 0x19 and 
DTCExtendedDataRecordNumber=0xFF requests all Extended Data Records for a 
specific DTC.  The request contains: 
 DTCMaskRecord 
 DTCExtendedDataRecordNumber (equal to 0xFF) 
[SWS_Dcm_00297]  ⌈ When sending a positive response to UDS Service 0x19 
with subfunction 0x06, 0x10 or 0x19 and DTCExtendedDataRecordNumber=0xFF, 
the Dcm module shall use the following data in the response message: 
Parameter name 
Value 
DTCAndStatusRecord 
see SWS_Dcm_00295 
DTCExtendedDataRecordNumber 
see SWS_Dcm_00296 
DTCExtendedDataRecord 
see SWS_Dcm_00296 
MemorySelection (subfunction 0x19 only) 
From request 
⌋()  
[SWS_Dcm_00295] ⌈ When responding to UDS Service 0x19 with subfunction 
0x06, 0x10 or 0x19, the Dcm module shall calculate the statusOfDTC by calling 
Dem_DcmGetStatusOfDTC() with the following parameters: 
 
reportDTCExtendedDataR
ecordByDTCNumber 
reportMirrorMemoryDT
CExtendedDataRecord
ByDTCNumber 
reportUserDefMemoryD
TCExtDataRecordByDT
CNumber 
 
0x06 
0x10 
0x19 
DTC 
DTCMaskRecord from 
request 
DTCMaskRecord from 
request 
DTCMaskRecord from 
request 
DTCOrigi
n 
PRIMARY_MEMORY 
MIRROR_MEMORY 
Memory Selection from 
request 
⌋(SRS_Diag_04010, SWS_BSW_04058)

<!-- page 113 -->

|                     | reportDTCExtendedDa taRecordByDTCNumb er | reportMirrorMemoryDT CExtendedDataRecordB yDTCNumber | reportUserDefMemoryDT CExtDataRecordByDTCN umber |
| ------------------- | ---------------------------------------- | ---------------------------------------------------- | ------------------------------------------------ |
|                     | 0x06                                     | 0x10                                                 | 0x19                                             |
| DTC                 | DTCMaskRecord from request               | DTCMaskRecord from request                           | DTCMaskRecord from request                       |
| DTCOrigin           | PRIMARY MEMORY _                         | MIRROR MEMORY _                                      | Memory Selection from request                    |
| ExtendedDataN umber | 0x01 to 0xEF                             | 0x01 to 0xEF                                         | 0x01 to 0xEF                                     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
113 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00296] ⌈ When responding to UDS Service 0x19 with subfunction 
0x06, 0x10 or 0x19, the Dcm module shall assemble the ExtendedDataRecords by 
calling Dem_DcmGetExtendedDataRecordByDTC() repeatedly (only If 
Dem_DcmGetExtendedDataRecordByDTC() returns DEM_RECORD_OK and 
BufSize different from 0 (not empty buffer) (where ExtendedDataNumber goes from 
0x01 to 0xEF) with the following parameter values: 
 
reportDTCExtendedDa
taRecordByDTCNumb
er 
reportMirrorMemoryDT
CExtendedDataRecordB
yDTCNumber 
reportUserDefMemoryDT
CExtDataRecordByDTCN
umber 
 
0x06 
0x10 
0x19 
DTC 
DTCMaskRecord from 
request 
DTCMaskRecord from 
request 
DTCMaskRecord from 
request 
DTCOrigin 
PRIMARY_MEMORY 
MIRROR_MEMORY 
Memory Selection from 
request 
ExtendedDataN
umber 
0x01 to 0xEF 
0x01 to 0xEF 
0x01 to 0xEF 
⌋(SRS_Diag_04010, SWS_BSW_04058)  
The DTCExtendedDataRecordNumber is equal to the ExtendedDataNumber, which 
is used an IN parameter in the DEM interface 
Dem_DcmGetExtendedDataRecordByDTC() 
[SWS_Dcm_00478] ⌈ The DCM module shall obtain the size of the data returned 
by DEM in Dem_DcmGetExtendedDataRecordByDTC() call by using 
Dem_DcmGetSizeOfExtendedDataRecordByDTC().⌋(SRS_Diag_04010)  
To get the size of all extended datas (corresponding to the sum of the size of 
extended record number(s) and the size of extended record(s) data), the DCM 
module call Dem_DcmGetSizeOfExtendedDataRecordByDTC()with 
ExtendedDataNumber set to 0xFF. 
[SWS_Dcm_01214]⌈ If Dem_DcmGetExtendedDataRecordByDTC() returns 
DEM_RECORD_WRONG_DTC, the Dcm shall send a NRC 0x31 (Request out of 
Range).⌋() 
[SWS_Dcm_01215]⌈ If Dem_DcmGetExtendedDataRecordByDTC() returns 
DEM_RECORD_WRONG_DTCORIGIN, the Dcm shall send a NRC 0x31 (Request 
out of Range).⌋() 
[SWS_Dcm_01216]⌈ If Dem_DcmGetExtendedDataRecordByDTC() returns 
DEM_RECORD_WRONG_NUMBER and if a single Extended Data Record is 
requested, the Dcm shall send a NRC 0x31 (Request out of Range)⌋() 
[SWS_Dcm_01217]⌈ If Dem_DcmGetExtendedDataRecordByDTC() returns 
DEM_RECORD_WRONG_NUMBER and  if multiple Extended Data Record is 
requested, the Dcm shall proceed with the next record.⌋()

<!-- page 114 -->

| Parameter name                          | Value                 |
| --------------------------------------- | --------------------- |
| DTCAndStatusRecord                      | see SWS Dcm 00475     |
| DTCExtendedDataRecordNumber             | _ _ see SWS Dcm 00476 |
| DTCExtendedDataRecord                   | _ _ see SWS Dcm 00476 |
| MemorySelection (subfunction 0x19 only) | _ _ From request      |

|            | reportDTCExtendedData RecordByDTCNumber | reportMirrorMemoryDTC ExtendedDataRecordByD TCNumber | reportUserDefMemoryDT CExtDataRecordByDTCN umber |
| ---------- | --------------------------------------- | ---------------------------------------------------- | ------------------------------------------------ |
|            | 0x06                                    | 0x10                                                 | 0x19                                             |
| DTC        | DTCMaskRecord from request              | DTCMaskRecord from request                           | DTCMaskRecord from request                       |
| DTCOrigi n | PRIMARY MEMORY _                        | MIRROR MEMORY _                                      | Memory Selection from request                    |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
114 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01218]⌈ If at least one of the requested extended data record is 
supported, the Dcm shall send a positive response. Otherwise the Dcm shall send a 
NRC 0x31 (Request out of Range).⌋() 
[SWS_Dcm_01219]⌈ If Dem_DcmGetExtendedDataRecordByDTC() returns 
DEM_RECORD_PENDING, the Dcm shall call again 
Dem_DcmGetExtendedDataRecordByDTC in next Dcm_MainFunction call.⌋() 
 
 
7.4.2.5.5.2 Subfunctions Extended record 0xFE 
 
UDS Service 0x19 with subfunction 0x06, 0x10 or 0x19 and 
DTCExtendedDataRecordNumber=0xFE requests all OBD Extended Data Records 
for a specific DTC.  The request contains: 
 DTCMaskRecord 
 DTCExtendedDataRecordNumber (equal to 0xFE) 
[SWS_Dcm_00474] ⌈ When sending a positive response to UDS Service 0x19 with 
subfunction 0x06, 0x10 or0x19 and DTCExtendedDataRecordNumber=0xFE, the 
Dcm module shall use the following data in the response message: 
Parameter name 
Value 
DTCAndStatusRecord 
see SWS_Dcm_00475 
DTCExtendedDataRecordNumber 
see SWS_Dcm_00476 
DTCExtendedDataRecord 
see SWS_Dcm_00476 
MemorySelection (subfunction 0x19 only) 
From request 
⌋()  
[SWS_Dcm_00475] ⌈ When responding to UDS Service 0x19 with subfunction 
0x06, 0x10 or 0x19, the Dcm module shall calculate the statusOfDTC by calling 
Dem_DcmGetStatusOfDTC() with the following parameters: 
 
reportDTCExtendedData
RecordByDTCNumber 
reportMirrorMemoryDTC
ExtendedDataRecordByD
TCNumber 
reportUserDefMemoryDT
CExtDataRecordByDTCN
umber 
 
0x06 
0x10 
0x19 
DTC 
DTCMaskRecord from 
request 
DTCMaskRecord from 
request 
DTCMaskRecord from 
request 
DTCOrigi
n 
PRIMARY_MEMORY 
MIRROR_MEMORY 
Memory Selection from 
request 
⌋(SRS_Diag_04010, SWS_BSW_04058)

<!-- page 115 -->

|                    | reportDTCExtended DataRecordByDTCN umber | reportMirrorMemoryD TCExtendedDataReco rdByDTCNumber | reportUserDefMemory DTCExtDataRecordBy DTCNumber |
| ------------------ | ---------------------------------------- | ---------------------------------------------------- | ------------------------------------------------ |
|                    | 0x06                                     | 0x10                                                 | 0x19                                             |
| DTC                | DTCMaskRecord from request               | DTCMaskRecord from request                           | DTCMaskRecord from request                       |
| DTCOrigin          | PRIMARY MEMORY _                         | MIRROR MEMORY _                                      | Memory Selection from request                    |
| ExtendedDataNumber | 0x90 to 0xEF                             | 0x90 to 0xEF                                         | 0x90 to 0xEF                                     |

| Parameter name              | Value                                                                                                           |
| --------------------------- | --------------------------------------------------------------------------------------------------------------- |
| DTCAndStatusRecord          | see SWS Dcm 00295                                                                                               |
| DTCExtendedDataRecordNumber | _ _ DTCExtendedDataRecordNumber from request only if Dem DcmGetExtendedDataRecord _ ByDTC returns DEM RECORD OK |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
115 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00476] ⌈ When responding to UDS Service 0x19 with subfunction 
0x06, 0x10 or 0x19, the Dcm module shall assemble the ExtendedDataRecords by 
calling Dem_DcmGetExtendedDataRecordByDTC() repeatedly (only If 
Dem_DcmGetExtendedDataRecordByDTC() returns DEM_RECORD_OK and 
BufSize different from 0 (not empty buffer) (where ExtendedDataNumber goes from 
0x90 to 0xEF) with the following parameter values: 
 
reportDTCExtended
DataRecordByDTCN
umber 
reportMirrorMemoryD
TCExtendedDataReco
rdByDTCNumber 
reportUserDefMemory
DTCExtDataRecordBy
DTCNumber 
 
0x06 
0x10 
0x19 
DTC 
DTCMaskRecord 
from request 
DTCMaskRecord from 
request 
DTCMaskRecord from 
request 
DTCOrigin 
PRIMARY_MEMORY 
MIRROR_MEMORY 
Memory Selection from 
request 
ExtendedDataNumber 
0x90 to 0xEF 
0x90 to 0xEF 
0x90 to 0xEF 
⌋(SRS_Diag_04010, SWS_BSW_04058)  
The DTCExtendedDataRecordNumber is equal to the ExtendedDataNumber, which 
is used an IN parameter in the DEM interface 
Dem_DcmGetExtendedDataRecordByDTC(). 
 
As required in  SWS_Dcm_00478, the DCM module shall obtain the size of the 
extended data record by using 
Dem_DcmGetSizeOfExtendedDataRecordByDTC(). 
 
To get the size of all OBD related extended data (corresponding to the sum of the 
size of extended record number(s) and the size of extended record(s) data), the 
DCM module call Dem_DcmGetSizeOfExtendedDataRecordByDTC() with 
ExtendedDataNumber set to 0xFE. 
 
7.4.2.5.5.3 Subfunctions Extended record different from 0xFF or 0xFE 
 
The UDS Service 0x19 with subfunction 0x06 or 0x10 and 
DTCExtendedDataRecordNumber different from 0xFF or 0xFE requests a specific 
Extended Data Records for a specific DTC.  The service request contains the 
parameters: 
 DTCMaskRecord 
 DTCExtendedDataRecordNumber (different from 0xFF or 0xFE) 
[SWS_Dcm_00386]  ⌈ When sending a positive response to UDS Service 0x19 
with subfunction 0x06, 0x10 or 0x19 and DTCExtendedDataRecordNumber different 
from 0xFF or 0xFE, the Dcm module shall use the following data in the response 
message: 
Parameter name 
Value 
DTCAndStatusRecord 
see SWS_Dcm_00295 
DTCExtendedDataRecordNumber 
DTCExtendedDataRecordNumber 
from request only if 
Dem_DcmGetExtendedDataRecord
ByDTC returns DEM_RECORD_OK

<!-- page 116 -->

|                                         | and BufSize different from 0. Else see [SWS Dcm 00841 |
| --------------------------------------- | ----------------------------------------------------- |
| DTCExtendedDataRecord                   | _ _ see SWS Dcm 00382                                 |
| MemorySelection (subfunction 0x19 only) | _ _ From request                                      |

|                     | reportDTCExtendedDat aRecordByDTCNumber   | reportMirrorMemoryDT CExtendedDataRecord ByDTCNumber | reportUserDefMemory DTCExtDataRecordBy DTCNumber |
| ------------------- | ----------------------------------------- | ---------------------------------------------------- | ------------------------------------------------ |
|                     | 0x06                                      | 0x10                                                 | 0x19                                             |
| DTC                 | DTCMaskRecord from request                | DTCMaskRecord from request                           | DTCMaskRecord from request                       |
| DTCOrigin           | PRIMARY MEMORY _                          | MIRROR MEMORY _                                      | Memory Selection from request                    |
| ExtendedDataNu mber | DTCExtendedDataRecor dNumber from request | DTCExtendedDataReco rdNumber from request            | DTCExtendedDataRecor dNumber from request        |

| Parameter name                     | Value                           |
| ---------------------------------- | ------------------------------- |
| DTCRecord/ DTCSnapshotRecordNumber | As defined in SWS Dcm 00299 _ _ |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
116 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
and BufSize different from 0. Else 
see [SWS_Dcm_00841 
DTCExtendedDataRecord 
see SWS_Dcm_00382 
MemorySelection (subfunction 0x19 only) 
From request 
⌋()  
 
[SWS_Dcm_00841] ⌈If Dem_DcmGetExtendedDataRecordByDTC returns 
DEM_RECORD_OK and BufSize 0 (empty buffer), the Dcm module shall omit the 
DTCExtendedDataRecordNumber for the related record in the response of service 
0x19 0x06/0x10/0x19.⌋() 
 [SWS_Dcm_00382]  ⌈ When responding to UDS Service 0x19 with subfunction 
0x06,  0x10 or 0x19 and DTCExtendedDataRecordNumber different from 0xFF or 
0xFE, the Dcm module shall calculate the DTCExtendedDataRecord from 
Dem_DcmGetExtendedDataRecordByDTC() with the following parameter 
values.⌋(SRS_Diag_04010, SWS_BSW_04058)  
 
reportDTCExtendedDat
aRecordByDTCNumber 
reportMirrorMemoryDT
CExtendedDataRecord
ByDTCNumber 
reportUserDefMemory
DTCExtDataRecordBy
DTCNumber 
 
0x06 
0x10 
0x19 
DTC 
DTCMaskRecord from 
request 
DTCMaskRecord from 
request 
DTCMaskRecord from 
request 
DTCOrigin 
PRIMARY_MEMORY 
MIRROR_MEMORY 
Memory Selection from 
request 
ExtendedDataNu
mber 
DTCExtendedDataRecor
dNumber from request 
DTCExtendedDataReco
rdNumber from request 
DTCExtendedDataRecor
dNumber from request 
 
As required in  SWS_Dcm_00478, the DCM module shall obtain the size of the 
extended data record by using 
Dem_DcmGetSizeOfExtendedDataRecordByDTC(). 
 
7.4.2.5.6 Subfunctions 0x03 
 
UDS Service 0x19 with subfunction 0x03 allows an external tester to request the 
corresponding DTCs for all FreezeFrame records present in an ECU.  
[SWS_Dcm_00300]  ⌈ When sending a positive response to UDS Service 0x19 
with subfunction 0x03, the DCM module shall use the following data in the response 
message: 
Parameter name 
Value 
DTCRecord/ 
DTCSnapshotRecordNumber 
As defined in SWS_Dcm_00299 
⌋()

<!-- page 117 -->

|                        |                        |        |
| ---------------------- | ---------------------- | ------ |
| DEM                    |                        |        |
| Event memory           |                        |        |
| DTC1                   | DTC2                   | free   |
| 1FreezeFrame (1st set) | 4FreezeFrame (1st set) | 7 free |
| 2FreezeFrame (2nd set) | 5 free                 | 8 free |
| 3 free                 | 6 free                 | 9 free |
|                        |                        |        |

|                 |     |
| --------------- | --- |
| External Tester |     |
|                 |     |

|                             |     |
| --------------------------- | --- |
| DCM NumberOfFilteredRecords |     |
|                             |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
117 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
DCM
External Tester
Response: $59 $03
(DTC + RecordNumber(s),
DTC2 + ...)
DTC
Function call
Return value(s)
Request: $19 $03
(no parameter)
DEM
Event 
memory
DTC1
DTC2
free
FreezeFrame
(1st set)
FreezeFrame
(2nd set)
free
FreezeFrame
(1st set)
free
free
free
free
free
Example:
…
...
DTC1
DTC1
NoDTC
DTC2   
…
Wrong ...
ForRecord
Record
RecordNumbers must be absolute
NumberOfFilteredRecords 
Dem_DcmSetFreezeRecordFilter
NumberOfFilteredRecords 
Dem_DcmGetNextFilteredRecord
 
Figure 7: Request DTC Snapshot Record Identification 
[SWS_Dcm_00298] ⌈ The DSP submodule shall call 
Dem_DcmSetFreezeFrameRecordFilter() that returns the 
NumberOfFilteredRecords value with DTCFormat equal to 
DEM_DTC_FORMAT_UDS.⌋(SRS_Diag_04010)  
[SWS_Dcm_00299] ⌈ When responding to UDS Service 0x19 with subfunction 
0x03, the DCM module shall obtain the consecutive DTCs and 
DTCSnapshotRecordNumbers by repeatedly calling 
Dem_DcmGetNextFilteredRecord().⌋(SRS_Diag_04010)  
When using paged buffer mechanism, in some case, it’s possible that the number of 
DTC matching the filter change between the calculation of the total size, needed for 
the first page transmission, and the sending of the further pages. For this reason, the 
requirement SWS_Dcm_00587 and SWS_Dcm_00588 shall be considered for the 
implementation of this subservice. 
 
[SWS_Dcm_01237]⌈ If Dem_DcmGetNextFilteredRecord() returns 
DEM_FILTERED_NO_MATCHING_ELEMENT and at least one matching element 
could be retrieved before, the Dcm shall send a positive response including these 
data elements.⌋()

<!-- page 118 -->

|     | DEM                     |             |          |                         |        |
| --- | ----------------------- | ----------- | -------- | ----------------------- | ------ |
|     | Event                   |             |          |                         |        |
|     | DTC                     |             |          | DTC                     | free   |
|     | 1 FreezeFrame (1st set) | FreezeFrame |          | 4 FreezeFrame (1st set) | 7 free |
|     | 2 FreezeFrame (2nd set) | FreezeFrame |          | 5 free                  | 8 free |
|     |                         |             | 2nd set) |                         |        |
|     | 3 free                  |             |          | 6 free                  | 9 free |
|     |                         |             |          |                         |        |

|             |          | : $59 $04     |           |      |              |     |
| ----------- | -------- | ------------- | --------- | ---- | ------------ | --- |
|             | DTC + DT | CStatus +     | Requ (Rec | Requ | est: $19 $04 |     |
| RecordNumbe |          | r + Number of |           |      | ordNumber)   |     |
|             |          | napshotData)  |           |      |              |     |

| Dcm |     |     |
| --- | --- | --- |
|     | Dcm |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
118 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01238]⌈ If Dem_DcmGetNextFilteredRecord() returns 
DEM_FILTERED_NO_MATCHING_ELEMENT and no matching element could be 
retrieved before, the Dcm shall send a positive response only for service and 
subservice.⌋() 
[SWS_Dcm_01256]⌈ If Dem_DcmSetFreezeFrameRecordFilter() returns 
DEM_WRONG_FILTER, the Dcm shall send a NRC 0x31 (Request out of Range). 
⌋() 
 
7.4.2.5.7 Subfunctions 0x04 and 0x18 
 
Using UDS Service 0x19 with subfunction 0x04 or 0x18, an external tester can 
request FreezeFrame information for one or all FreezeFrames of a specific DTC. The 
service request contains parameters: 
 DTCMaskRecord 
 DTCSnapshotRecordNumber 
The subfunction 0x18 has an additional MemorySelection. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
Figure 8: Request DTC Snapshot Record by Snapshot Record Number 
[SWS_Dcm_00302] ⌈ When sending a positive response to UDS Service 0x19 with 
subfunction 0x04 or 0x18 and DTCSnapshotRecordNumber not 0xFF, the Dcm 
module shall use the following data in the response message:  
Dcm 
DTC + 
DTCSnapshotRecordNumberOfIdentifiers + 
DTCSnapShotRecord 
 
Function 
Return 
DEM 
Event 
DTC
DTC
free 
FreezeFrame 
(1st set) 
FreezeFrame 
(2nd set) 
free 
FreezeFrame 
(1st set) 
free 
free 
free 
free 
free 
RecordNumbers must be absolute 
External Tester 
Response: $59 $04 
(DTC + DTCStatus + 
RecordNumber + Number of 
Identifiers + SnapshotData) 
Request: $19 $04 
(RecordNumber) 
Dem_DcmGetOBDFreezeFrameData

<!-- page 119 -->

| Parameter name                                           | Value in Subservice 0x04                                                                                                               | Value in Subservice 0x18                                                                                                                 |
| -------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| DTCAndStatusRecor d                                      | DTC from the request, statusOfDTC according to SWS Dcm 00383 _ _                                                                       | DTC from the request, statusOfDTC according to [SWS Dcm 01147]                                                                           |
| DTCSnapshotRecord Number                                 | The DTCSnapshotRecordNumber is contained in the output buffer from the Dem DcmGetFreezeFrameDataByD _ TC() call. see SWS Dcm 00384 _ _ | _ _ The DTCSnapshotRecordNumber is contained in the output buffer from the Dem DcmGetFreezeFrameDat _ aByDTC() call. see [SWS Dcm 01148] |
| DTCSnapshotRecord NumberOfIdentifiers/ DTCSnapshotRecord | As defined in SWS Dcm 00384 _ _                                                                                                        | _ _ As defined in [SWS Dcm 01148] _ _                                                                                                    |
| MemorySelection                                          | n/a                                                                                                                                    | From request                                                                                                                             |

| Parameter name                                           | Value in Subservice 0x04                                                                                                               | Value in Subservice 0x18                                                                                                                     |
| -------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| DTCAndStatusRecor d                                      | DTC from the request, statusOfDTC according to SWS Dcm 00383 _ _                                                                       | DTC from the request, statusOfDTC according to [SWS Dcm 01147]                                                                               |
| DTCSnapshotRecord Number                                 | The DTCSnapshotRecordNumber is contained in the output buffer from the Dem DcmGetFreezeFrameDataByD _ TC() call. see SWS Dcm 00385 _ _ | _ _ The DTCSnapshotRecordNumber is contained in the output buffer from the Dem DcmGetFreezeFrameData _ ByDTC() call. see [SWS Dcm 01149] _ _ |
| DTCSnapshotRecord NumberOfIdentifiers/ DTCSnapshotRecord | As defined in SWS Dcm 00385 _ _                                                                                                        | As defined in [SWS Dcm 01149] _ _                                                                                                            |
| MemorySelection                                          | n/a                                                                                                                                    | From request                                                                                                                                 |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
119 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Parameter name 
Value in Subservice 0x04 
Value in Subservice 0x18 
DTCAndStatusRecor
d 
DTC from the request, statusOfDTC 
according to SWS_Dcm_00383 
DTC from the request, 
statusOfDTC according to 
[SWS_Dcm_01147] 
DTCSnapshotRecord
Number 
The DTCSnapshotRecordNumber is 
contained in the output buffer from 
the 
Dem_DcmGetFreezeFrameDataByD
TC() call. see SWS_Dcm_00384 
The 
DTCSnapshotRecordNumber is 
contained in the output buffer 
from the 
Dem_DcmGetFreezeFrameDat
aByDTC() call. see 
[SWS_Dcm_01148] 
DTCSnapshotRecord
NumberOfIdentifiers/ 
DTCSnapshotRecord 
As defined in SWS_Dcm_00384 
As defined in 
[SWS_Dcm_01148] 
MemorySelection 
n/a 
From request 
⌋()  
[SWS_Dcm_00387] ⌈ When sending a positive response to UDS Service 0x19 with 
subfunction 0x04 or 0x18 and DTCSnapshotRecordNumber=0xFF, the Dcm module 
shall use the following data in the response message:  
Parameter name 
Value in Subservice 0x04 
Value in Subservice 0x18 
DTCAndStatusRecor
d 
DTC from the request, statusOfDTC 
according to SWS_Dcm_00383 
DTC from the request, 
statusOfDTC according to 
[SWS_Dcm_01147] 
DTCSnapshotRecord
Number 
The DTCSnapshotRecordNumber is 
contained in the output buffer from the 
Dem_DcmGetFreezeFrameDataByD
TC() call. see SWS_Dcm_00385 
The DTCSnapshotRecordNumber 
is contained in the output buffer 
from the 
Dem_DcmGetFreezeFrameData
ByDTC() call. see 
[SWS_Dcm_01149] 
DTCSnapshotRecord
NumberOfIdentifiers/ 
DTCSnapshotRecord 
As defined in SWS_Dcm_00385  
As defined in [SWS_Dcm_01149] 
MemorySelection 
n/a 
From request 
⌋()  
[SWS_Dcm_00383]  ⌈ When responding to UDS Service 0x19 with subfunction 
0x04, the DCM module shall obtain the status of the DTC by calling 
Dem_DcmGetStatusOfDTC() with the following parameters: 
DTC: DTC from the request 
DTCOrigin: DEM_DTC_ORIGIN_PRIMARY_MEMORY⌋(SRS_Diag_04010, 
SWS_BSW_04058)

<!-- page 120 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
120 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01147]⌈ When responding to UDS Service 0x19 with subfunction 
0x18, the Dcm module shall obtain the status of the DTC by calling 
Dem_DcmGetStatusOfDTC() with the following parameters: 
DTC: DTC from the request 
DTCOrigin: Memory Selection from request⌋(SRS_Diag_04010, 
SWS_BSW_04058) 
[SWS_Dcm_00384] ⌈ Upon reception of UDS Service 0x019 with subfunction 0x04 
and DTCSnapshotRecordNumber not 0xff, DCM module shall obtain the 
“DTCSnapshotRecordNumberOfIdentifiers” and the FreezeFrame  by calling 
Dem_DcmGetFreezeFrameDataByDTC() with the following parameter values: 
DTC: DTCMaskRecord from the request in UDS format 
DTCOrigin: DEM_DTC_ORIGIN_PRIMARY_MEMORY 
RecordNumber: DTCSnapshotRecordNumber from the request⌋(SRS_Diag_04010, 
SWS_BSW_04058)  
[SWS_Dcm_01148]⌈ Upon reception of UDS Service 0x019 with subfunction 0x18 
and DTCSnapshotRecordNumber not 0xff, Dcm module shall obtain the 
“DTCSnapshotRecordNumberOfIdentifiers” and the FreezeFrame  by calling 
Dem_DcmGetFreezeFrameDataByDTC() with the following parameter values: 
DTC: DTCMaskRecord from the request in UDS format 
DTCOrigin: Memory Selection from requestRecordNumber: 
DTCSnapshotRecordNumber from the request⌋(SRS_Diag_04010, 
SWS_BSW_04058) 
[SWS_Dcm_00385] ⌈ Upon reception of UDS Service 0x19 with subfunction 0x04 
and DTCSnapshotRecordNumber 0xff, the DCM module shall cycle through all 
FreezeFrame numbers from 0x00 to 0xfe and obtain the corresponding 
“DTCSnapshotRecordNumberOfIdentifiers” and FreezeFrame by calling 
Dem_DcmGetFreezeFrameDataByDTC() with the following parameter values: 
DTC: DTCMaskRecord from the request in UDS format 
DTCOrigin: DEM_DTC_ORIGIN_PRIMARY_MEMORY 
RecordNumber: value from 0x00 -> 0xFE⌋(SRS_Diag_04010, SWS_BSW_04058)  
[SWS_Dcm_01149]⌈ Upon reception of UDS Service 0x19 with subfunction 0x18 
and DTCSnapshotRecordNumber 0xff, the Dcm module shall cycle through all 
FreezeFrame numbers from 0x00 to 0xfe and obtain the corresponding 
“DTCSnapshotRecordNumberOfIdentifiers” and FreezeFrame by calling 
Dem_DcmGetFreezeFrameDataByDTC() with the following parameter values: 
DTC: DTCMaskRecord from the request in UDS format 
DTCOrigin: Memory Selection from request 
RecordNumber: value from 0x00 -> 0xFE⌋(SRS_Diag_04010, SWS_BSW_04058)

<!-- page 121 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
121 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00441] ⌈ The DCM module shall obtain the size of the data returned 
by DEM in Dem_DcmGetFreezeFrameDataByDTC()call by using 
Dem_DcmGetSizeOfFreezeFrameByDTC().⌋(SRS_Diag_04010, 
SWS_BSW_04079)  
To get the size of all FreezeFrame data, the DCM module call 
Dem_DcmGetSizeOfFreezeFrameByDTC()with RecordNumber set to 0xFF. 
[SWS_Dcm_01220]⌈ If Dem_DcmGetFreezeFrameDataByDTC() returns 
DEM_GET_FFDATABYDTC_WRONG_DTC, the Dcm shall send a NRC 0x31 
(Request out of Range)⌋() 
[SWS_Dcm_01221]⌈ If Dem_DcmGetFreezeFrameDataByDTC() returns 
DEM_GET_FFDATABYDTC_WRONG_DTCORIGIN, the Dcm shall send a NRC 
0x31 (Request out of Range).⌋() 
[SWS_Dcm_01222]⌈ If Dem_DcmGetFreezeFrameDataByDTC() returns 
DEM_GET_FFDATABYDTC_WRONG_RECORDNUMBER and if a single Extended 
Data Record is requested, the Dcm shall send a NRC 0x31 (Request out of 
Range).⌋() 
[SWS_Dcm_01223]⌈ If Dem_DcmGetFreezeFrameDataByDTC() returns 
DEM_RECORD_WRONG_NUMBER and  if multiple Extended Data Record is 
requested, the Dcm shall proceed with the next record.⌋() 
[SWS_Dcm_01224]⌈ If at least one of the requested extended data is supported, 
the Dcm shall send a positive response. Otherwise the Dcm shall send a NRC 0x31 
(Request out of Range).⌋() 
[SWS_Dcm_01225]⌈ If Dem_DcmGetFreezeFrameDataByDTC() returns 
DEM_GET_FFDATABYDTC_PENDING, the Dcm shall call again 
Dem_DcmGetFreezeFrameDataByDTC() API in next Dcm_MainFunction() 
call.⌋() 
[SWS_Dcm_01246]⌈ If Dem_DcmGetSizeOfFreezeFrameByDTC() returns 
DEM_GETSIZEBYDTC_WRONG_DTC, the Dcm shall  send a NRC 0x31 (Request 
out of Range).⌋() 
[SWS_Dcm_01247]⌈ If Dem_DcmGetSizeOfFreezeFrameByDTC() returns 
DEM_GETSIZEBYDTC_WRONG_DTCORIGIN, the Dcm shall send a NRC 0x31 
(Request out of Range).⌋()

<!-- page 122 -->

| Parameter name                                                | Value                                                                        |
| ------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| DTCStoredDataRecordNumber                                     | DTCStoredDataRecordNumber from request (0x00)                                |
| DTCAndStatusRecord                                            | DTC according to [SWS Dcm 01193], _ _ statusOfDTC according to SWS Dcm 00389 |
| DTCStoredDataRecordNumberOfIdentif iers / DTCStoredDataRecord | _ _ As defined in SWS Dcm 00388 _ _                                          |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
122 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01248]⌈ If Dem_DcmGetSizeOfFreezeFrameByDTC() returns 
DEM_GETSIZEBYDTC_WRONG_RECNUM, the Dcm shall send a NRC 0x31 
(Request out of Range).⌋() 
[SWS_Dcm_01249]⌈ If Dem_DcmGetSizeOfFreezeFrameByDTC() returns 
DEM_GETSIZEBYDTC_PENDING, the Dcm shall call again  
Dem_DcmGetSizeOfFreezeFrameByDTC() API in next Dcm_MainFunction 
call⌋() 
 
7.4.2.5.8 Subfunction 0x05  
 
UDS Service 0x19 with subfunction 0x05 allows an external tester to request 
FreezeFrame information for a specific FreezeFrame record number.  The service 
request contains parameter: 
 DTCStoredDataRecordNumber 
 
Due to DEM limitation, the diagnostic service $19 05 is limited to the OBD legislative 
freeze frame. 
[SWS_Dcm_00632] ⌈ On reception of service 0x19 with subfunction 0x05, if  the 
record number of the diagnostic request is different from 0x00, the DCM module 
shall send a negative response with NRC 0x31 (request out of range).⌋()  
[SWS_Dcm_00574] ⌈ When sending a positive response to UDS Service 0x19 with 
subfunction 0x05 and DTCStoredDataRecordNumber is 0x00, the DCM module shall 
use the following data in the response message: 
Parameter name 
Value 
DTCStoredDataRecordNumber 
DTCStoredDataRecordNumber from request (0x00) 
DTCAndStatusRecord 
DTC according to [SWS_Dcm_01193], 
statusOfDTC according to SWS_Dcm_00389 
DTCStoredDataRecordNumberOfIdentif
iers / DTCStoredDataRecord 
As defined in SWS_Dcm_00388 
⌋()  
 
 [SWS_Dcm_00388] ⌈ When responding to UDS Service 0x19 with subfunction 
0x05 and  DTCStoredDataRecordNumber is 0x00, the Dcm shall compose the OBD 
Freezeframe by looping all DcmDspPid and collecting all DcmDspPidData which 
are configured for service 0x02 by calling 
Dem_DcmReadDataOfOBDFreezeFrame() for the Data Element. The Dcm shall 
compose the DidId by adding 0xF400 to the Pid, and calculate padding and 
supported informations.⌋(SRS_Diag_04010, SWS_BSW_04058) 
[SWS_Dcm_01193]⌈ When responding to UDS Service 0x19 with subfunction 0x05 
and DTCStoredDataRecordNumber is 0x00, the Dcm shall call 
Dem_DcmGetDTCOfOBDFreezeFrame() with FrameNumber 0x00 and DTCFormat 
DEM_DTC_FORMAT_UDS to retrieve the DTC of the provided FreezeFrame.⌋()

<!-- page 123 -->

| Parameter name            | Value                                                                                                          |
| ------------------------- | -------------------------------------------------------------------------------------------------------------- |
| DTCStatusAvailabilityMask | DTCStatusAvailabilityMask (see SWS Dcm 00007)                                                                  |
| DTCAndStatusRecord        | _ _ The DTC is obtained according to SWS Dcm 00466, the _ _ StatusOfDtc is obtained according to SWS Dcm 00393 |

|            | reportFirstTe stFailedDTC | reportFirstConfir medDTC   | reportMostRe centTestFaile dDTC | reportMostRece ntConfirmedDTC |
| ---------- | ------------------------- | -------------------------- | ------------------------------- | ----------------------------- |
|            | 0x0B                      | 0x0C                       | 0x0D                            | 0x0E                          |
| DTCRequest | DEM FIRST _ _ FAILED DTC  | DEM FIRST _ _ DET CONFIRME | DEM MOST R _ _ ECENT            | DEM MOST RE _ _ C             |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
123 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00389] ⌈ When responding to UDS Service 0x19 with subfunction 
0x05 and DTCStoredDataRecordNumber is 0x00, the DCM module shall obtain the 
status of the DTC by calling Dem_DcmGetStatusOfDTC() with the following 
parameters: 
DTC: DTC as defined in SWS_Dcm_00388 
DTCOrigin: DEM_DTC_ORIGIN_PRIMARY_MEMORY⌋(SRS_Diag_04010, 
SWS_BSW_04058)  
 
 
 
 
 
7.4.2.5.9 Subfunctions 0x0B, 0x0C, 0x0D and 0x0E  
 
An external test tool may request an ECU to report DTCs and the associated status, 
matching a by the tester defined occurrence criterion, by sending a UDS Service 
request 0x19 including one of the following subfunctions 0x0B, 0x0C, 0x0D, 0x0E.   
[SWS_Dcm_00392]  ⌈ When sending a positive response to UDS Service 0x19 
with subfunction 0x0B, 0x0C, 0x0D or 0x0E, the DCM module shall use the following 
data in the response message:  
Parameter name 
Value 
DTCStatusAvailabilityMask 
DTCStatusAvailabilityMask (see SWS_Dcm_00007) 
DTCAndStatusRecord 
The DTC is obtained according to SWS_Dcm_00466, the 
StatusOfDtc is obtained according to SWS_Dcm_00393 
⌋()  
 [SWS_Dcm_00393] ⌈ For the purpose of responding to UDS Service 0x19 with 
subfunctions 0x0B, 0x0C, 0x0D or 0x0E, the DCM module shall obtain the 
StatusOfDtc by calling Dem_DcmGetStatusOfDTC() with the following parameter 
values: 
DTC: the DTC value as defined in SWS_Dcm_00466 
DTCOrigin: DEM_DTC_ORIGIN_PRIMARY_MEMORY⌋(SRS_Diag_04010, 
SWS_BSW_04058)  
[SWS_Dcm_00466] ⌈ For the purpose of responding to UDS Service 0x19 with 
subfunctions 0x0B, 0x0C, 0x0D or 0x0E, the DCM shall obtain the DTC with 
Dem_DcmGetDTCByOccurrenceTime() using the parameter values of the 
following table: 
 
reportFirstTe
stFailedDTC 
reportFirstConfir
medDTC 
reportMostRe
centTestFaile
dDTC 
reportMostRece
ntConfirmedDTC 
 
0x0B 
0x0C 
0x0D 
0x0E 
DTCRequest 
DEM_FIRST_ 
FAILED_DTC 
DEM_FIRST_ 
DET_CONFIRME
DEM_MOST_R
ECENT_ 
DEM_MOST_RE
C_

<!-- page 124 -->

| Parameter name           | Value                                                                                                   |
| ------------------------ | ------------------------------------------------------------------------------------------------------- |
| DTC                      | The DTC is obtained according from the call to Dem DcmGetNextFilteredDTCAndFDC()                        |
| DTCFaultDetectionCounter | _ The DTCFaultDetectionCounter is obtained according from the call to Dem DcmGetNextFilteredDTCAndFDC() |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
124 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
D_DTC 
FAILED_DTC 
DET_CONFIRME
D_DTC 
⌋(SRS_Diag_04010)  
 
[SWS_Dcm_00766] ⌈If the Dcm received DEM_OCCURR_NOT_AVAILABLE by 
calling Dem_DcmGetDTCByOccurrenceTime it shall response with a positive and 
empty response⌋() 
7.4.2.5.10 Subfunction 0x14 
 
An external test tool may request an ECU to report the FaultDetectionCounter for all 
DTCs with a “Prefailed” status, by sending a UDS Service request 0x19 with 
subfunction 0x14. 
[SWS_Dcm_00464] ⌈ When sending a positive response to UDS Service 0x19 with 
subfunction 0x14,  the DCM module shall use the following data in the response 
message: 
Parameter name 
Value 
DTC 
The DTC is obtained according from the call to 
Dem_DcmGetNextFilteredDTCAndFDC() 
DTCFaultDetectionCounter 
The DTCFaultDetectionCounter is obtained according from 
the call to Dem_DcmGetNextFilteredDTCAndFDC() 
⌋(SRS_Diag_04010)  
[SWS_Dcm_00465] ⌈ When responding to UDS Service 0x19 with subfunctions 
0x14, the DCM module shall obtain the DTCFaultCounter of every DTCs with status 
“prefailed” by repeatedly calling Dem_DcmGetNextFilteredDTCAndFDC() after 
having configured the filter with Dem_DcmSetDTCFilter() using the parameter 
values of the following table: 
DTCStatusMask 
0x00 
DTCKind 
DEM_DTC_KIND_ALL_DTCS 
DTCFormat 
DEM_DTC_FORMAT_UDS 
DTCOrigin 
PRIMARY_MEMORY 
FilterWithSeverity 
NO 
DTCSeverityMask 
Not relevant 
FilterForFaultDetectionCounter 
YES 
⌋(SRS_Diag_04010, SWS_BSW_04058)  
[SWS_Dcm_00681] ⌈ The DCM module shall obtain the number of records that will 
be found using Dem_DcmGetNextFilteredDTCAndFDC() by using 
Dem_DcmGetNumberOfFilteredDTC().⌋()  
[SWS_Dcm_00519] ⌈ The calls to Dem_DcmSetDTCFilter() with parameter 
FilterForFaultDetectionCounter set to YES shall be done in the context of the 
Dcm_MainFunction()⌋(SRS_Diag_04010)

<!-- page 125 -->

| Parameter name              | Value                                                             |
| --------------------------- | ----------------------------------------------------------------- |
| FunctionalGroupIdentifier   | 0x33                                                              |
| DTCStatusAvailabilityMask   | Dem DcmGetDTCStatusAvailabilityMask (see _ [SWS Dcm 00007] )      |
| DTCSeverityAvailabilityMask | _ _ Dem DcmGetDTCSeverityAvailabilityMask _ (see [SWS Dcm 01127]) |
| DTCFormatIdentifier         | _ _ Dem DcmGetTranslationType (limited to _ values 0x04 and 0x02) |
| DTCAndSeverityRecord        | As defined in [SWS Dcm 01130]                                     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
125 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
This allows the implementation to calculate the total size of the response before 
cycling through the DTCs.  
 
When using paged buffer mechanism, in some case, it’s possible that the number of 
DTC matching the filter change between the calculation of the total size, needed for 
the first page transmission, and the sending of the further pages. For this reason, the 
requirement SWS_Dcm_00587 and SWS_Dcm_00588 shall be considered for the 
implementation of this subservice. 
[SWS_Dcm_01232]⌈ If Dem_DcmGetNextFilteredDTCAndFDC() returns 
DEM_FILTERED_NO_MATCHING_ELEMENT and at least one matching element 
could be retrieved before, the Dcm shall send a positive response including these 
data elements.⌋() 
[SWS_Dcm_01233]⌈ If Dem_DcmGetNextFilteredDTCAndFDC() returns 
DEM_FILTERED_NO_MATCHING_ELEMENT and no matching element could be 
retrieved before, the Dcm shall send a positive response only for service and  
subservice.⌋() 
 
7.4.2.5.11  Subfunction 0x42 
 
UDS Service 0x19 with subfunction 0x42 requests WWH OBD DTCs matching a 
DTC status mask a severity mask record.  The service request contains the following 
parameters: 
 
• 
FunctionalGroupIdentifier  
• 
DTCSeverityMask 
• 
DTCStatusMask 
[SWS_Dcm_01128]⌈ The Dcm shall reject request messages for subFunction 0x42 
with FunctionalGroupIdentifier unequal to 0x33 by returning NRC 0x31 
(RequestOutOfRange)⌋() 
[SWS_Dcm_01129]⌈ When sending a positive response to UDS Service 0x19 with 
subfunction 0x42, the Dcm module shall use the following data in the response 
message:  
Parameter name 
Value 
FunctionalGroupIdentifier   
0x33 
DTCStatusAvailabilityMask 
Dem_DcmGetDTCStatusAvailabilityMask (see 
[SWS_Dcm_00007] ) 
DTCSeverityAvailabilityMask    Dem_DcmGetDTCSeverityAvailabilityMask 
(see [SWS_Dcm_01127]) 
DTCFormatIdentifier 
Dem_DcmGetTranslationType (limited to 
values 0x04 and 0x02) 
DTCAndSeverityRecord 
As defined in [SWS_Dcm_01130]

<!-- page 126 -->

| Parameter name                  | Value                                            |
| ------------------------------- | ------------------------------------------------ |
| DTCStatusMask                   | DTCStatusMask from request (see [SWS Dcm 00700]) |
| DTCKind                         | _ _ DEM DTC KIND EMISSION REL DTCS               |
| DTCFormat                       | _ _ _ _ _ DEM DTC FORMAT UDS                     |
| DTCOrigin                       | _ _ _ PRIMARY MEMORY                             |
| FilterWithSeverity              | _ YES                                            |
| DTCSeverityMask                 | DTCSeverityMask from request                     |
| FilterForFaultDetectionCount er | NO                                               |

| Parameter name    | Value             |
| ----------------- | ----------------- |
| DTCSeverity       | DTCSeverity       |
| DTCHighByte (MSB) | DTC (high byte)   |
| DTCMiddleByte     | DTC (middle byte) |
| DTCLowByte        | DTC (low byte)    |
| statusOfDTC       | DTCStatus         |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
126 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
⌋() 
 
[SWS_Dcm_01130]⌈ When responding to UDS Service 0x19 with subfunction 
0x42, the Dcm module shall obtain the DTCAndSeverityRecords by repeatedly 
calling Dem_DcmGetNextFilteredDTCAndSeverity() after having configured 
the filter with Dem_DcmSetDTCFilter() using the parameter values of the 
following table:  
Parameter name 
Value 
DTCStatusMask 
DTCStatusMask from request (see 
[SWS_Dcm_00700]) 
DTCKind 
DEM_DTC_KIND_EMISSION_REL_DTCS 
DTCFormat 
DEM_DTC_FORMAT_UDS 
DTCOrigin 
PRIMARY_MEMORY 
FilterWithSeverity 
YES 
DTCSeverityMask 
DTCSeverityMask from request 
FilterForFaultDetectionCount
er 
NO 
⌋(SRS_Diag_04010) 
[SWS_Dcm_01131]⌈ The return values of 
Dem_DcmGetNextFilteredDTCAndSeverity shall be filled as follows: 
Parameter name 
Value 
DTCSeverity         
DTCSeverity 
DTCHighByte (MSB)   
DTC (high byte) 
DTCMiddleByte 
DTC (middle byte) 
DTCLowByte 
DTC (low byte) 
statusOfDTC 
DTCStatus 
⌋(SRS_Diag_04010)  
Note: The Dcm module can get an indication of the number of records that will be 
found using Dem_DcmGetNextFilteredDTCAndSeverity() by using 
Dem_DcmGetNumberOfFilteredDTC(). 
 
7.4.2.6 Service 0x22 - ReadDataByIdentifier 
[SWS_Dcm_00253] ⌈ The DCM module shall implement the UDS Service 
ReadDataByIdentifier (0x22)⌋()  
With UDS Service 0x22, the tester can request the value of one or more DIDs.

<!-- page 127 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
127 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00438] ⌈On reception of the UDS Service ReadDataByIdentifier 
(0x22) , for every requested DID the DCM module shall check if the DID is supported 
(see configuration parameter DcmDspDid and DcmDspDidRange) If none of the 
requested DIDs is supported, the DCM module shall send NRC 0x31 (Request out of 
range).⌋()  
 
[SWS_Dcm_00651] ⌈On reception of the UDS Service ReadDataByIdentifier 
(0x22) with DID in the range 0xF200 to 0xF3FF, the Dcm module shall check if the 
DID can be dynamically defined (the DcmDspDidInfo it references has the 
DcmDspDidDynamicallyDefined set to true). If yes, if this DID has not been 
dynamically defined yet by calls to the DynamicallyDefineDataIdentifier (0x2C) 
service, i.e. it has no data sources defined, the Dcm module shall send NRC 0x31 
(Requestout of range)⌋()  
[SWS_Dcm_00652] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22) with DID in the range 0xF200 to 0xF3FF, if verification has been successfully 
done (see SWS_Dcm_00651) and the dynamic DID has been defined with a DID 
source (see SWS_Dcm_00646), the DCM module shall use the configuration of this 
DID source to read the data.⌋()  
[SWS_Dcm_00864] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22) with DID in the range 0xF200 to 0xF3FF, if verification has been successfully 
done (see SWS_Dcm_00651) and the dynamic DID has been defined with a DID 
source (see SWS_Dcm_00646), the DCM module shall do the session, security and 
mode dependencies checks for all source DIDs in case the configuration parameter 
DcmDspDDDIDcheckPerSourceDID is set to TRUE. ⌋() 
[SWS_Dcm_00865] ⌈ In case the configuration parameter 
DcmDspDDDIDcheckPerSourceDID is set to FALSE, there is no session, security 
or mode dependencies check for the source DIDs. ⌋() 
Note: In case there is a need to validate the session or security dependencies 
always, the DDDID should be cleared by any security and session transitions.  
[SWS_Dcm_00653] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22) with DID in the range 0xF200 to 0xF3FF, if verification has been successfully 
done (see SWS_Dcm_00651) and the dynamic DID has been defined with a 
memory address (see SWS_Dcm_00646), the DCM module shall use the callout 
Dcm_ReadMemory to read the data.⌋()  
 
[SWS_Dcm_00561] ⌈ If a DID is set as unused (DcmDspDidUsed set to FALSE), 
the DCM shall consider the DID as not supported (according to 
SWS_Dcm_00438)⌋()

<!-- page 128 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
128 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00433] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22), for every requested DID the DCM module shall check if the DID has a Read 
access configured (see configuration parameter DcmDspDidRead in 
DcmDspDidInfo). If none of the DID has a Read access, the DCM module shall 
send NRC 0x31 (Request out of range).⌋()  
[SWS_Dcm_00434] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22), for every requested DID the DCM module shall check if the DID can be read 
in the current session (see configuration parameter DcmDspDidReadSessionRef). 
If none of the DID can be renden in the current session, the DCM module shall send 
a NRC 0x31 (Request out of Range).⌋()  
[SWS_Dcm_00435] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22), for every requested DID the DCM module shall check if the DID can be read 
in the current security level (see configuration parameter 
DcmDspDidReadSecurityLevelRef). If not, the DCM module shall send NRC 0x33 
(Security access denied).⌋()  
[SWS_Dcm_00819] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22), for every requested DID the DCM module shall check if the DID can be read 
in the current mode condition (according to the configuration parameter 
DcmDspDidReadModeRuleRef). If not, the DCM module shall send the calculated 
negative response of the referenced DcmModeRule.⌋()  
[SWS_Dcm_00440] ⌈ If the requested DID references other DID using 
DcmDspDidRef, the DCM module shall process the verification and the reading of 
every referenced DID and concatenate the response data without any gaps based on 
the sequence in the configuration.⌋()  
[constr_6022]{OBSOLETE} DcmDspDid container shall either have a 
DcmDspDidPidRef parameter, a DcmDspDidInfotypeRef parameter, 
DcmDspDidRef parameters or DcmDspDidSignal containers, but not a 
combination of several types.⌋() 
 
[constr_6023] DcmDspDidRef shall not reference the same DID reference twice ⌈ 
DcmDspDid container shall not include the same DcmDspDidRef parameters more 
than once. ⌋() 
7.4.2.6.1 Non-OBD DID

<!-- page 129 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
129 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00578] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22), for every requested DID outside the OBD range (F400-F8FF), after all 
verification (see SWS_Dcm_00433, SWS_Dcm_00434 and SWS_Dcm_00435), If 
the data is configured as a “ECU signal” of the IoHwAb (parameter 
DcmDspDataUsePort), the DCM shall call the Api 
IoHwAb_Dcm_Read<EcuSignalName >() (parameter DcmDspDataReadEcuSignal) 
to get the Data. In this case, the requirements SWS_Dcm_00439, SWS_Dcm_00436 
and SWS_Dcm_00437 shall not apply.⌋()  
[SWS_Dcm_00439] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22), for every requested DID outside the OBD range (F400-F8FF), the DCM 
module shall request the application if the DID can be read by calling the configured 
function (if parameter DcmDspDataUsePort set to USE_DATA_SYNCH_FNC or 
USE_DATA_ASYNCH_FNC or USE_DATA_ASYNCH_FNC_ERROR; see 
configuration parameter DcmDspDataConditionCheckReadFnc) on each data of 
the DID or call the associated ConditionCheckRead operation (if parameter 
DcmDspDataUsePort set to USE_DATA_SYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR). If not (one function returns 
E_NOT_OK) , the DCM module shall send a negative response with NRC set to 
value from the parameter “ErrorCode” of DcmDspDataConditionCheckReadFnc 
function or ConditionCheckRead operation.⌋()  
[SWS_Dcm_00436] ⌈On reception of the UDS Service ReadDataByIdentifier 
(0x22), for every requested DID outside the OBD range (F400-F8FF), the DCM 
module shall for each signal (DcmDspDidSignal) with a dynamic data length 
(DcmDspDataType is set to UINT8_DYN):  call either the configured function 
DcmDspDataReadDataLengthFnc (if parameter DcmDspDataUsePort set to 
USE_DATA_SYNCH_FNC or USE_DATA_ASYNCH_FNC or 
USE_DATA_ASYNCH_FNC_ERROR) or the associated ReadDataLength operation 
(if parameter DcmDspDataUsePort set to USE_DATA_SYNCH_CLIENT_SERVER 
or USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR) to get the data length in 
byte.⌋()

<!-- page 130 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
130 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00437] ⌈ After all verification (see SWS_Dcm_00433, 
SWS_Dcm_00434, SWS_Dcm_00435 and SWS_Dcm_00436) the DCM module 
shall get for every requested DID outside the OBD range (F400-F8FF), all the data 
values by calling all the configured function (if parameter DcmDspDataUsePort set 
to USE_DATA_SYNCH_FNC or USE_DATA_ASYNCH_FNC or 
USE_DATA_ASYNCH_FNC_ERROR; see configuration parameter 
DcmDspDataReadFnc) or call all the associated ReadData operations (if parameter 
DcmDspDataUsePort set to USE_DATA_SYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR) or read all the associated 
SenderReceiver interfaces (if parameter DcmDspDataUsePort set to 
USE_DATA_SENDER_RECEIVER or to 
USE_DATA_SENDER_RECEIVER_AS_SERVICE).⌋()  
[SWS_Dcm_00560] ⌈ If the data is configured  as a BlockId of the NvRam 
(parameter DcmDspDataUsePort), the DCM shall call the Api NvM_ReadBlock() with 
the BlockId (parameter DcmDspDataBlockIdRef) ⌋() 
Note : For more information, refer to [10]. 
[SWS_Dcm_00638] ⌈ To serialize the required AUTOSAR data types (signed- and 
unsigned integer) into the response message of ReadDataByIdentifier responses the 
target endianness configured in DcmDspDataEndianness shall be considered for 
DcmDspData elements having DcmDspDataUsePort set to 
{USE_DATA_SENDER_RECEIVER, 
USE_DATA_SENDER_RECEIVER_AS_SERVICE, USE_ECU_SIGNAL}. In case 
DcmDspDataEndianness is not present, the DcmDspDataDefaultEndianness 
shall be used instead.⌋()  
7.4.2.6.2 OBD DID 
[SWS_Dcm_00481] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22), for every requested DID inside the OBD range (F400-F4FF), the Dcm module 
shall get the DID value as defined for OBD Service $01 (see [SWS_Dcm_00407], 
[SWS_Dcm_00408],  [SWS_Dcm_00943], [SWS_Dcm_00621], 
[SWS_Dcm_00622], [SWS_Dcm_00623], [SWS_Dcm_00944] and 
[SWS_Dcm_00718] ), if DcmDspEnableObdMirror is set to true.⌋()  
[SWS_Dcm_00482] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22), for every requested DID inside the OBD Monitor range (F600-F6FF), the 
DCM module shall get the DID value as defined for OBD Service $06 (see 
[SWS_Dcm_00957], [SWS_Dcm_00958], [SWS_Dcm_00945] and  
[SWS_Dcm_00956])⌋()

<!-- page 131 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
131 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00483] ⌈ On reception of the UDS Service ReadDataByIdentifier 
(0x22), for every requested DID inside the OBD InfoType range (F800-F8FF), the 
Dcm module shall get the DID value as defined for OBD Service $09 (see 
[SWS_Dcm_00422], [SWS_Dcm_00423] and [SWS_Dcm_00949] without including 
the number of data items within the response, if DcmDspEnableObdMirror is set to 
true.⌋()  
[SWS_Dcm_01195]⌈ If DcmDspEnableObdMirror is set to true, an explicitly 
configured DID inside the OBD range (F400-F4FF) and the OBD InfoType range 
(F800-F8FF) shall use the UDS interface.⌋() 
[SWS_Dcm_01197]⌈ If DcmDspEnableObdMirror is set to False, all requests 
within the OBD DID range shall use the UDS interface.⌋()

<!-- page 132 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
132 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Service 0x24 - ReadScalingDataByIdentifier 
[SWS_Dcm_00258] ⌈ The DCM module shall implement the UDS Service 
ReadScalingDataByIdentifier (0x24)⌋()  
To obtain scaling information, the tester can invoke UDS Service 0x24 with the 2-
byte DID as parameter. 
The configuration of the DCM contains for each configured DID: 
 The 2-byte DID (see configuration parameter DcmDspDidIdentifier) 
 For every data of the DID : 
 The function GetScalingInformation (see configuration parameters 
DcmDspDataGetScalingInfoFnc and DcmDspDataUsePort) 
 The length of the ScalingInfo returned by the GetScalingInformation 
function (see configuration parameter DcmDspDataScalingInfoSize) 
[SWS_Dcm_00394] ⌈ On reception of a request for UDS Service 
ReadScalingByIdentifier, the DCM module shall call every function 
Xxx_GetScalingInformation() configured for everay data of the DID received 
in the request and return the data received in the response⌋()  
7.4.2.7 Service 0x27 - SecurityAccess  
[SWS_Dcm_00252] ⌈ The DCM module shall implement the UDS Service 
SecurityAccess (0x27)⌋(SWS_BSW_04005)  
The purpose of this service is to provide a means to access data and/or diagnostic 
services, which have restricted access for security, emissions, or safety reasons. 
[SWS_Dcm_00321] ⌈ If the request length is correct, the DSP submodule shall 
check if the requested subfunction value (access type) is configured in the ECU (see 
configuration parameter DcmDspSecurityLevel). If the requested subfunction value 
is not configured, the DSP submodule shall trigger a negative response with NRC 
0x12 (SubFunction not supported).⌋()  
[SWS_Dcm_00323] ⌈ If the requested subfunction value is configured and a 
service with subfunction type “requestSeed “(= odd value) has been received and if 
the requested access type is already active (see Dcm_GetSecurityLevel()), the 
DSP submodule shall set the seed content to 0x00.⌋()  
[SWS_Dcm_00324] ⌈In the other case than the one described in [SWS_Dcm_00323 
(access type is not active or “send key” request), if DcmDspSecurityUsePort is set 
to USE_ASYNCH_CLIENT_SERVER, the  DSP submodule shall call the configured 
operation Xxx_GetSeed() (in case “request seed” is received) or Xxx_CompareKey() 
(in case “send key” is received).⌋()

<!-- page 133 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
133 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00862] ⌈ On reception of the UDS Service SecurityAccess (0x27) with 
subfunction type “requestSeed” and if the requested access type is not already 
active, the DCM module shall request a seed by calling the configured 
Xxx_GetSeed() function (if the configuration parameter DcmDspSecurityUsePort is 
set to USE_ASYNCH_FNC, refer to configuration parameter 
DcmDspSecurityGetSeedFnc). ⌋() 
Note : If the static seed mechanism is used, the processing needs to be done by the 
application implementing the Xxx_GetSeed() and Xxx_CompareKey() functions. 
[SWS_Dcm_00863] ⌈ On reception of the UDS Service SecurityAccess (0x27 with 
subfunction type “sendKey”, if the requested access type is not already active and if 
the “request seed” for the related access type was executed successfully, the DCM 
module shall request the result of a key comparison by calling the configured 
Xxx_CompareKey() function (if the configuration parameter 
DcmDspSecurityUsePort is set to USE_ASYNCH_FNC, refer to configuration 
parameter DcmDspSecurityCompareKeyFnc). ⌋() 
 
The following list gives as an example, which errors can be detected by the security 
access service and stored in the error code information: 
 RequestSequenceError (NRC 0x24), when invalid access type is send at 
“send key”, 
 RequiredTimeDelayNotExpired (NRC 0x37), when time delay is active (see 
configuration parameter DcmDspSecurityDelayTime), 
 ExeedNumberOfAttempts (NRC 0x36), when number of attempts to get 
security access exceeds (see configuration parameter 
DcmDspSecurityNumAttDelay), and 
 InvalidKey (NRC 0x35), when invalid key is send at “send key”. 
[SWS_Dcm_00325] ⌈ If the operation CompareKey()returns E_OK, the DSP 
submodule shall set the new access type with  
DslInternal_SetSecurityLevel()(see the conversion formula given in 
[SWS_Dcm_00754]).⌋()

<!-- page 134 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
134 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.4.2.8 Service 0x28 – CommunicationControl 
[SWS_Dcm_00511] ⌈ The DCM module shall implement the 
CommunicationControl (service 0x28) of the Unified Diagnostic Services.⌋()  
 
[SWS_Dcm_00512] ⌈ On invocation of the sent confirmation function of the UDS 
Service CommunicationControl (0x28) from DSD with the subnet parameter of the 
request equal to 0x00, the DCM shall do for each NetworkHandle (see 
DcmDspAllComMChannelRef) which is configured in 
DcmDspComControlAllChannel: 
1) trigger the mode switch Dcm_CommunicationControl_<Network> 
ModeDeclarationGroupPrototype to the mode corresponding the 
communicationType  and controlType parameter from the 
CommunicationControl request. 
2) call the Api BswM_Dcm_CommunicationMode_CurrentState 
  with the parameters NetworkHandleType and Dcm_CommunicationModeType 
corresponding to the communicationType  and controlType parameter from the 
CommunicationControl request (see Dcm_CommunicationModeType definition).⌋()  
 
[SWS_Dcm_00785] ⌈On invocation of the sent confirmation function of the UDS 
Service CommunicationControl (0x28) from DSD with the subnet parameter of the 
request equal to 0x0F(CommunicationControl on the network which request is 
received on), the DCM shall do for the NetworkHandle (see 
DcmDslProtocolComMChannelRef) of the current received 
DcmDslProtocolRxPduRef: 
1) trigger the mode switch Dcm_CommunicationControl_<Network> 
ModeDeclarationGroupPrototype to the mode corresponding to the 
communicationType  and controlType parameter from the 
CommunicationControl request. 
2) call the Api BswM_Dcm_CommunicationMode_CurrentState with the 
parameters NetworkHandleType and Dcm_CommunicationModeType  
corresponding to the communicationType  and controlType parameter from 
the CommunicationControl request (see Dcm_CommunicationModeType 
definition)⌋()  
 
[SWS_Dcm_00786] ⌈On invocation of the sent confirmation function of the UDS 
Service CommunicationControl (0x28) from DSD with the subnet parameter of the 
request between 0x01 and  0x0E, the DCM shall check if the received subnet 
parameter (see DcmDspSubnetNumber) is supported. In case it is not supported a 
NegativeResponse code 0x31 shall be sent. In case it is supported the DCM shall do 
for the corresponding NetworkHandle (see DcmDspSpecificComMChannelRef) of 
the received subnet parameter (see DcmDspSubnetNumber): 
1) trigger the mode switch Dcm_CommunicationControl_<Network> 
ModeDeclarationGroupPrototype to the mode corresponding the 
communicationType  and controlType parameter from the 
CommunicationControl request.

<!-- page 135 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
135 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
2) call the Api BswM_Dcm_CommunicationMode_CurrentState the parameters 
NetworkHandleType and with Dcm_CommunicationModeType  corresponding 
the communicationType  and controlType parameter from the 
CommunicationControl request (see Dcm_CommunicationModeType 
definition) ⌋()  
 
For some use-cases the DCM may re-enable the CommunicationControl due to 
external changed mode conditions: 
 
[SWS_Dcm_00753] ⌈ In case that the referenced ModeRule (see 
ECUC_Dcm_00943 : ) is not fulfilled anymore for a NetworkHandle which is currently 
in a state other than DCM_ENABLE_RX_TX_NORM_NM, the Dcm shall: 
1) switch the mode group Dcm_CommunicationControl_<Network> 
ModeDeclarationGroupPrototype toDCM_ENABLE_RX_TX_NORM_NM 
2) call BswM_Dcm_CommunicationMode_CurrentState with the parameters 
NetworkHandleType set to the corresponding NetworkHandle of the network 
and RequestedCommunicationMode set to 
DCM_ENABLE_RX_TX_NORM_NM⌋()  
[SWS_Dcm_00860] ⌈ For a NetworkHandle which is currently in a state other than 
DCM_ENABLE_RX_TX_NORM_NM if the Dcm is transitioning to default session or 
upon any diagnostic session change where the new session does not support UDS 
Service CommunicationControl anymore, the Dcm shall: 
1) switch the mode group Dcm_CommunicationControl_<Network> 
ModeDeclarationGroupPrototype to DCM_ENABLE_RX_TX_NORM_NM 
2) call BswM_Dcm_CommunicationMode_CurrentState with the parameters 
NetworkHandleType set to the corresponding NetworkHandle of the network 
and RequestedCommunicationMode set to 
DCM_ENABLE_RX_TX_NORM_NM⌋()  
Note: the NetworkHandles to be considered are all ComM channels which are 
referenced from either DcmDspSpecificComMChannelRef, 
DcmDspAllComMChannelRef or 
DcmDspComControlSubNodeComMChannelRef. 
 
[SWS_Dcm_01077]⌈ If a CommunicationControl Request with the sub-function 
“enableRxAndDisableTxWithEnhancedAddressInformation” is received, the Dcm 
shall check the “nodeIdentification-Number” listed as 
DcmDspComControlSubNodeId and for the referenced network (see 
DcmDspComControlSubNodeComMChannelRef ), it shall do the followings: 
1) trigger the mode switch Dcm_CommunicationControl_<Network> 
ModeDeclarationGroupPrototype to the mode corresponding the 
communicationType  and controlType parameter from the 
CommunicationControl request. 
2) call the Api BswM_Dcm_CommunicationMode_CurrentState with the 
parameters NetworkHandleType and Dcm_CommunicationModeType 
corresponding to the communicationType  and controlType parameter from 
the CommunicationControl request (see Dcm_CommunicationModeType 
definition).

<!-- page 136 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
136 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
⌋() 
 
[SWS_Dcm_01078]⌈ The Dcm shall trigger a negative response with NRC 0x31 
(RequestOutOfRange), if a CommunicationControl Request with the sub-function 
“enableRxAndDisableTxWithEnhancedAddressInformation” and a 
"nodeIdentification-Number" which is not listed as DcmDspComControlSubNodeId 
is received.⌋() 
 
[SWS_Dcm_01079]⌈ If a CommunicationControl Request with the sub-function 
“enableRxAndTxWithEnhancedAddressInformation” is received, the Dcm shall check 
the “nodeIdentification-Number” listed as DcmDspComControlSubNodeId and for the 
referenced network (see DcmDspComControlSubNodeComMChannelRef ) it shall 
do the followings: 
1) trigger the mode switch Dcm_CommunicationControl_<Network> 
ModeDeclarationGroupPrototype to the mode corresponding the 
communicationType  and controlType parameter from the 
CommunicationControl request. 
2) call the Api BswM_Dcm_CommunicationMode_CurrentState with the 
parameters NetworkHandleType and Dcm_CommunicationModeType 
corresponding to the communicationType  and controlType parameter from 
the CommunicationControl request (see Dcm_CommunicationModeType 
definition).⌋() 
 
[SWS_Dcm_01080]⌈ The Dcm shall trigger a negative response with NRC 0x31 
(RequestOutOfRange), if a CommunicationControl Request with the sub-function 
“enableRxAndTxWithEnhancedAddressInformation” and a "nodeIdentification-
Number" which is not listed as DcmDspComControlSubNodeId is received.⌋() 
 
[SWS_Dcm_01081]⌈ If DcmDspComControlSubNodeUsed is set to FALSE the 
subsystem (DcmDspComControlSubNode) is not available in this configuration.⌋() 
  
[SWS_Dcm_01082]⌈ If DcmDspComControlSubNodeUsed is set to TRUE the 
subsystem (DcmDspComControlSubNode) is available in this configuration. ⌋()  
 
Note : Condition checks (i.e. NRC 22 checks) on CommunicationType and 
NetworkType as well as check of CommunicationType support (i.e. NRC 0x31 check 
for CommunicationType) are not directly supported by the Dcm. 
Supplier/manufacturer notifications can be used.

<!-- page 137 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
137 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
7.4.2.9 Service 0x2A - ReadDataByPeriodicIdentifier  
[SWS_Dcm_00254]⌈ The DSP submodule shall implement the UDS Service 
ReadDataByPeriodicIdentifier (0x2A)⌋()  
[SWS_Dcm_01093]⌈ On reception of the UDS Service 
ReadDataByPeriodicIdentifier (0x2A), the Dcm module shall check the request 
minimum length. If length of the request is wrong, the Dcm module shall send a NRC 
0x13 (Incorrect message length or invalid format).⌋() 
[SWS_Dcm_00721] ⌈On reception of the UDS Service 
ReadDataByPeriodicIdentifier (0x2A), for every requested periodicDIDs, the Dcm 
module shall check if the periodicDID can be read in the current session (see 
configuration parameter DcmDspDidReadSessionRef). If none of the periodicDID 
can be read in the current session, the Dcm module shall send a NRC 0x31 
(Request out of Range).⌋() 
[SWS_Dcm_00722]⌈On reception of the UDS Service 
ReadDataByPeriodicIdentifier (0x2A), for every requested periodicDIDs, the Dcm 
module shall check if the periodicDID can be read in the current security level (see 
configuration parameter DcmDspDidReadSecurityLevelRef). If not, the Dcm 
module shall send NRC 0x33 (Security access denied).⌋() 
[SWS_Dcm_00820]⌈On reception of the UDS Service 
ReadDataByPeriodicIdentifier (0x2A), for every requested periodicDIDs, the Dcm 
module shall check if the periodicDID can be read in the current mode condition (see 
configuration parameter DcmDspDidReadModeRuleRef). If not, the Dcm module 
shall send the calculated negative response code of the reference 
DcmModeRule⌋() 
[SWS_Dcm_01097]⌈ On reception of the UDS Service 
ReadDataByPeriodicIdentifier (0x2A), if verification has been successfully done 
([SWS_Dcm_00721], [SWS_Dcm_00722] and [SWS_Dcm_00820]), and if the 
request contains one or more dynamically defined DID(s), the Dcm module shall do 
the session, security and mode dependencies checks for all source data in case the 
configuration parameter DcmDspDDDIDcheckPerSourceDID is set to TRUE.⌋() 
[SWS_Dcm_01098]⌈  On reception of the UDS Service 
ReadDataByPeriodicIdentifier (0x2A), for every requested periodicDIDs, the Dcm 
module shall invoke the ConditionCheckRead operation (or the respective C-
Function) if configured. In case of a negative result, the returned ErrorCode shall be 
used as final negative response code.⌋()

<!-- page 138 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
138 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01099]⌈ On reception of the UDS Service 
ReadDataByPeriodicIdentifier (0x2A), for every requested periodicDIDs, with a 
configured dynamic length the Dcm module shall invoke the ReadDataLength 
operation (or the respective C-Function) to retrieve the length of the periodicDID. 
This length is valid for each ReadData operation till the periodicDID is removed from 
the scheduler or updated via a new request. This length shall further be used to 
check against the UUDT size.⌋() 
[SWS_Dcm_01100]⌈ The verification for session, security and mode rule will be 
made only for requests with transmissionMode different than stopSending. Requests 
with transmissionMode stopSending may not contain any DIDs.⌋() 
[SWS_Dcm_00716]⌈ To serialize the required AUTOSAR data types (signed- and 
unsigned integer) into the response message of ReadDataByPeriodicIdentifier 
responses the target endianness configured in DcmDspDataEndianness shall be 
considered for DcmDspData elements having DcmDspDataUsePort set to 
{USE_DATA_SENDER_RECEIVER, 
USE_DATA_SENDER_RECEIVER_AS_SERVICE, USE_ECU_SIGNAL}. In case 
DcmDspDataEndianness is not present, the DcmDspDataDefaultEndianness 
shall be used instead.⌋() 
[SWS_Dcm_00843]⌈ On reception of the UDS Service 
ReadDataByPeriodicIdentifier (0x2A),the Dcm module shall check if the 
periodicDataIdentifiers requested in a single request do not exceed the configured 
DcmDspMaxPeriodicDidToRead (maximum length check). Otherwise (in case the 
number of elements is exceeded) the Dcm module shall send a NRC 0x13 (Incorrect 
message length or invalid format).⌋() 
[SWS_Dcm_01094]⌈ On reception of the UDS Service 
ReadDataByPeriodicIdentifier(0x2A), the Dcm module shall check if the 
transmissionMode is supported, otherwise the Dcm module shall send a NRC 
0x31(Request out of range).⌋() 
Note: With UDS Service ReadDataByPeriodicIdentifier  (0x2A), the tester can start 
one or more periodicDIDs. 
 
Note:  A request of UDS Service ReadDataByPeriodicIdentifier will contain DIDs 
represented by only one byte, the low byte of the configured DID. In all cases the 
complete DID will be constructed by adding 0xF2 as high byte.   
 
[SWS_Dcm_01095]⌈ On reception of the UDS Service 
ReadDataByPeriodicIdentifier (0x2A), for every requested periodicDIDs, the Dcm 
module shall check if the periodicDID is supported (see configuration parameter 
DcmDspDid). If none of the periodicDIDs are supported, the Dcm module shall send 
NRC 0x31 (Request out of range). ⌋()

<!-- page 139 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
139 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01096]⌈ If a DID is set as unused (DcmDspDidUsed set to FALSE), 
the Dcm shall consider the DID as not supported. ⌋() 
[SWS_Dcm_00851] ⌈ On reception of the UDS Service 
ReadDataByPeriodicIdentifier(0x2A) with transmissionMode different than 0x04 
“stopSending”, the Dcm module shall check if all requested periodicDataIdentifiers 
not currently in the periodic scheduler can be added to the scheduler considering the 
free space of the scheduler (maximum size is defined by configuration parameter 
DcmDspMaxPeriodicDidScheduler).  Otherwise (in case the requested 
periodicDataIdentifiers can not be added to the scheduler) the DCM module shall 
send a NRC 0x31 (Request out of Range).⌋() 
Note : To optimize the resource consumption AUTOSAR has chosen a simplified 
approach to validate the request message. ISO recommends to check the size only 
for currently supported dataIdentifers. 
 
7.4.2.9.1 Scheduler PeriodicTransmission 
 
Note: The periodic responses will only contain the DID and its data, and no Service 
ID (no A_PCI byte). 
 
[SWS_Dcm_01101]⌈ All periodic responses (scheduled responses, not the initial 
response) will use dedicated IF-PDU’s and transmission will be done through PduR. 
Each time PduR_DcmTransmit is called the data pointer shall be valid.⌋() 
Note : Only UUDT messages (IF-PDUs) are supported  
 
[SWS_Dcm_01102]⌈ After triggering the transmission request to the PduR the 
corresponding periodicDID counter shall be reloaded.⌋() 
[SWS_Dcm_01103]⌈ The Dcm shall not trigger a transmission request to the PduR 
unless the transmit confirmation for the previously transmitted periodic response is 
received.⌋() 
[SWS_Dcm_01104]⌈ In case of multiple configured UUDT messages, the Dcm 
shall use always the same order of periodicDIDs per client. Transmission errors shall 
not influence this order, the Dcm shall continue to retry the transmission. The Dcm 
shall consider the priority inversion of message transmission as well.⌋() 
[SWS_Dcm_01105]⌈ After the periodicDIDs are started, initial request was 
responded positively, no negative response will be sent for those periodicDID’s 
(when periodically triggered).⌋()

<!-- page 140 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
140 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01106]⌈ Each time the counter of a periodicDataIdentifiers elapses, 
the Dcm shall retrieve the data via the ReadData operation (or respective C-
Function) without validating the other conditions (i.e. session, security, mode 
dependencies, ConditionCheckRead and ReadDataLength).⌋() 
[SWS_Dcm_01107]⌈ When the diagnostic session changes to DefaultSession, any 
scheduled periodic DID shall be stopped (see [SWS_Dcm_01113], 
[SWS_Dcm_01114], [SWS_Dcm_01115], [SWS_Dcm_01116], 
[SWS_Dcm_01117] and [SWS_Dcm_01118]).⌋() 
[SWS_Dcm_01108]⌈ When the diagnostic session changes to a non-
defaultSession, any scheduled periodic DID that was restricted by security access 
shall be stopped (see [SWS_Dcm_01113], [SWS_Dcm_01114], 
[SWS_Dcm_01115], [SWS_Dcm_01116], [SWS_Dcm_01117] and 
[SWS_Dcm_01118]).⌋() 
[SWS_Dcm_01109]⌈ When the diagnostic session changes to a non-
defaultSession, any scheduled periodic DID that is not supported in the new session 
shall be stopped (see [SWS_Dcm_01113], [SWS_Dcm_01114], 
[SWS_Dcm_01115], [SWS_Dcm_01116], [SWS_Dcm_01117] and 
[SWS_Dcm_01118]).⌋() 
 
   
Note:  The rate for a specific transmissionMode is defined as the time between any 
two consecutive response messages with the same periodicDataIdentifier, when only 
a single periodicDID is scheduled. If multiple periodicDIDs are scheduled 
concurrently, the effective period between the same periodicDataIdentifier will vary 
based upon the following design parameters: 
 The main function recurrence  (see configuration parameter DcmTaskTime) 
 The number of available periodic connections 
 The number of periodicDIDs that can be scheduled concurrently (see 
configuration parameter DcmDspMaxPeriodicDidScheduler). 
 
[SWS_Dcm_01110]⌈ On any security level change, the Dcm shall stop any 
scheduled periodic DID (see [SWS_Dcm_01113], [SWS_Dcm_01114], 
[SWS_Dcm_01115], [SWS_Dcm_01116], [SWS_Dcm_01117] and 
[SWS_Dcm_01118]), that was restricted by security access, but not supported by 
the new security level anymore.⌋() 
[SWS_Dcm_01111]⌈ On any Session change, the Dcm shall stop any scheduled 
periodic DDDID (see [SWS_Dcm_01114], [SWS_Dcm_01116], [SWS_Dcm_01117] 
and [SWS_Dcm_01118]), that contains source data, not supported in the current 
session or requires security access, in case the configuration parameter 
DcmDspDDDIDcheckPerSourceDID is set to TRUE⌋()

<!-- page 141 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
141 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01112]⌈ On any security level change, the Dcm shall stop any 
scheduled periodic DDDID (see [SWS_Dcm_01114], [SWS_Dcm_01116], 
[SWS_Dcm_01117] and [SWS_Dcm_01118]), that contains source data, not 
supported in the current security level, in case the configuration parameter 
DcmDspDDDIDcheckPerSourceDID is set to TRUE.⌋() 
[SWS_Dcm_01113]⌈ On a static periodic DID stop event, the Dcm shall no longer 
call the “ReadData” function of this DID’s data (i.e. periodic DID is removed from 
scheduler).⌋() 
[SWS_Dcm_01114]⌈ On a dynamically defined periodic DID stop event, the Dcm 
shall no longer call any source data “ReadMemory” or “ReadData” function of the 
periodic DDDID (i.e. periodic DDDID is removed from scheduler).⌋() 
[SWS_Dcm_01115]⌈ On a static periodic DID stop event, after the asynchronous 
call of its data service port has already been initiated (i.e. its “ReadData” port 
operation already returned E_PENDING), the corresponding service port shall be 
immediately aborted by signaling OpStatus=DCM_CANCEL.⌋() 
[SWS_Dcm_01116]⌈ On a dynamically defined periodic DID stop event, after the 
asynchronous call of its source data service port/callout has already been initiated 
(e.g. a “ReadMemory” callout already returned DCM_READ_PENDING), the 
corresponding service port/callout shall be immediately aborted by signaling 
OpStatus=DCM_CANCEL.⌋() 
[SWS_Dcm_01117]⌈ On a periodic DID stop event, all its data in a Dcm queue 
(waiting to be transmitted) is cleared.⌋() 
[SWS_Dcm_01118]⌈ On a periodic DID stop event, Dcm will NOT try to cancel any 
data transmission already initiated by the call of PduR_DcmTransmit.⌋() 
 
7.4.2.10 
 Service 0x2C - DynamicallyDefineDataIdentifier 
 [SWS_Dcm_00259] ⌈ The DSP submodule shall implement the 
DynamicallyDefineDataIdentifier (service 0x2C, diagnostic data access) of the 
Unified Diagnostic Services.⌋()  
The DynamicallyDefineDataIdentifier service is implemented internally in DCM 
module. 
[SWS_Dcm_00866] ⌈ If DcmDDDIDStorage configuration parameter is set to 
FALSE, the DCM shall initialize all DDDIDs as not present at power-up 
(Dcm_Init).⌋()

<!-- page 142 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
142 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00867] ⌈ If DcmDDDIDStorage configuration parameter is set to 
TRUE, the DCM shall restore the DDDID definition from NvM at power-up 
(Dcm_Init).⌋() 
[SWS_Dcm_00868] ⌈ If DcmDDDIDStorage configuration parameter is set to 
TRUE, the DCM shall trigger the storage of the DDDID definition to NvRam (via 
NvM_SetRamBlockStatus).⌋() 
[SWS_Dcm_00646] ⌈ On reception of service DynamicallyDefineDataIdentifier with 
subservice defineByIdentifier or defineByMemoryAddress, the DCM module shall 
configure this new DID with associated information receive from the diagnostic 
request: Memory address and memory length or DID source, position and size.⌋()  
[SWS_Dcm_00861] ⌈ On reception of the UDS Service 
DynamicallyDefineDataIdentifier (0x2C), the DCM module shall check if the DDDID 
will not exceed the configured parameter value DcmDspDDDIDMaxElements. 
Otherwise (in case the number of elements will be exceeded) the DCM module shall 
send a NRC 0x31 (Request out of Range).⌋() 
[SWS_Dcm_00854] ⌈On reception of the UDS Service 
DynamicallyDefineDataIdentifier (0x2C) with subservice defineByMemoryAddress, 
the DCM shall check if the requested AddressAndLengthFormatIdentifier is 
supported (refer to configuration parameter 
DcmDspSupportedAddressAndLengthFormatIdentifier), Otherwise the NRC 
0x31 (requestOutOfRange) shall be responded. In case the container 
AddressAndLengthFormatIdentifier is not present, the DCM shall accept all possible 
AddressAndLengthFormatIdentifiers.⌋()  
[SWS_Dcm_00647] ⌈ On reception of service DynamicallyDefineDataIdentifier with 
subservice clearDynamicallyDefinedDataIdentifier, the DCM module shall remove the 
configuration of this DID.⌋()  
[SWS_Dcm_00723]: ⌈On reception of the UDS Service 
DynamicallyDefineDataIdentifier (0x2C),the DCM module shall check if the DDDID 
can be defined in the current session (see configuration parameter 
DcmDspDidReadSessionRef). If not, the DCM module shall send a NRC 0x31 
(Request out of Range).⌋() 
[SWS_Dcm_00724]: ⌈On reception of the UDS Service 
DynamicallyDefineDataIdentifier (0x2C), the DCM module shall check if the DDDID 
can be defined in the current security level (see configuration parameter 
DcmDspDidReadSecurityLevelRef). If not, the DCM module shall send NRC 0x33 
(Security access denied). ⌋()

<!-- page 143 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
143 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00725]: ⌈On reception of the UDS Service 
DynamicallyDefineDataIdentifier (0x2C), the DCM module shall check if the 
requested Source-DIDs are supported in the current session (see configuration 
parameter of referenced DID DcmDspDidReadSessionRef)). If not, the DCM 
module shall send a NRC 0x31 (Request out of Range).⌋() 
[SWS_Dcm_00726]: ⌈On reception of the UDS Service 
DynamicallyDefineDataIdentifier (0x2C), the DCM module shall check if the 
requested Source-DID or the memoryRange are supported in the current security 
level (see configuration parameter of referenced DID 
DcmDspDidReadSecurityLevelRef or memoryRange 
DcmDspReadMemoryRangeSecurityLevelRef). If not, the DCM module shall send 
a NRC 0x33 (Security access denied).⌋() 
[SWS_Dcm_00821] ⌈On reception of the UDS Service 
DynamicallyDefineDataIdentifier (0x2C), the DCM module shall check if the 
requested Source-DID or the memoryRange are supported in the current mode 
condition (see configuration parameter of referenced DID 
DcmDspDidReadModeRuleRef or memoryRange 
DcmDspReadMemoryRangeModeRuleRef). If not, the DCM module shall send the 
calculated negative response code of the referenced DcmModeRule.⌋() 
 
In case of memory address(es), on reception of ReadDataByIdentifier or 
ReadDataByPeriodicIdentifier request for a dynamically defined DID, the DCM will 
use the callout Dcm_ReadMemory for all contained memory addresses  to access 
the data. 
 
[SWS_Dcm_01051] ⌈On reception of the UDS Service 
DynamicallyDefineDataIdentifier (0x2C), if the request message contains different 
MemoryIdValue compare to the configured values in DcmDspMemoryIdInfo 
container, the Dcm shall send a NRC 0x31 (Request out of Range).⌋() 
 
 
In case of DID source(s), on reception of ReadDataByIdentifier or 
ReadDataByPeriodicIdentifier request for a dynamically defined DID, the DCM will 
use the configuration of the contained DIDs to read the data. 
7.4.2.11 
 Service 0x2E - WriteDataByIdentifier 
[SWS_Dcm_00255] ⌈ The DCM module shall implement the UDS Service 
WriteDataByIdentifier (0x2E) of the Unified Diagnostic Services.⌋()  
When using Service 0x2E, the request of the tester contains a 2-byte DID and a 
dataRecord with the data to be written. 
The configuration of the DCM contains a list of supported DIDs and defines for each 
configured DID:

<!-- page 144 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
144 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 The 2-byte DID (see configuration parameter DcmDspDidIdentifier) 
 For every data of the DID: 
  The function WriteData to be used for this data (see configuration 
parameters DcmDspDataWriteFnc and DcmDspDataUsePort) 
[SWS_Dcm_00467] ⌈ On reception of the UDS Service WriteDataByIdentifier 
(0x2E), the DCM module shall check if the DID is supported (see configuration 
parameter DcmDspDid and DcmDspDidRange) If not, the DCM module shall send 
NRC 0x31 (Request out of range) .⌋()  
[SWS_Dcm_00562] ⌈ If a DID is set as unused (DcmDspDidUsed set to FALSE), 
the DCM shall consider the DID as not supported (according to 
SWS_Dcm_00467)⌋()  
[SWS_Dcm_00468] ⌈ On reception of the UDS Service WriteDataByIdentifier 
(0x2E), the DCM module shall check if the DID has a Write access configured (see 
configuration parameter DcmDspDidWrite in DcmDspDidInfo). If not, the DCM 
module shall send NRC 0x31 (Request out of range).⌋()  
[SWS_Dcm_00469] ⌈ On reception of the UDS Service WriteDataByIdentifier 
(0x2E), the DCM module shall check if the DID can be written in the current session 
(see configuration parameter DcmDspDidWriteSessionRef). If not, the DCM 
module shall send a NRC 0x31 (Request Out of Range).⌋()  
[SWS_Dcm_00470] ⌈ On reception of the UDS Service WriteDataByIdentifier 
(0x2E), the DCM module shall check if the DID can be written in the current security 
level (see configuration parameter DcmDspDidWriteSecurityLevelRef). If not, the 
DCM module shall send NRC 0x33 (Security access denied).⌋()  
[SWS_Dcm_00822] ⌈On reception of the UDS Service WriteDataByIdentifier 
(0x2E), the DCM module shall check if the DID can be written in the current mode 
condition (see configuration parameter DcmDspDidWriteModeRuleRef). If not, the 
DCM module shall send the calculated negative response code of the referenced 
DcmModeRule. ⌋() 
[SWS_Dcm_00473] ⌈ On reception of the UDS Service WriteDataByIdentifier 
(0x2E), if all signals (DcmDspDidSignal) of the DID have fixed length 
(DcmDspDataType is different than UINT8_DYN), the Dcm module shall check if 
the received data length corresponds to the DID data length (addition of all 
DcmDspDataSize).⌋()

<!-- page 145 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
145 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00395] ⌈After all verifications (see SWS_Dcm_00467, 
SWS_Dcm_00468, SWS_Dcm_00469, SWS_Dcm_00470, SWS_Dcm_00473 ) the 
Dcm module shall write all the signals (DcmDspDidSignal) of the DID by either 
calling the configured function DcmDspDataWriteFnc (if parameter 
DcmDspDataUsePort is set to USE_DATA_SYNCH_FNC or 
USE_DATA_ASYNCH_FNC or USE_DATA_ASYNCH_FNC_ERROR) or the 
associated WriteData operations (if parameter DcmDspDataUsePort is set to 
USE_DATA_SYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR) or the associated 
SenderReceiver interfaces (if parameter DcmDspDataUsePort is set to 
USE_DATA_SENDER_RECEIVER or to 
USE_DATA_SENDER_RECEIVER_AS_SERVICE) with the following parameter 
values: 
Data: the dataRecord form the request 
DataLength: the number of bytes in the dataRecord (get from the configuration if the 
data has fixed length (DcmDspDataType is different than UINT8_DYN) or from the 
diagnostic request length if the data has dynamic length (DcmDspDataType is set to 
UINT8_DYN)).⌋()  
[SWS_Dcm_00541] ⌈ If the data is configured as a BlockId of the NvRam 
(parameter DcmDspDataUsePort set to USE_BLOCK_ID), the Dcm shall : 
1. Request NvM_SetBlockLockStatus(<DcmDspDataBlockIdRef>, FALSE), to 
temporarily unlock the NvM Block (It might be locked by executing this procedure 
before).  
2. Request NvM_WriteBlock(<DcmDspDataBlockIdRef >, <DataBuffer>) with 
BlockId corresponding to the configuration parameter DcmDspDataBlockIdRef) 
3. Poll for completion of write request, using NvM_GetErrorStatus()  
4.a) On success (NVM_REQ_OK), the DCM shall issue  
NvM_SetBlockLockStatus(<DcmDspDataBlockIdRef >, TRUE) (to lock the NvM 
block against further updates from the application) and send a positive response 
message.  
4.b) Otherwise (on any NvM failure) the DCM module shall trigger a negative 
response with NRC 0x10 (GeneralReject).⌋() 
[constr_6039] Signals with variable datalength ⌈ Only the last signal 
(DcmDspDidSignal) of a DID can have variable datalength (DcmDspDataType is 
set to UINT8_DYN).⌋() 
In other case the DCM won’t be able to split the data from the request

<!-- page 146 -->

| Hex | Description        |
| --- | ------------------ |
| 00  | returnControlToECU |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
146 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
[SWS_Dcm_00639] ⌈ To serialize the request message of UDS Service 
WriteDataByIdentifier request into the required AUTOSAR data types (signed- and 
unsigned integer), the target endianness configured in DcmDspDataEndianness 
shall be considered for DcmDspData elements having DcmDspDataUsePort set to 
{USE_DATA_SENDER_RECEIVER, 
USE_DATA_SENDER_RECEIVER_AS_SERVICE }. In case 
DcmDspDataEndianness is not present, the DcmDspDataDefaultEndianness 
shall be used instead.⌋()  
[constr_6018] ⌈DcmDspData elements used in service 0x2E shall not have 
DcmDspDataUsePorts set to USE_ECU_SIGNAL⌋() 
 
7.4.2.12 
 Service 0x2F - InputOutputControlByIdentifier  
 
[SWS_Dcm_00256] ⌈ The DCM module shall implement the UDS Service 
InputOutputControlByIdentifier (0x2F).⌋()  
When using Service 0x2F, the request of the tester contains a 2-byte DID.  
 
The configuration of the DCM contains a list of supported DID’s.  For each DID, the 
DCM configuration specifies: 
 The 2-bytes DID (see configuration parameter DcmDspDidIdentifier) 
 For every data of the DID : 
 The function Xxx_ReturnControlToECU() for this data (see 
configuration parameters DcmDspDataReturnControlToEcuFnc and 
DcmDspDataUsePort) 
 The function Xxx_ResetToDefault() for this data (see configuration 
parameters DcmDspDataResetToDefaultFnc and 
DcmDspDataUsePort) 
 The function Xxx_FreezeCurrentState() for this DID (see 
configuration parameters DcmDspDataFreezeCurrentStateFnc and 
DcmDspDataUsePort) 
 The function Xxx_ShortTermAdjustment() for this DID (see 
configuration parameters DcmDspDataShortTermAdjustmentFnc and 
DcmDspDataUsePort) 
 The sizes of the control record used in the function 
Xxx_ShortTermAdjustment() (see configuration parameter and 
DcmDspDataSize) 
 
[SWS_Dcm_00579] ⌈ The DCM shall support the following 
InputOutputControlParameter definitions: 
Hex 
Description 
returnControlToECU

<!-- page 147 -->

| 01  | resetToDefault      |
| --- | ------------------- |
| 02  | freezeCurrentState  |
| 03  | shortTermAdjustment |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
147 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
resetToDefault 
freezeCurrentState 
shortTermAdjustment 
⌋()  
[SWS_Dcm_00563] ⌈ On reception of the UDS Service 
InputOutputControlByIdentifier (0x2F), the DCM module shall check if the DID is 
supported (see configuration parameter DcmDspDid) If not, the DCM module shall 
send NRC 0x31 (Request out of range).⌋()  
[SWS_Dcm_00564] ⌈ If a DID is set as unused (DcmDspDidUsed set to FALSE), 
the DCM shall consider the DID as not supported (according to 
SWS_Dcm_00563)⌋()  
 
[SWS_Dcm_00565] ⌈ On reception of the UDS Service 
InputOutputControlByIdentifier (0x2F), the DCM module shall check if the DID has a 
Control access configured (see configuration parameter DcmDspDidControl in 
DcmDspDidInfo). If not, the DCM module shall send NRC 0x31 (Request out of 
range).⌋()  
[SWS_Dcm_00566] ⌈ On reception of the UDS Service 
InputOutputControlByIdentifier (0x2F), the DCM module shall check if the DID can be 
control in the current session (see configuration parameter 
DcmDspDidControlSessionRef). If not, the DCM module shall send a NRC 0x31 
(Request Out of Range).⌋()  
[SWS_Dcm_00567] ⌈ On reception of the UDS Service 
InputOutputControlByIdentifier (0x2F), the DCM module shall check if the DID can be 
control in the current security level (see configuration parameter 
DcmDspDidControlSecurityLevelRef). If not, the DCM module shall send NRC 
0x33 (Security access denied).⌋()  
[SWS_Dcm_00823] ⌈On reception of the UDS Service 
InputOutputControlByIdentifier (0x2F), the DCM module shall check if the DID can be 
control in the current mode condition (see configuration parameter 
DcmDspDidControlModeRuleRef). If not, the DCM module shall send the 
calculated negative response code of the referenced DcmModeRule.⌋()

<!-- page 148 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
148 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00580] ⌈ On reception of a request for UDS Service 
InputOutputControlByIdentifier (0x2F) , if all verifications have been successfully 
done (see SWS_Dcm_00563, SWS_Dcm_00565, SWS_Dcm_00566, 
SWS_Dcm_00567 ) and if the data is configured as a “ECU signal” of the IoHwAb 
(parameter DcmDspDataUsePort), the DCM shall call the Api 
IoHwAb_Dcm_<symbolic name of ECU signal (parameter 
DcmDspDataEcuSignal)>() with InputOutputControlParameter for the ‘action’ 
parameter and in case of InputOutputControlParameter is set to 
‘shortTermAdjustment’ the signal value for the “signal” parameter. In this case the 
requirements SWS_Dcm_00396, SWS_Dcm_00397, SWS_Dcm_00398 and 
SWS_Dcm_00399 doesn’t apply.⌋()  
[SWS_Dcm_00581] ⌈ In case of more than one supported I/O signal per 
DataIdentifier and the configuration parameter DcmDspDidControlMask is set to 
DCM_CONTROLMASK_INTERNAL, the Dcm shall internally consider the parameter 
controlEnableMaskRecord and control only the included signals in the request 
message. ⌋() 
[SWS_Dcm_01272]⌈ If the configuration parameter DcmDspDidControlMask is 
set to DCM_CONTROLMASK_EXTERNAL, the control enable mask record shall be 
forwarded within each interface.⌋() 
[SWS_Dcm_01273]⌈ If the configuration parameter DcmDspDidControlMask is 
set to DCM_CONTROLMASK_EXTERNAL or DCM_CONTROLMASK_INTERNAL, 
or the DcmDspData element used in service 0x2F has DcmDspDataUsePorts set 
to USE_DATA_SENDER_RECEIVER or to 
USE_DATA_SENDER_RECEIVER_AS_SERVICE, the Dcm shall reject request 
without included control enable mask record with the NRC 0x13  
(incorrectMessageLengthOrInvalidFormat).⌋() 
[SWS_Dcm_01274]⌈ If the configuration parameter DcmDspDidControlMask is 
set to DCM_CONTROLMASK_NO, the Dcm shall reject request with included control 
enable mask record with the NRC 0x13  
(incorrectMessageLengthOrInvalidFormat).⌋() 
[constr_6049] Limitation to one data element ⌈In case DcmDspDidControlMask 
is set to DCM_CONTROLMASK_EXTERNAL, or the DcmDspData element used in 
service 0x2F has DcmDspDataUsePorts set to USE_DATA_SENDER_RECEIVER 
|| USE_DATA_SENDER_RECEIVER_AS_SERVICE, the upper multiplicity 
DcmDspDidSignal is limited to 1.⌋()

<!-- page 149 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
149 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[constr_6050]⌈ In case DcmDspDidControlMask is set to 
DCM_CONTROLMASK_EXTERNAL, or the DcmDspData element used in service 
0x2F has DcmDspDataUsePorts set to USE_DATA_SENDER_RECEIVER || 
USE_DATA_SENDER_RECEIVER_AS_SERVICE, the parameter 
DcmDspDidControlMaskSize shall be present with a value greater than zero.⌋() 
[SWS_Dcm_00680] ⌈ The following mapping shall be used for the controlMask 
management: First bit of controlMask maps to first DID data element)⌋()  
The controlEnableMaskRecord is only present, if the DataIdentifer supports more 
than one signal. 
[SWS_Dcm_00396] ⌈ On reception of a request for UDS Service 
InputOutputControlByIdentifier (0x2F) with InputOutputControlParameter equal to 
returnControlToEcu, if all verifications have been successfully done (see 
SWS_Dcm_00563, SWS_Dcm_00565, SWS_Dcm_00566, SWS_Dcm_00567 ), the 
DCM module shall invoke all impacted configured function of the 
controlEnableMaskRecord (if parameter DcmDspDataUsePort set to 
USE_DATA_SYNCH_FNC or USE_DATA_ASYNCH_FNC or 
USE_DATA_ASYNCH_FNC_ERROR; see configuration parameter 
DcmDspDataReturnControlToEcuFnc). Alternatively call all the associated 
ReturnControlToECU operations (if parameter DcmDspDataUsePort set to 
USE_DATA_SYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR) for every data of the DID 
received in the request.⌋()  
[SWS_Dcm_00397] ⌈ On reception of a request for UDS Service 
InputOutputControlByIdentifier (0x2F) with InputOutputControlParameter equal to 
resetToDefault, if all verifications have been successfully done (see 
SWS_Dcm_00563, SWS_Dcm_00565, SWS_Dcm_00566, SWS_Dcm_00567 ), the 
DCM module shall invoke all impacted configured function of the 
controlEnableMaskRecord (if parameter DcmDspDataUsePort set to 
USE_DATA_SYNCH_FNC or USE_DATA_ASYNCH_FNC or 
USE_DATA_ASYNCH_FNC_ERROR; see configuration parameter 
DcmDspDataResetToDefaultFnc). Alternatively call all the associated 
ResetToDefault operations (if parameter DcmDspDataUsePort set to 
USE_DATA_SYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR) for every data of the DID 
received in the request.⌋()

<!-- page 150 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
150 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00398] ⌈ On reception of a request for UDS Service 
InputOutputControlByIdentifier (0x2F) with InputOutputControlParameter equal to 
freezeCurrentState, if all verifications have been successfully done (see 
SWS_Dcm_00563, SWS_Dcm_00565, SWS_Dcm_00566, SWS_Dcm_00567 ), the 
DCM module shall invoke all impacted configured function of the 
controlEnableMaskRecord (if parameter DcmDspDataUsePort set to 
USE_DATA_SYNCH_FNC or USE_DATA_ASYNCH_FNC or 
USE_DATA_ASYNCH_FNC_ERROR; see configuration parameter 
DcmDspDataFreezeCurrentStateFnc). Alternatively call all the associated 
FreezeCurrentState operations (if parameter DcmDspDataUsePort set to 
USE_DATA_SYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR) for every data of the DID 
received in the request.⌋()  
[SWS_Dcm_00399] ⌈ On reception of a request for UDS Service 
InputOutputControlByIdentifier (0x2F) with InputOutputControlParameter equal to 
shortTermAdjustment, if all verifications have been successfully done (see 
SWS_Dcm_00563, SWS_Dcm_00565, SWS_Dcm_00566, SWS_Dcm_00567 ), the 
DCM module shall invoke all impacted configured function of the 
controlEnableMaskRecord (if parameter DcmDspDataUsePort set to 
USE_DATA_SYNCH_FNC or USE_DATA_ASYNCH_FNC or 
USE_DATA_ASYNCH_FNC_ERROR; see configuration parameter 
DcmDspDataShortTermAdjustmentFnc). Alternatively call all the associated 
ShortTermAdjustment operations (if parameter DcmDspDataUsePort set to 
USE_DATA_SYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR) for every data of the DID 
received in the request.⌋()  
 [SWS_Dcm_00858] ⌈ On any session transition, the Dcm shall stop all controls in 
progress which are not support in the new session anymore:  
 
For every DID signals with DcmDspDataUsePort set to USE_ECU_SIGNAL and 
either DcmDspDidFreezeCurrentState or DcmDspDidResetToDefault or 
DcmDspDidShortTermAdjustment enabled: call to IoHwAb_Dcm_<symbolic 
name of ECU signal (parameter DcmDspDataEcuSignal)>() with ‘action’ 
parameter set to returnControlToEcu.  
 
For every DID signals with DcmDspDataUsePort set to 
USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_SYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR and either 
DcmDspDidFreezeCurrentState or DcmDspDidResetToDefault or 
DcmDspDidShortTermAdjustment enabled: call the port interface operation 
“ReturnControlToECU”

<!-- page 151 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
151 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
For every DID signals with DcmDspDataUsePort set to 
USE_DATA_SYNCH_FNC or USE_DATA_ASYNCH_FNC or 
USE_DATA_ASYNCH_FNC_ERROR and either DcmDspDidFreezeCurrentState 
or DcmDspDidResetToDefault or DcmDspDidShortTermAdjustment enabled: call 
the configured function xxx_ReturnControlToECU (see parameter 
DcmDspDataReturnControlToEcuFnc) 
 
For every DID signals with DcmDspDataUsePort set to 
USE_DATA_SENDER_RECEIVER or to  
USE_DATA_SENDER_RECEIVER_AS_SERVICE and either 
DcmDspDidFreezeCurrentState or DcmDspDidResetToDefault or 
DcmDspDidShortTermAdjustment enabled: update the data element 
IOOperationRequest with inputOutputControlParameter = 0x00, the 
controlEnableMask = 0xFFFFFFFF1 and data element underControl = 0x00. 
There is no need to analyse the data element  IOOperationResponse wherefore 
the result shall be ignored.⌋() 
[SWS_Dcm_00628] ⌈ On a session transition to default session (either from default 
session or from non-default session), the Dcm shall stop all the control in progress: 
 
For every DID signals with DcmDspDataUsePort set to USE_ECU_SIGNAL and 
either DcmDspDidFreezeCurrentState or DcmDspDidResetToDefault or 
DcmDspDidShortTermAdjustment enabled: call to IoHwAb_Dcm_<symbolic 
name of ECU signal (parameter DcmDspDataEcuSignal)>() with ‘action’ 
parameter set to returnControlToEcu. 
 
For every DID signals with DcmDspDataUsePort set to 
USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_SYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR and either 
DcmDspDidFreezeCurrentState or DcmDspDidResetToDefault or 
DcmDspDidShortTermAdjustment enabled: call the port interface operation 
“ReturnControlToECU” 
 
For every DID signals with DcmDspDataUsePort set to 
USE_DATA_SYNCH_FNC or USE_DATA_ASYNCH_FNC or 
USE_DATA_ASYNCH_FNC_ERROR and either DcmDspDidFreezeCurrentState 
or DcmDspDidResetToDefault or DcmDspDidShortTermAdjustment enabled: call 
the configured function xxx_ReturnControlToECU (see parameter 
DcmDspDataReturnControlToEcuFnc) 
                                            
1The size of the mask depends on the parameter DcmDspDidControlMaskSize

<!-- page 152 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
152 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
For every DID signals with DcmDspDataUsePort set to 
USE_DATA_SENDER_RECEIVER or to 
USE_DATA_SENDER_RECEIVER_AS_SERVICE and either 
DcmDspDidFreezeCurrentState or DcmDspDidResetToDefault or 
DcmDspDidShortTermAdjustment enabled: update the data element 
IOOperationRequest with inputOutputControlParameter = 0x00, the 
controlEnableMask = 0xFFFFFFFF2 and data element underControl = 0x00. 
There is no need to analyse the data element  IOOperationResponse wherefore 
the result shall be ignored.⌋()  
[SWS_Dcm_00859] ⌈ On any security level change, the Dcm shall stop all controls 
in progress which are not support by the new security level anymore: 
 
For every DID signals with DcmDspDataUsePort set to USE_ECU_SIGNAL and 
either DcmDspDidFreezeCurrentState or DcmDspDidResetToDefault or 
DcmDspDidShortTermAdjustment enabled: call to IoHwAb_Dcm_<symbolic 
name of ECU signal (parameter DcmDspDataEcuSignal)>() with ‘action’ 
parameter set to returnControlToEcu. 
 
For every DID signals with DcmDspDataUsePort set to 
USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_SYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR and either 
DcmDspDidFreezeCurrentState or DcmDspDidResetToDefault or 
DcmDspDidShortTermAdjustment enabled: call the port interface operation 
“ReturnControlToECU” 
 
For every DID signals with DcmDspDataUsePort set to 
USE_DATA_SYNCH_FNC or USE_DATA_ASYNCH_FNC or 
USE_DATA_ASYNCH_FNC_ERROR and either DcmDspDidFreezeCurrentState 
or DcmDspDidResetToDefault or DcmDspDidShortTermAdjustment enabled: call 
the configured function xxx_ReturnControlToECU (see parameter 
DcmDspDataReturnControlToEcuFnc 
 
 
                                            
2The size of the mask depends on the parameter DcmDspDidControlMaskSize

<!-- page 153 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
153 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
For every DID signals with DcmDspDataUsePort set to 
USE_DATA_SENDER_RECEIVER or to 
USE_DATA_SENDER_RECEIVER_AS_SERVICE and either 
DcmDspDidFreezeCurrentState or DcmDspDidResetToDefault or 
DcmDspDidShortTermAdjustment enabled: update the data element 
IOOperationRequest with inputOutputControlParameter = 0x00, the 
controlEnableMask = 0xFFFFFFFF3 and data element underControl = 0x00. 
There is no need to analyse the data element  IOOperationResponse wherefore 
the result shall be ignored.⌋() 
[SWS_Dcm_00640] ⌈ To serialize the required AUTOSAR data types (signed- and 
unsigned integer) from the request message (in case of 
InputOutputControlParameter is set to ‘shortTermAdjustment’) / into the response 
message of UDS Service InputOutputControlByIdentifier responses, the target 
endianness configured in DcmDspDataEndianness shall be considered for 
DcmDspData elements having DcmDspDataUsePort set to {USE_ECU_SIGNAL}. 
In case DcmDspDataEndianness is not present, the DcmDspDataDefaultEndianness 
shall be used instead.⌋()  
[SWS_Dcm_00682] ⌈ The controlState in the ControlStatusRecord in the positive 
response message of for the IoControl service shall be retrieved using the 
associated ReadData operation/function/SenderReceiver after applicaton processing 
on the IO control request is positively finalized.⌋()  
Beside the Client/Server interface, the Dcm provides a SenderReceiver interface 
IOControlRequest_{Data} for I/O control service. Within this interface the Dcm will 
maintain a bit-mask underControl with a state for each data element identical to the 
controlEnableMask. With this state the application could directly derives the control 
enable status without the need to maintain internal states. 
 
The bit-mask underControl contains the status if any data elements of this particular 
I/O is currently under diagnostic control. The normal operation state could be derived 
if the value of underControl is set to 0x00 (which is the initial value). Each bit which is 
set is under diagnostic control via ‘freezeCurrentState’, ‘resetToDefault’ or 
‘shortTermAdjustment’, 
 
With each I/O Control request a command IOOperationRequest is provided to the 
application to update the input or the respective output. IOOperationRequest 
contains the inputOutputControlParameter, the controlEnableMask and in case of 
'shortTermAdjustment' the controlState. The controlState could be processed by a 
data transmformer to provide a composite type to the application. 
 
The value 0xFF of the inputOutputControlParameter of the command 
IOOperationRequest is the ‘idle’ state. The values 0x00 (returnControlToECU), 0x01 
(resetToDefault), 0x02 (freezeCurrentState) or 0x03 (shortTermAdjustment) start the 
request processing and include the control option: 
                                            
3The size of the mask depends on the parameter DcmDspDidControlMaskSize

<!-- page 154 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
154 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
inputOutputControlParameter | controlEnableMask | controlState (optional) 
 
The application needs to update their output values and finalizes the request with the 
response message IOOperationResponse to the Dcm.  
The possible values are: 
 
 0x00 – positive response (similar to E_OK) 
 0x10  generalReject  
 0x21  busyRepeatRequest  
 0x22  conditionsNotCorrect 
 0x26  FailurePreventsExecutionOfRequestedAction  
 0x31  requestOutOfRange 
 0x78  ResponsePending (similar to E_PENDING) 
 0xFF Idle – no request present 
 
Based on this respoinse message the Dcm will: 
 
1) wait for final processing (0x78) 
2) send a positive response message  (0x00) 
3) send a negative response message (all other values, except 0xFF) 
 
 
Example: 
 
 
 
DCM -> application Figure 9: IO-Control with Sender/Receiver interfaces

<!-- page 155 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
155 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
0x2F D001 02  0x80 (freezeCurrentState) //Diagnostic request message  
 IOControlRequest_{Data}  //P-Port of interface IOControlRequest_{Data} 
  IOOperationRequest.inputOutputControlParameter = 0x02 
  IOOperationRequest.controlEnableMask = 0x80 
 … 
 IOControlResponse_{Data} // R-Port of interface IOControlResponse_{Data} 
  IOOperationResponse == 0x00 
 IOControlRequest_{Data}  //P-Port of interface IOControlRequest_{Data} 
  IOOperationRequest.inputOutputControlParameter = 0xFF 
  underControl = 0x80 
 controlState = DataServices_{Data} 
  .data //Read current data 
0x6F D001 02 <controlState> // Diagnostic response message 
 
0x2F D001 03  <data> 0x40 (shortTermAdjustment) Diagnostic request message  
 IOControlRequest_{Data}  //P-Port of interface IOControlRequest_{Data}   
  IOControlState = <data> //could be transformed to a complex type 
 IOControlRequest_{Data}  //P-Port of interface IOControlRequest_{Data} 
  IOOperationRequest.inputOutputControlParameter = 0x03 
       IOOperationRequest.controlEnableMask = 0x40 
 …  
 IOControlResponse_{Data} // R-Port of interface IOControlResponse_{Data} 
  IOOperationResponse == 0x78 
 … 
 IOControlResponse_{Data} // R-Port of interface IOControlResponse_{Data} 
  IOOperationResponse == 0x00 
 IOControlRequest_{Data}  //P-Port of interface IOControlRequest_{Data} 
  IOOperationRequest.inputOutputControlParameter = 0xFF 
  underControl = 0xC0 
 controlState = DataServices_{Data} 
  .data //Read current data 
0x6F D001 03 <controlState> // Diagnostic response message 
 
 
Application pseudo-code 
 
IOcheck 
{ 
  If (underControl & 0x80) 
  { 
    signal_1 = signal_1.overruleValue; 
  } else { 
    signal_1 = signal_1.currentValue; 
  } 
  If (underControl & 0x40) 
  { 
    signal_2 = signal_2.overruleValue; 
  } else { 
    signal_2 = signal_2.currentValue; 
  }

<!-- page 156 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
156 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
  switch(IOOperationRequest.inputOutputControlParameter) 
  { 
    case 0x00: // returnControlToECU 
      IOOperationResponse == 0x00; 
    break; 
    case 0x01: // resetToDefault 
      if (IOOperationRequest.controlEnableMask & 0x80) 
        signal_1.overruleValue = defaultValue_signal_1; 
      if (IOOperationRequest.controlEnableMask & 0x40) 
        signal_2.overruleValue = defaultValue_signal_2; 
      IOOperationResponse == 0x00; 
    break; 
    case 0x02: // freezeCurrentState 
      if (IOOperationRequest.controlEnableMask & 0x80) 
        signal_1.overruleValue = currentValue; 
      if (IOOperationRequest.controlEnableMask & 0x40) 
        signal_2.overruleValue = currentValue; 
      IOOperationResponse == 0x00; 
    break; 
    case 0x03: // shortTermAdjustment 
      if (IOOperationRequest.controlEnableMask & 0x80) 
        signal_1.overruleValue = controlState.signal_1; 
      if (IOOperationRequest.controlEnableMask & 0x40) 
        signal_2.overruleValue = controlState.signal_2; 
      IOOperationResponse == 0x00; 
    break; 
    default: // Idle 
    break; 
   } 
}  
 
[SWS_Dcm_01275]⌈ On reception of a request for UDS Service 
InputOutputControlByIdentifier (0x2F) with InputOutputControlParameter equal to 
returnControlToEcu, if all verifications have been successfully done (see 
SWS_Dcm_00563, SWS_Dcm_00565, SWS_Dcm_00566, SWS_Dcm_00567), if 
parameter DcmDspDataUsePort set to USE_DATA_SENDER_RECEIVER or to 
USE_DATA_SENDER_RECEIVER_AS_SERVICE, the Dcm module shall update 
the IOOperationRequest command with inputOutputControlParameter = 0x00, the 
controlEnableMask = controlEnableMaskRecord of the request message.⌋() 
[SWS_Dcm_01276]⌈ On reception of a request for UDS Service 
InputOutputControlByIdentifier (0x2F) with InputOutputControlParameter equal to 
resetToDefault or freezeCurrentState, if all verifications have been successfully done 
(see SWS_Dcm_00563, SWS_Dcm_00565, SWS_Dcm_00566, SWS_Dcm_00567), 
if parameter DcmDspDataUsePort set to USE_DATA_SENDER_RECEIVER or to  
USE_DATA_SENDER_RECEIVER_AS_SERVICE, the Dcm module shall  
update the IOOperationRequest command with  inputOutputControlParameter = 
InputOutputControlParameter of the request message, the controlEnableMask = 
controlEnableMaskRecord of the request message.⌋()

<!-- page 157 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
157 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01277]⌈ On reception of a request for UDS Service 
InputOutputControlByIdentifier (0x2F) with InputOutputControlParameter equal to 
shortTermAdjustment, if all verifications have been successfully done (see 
SWS_Dcm_00563, SWS_Dcm_00565, SWS_Dcm_00566, SWS_Dcm_00567), if 
parameter DcmDspDataUsePort set to USE_DATA_SENDER_RECEIVER or to  
USE_DATA_SENDER_RECEIVER_AS_SERVICE, the Dcm module shall  
1) Update the data element controlState in the corresponding port 
IOControlRequest_{Data}  with  controlState of the request message. 
2) Update the data element IOOperationRequest in the corresponding port 
IOControlRequest_{Data} with inputOutputControlParameter = 
InputOutputControlParameter of the request message, controlEnableMask = 
controlEnableMaskRecord of the request message.⌋() 
Note: The controlState is a separate data elment that it can be optionally processed 
by a data transformer to transform the byte stream into a composite type (see Figure 
9: IO-Control with Sender/Receiver interfaces). 
[SWS_Dcm_01278]⌈ The Dcm shall sent a final diagnostic response message if 
the data element  IOOperationResponse in the corresponding port 
IOControlResponse_{Data} IOOperationResponse is update and the value is either 
unequal to 0x78 or equal to 0xFF. The final response message shall be a positive 
response message in case of IOOperationResponse == 0x00 or a negative response 
in case of all other IOOperationResponse values with the NRC value equal to the 
IOOperationResponse value.⌋() 
 [SWS_Dcm_01280]⌈ After the final response message (of [SWS_Dcm_01278]) is 
triggered, the data element IOOperationRequest in the corresponding port 
IOControlRequest_{Data} shall be updated with inputOutputControlParameter = 
0xFF (Idle) to reset the command interface and the positive bits of the current 
controlEnableMask shall be added to underControl.⌋() 
 [constr_6030]⌈ The ReturnControlToEcu functionnality is existing if at least one of 
the following parameters are activated : DcmDspDidFreezeCurrentState in 
ECUC_Dcm_00624 : or DcmDspDidResetToDefault in ECUC_Dcm_00623 : or 
DcmDspDidShortTermAdjustment in ECUC_Dcm_00625 : .⌋() 
 
7.4.2.13 
 Service 0x31 - RoutineControl  
[SWS_Dcm_00257] ⌈ The DCM module shall implement the UDS Service 
RoutineControl (0x31) for subFunctions startRoutine, stopRoutine and 
requestsRoutineResults.⌋()  
A tester can use UDS Service 0x31 to start, stop or obtain the results of a routine 
identified by a 2-byte routineIdentifier. 
The DCM module configuration contains a list of the routineIdentifiers (see 
configuration parameter DcmDspRoutineIdentifier) supported by the DCM.  For 
each routineIdentifier, the DCM configuration specifies:

<!-- page 158 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
158 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 The function Xxx_Start() associated with this routineIdentifier (see 
configuration parameters DcmDspStartRoutineFnc and 
DcmDspRoutineUsePort) 
 List of signal available in the request and in the response (see configuration 
parameters DcmDspStartRoutineIn and DcmDspStartRoutineOut) 
 The function Xxx_Stop() associated with this routineIdentifier (see 
configuration parameters DcmDspStopRoutineFnc and 
DcmDspRoutineUsePort) 
 List of signal available in the request and in the response (see configuration 
parameters DcmDspStopRoutineIn and DcmDspStopRoutineOut) 
 The function Xxx_RequestResults() associated with this routineIdentifier 
(see configuration parameters DcmDspRequestRoutineResultsFnc and 
DcmDspRoutineUsePort) 
 List of signal available in the response (see configuration parameter 
DcmDspRequestRoutineResultsOut) 
 
[SWS_Dcm_00568] ⌈ On reception of the UDS Service RoutineControl (0x31), the 
DCM module shall check if the Routine is supported (see configuration parameter 
DcmDspRoutine) If not, the DCM module shall send NRC 0x31 (Request out of 
range).⌋()  
[SWS_Dcm_00569] ⌈ If a Routine is set as unused (DcmDspRoutineUsed set to 
FALSE), the DCM shall consider the Routine as not supported (according to 
SWS_Dcm_00568)⌋()  
[SWS_Dcm_00570] ⌈ On reception of the UDS Service RoutineControl (0x31), the 
DCM module shall check if the Routine can be executed in the current session (see 
configuration parameters DcmDspStartRoutineCommonAuthorizationRef, 
DcmDspStopRoutineCommonAuthorizationRef  and 
DcmDspRequestRoutineResultsCommonAuthorizationRef). If not, the Dcm 
module shall send a NRC 0x31 (Request Out of Range).⌋()  
[SWS_Dcm_00571] ⌈ On reception of the UDS Service RoutineControl (0x31), the 
DCM module shall check if the Routine can be executed in the current security level 
(see configuration parameter DcmDspStartRoutineCommonAuthorizationRef, 
DcmDspStopRoutineCommonAuthorizationRef  and 
DcmDspRequestRoutineResultsCommonAuthorizationRef). If not, the Dcm 
module shall send NRC 0x33 (Security access denied).⌋()  
[SWS_Dcm_00869] ⌈ On reception of the UDS Service RoutineControl (0x31), the 
Dcm module shall check if the SubFunction to the corresponding Routine is 
supported (see existence of configuration container DcmDspStopRoutine for 
SubFunction 0x02; DcmDspRequestRoutineResults for SubFunction 0x03). If not, 
the Dcm module shall send NRC 0x12 (SubFunction not supported).⌋()

<!-- page 159 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
159 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 [SWS_Dcm_01169]⌈ On reception of the UDS Service RoutineControl (0x31) with 
SubFunction startRoutine, the Dcm module shall check if the Routine can be 
executed in the current mode condition (see configuration parameter 
DcmDspStartRoutineCommonAuthorizationRef). If not, the Dcm module shall 
send the calculated negative response code of the referenced DcmModeRule.⌋() 
[SWS_Dcm_01170]⌈ On reception of the UDS Service RoutineControl (0x31) with 
SubFunction stopRoutine, the Dcm module shall check if the Routine can be 
executed in the current mode condition (see configuration parameter 
DcmDspStopRoutineCommonAuthorizationRef). If not, the Dcm module shall 
send the calculated negative response code of the referenced DcmModeRule.⌋() 
[SWS_Dcm_01171]⌈ On reception of the UDS Service RoutineControl (0x31) with 
SubFunction requestRoutineResults, the Dcm module shall check if the Routine can 
be executed in the current mode condition (see configuration parameter 
DcmDspRequestRoutineResultsCommonAuthorizationRef). If not, the Dcm 
module shall send the calculated negative response code of the referenced 
DcmModeRule.⌋() 
[SWS_Dcm_00590] ⌈ When receiving a request for UDS Service RoutineControl 
(0x31) if all verifications have been successfully done (see SWS_Dcm_00568, 
SWS_Dcm_00570, SWS_Dcm_00571), the DCM module shall split the 
routineControlOptionRecord received according of the list of input signal configured 
for this routine ( see configuration parameters DcmDspStartRoutineIn and 
DcmDspStopRoutineIn)⌋() 
 [SWS_Dcm_00400] ⌈ When receiving a request for UDS Service RoutineControl 
(0x31) with subfunction startRoutine, if all verifications have been successfully done 
(see SWS_Dcm_00568, SWS_Dcm_00570, SWS_Dcm_00571), the DCM module 
shall call the configured Xxx_Start() function passing the dataIn, calculated from 
routineControlOptionRecord (see SWS_Dcm_00590), and the dataOut reference 
according of the list of output signal configured for this routine ( see configuration 
parameter DcmDspStartRoutineOut). The datalength of the dataIn can be fixed or 
dynamic according to DcmDspRoutineSignalType. If dynamic, the datalength shall 
be provided in the parameter currentDataLength who holds the length in bytes of the 
last dataIn parameter. The datalength can be dynamic only on the last dataIn 
parameter.⌋()

<!-- page 160 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
160 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00401] ⌈ Upon completing SWS_Dcm_00400, when Xxx_Start() 
returns no ErrorCode, the Dcm module shall reply with a positive response with the 
data returned by Xxx_Start() in the dataOut as routineInfo and 
routineStatusRecord (dataOut are merged according to the list of output signal 
configured for this routine ( see configuration parameter DcmDspStartRoutineOut)). 
The datalength of the dataOut can be fixed or dynamic according to 
DcmDspRoutineSignalType. If dynamic, the datalength shall be provided in the 
parameter currentDataLength who holds the length in bytes of the last dataOut 
parameter. The datalength can be dynamic only on the last dataOut parameter.⌋()  
[SWS_Dcm_00402] ⌈ When receiving a request for UDS Service RoutineControl 
(0x31) with subfunction stopRoutine, if all verifications have been successfully done 
(see SWS_Dcm_00568, SWS_Dcm_00570, SWS_Dcm_00571),  the DCM module 
shall call the configured Xxx_Stop() function passing the dataIn, calculated from 
routineControlOptionRecord (see SWS_Dcm_00590), and the dataOut reference 
according of the list of output signal configured for this routine ( see configuration 
parameter DcmDspStopRoutineOut). The datalength of the dataIn can be fixed or 
dynamic according to DcmDspRoutineSignalType. If dynamic, the datalength shall 
be provided in the parameter currentDataLength who holds the length in bytes of the 
last dataIn parameter. The datalength can be dynamic only on the last dataIn 
parameter.⌋()  
[SWS_Dcm_00403] ⌈ Upon completing SWS_Dcm_00402, when Xxx_Stop() 
returns no ErrorCode, the Dcm module shall reply with a positive response with the 
data returned by Xxx_Stop()in the dataOut as routineInfo and routineStatusRecord 
(dataOut are merged according  to the list of output signal configured for this routine 
( see configuration parameter DcmDspStopRoutineOut)).The datalength of the 
dataOut can be fixed or dynamic according to DcmDspRoutineSignalType. If 
dynamic, the datalength shall be provided in the parameter currentDataLength who 
holds the length in bytes of the last dataOut parameter.The datalength can be 
dynamic only on the last dataOut parameter.⌋()  
[SWS_Dcm_00404] ⌈ When receiving a request for UDS Service RoutineControl 
(0x31) with subfunction requestRoutineResults, if all verifications have been 
successfully done (see SWS_Dcm_00568, SWS_Dcm_00570, SWS_Dcm_00571),  
the DCM module shall call the configured Xxx_RequestResults() function and 
provide the dataOut reference according of the list of output signal configured for this 
routine ( see configuration parameter DcmDspRequestRoutineResultsOut).⌋()

<!-- page 161 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
161 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00405] ⌈ Upon completing SWS_Dcm_00404, when 
Xxx_RequestResults() returns no ErrorCode, the Dcm module shall reply with a 
positive response with the data returned by Xxx_RequestResults()in the dataOut 
as routineInfo and routineStatusRecord (dataOut are merged according  to the list of 
output signal configured for this routine ( see configuration parameter 
DcmDspRequestRoutineResultsOut)).The datalength of the dataOut can be fixed 
or dynamic according to DcmDspRoutineSignalType. If dynamic, the datalength 
shall be provided in the parameter currentDataLength who holds the length in bytes 
of the last dataOut parameter.The datalength can be dynamic only on the last 
dataOut parameter.⌋()  
[SWS_Dcm_00641] ⌈ To serialize the required AUTOSAR data types (signed- and 
unsigned integer) from the request message / into the response message of UDS 
Service RoutineControl the target endianness configured in 
DcmDspRoutineSignalEndianness shall be considered for DcmDspRoutine signals 
having DcmDspRoutineSignalType set to fixed length (DcmDspRoutineSignalType 
set to other value than VARIABLE_LENGTH). In case 
DcmDspRoutineSignalEndianness is not present, the 
DcmDspDataDefaultEndianness shall be used instead. 
 [SWS_Dcm_01139]⌈ The Dcm shall follow the NRC handling for 
RoutineControlService according to ISO 14229-1 [15].⌋() 
[SWS_Dcm_01140]⌈ On reception of the UDS Service RoutineControl (0x31), the 
Dcm module shall check the overall length of the request. If length of the request is 
wrong, the Dcm module shall send NRC 0x13 (Incorrect message length or invalid 
format) to the tester.⌋() 
[SWS_Dcm_01141]⌈ The Dcm shall call the appropriate routine functions of the 
SWC after having performed the total length check and the Mode rules, security level 
and session checks (DcmDspStartRoutineCommonAuthorizationRef, 
DcmDspStopRoutineCommonAuthorizationRef  and 
DcmDspRequestRoutineResultsCommonAuthorizationRef).⌋() 
Note: Subsequent checks have to be performed by the SWC. (SRS_Diag_04000) 
[SWS_Dcm_01194]⌈ On reception of the UDS Service RoutineControl (0x31), for 
every requested RID inside the OBD range (E000-E0FF), the Dcm shall implicitly 
allow sub-function StartRoutine.⌋() 
[SWS_Dcm_00701] ⌈ On reception of the UDS Service RoutineControl (0x31), for 
every requested RID inside the OBD range (E000-E0FF), the Dcm module shall use 
the routineInfo byte value from the configuration (see ECUC_Dcm_01063 : ) in the 
response to the tester.⌋()

<!-- page 162 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
162 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Note: The switch DcmDspEnableObdMirror can not be used to enable an internal 
routing of service $31 to service $08. 
[constr_6031]{OBSOLETE} ⌈ If DcmDspRoutineTidRef is not used, 
DcmDspStartRoutine, and DcmDspRoutineUsePort shall be mandatory.⌋() 
[constr_6032]{OBSOLETE} ⌈ If DcmDspRoutineTidRef is used, 
DcmDspCommonAuthorizationRef, DcmDspRequestRoutineResults, 
DcmDspStopRoutine, DcmDspStartRoutine and DcmDspRoutineUsePort shall 
be disabled.⌋() 
 
7.4.2.14 
 Service 0x3E - Tester Present 
[SWS_Dcm_00251] ⌈ The DCM module shall implement the Tester Present 
(service 0x3E, diagnostic communication and security) of the Unified Diagnostic 
Services for the subfunction values 0x00 and 0x80.⌋()  
This service is used to keep one or multiple servers in a diagnostic session being 
different than the defaultSession. 
 
7.4.2.15 
 Service 0x3D – WriteMemoryByAddress 
[SWS_Dcm_00488] ⌈ The DCM module shall implement the 
WriteMemoryByAddress (service 0x3D) of the Unified Diagnostic Services.⌋()  
This service is used to write data using a physical memory address. 
[SWS_Dcm_00855] ⌈On reception of the UDS Service WriteMemoryByAddress 
(0x3D), the DCM shall check if the requested AddressAndLengthFormatIdentifier is 
supported (refer to configuration parameter 
DcmDspSupportedAddressAndLengthFormatIdentifier), Otherwise the NRC 
0x31 (requestOutOfRange) shall be responded. In case the container 
AddressAndLengthFormatIdentifier is not present, the DCM shall accept all possible 
AddressAndLengthFormatIdentifiers.⌋() 
[SWS_Dcm_00489] ⌈ On reception of the UDS Service WriteMemoryByAddress 
(0x3D), the DCM shall check if the complete memory range to write (from 
‘memoryAddress’ parameter to ‘memoryAddress + memorySize -1’)  is inside the 
allowed memory ranges (check of DcmDspWriteMemoryRangeLow and 
DcmDspWriteMemoryRangeHigh parameters for each 
DcmDspWriteMemoryRangeInfo container). If not, the DCM module shall send NRC 
0x31 (Request out of range).⌋()

<!-- page 163 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
163 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 [SWS_Dcm_00490] ⌈ On reception of the UDS Service WriteMemoryByAddress 
(0x3D), the DCM shall check if the complete memory range (from ‘memoryAddress’ 
parameter to ‘memoryAddress + memorySize -1’)  can be written in the current 
security level (see DcmDspWriteMemoryRangeSecurityLevelRef). If security level 
is not correct, the DCM module shall send NRC 0x33 (securityAccessDenied).⌋()  
[SWS_Dcm_00825] ⌈On reception of the UDS Service WriteMemoryByAddress 
(0x3D), the DCM shall check if the complete memory range (from ‘memoryAddress’ 
parameter to ‘memoryAddress + memorySize -1’)  can be written in the current mode 
condition (see DcmDspWriteMemoryRangeModeRuleRef). If mode condition is not 
correct, the DCM module shall send the calculated negative response code of the 
referenced dcmModeRule.⌋()  
[SWS_Dcm_00491] ⌈ On reception of the UDS Service WriteMemoryByAddress 
(0x3D), and after verification of the validity of the request (see [SWS_Dcm_00489 
and [SWS_Dcm_00490) the DCM module shall call the callout 
Dcm_WriteMemory().⌋()  
[SWS_Dcm_01052] ⌈On reception of the UDS Service WriteMemoryByAddress 
(0x3D), if the request message contains different MemoryIdValue compare to the 
configured values in DcmDspMemoryIdInfo container, the Dcm shall send a NRC 
0x31 (Request out of Range).⌋() 
[SWS_Dcm_01056] ⌈The configured ranges of memory address 
(DcmDspWriteMemoryRangeHigh and DcmDspWriteMemoryRangeLow) should not 
overlap each other.⌋() 
7.4.2.16 
 Service 0x23 – ReadMemoryByAddress 
[SWS_Dcm_00492] ⌈ The DCM module shall implement the 
ReadMemoryByAddress (service 0x23) of the Unified Diagnostic Services.⌋()  
This service is used to read data using a physical memory address. 
 
[SWS_Dcm_00853] ⌈ On reception of the UDS Service ReadMemoryByAddress 
(0x23), the DCM shall check if the requested AddressAndLengthFormatIdentifier is 
supported (refer to configuration parameter 
DcmDspSupportedAddressAndLengthFormatIdentifier), Otherwise the NRC 
0x31 (requestOutOfRange) shall be responded. In case the container 
DcmDspAddressAndLengthFormatIdentifier is not present, the DCM shall accept all 
possible AddressAndLengthFormatIdentifiers. ).⌋()

<!-- page 164 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
164 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00493] ⌈ On reception of the UDS Service ReadMemoryByAddress 
(0x23), the DCM shall check if the complete memory range to read (from 
‘memoryAddress’ parameter to ‘memoryAddress + memorySize -1’)  is inside the 
allowed memory ranges (check of DcmDspReadMemoryRangeLow and 
DcmDspReadMemoryRangeHigh parameters for each 
DcmDspReadMemoryRangeInfo container). If not, the DCM module shall send 
NRC 0x31 (Request out of range).⌋()  
 [SWS_Dcm_00494] ⌈ On reception of the UDS Service ReadMemoryByAddress 
(0x23), the DCM shall check if the complete memory range (from ‘memoryAddress’ 
parameter to ‘memoryAddress + memorySize -1’)  can be readen in the current 
security level (see DcmDspReadMemoryRangeSecurityLevelRef). If security level 
is not correct, the DCM module shall send NRC 0x33 (securityAccessDenied).⌋()  
[SWS_Dcm_00826] ⌈ On reception of the UDS Service ReadMemoryByAddress 
(0x23), the DCM shall check if the complete memory range (from ‘memoryAddress’ 
parameter to ‘memoryAddress + memorySize -1’)  can be readen in the current 
mode condition (see DcmDspReadMemoryRangeModeRuleRef). If mode condition 
is not correct, the DCM module shall send calclulated negative response code of the 
referenced DcmModeRule.⌋()  
[SWS_Dcm_00495] ⌈ On reception of the UDS Service ReadMemoryByAddress 
(0x23), and after verification of the validity of the request (see [SWS_Dcm_00493 
and [SWS_Dcm_00494) the DCM module shall call the callout 
Dcm_ReadMemory().⌋()  
[SWS_Dcm_01053] ⌈On reception of the UDS Service ReadMemoryByAddress 
(0x23), if the request message contains different MemoryIdValue compare to the 
configured values in DcmDspMemoryIdInfo container, the Dcm shall send a NRC 
0x31 (Request out of Range).⌋() 
[SWS_Dcm_01158] ⌈The configured ranges of memory address 
(DcmDspReadMemoryRangeHigh and DcmDspReadMemoryRangeLow) should not 
overlap each other.⌋() 
7.4.2.17 
 Service 0x34 – RequestDownload 
[SWS_Dcm_00496] ⌈ The DCM module shall implement the RequestDownload 
(service 0x34) of the Unified Diagnostic Services.⌋(SWS_BSW_04033)

<!-- page 165 -->

|                                  | NRC |     |                                                                                                                                                                                            | Use Case |     |
| -------------------------------- | --- | --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- | --- |
| 0x31 – requestOutOfRange         |     |     | The specified dataFormatIdentifier is not valid.                                                                                                                                           |          |     |
| 0x70 - uploadDownloadNotAccepted |     |     | An attempt to download to a server's memory cannot be accomplished due to some fault conditions. Note: this NRC will be handled by the callout only if mode rule is not used for this case |          |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
165 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00856] ⌈On reception of the UDS ServiceRequestDownload (0x34), 
the DCM shall check if the requested AddressAndLengthFormatIdentifier is 
supported (refer to configuration parameter 
DcmDspSupportedAddressAndLengthFormatIdentifier), Otherwise the NRC 
0x31 (requestOutOfRange) shall be responded. In case the container 
AddressAndLengthFormatIdentifier is not present, the DCM shall accept all possible 
AddressAndLengthFormatIdentifiers.⌋() 
[SWS_Dcm_01057] ⌈On reception of the UDS ServiceRequestDownload (0x34), if 
the request message contains different MemoryIdValue compare to the configured 
values in DcmDspMemoryIdInfo container, the Dcm shall send a NRC 0x31 
(Request out of Range).⌋() 
[SWS_Dcm_01132]⌈ Following NRC will be the responsibility of the callout function  
NRC 
Use Case 
0x31 –  
requestOutOfRange 
The specified dataFormatIdentifier is 
not valid. 
0x70 - 
uploadDownloadNotAccepted 
An attempt to download to a server's 
memory cannot be accomplished due 
to some fault conditions. 
 
Note: this NRC will be handled by the 
callout only if mode rule is not used for 
this case 
⌋() 
Note: the callout function can, if needed, return also other NRC but the ones above 
won’t be treated by the Dcm module.   
 
This service is used to request the start of a download process. 
 
7.4.2.18 
 Service 0x35 – RequestUpload 
[SWS_Dcm_00499] ⌈ The DCM module shall implement the RequestUpload 
(service 0x35) of the Unified Diagnostic Services.⌋(SWS_BSW_04033)  
[SWS_Dcm_00857] ⌈On reception of the UDS RequestUpload (0x35), the DCM 
shall check if the requested AddressAndLengthFormatIdentifier is supported (refer to 
configuration parameter DcmDspSupportedAddressAndLengthFormatIdentifier), 
Otherwise the NRC 0x31 (requestOutOfRange) shall be responded. In case the 
container AddressAndLengthFormatIdentifier is not present, the DCM shall accept all 
possible AddressAndLengthFormatIdentifiers.⌋()

<!-- page 166 -->

|                                  | NRC |     |                                                                                                                                                                                            | Use Case |     |
| -------------------------------- | --- | --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- | --- |
| 0x31 - requestOutOfRange         |     |     | The specified dataFormatIdentifier is not valid.                                                                                                                                           |          |     |
| 0x70 - uploadDownloadNotAccepted |     |     | An attempt to download to a server's memory cannot be accomplished due to some fault conditions. Note: this NRC will be handled by the callout only if mode rule is not used for this case |          |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
166 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01055] ⌈On reception of the UDS RequestUpload (0x35), if the 
request message contains different MemoryIdValue compare to the configured 
values in DcmDspMemoryIdInfo container, the Dcm shall send a NRC 0x31 
(Request out of Range).⌋() 
[SWS_Dcm_01133]⌈ Following NRC will be the responsibility of the callout function  
NRC 
Use Case 
0x31 -   
requestOutOfRange 
The specified dataFormatIdentifier is 
not valid. 
0x70 - 
uploadDownloadNotAccepted 
An attempt to download to a server's 
memory cannot be accomplished due 
to some fault conditions. 
 
Note: this NRC will be handled by the 
callout only if mode rule is not used for 
this case 
⌋() 
Note: the callout function can, if needed, return also other NRC but the ones above 
won’t be treated by the Dcm module.   
 
This service is used to request the start of a upload process. 
 
7.4.2.19 
 Service 0x36 – TransferData 
[SWS_Dcm_00502] ⌈ The DCM module shall implement the TransferData (service 
0x36) of the Unified Diagnostic Services.⌋(SWS_BSW_04033)  
This service is used to transfer data during a download or upload process. 
 
[SWS_Dcm_00503] ⌈ On reception of the UDS Service TransferData (0x36), if a 
download process is running (RequestDownload service has been previously 
received) and the request format is correct, the DCM module shall call the callout 
Dcm_WriteMemory().⌋(SWS_BSW_04033)  
[SWS_Dcm_00504] ⌈ On reception of the UDS Service TransferData (0x36), if an 
upload process is running (RequestUpload service has been previously received) 
and the request format is correct, the DCM module shall call the callout 
Dcm_ReadMemory().⌋(SWS_BSW_04033)  
[SWS_Dcm_00645] ⌈ On reception of the UDS Service TransferData (0x36), if a 
block sequence error is detected, the DCM module shall trigger a negative response 
with NRC 0x73 (WrongBlockSequenceCounter)⌋()

<!-- page 167 -->

| NRC                              |     |                                                                                                                                                                                                                                                                                                 | Use Case |
| -------------------------------- | --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| 0x24 – requestSequenceError      |     | only for the following conditions: If the RequestDownload or RequestUpload service is active, but the server has already received all data as determined by the memorySize parameter in the active RequestDownload or RequestUpload service                                                     |          |
| 0x31 - requestOutOfRange         |     | Only for the following conditions: The transferRequestParameterRecord contains additional control parameters (e.g. additional address information) and this control information is invalid. The transferRequestParameterRecord is not consistent with the server’s memory alignment constraints |          |
| 0x71 - transferDataSuspended     |     | The data transfer operation was halted due to some fault.                                                                                                                                                                                                                                       |          |
| 0x72 – generalProgrammingFailure |     | If the server detects an error when finalizing the data transfer between the client and server (e.g., via an integrity check).                                                                                                                                                                  |          |
| 0x92 - voltageTooHigh            |     | The voltage measured is higher than the maximum acceptable voltage for downloading data.                                                                                                                                                                                                        |          |
| 0x93 - voltageTooLow             |     | The voltage measured is under the minimum acceptable voltage for downloading data.                                                                                                                                                                                                              |          |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
167 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01173]⌈ Following NRCs shall be the responsibility of the callout 
function 
NRC 
Use Case 
0x24 – requestSequenceError 
only for the following conditions: 
If the RequestDownload or  
RequestUpload service is active, but the 
server has already received all data as 
determined by the memorySize 
parameter in the active  
RequestDownload or RequestUpload 
service 
0x31 - requestOutOfRange 
Only for the following conditions: 
The transferRequestParameterRecord 
contains additional control parameters 
(e.g. additional address information) and 
this control information is invalid.                 
The transferRequestParameterRecord is 
not consistent with the server’s memory 
alignment constraints 
0x71 - transferDataSuspended 
The data transfer operation was halted 
due to some fault. 
0x72 –  
generalProgrammingFailure 
If the server detects an error when 
finalizing the data transfer 
between the client and server (e.g., via 
an integrity check). 
0x92 - voltageTooHigh 
The voltage measured is higher than the 
maximum acceptable voltage for 
downloading data. 
0x93 - voltageTooLow 
The voltage measured is under the 
minimum acceptable voltage for 
downloading data. 
⌋() 
Note: the callout function can, if needed, return also other NRCs but the ones above 
won’t be treated by the Dcm module. 
 
7.4.2.20 
 Service 0x37 – RequestTransferExit 
[SWS_Dcm_00505] ⌈ The DCM module shall implement the RequestTransferExit 
(service 0x37) of the Unified Diagnostic Services.⌋(SWS_BSW_04033)

<!-- page 168 -->

| NRC                                           |     |                                                                                                                                | Use Case |
| --------------------------------------------- | --- | ------------------------------------------------------------------------------------------------------------------------------ | -------- |
| 0x13 - incorrectMessageLengthOrInvalidForma t |     | If the length of the message is wrong.                                                                                         |          |
| 0x24 - requestSequenceError                   |     | The programming process is not completed when a request for this service is received.                                          |          |
| 0x31 – requestOutOfRange                      |     | If the transferRequestParameterRecord contains invalid data                                                                    |          |
| 0x72 – generalProgrammingFailure              |     | If the server detects an error when finalizing the data transfer between the client and server (e.g., via an integrity check). |          |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
168 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01134]⌈ Following NRC will be the responsibility of the callout function  
NRC 
Use Case 
0x13 - 
incorrectMessageLengthOrInvalidForma
t 
If the length of the message is wrong. 
0x24 -   
requestSequenceError 
The programming process is not 
completed when a request for this 
service is received. 
0x31 –  
 requestOutOfRange 
If the 
transferRequestParameterRecord 
contains invalid data 
0x72 –  
generalProgrammingFailure 
If the server detects an error when 
finalizing the data transfer 
between the client and server (e.g., 
via an integrity check). 
⌋() 
Note: the callout function can, if needed, return also other NRC but the ones above 
won’t be treated by the Dcm module 
 
This service is used to terminate a download or upload process.

<!-- page 169 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
169 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.4.2.21 
 Service 0x38 – RequestFileTransfer 
 
[SWS_Dcm_01083]⌈ The Dcm module shall implement the RequesFileTransfer 
(service 0x38) of the Unified Diagnostic Services by calling a callout.⌋() 
This service is used to request the start of a file transfer process according to ISO-
14229-1. 
[SWS_Dcm_01084]⌈ The Dcm shall process RequestFileTransfer accoding to [5] 
and call XXX_ProcessRequestFileTransfer after the Full length check. Further 
checks shall be performed in the callout.⌋() 
[SWS_Dcm_01085]⌈ The Dcm shall pass the parameter of the 
RequestFileTransfer request to the parameter with the same name of the 
XXX_ProcessRequestFileTransfer operation.⌋() 
[SWS_Dcm_01086]⌈ If the parameters in the RequestFileTransfer request are 
smaller than the according paramters in the XXX_ProcessRequestFileTransfer 
operation, the Dcm shall adapt the size to the size expected by 
XXX_ProcessRequestFileTransfer.⌋()  
[SWS_Dcm_01087]⌈ If the parameters in the RequestFileTransfer request are 
greater  than the according parameters in the 
XXX_ProcessRequestFileTransfer operation, the Dcm shall send a negative 
response with NRC 0x31 (RequestOutOfRange).⌋() 
[SWS_Dcm_01088] ⌈ If the operation ProcessRequestFileTransfer returns value 
E_NOT_OK, the Dcm module shall send a negative response with NRC code equal 
to the parameter ErrorCode parameter value.⌋() 
[SWS_Dcm_01089]⌈ ⌈ If the parameter is not part of the request, the Dcm shall 
set the according value to 0 in the XXX_ProcessRequestFileTransfer operation 
⌋(). 
[SWS_Dcm_01090]⌈ The configuration parameter 
DcmRequestFileTransferFileSizeParameterLength shall define the size of the 
parameter filePathAndName of the XXX_ProcessRequestFileTransfer 
operation.⌋() 
[SWS_Dcm_01091]⌈ The configuration parameter 
DcmRequestFileTransferLengthFormatIdentifier shall define the size of the 
parameter filePathAndName of the XXX_ProcessRequestFileTransfer 
operation ⌋()

<!-- page 170 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
170 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.4.2.22 
Service 0x85 - ControlDTCSetting 
[SWS_Dcm_00249] ⌈ The DCM module shall implement UDS Service 
ControlDTCSetting (0x85) for DTCSettingType on or off.⌋()  
An external test tool can request an ECU to either disable or enable DTC storage in 
the ECUs error memory by sending a UDS Service 0x85 request with subfunction on 
or off. 
[SWS_Dcm_00304] ⌈On reception of the UDS Service 0x85 with 
DTCSettingType=on and the optional parameter DTCSettingControlOptionRecord is 
NOT present in the request message, the DCM module shall call 
Dem_DcmEnableDTCSetting(DTCGroup, DTCKind)with DTCGroup =  
DEM_DTC_GROUP_ALL_DTCS and DTCKind = 
DEM_DTC_KIND_ALL_DTCS.SRS_Diag_04010) 
[SWS_Dcm_01063]⌈ On reception of the UDS Service 0x85 with 
DTCSettingType=on and the optional parameter DTCSettingControlOptionRecord is 
present in the request message, the DCM module shall call 
Dem_DcmEnableDTCSetting(DTCGroup, DTCKind)with DTCGroup =  
DTCSettingControlOptionRecord of the request message and DTCKind = 
DEM_DTC_KIND_ALL_DTCS. ⌋ (SRS_Diag_04010) 
This requirement is only valid if DcmSupportDTCSettingControlOptionRecord is set 
to true (see [SWS_Dcm_00829] and [SWS_Dcm_00852]) 
[SWS_Dcm_01064]⌈ On reception of the UDS Service 0x85 with 
DTCSettingType=off and the optional parameter DTCSettingControlOptionRecord is 
NOT present in the request message, the DCM module shall call 
Dem_DcmDisableDTCSetting(DTCGroup, DTCKind)with DTCGroup = 
DEM_DTC_GROUP_ALL_DTCS and DTCKind = DEM_DTC_KIND_ALL_DTCS.⌋( 
SRS_Diag_04010) 
[SWS_Dcm_00783] ⌈ In case of Dem_DcmEnableDTCSetting returns 
DEM_CONTROL_DTC_SETTING_OK (see [SWS_Dcm_00304]), the DCM shall 
invoke a mode switch of the ModeDeclarationGroupPrototype 
DcmControlDTCSetting by calling SchM_Switch_<bsnp>_DcmControlDTCSetting 
(RTE_MODE_DcmControlDTCSetting_ENABLEDTCSETTING).⌋()  
[SWS_Dcm_00406] ⌈On reception of the UDS Service 0x85 with 
DTCSettingType=off and the optional parameter DTCSettingControlOptionRecord is 
present in the request message, the DCM module shall call 
Dem_DcmDisableDTCSetting(DTCGroup, DTCKind)with DTCGroup = 
DTCSettingControlOptionRecord of the request message and DTCKind = 
DEM_DTC_KIND_ALL_DTCS.⌋(SRS_Diag_04010)  
This requirement is only valid if DcmSupportDTCSettingControlOptionRecord is set 
to true (see [SWS_Dcm_00829] and [SWS_Dcm_00852])

<!-- page 171 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
171 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00784] ⌈ In case of Dem_DcmDisableDTCSetting returns 
DEM_CONTROL_DTC_SETTING_OK (see [SWS_Dcm_00406] ), the DCM shall 
invoke a mode switch of the ModeDeclarationGroupPrototype 
DcmControlDTCSetting by calling SchM_Switch_<bsnp>_DcmControlDTCSetting 
(RTE_MODE_DcmControlDTCSetting_DISABLEDTCSETTING).⌋()  
[SWS_Dcm_00751] ⌈ In case the DTCSetting is disabled and a transitions to 
default session or upon any diagnostic session change where the new session do 
not support UDS Service ControlDTCsetting anymore, the DCM module shall call 
Dem_DcmEnableDTCSetting(DTCGroup, DTCKind)with DTCGroup =  
DEM_DTC_GROUP_ALL_DTCS and DTCKind = DEM_DTC_KIND_ALL_DTCS; as 
well as switch the mode DcmControlDTCSetting to ENABLEDTCSETTING.⌋()  
For some use-cases the DCM may re-enable the controlDTCsetting due to external 
changed mode conditions: 
[SWS_Dcm_00752] ⌈ In case the DTCSetting is disabled and at least one 
referenced arbitrary ModeDeclarationGroupPrototypes (see configuration parameter 
DcmDspControlDTCSettingReEnableModeRuleRef) for service ControlDTCSetting 
(0x85) with DTCSettingType off (0x02) are not fulfilled anymore; the DCM module 
shall call Dem_DcmEnableDTCSetting(DTCGroup, DTCKind)with DTCGroup =  
DEM_DTC_GROUP_ALL_DTCS and DTCKind = DEM_DTC_KIND_ALL_DTCS  as 
well as switch the mode DcmControlDTCSetting to ENABLEDTCSETTING.⌋()  
Note: This active observation of the referenced mode declaration groups can either 
be achieved by polling the mode condtion each MainFuntion cycle or by attaching to 
the change notification of mode declaration group (SchM will trigger a BSWEntitiy in 
DCM on changes of this mode declaration group) 
 
[SWS_Dcm_00829] ⌈In case the configuration parameter 
DcmSupportDTCSettingControlOptionRecord  is set to true and  the length of the 
optional parameter DTCSettingControlOptionRecord  in the request is different from 
3 bytes, the Dcm shall return NRC 0x13 (Incorrect message length or invalid format) 
to the tester.⌋()  
[SWS_Dcm_00852] ⌈In case the configuration parameter 
DcmSupportDTCSettingControlOptionRecord  is set to false the DCM shall return 
NRC 0x13 (Incorrect message length or invalid format)  if any data is present after 
the subFunction.⌋()  
[SWS_Dcm_00830] ⌈In case of Dem_DcmDisableDTCSetting or 
Dem_DcmEnableDTCSetting returns 
DEM_CONTROL_DTC_WRONG_DTCGROUP (wrong groupOfDTC), the Dcm shall 
return NRC 0x31 (RequestOutOfRange).⌋()

<!-- page 172 -->

|     | Relevant OBD |     | Support in the DCM |
| --- | ------------ | --- | ------------------ |
|     | Service      |     |                    |
|     | Identifier   |     |                    |
| $01 |              |     | Supported          |
| $02 |              |     | Supported          |
| $03 |              |     | Supported          |
| $04 |              |     | Supported          |
| $06 |              |     | Supported          |
| $07 |              |     | Supported          |
| $08 |              |     | Supported          |
| $09 |              |     | Supported          |
| $0A |              |     | Supported          |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
172 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
7.4.2.23 
Service 0x87 – LinkControl 
 
This service is used to gain bus bandwidth for diagnostic purposes 
 
The Service LinkControl (0x87) is user optional. There are different project 
specific use cases which are not handled in the default Dcm. One use case is to 
switch the bandwidth in application an other use case performs an OEM bootloader 
jump.  
 
Therefore the service LinkControl needs to be implemented project specific as 
external service (refer to Chapter 8.9 DCM as Service-Component) 
7.4.3 OBD Services 
7.4.3.1 Overview 
The following table defines the OBD Services supported by the DCM. 
Relevant OBD 
Service 
Identifier 
Support in the DCM 
$01 
Supported 
$02 
Supported 
$03 
Supported 
$04 
Supported 
$06 
Supported 
$07 
Supported 
$08 
Supported 
$09 
Supported 
$0A 
Supported 
Table 1: Support for OBD services in the DCM 
7.4.3.2 General behavior 
In many cases, the DCM protocol allows the bundling of several requests (for 
example several “PIDs”) and the corresponding bundling of the responses.  The 
descriptions of the behavior for the individual services do not explicitly consider this.  
As the DCM needs to comply with OBD standard (as is defined through various 
requirements below), the DCM might need to repeat the steps defined below to 
parse a request and assemble a valid response. 
 
 
 
In a vehicle there can be 3 different types of OBD ECUs: 
 Master ECU (one per vehicle) 
 Primary ECU (several per vehicle) 
 Dependent / Secondary ECUs (several per vehicle) 
 
From the Basic Software point of view Dependent / Secondary ECUs doesn't need 
any specific OBD functionality. In Dependent / Secondary ECUs OBD-relevant

<!-- page 173 -->

| Functionality              | Master ECU | Primary ECU | Dependent / Secondary ECU |
| -------------------------- | ---------- | ----------- | ------------------------- |
| OBD Scantool Communication | Yes        | Yes         | No                        |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
173 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
information will not be stored in the Basic Software (e.g. no direct communication 
with the scan tool). The respective OBD functionality might be handeled in 
Dependent / Secondary ECUs by a SWC. 
 
The following OBD requirements are only valid for Master and Primary ECUs.  
If necessary the OBD requirements differenciate between Master and Primary 
Requirement. 
 
The following table gives an overview about which OBD functionality must be 
supported in a Master ECU, Primary ECU or Dependent / Secondary ECU: 
 
Functionality 
Master ECU 
Primary ECU 
Dependent / 
Secondary ECU 
OBD Scantool Communication 
Yes 
Yes 
No 
Table 7:  Overview about OBD functionality in different OBD ECUs 
 
[SWS_Dcm_00077] ⌈ When calling the DEM module for OBD services, the DCM 
module shall use the following values for the parameter DTCOrigin: 
Service $0A uses DEM_DTC_ORIGIN_PERMANENT_MEMORY 
All other services use 
DEM_DTC_ORIGIN_PRIMARY_MEMORY⌋(SWS_BSW_04058)  
7.4.3.3 Service $01 – Request Current Powertrain diagnostic Data 
[SWS_Dcm_00243] ⌈ The DCM module shall implement the OBD service $01 
(Request Current Powertrain diagnostic Data) in compliance to all provisions of the 
OBD standard.⌋(SWS_BSW_04082, SWS_BSW_04001)  
Using Service $01, an external test tool can request an emission-related ECU to 
return PID-values or to return the supported PIDs.  OBD reserves certain PIDs for 
the special purpose of obtaining the list of available PIDs in a certain range.  These 
PIDs are called “availability PIDs” and are $00, $20, $40, $60, $80, $A0, $C0 an 
$E0. 
 
The DCM collects the PID information from 1 to n SW-Cs. This applies in particular 
for PIDs which contain several data values for potentially different sources.  
Example: PID$83 reports Nox Sensor Data for sensor 1 and sensor 2 in one  
composed PID which might come from different SW-C. 
 
 
The DCM configuration defines the PIDs that are available on the ECU.  The DCM 
configuration defines for each such PID: 
 The PID Identifier (see configuration parameter DcmDspPidIdentifier) 
 Indication of the PID is used or not (for postbuild configuration) (see 
configuration parameter DcmDspPidUsed) 
 The size of the PID (see configuration parameter DcmDspPidSize) 
 The supported information for this PID (see configuration parameter  
DcmDspPidSupportInfo)

<!-- page 174 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
174 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
 List of data (DcmDspPidData) for the PID with the following configuration for 
every data 
 
 The length of the data associated with the PID (see configuration 
parameter DcmDspPidDataSize) 
 The position of the data in the PID (see configuration parameter 
DcmDspPidDataPos) 
 The reference to the supported information container (see configuration 
parameter DcmDspPidDataSupportInfo) 
 The Xxx_ReadData() function that the DCM must call to obtain the 
current value of the data or the name of the port that the DCM uses to 
obtain the current value through the RTE from a SW-C (see configuration 
parameters DcmDspPidDataReadFnc and DcmDspPidDataUsePort) 
[SWS_Dcm_00407] ⌈ On reception of an OBD Service $01 request with only 
“availability PIDs” as parameter, the DCM shall respond with the corresponding 
supported (=configured) PIDs encoded according to the OBD standard.⌋()  
To obtain the value for a PID, the DCM uses the configured Xxx_ReadData() 
functions for every data of the PID. 
To provide OBD Service $01, the DCM relies on external functions that allow it to 
obtain the value of the PIDs.  There is one such function per data of every PID that is 
needed by the DCM. 
 
When using a Xxx_ReadData() function, the DCM provides a buffer of the correct 
length, which is filled by the function with the data PID value.  
[SWS_Dcm_00408] ⌈ On reception of an OBD Service $01 request with only  PIDs 
that are not “availability PIDs”, the DCM shall obtain the current value of these PIDs 
by invoking the configured Xxx_ReadData() functions for every data of the PID and 
shall return these values as response to Service $01.⌋()  
[SWS_Dcm_00943] ⌈ On reception of an OBD Service $01 request with a mixure 
of “avalibility PIDs” and not “avalibility PIDs”, this request shall be ignored by the 
Dcm.⌋() 
The entity providing the actual implementation of the Xxx_ReadData() function for 
a specific signal of a PID might be a SW-C or another basic software module.  The 
origin of the function is not known to the DCM but is part of the DCM configuration.  
Some PIDs are provided by the DEM.  These PIDs are also explicitly configured in 
the DCM configuration and it is the responsibility of a correct DCM configuration to 
make the Xxx_ReadData() function point to the correct function provided by the 
DEM. 
 
For certain PIDs, the DEM provides the function to obtain the PID  value.  Which 
PIDs come from the DEM are part of the DCM configuration.

<!-- page 175 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
175 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Note: For PIDs where Dem provides the function, DcmDspPidDataUsePort for that 
PID should be set to USE_DATA_SYNCH_FNC and DcmDspPidDataReadFnc shall 
point to the function Dem_DcmReadDataOfPID<NN> where <NN> represents the Id 
of the PID. 
 
The data byte A of the PIDs contain the support status of the subsequent data bytes. 
Since not all data values might be available due to the particular vehicle 
configuration (e.g. there is only a Nox-sensor 1 available in the vehicle in the 
example above), the PID response contains in this data byte A the information about 
the support status of the following data values. Note, that the PIDs always contain 
the same number of bytes – even if not all values are really available. 
 
[SWS_Dcm_00621] ⌈ If a PID contains support information (presence of 
DcmDspPidDataSupportInfo container) the DCM shall add the support information 
in the diagnostic response.⌋()  
 
[SWS_Dcm_00622] ⌈ If a PID contains support information (presence of 
DcmDspPidDataSupportInfo container) the DCM shall calculate the support 
information value according to the available data for this PID:  for every 
DcmDspPidData container existing for this PID, the associated support information 
bits, referenced in DcmDspPidDataSupportInfo,  shall be set to one⌋()  
 
The response to the OBD-tester needs to be composed out of the available data  
values. Data bytes that are not provided by an SW-C need to be replaced with  
fill-byte to obtain a complete PID contents. 
 
[SWS_Dcm_00623] ⌈When responding to OBD Service $01, the DCM shall put fill-
bytes between DcmDspPidData in the PID whenever content bytes are missing in 
order to fit to the PID size (see configuration parameter DcmDspPidSize).⌋() 
[SWS_Dcm_00944] ⌈ The Dcm shall set the fill bytes to 0x00.⌋() 
Note: If other fill-bytes than 0x00 are needed by legistlation, the application has to 
provide the value of the fill-byte. 
[SWS_Dcm_00718] ⌈ To serialize the required AUTOSAR data types (signed- and 
unsigned integer) into the response message of OBD Service $01 responses the 
target endianness configured in DcmDspPidDataEndianness shall be considered 
for DcmDspPidData elements having DcmDspPidDataUsePort set to 
USE_DATA_SENDER_RECEIVER. In case DcmDspPidDataEndianness is not 
present, the DcmDspDataDefaultEndianness shall be used instead.⌋()

<!-- page 176 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
176 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.4.3.4 Service $02 – Request Power Train FreezeFrame Data 
[SWS_Dcm_00244] ⌈ The DCM shall implement OBD Service $02 (Request Power 
Train FreezeFrame Data) in compliance to all provisions of the OBD 
standard.⌋(SWS_BSW_04082, SWS_BSW_04001)  
For OBD-relevant FreezeFrames AUTOSAR only supports frame 0, which is the 
minimum required by legislation. 
[SWS_Dcm_00409] ⌈ The DCM shall ignore all requests regarding record-numbers 
that are not 0⌋()  
[SWS_Dcm_00972] ⌈ On reception of an OBD Service $02 request with a mixure 
of “avalibility PIDs” and not “avalibility PIDs”, this request shall be ignored by the 
Dcm.⌋() 
[SWS_Dcm_00973] ⌈When responding to OBD Service $02, the DCM shall put fill-
bytes between DcmDspPidData in the PID whenever content bytes are missing in 
order to fit to the PID size (see configuration parameter DcmDspPidSize).⌋() 
[SWS_Dcm_00974] ⌈ The Dcm shall set the fill bytes to 0x00.⌋() 
Note: If other fill-bytes than 0x00 are needed by legistlation, the application has to 
provide the value of the fill-byte. 
 
The following sections define how specific PIDs are handled by the DCM. 
7.4.3.4.1 Service $02 – PID$02 
 
An external tester can request the DTC that caused a FreezeFrame to be stored by 
using the Service $02 with the PID value $02. 
[SWS_Dcm_00279] ⌈ On reception of a request for Service $02 with PID $02, the 
DCM shall call Dem_DcmGetDTCOfOBDFreezeFrame() with FrameNumber set to 
0x00 to get the DTC number⌋(SRS_Diag_04010, SWS_BSW_04058)  
The DEM module returns the corresponding DTC. Note that  
this 2-byte DTC is packed into the 4-byte data returned by the call to  
Dem_DcmGetDTCOfOBDFreezeFrame ().  see DEM specification on how this is 
done. 
 
[SWS_Dcm_01061]⌈ If Dem_DcmGetDTCOfOBDFreezeFrame returns 
E_NOT_OK, the Dcm shall answer positively with $0000 (indicates no stored freeze 
frame data).⌋() 
7.4.3.4.2 Service $02 – availability PID

<!-- page 177 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
177 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Using Service $02, an external tester may request the supported PIDs for a specific 
freeze-frame by using the “availability PIDs”. 
[SWS_Dcm_00284] ⌈ On reception of a service $02 request with an “availability 
PID”, the DCM shall respond with the corresponding supported (=configured) PIDs 
encoded according to the OBD standard.⌋(SRS_Diag_04010)  
7.4.3.4.3 Service $02 – other PIDs  
 
Using Service $02, an external tester may request the values of specific PIDs in 
specific FreezeFrames. 
[SWS_Dcm_00286] ⌈ On reception of a service $02 request with a PID that is not 
an “availability PID” and is not $02, the DCM shall call 
Dem_DcmReadDataOfOBDFreezeFrame() for every data of the PID with the 
following parameter values: 
PID = the PID received in the OBD request 
DestBuffer = a buffer in which the callee can write the value of the PID 
BufSize = the size of the DestBuffer, this must be at least equal to the size needed to 
store the value of the PID as configured in the DCM 
DataElementIndexOfPid = implicit index (from 0 to n) of the DataElement calculated 
by DCM according to the order of the DataElement positions in the PID (see 
parameter DcmDspPidDataPos)⌋(SRS_Diag_04010)  
 
Note that is not necessary for the DCM module to lock or unlock the record updates 
of the DEM module. 
[SWS_Dcm_00287] ⌈ Upon the completion of SWS_Dcm_00286, the DCM shall 
generate a response message including the respective PID, FreezeFrame Number 
and the associated data record for the requested FreezeFrame number.⌋()  
[SWS_Dcm_01252]⌈ If Dem_DcmReadDataOfOBDFreezeFrame() returns 
E_NOT_OK and a single PID is requested, the Dcm shall not provide any 
answer.⌋() 
[SWS_Dcm_01253]⌈ If Dem_DcmReadDataOfOBDFreezeFrame() returns 
E_NOT_OK and all PIDs from the requested multiple PID(s) are not supported, the 
Dcm shall not provide any answer.⌋() 
[SWS_Dcm_01254]⌈ If Dem_DcmReadDataOfOBDFreezeFrame() returns 
E_NOT_OK and at least one PID from the requested multiple PID(s) is supported, 
the Dcm shall send a positive response including the data of the supported 
PID(s).⌋()

<!-- page 178 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
178 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.4.3.5 Service $03 / $07 / $0A – Obtaining DTCs 
[SWS_Dcm_00245] ⌈ The DCM module shall implement OBD Service $03 
(Request emission-related diagnostic trouble codes) in compliance to all provisions 
of the OBD standard.⌋(SWS_BSW_04082, SWS_BSW_04001)  
[SWS_Dcm_00410] ⌈ The DCM module shall implement OBD Service $07 
(Request Emission-Related Diagnostic Trouble Codes Detected during Current or 
Last Completed Driving Cycle) in compliance to all provisions of the OBD 
standard.⌋(SWS_BSW_04082, SWS_BSW_04001)  
[SWS_Dcm_00411] ⌈ The DCM module shall implement OBD Service $0A 
(Request Emission-Related Diagnostic Trouble Codes with Permanent Status) in 
compliance to all provisions of the OBD standard.⌋(SWS_BSW_04082, 
SWS_BSW_04001)  
An external test tool can request an emission-related ECU to report all stored, 
pending or permanent emission-related DTCs by sending the request $03, $07, $0A 
respectively.  
 
[SWS_Dcm_00289] ⌈ When receiving a request for OBD Service $03, the DCM 
module shall obtain from the DEM all DTCs in primary memory and with a 
“confirmed” status using the functions Dem_DcmSetDTCFilter() and 
Dem_DcmGetNextFilteredDTC().⌋(SRS_Diag_04010)  
Note: The Dcm module can get an indication of the number of records that will be 
found using Dem_DcmGetNextFilteredDTC() by using 
Dem_DcmGetNumberOfFilteredDTC(). This allows the implementation to 
calculate the total size of the response before cycling through the DTCs. 
[SWS_Dcm_00412] ⌈ When receiving a request for OBD Service $07, the DCM 
module shall obtain from the DEM module all DTCs in primary memory with a 
“pending” status using the functions Dem_DcmSetDTCFilter() and 
Dem_DcmGetNextFilteredDTC().⌋(SRS_Diag_04010)  
Note: The Dcm module can get an indication of the number of records that will be 
found using Dem_DcmGetNextFilteredDTC() by using 
Dem_DcmGetNumberOfFilteredDTC(). This allows the implementation to 
calculate the total size of the response before cycling through the DTCs. 
[SWS_Dcm_00330] ⌈ When receiving a request for OBD Service $0A, the DCM 
module shall obtain from the DEM all DTCs stored in permanent memory using the 
functions Dem_DcmSetDTCFilter() and 
Dem_DcmGetNextFilteredDTC().⌋(SRS_Diag_04010)

<!-- page 179 -->

| Parameters to Dem DcmSetDTCFilter |                                           |                                           |                                           |
| --------------------------------- | ----------------------------------------- | ----------------------------------------- | ----------------------------------------- |
| OBD Service                       | $03                                       | _ $07                                     | $0A                                       |
| DTCStatusMask                     | 0x08 (confirmed bit set)                  | 0x04 (pending bit set)                    | 0x00                                      |
| DTCKind                           | DEM DTC KIND _ _ _ EMISSION REL DT _ _ CS | DEM DTC KIND _ _ _ EMISSION REL DT _ _ CS | DEM DTC KIND _ _ _ EMISSION REL DTC _ _ S |
| DTCFormat                         | DEM DTC FORMAT _ _ OBD                    | DEM DTC FORMAT _ _ OBD                    | DEM DTC FORMAT _ _ _ OBD                  |
| DTCOrigin                         | _ DEM DTC ORIGIN _ _ _ PRIMARY MEMORY     | _ DEM DTC ORIGIN _ _ _ PRIMARY MEMORY     | DEM DTC ORIGIN _ _ _ PERMANENT            |
| FilterWithSeverity                | _ DEM FILTER WITH _ _ _ SEVERITY NO       | _ DEM FILTER WITH _ _ _ SEVERITY NO       | DEM FILTER WITH _ _ _ SEVERITY NO _       |
| DTCSeverityMask                   | _ Not relevant                            | _ Not relevant                            | Not relevant                              |
| FilterForFault DetectionCounter   | DEM FILTER _ _ FOR FDC NO                 | DEM FILTER _ _ FOR FDC NO                 | DEM FILTER _ _ FOR FDC NO                 |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
179 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Note: The Dcm module can get an indication of the number of records that will be 
found using Dem_DcmGetNextFilteredDTC() by using 
Dem_DcmGetNumberOfFilteredDTC(). This allows the implementation to 
calculate the total size of the response before cycling through the DTCs. 
 
The following table illustrates the parameters the DCM module must use when 
calling Dem_DcmSetDTCFilter() in response to a request for OBD Service $03, 
$07 or $0A. 
Parameters to Dem_DcmSetDTCFilter 
OBD Service 
$03 
$07 
$0A 
DTCStatusMask 
0x08  
(confirmed bit set) 
0x04 
(pending bit set) 
0x00 
DTCKind 
DEM_DTC_KIND_ 
EMISSION_REL_DT
CS 
DEM_DTC_KIND_ 
EMISSION_REL_DT
CS 
DEM_DTC_KIND_ 
EMISSION_REL_DTC
S 
DTCFormat 
DEM_DTC_FORMAT
_OBD 
DEM_DTC_FORMAT
_OBD 
DEM_DTC_FORMAT_
OBD 
DTCOrigin 
DEM_DTC_ORIGIN_ 
PRIMARY_MEMORY 
DEM_DTC_ORIGIN_ 
PRIMARY_MEMORY 
DEM_DTC_ORIGIN_ 
PERMANENT 
FilterWithSeverity 
DEM_FILTER_WITH
_ 
SEVERITY_NO 
DEM_FILTER_WITH
_ 
SEVERITY_NO 
DEM_FILTER_WITH_ 
SEVERITY_NO 
DTCSeverityMask 
Not relevant 
Not relevant 
Not relevant 
FilterForFault 
DetectionCounter 
DEM_FILTER_ 
FOR_FDC_NO 
DEM_FILTER_ 
FOR_FDC_NO 
DEM_FILTER_ 
FOR_FDC_NO 
 
When using paged buffer mechanism, in some case, it’s possible that the number of 
DTC matching the filter change between the calculation of the total size, needed for 
the first page transmission, and the sending of the further pages. For this reason, the 
requirement SWS_Dcm_00587 and SWS_Dcm_00588 shall be considered for the 
implementation of this service. 
 
[SWS_Dcm_01227]⌈ Dem_DcmGetNextFilteredDTC returns 
DEM_FILTERED_NO_MATCHING_ELEMENT and at least one matching element 
could be retrieved before, the Dcm shall send a positive response including these 
data elements and the number of DTCs.⌋() 
[SWS_Dcm_01228]⌈ If Dem_DcmGetNextFilteredDTC returns 
DEM_FILTERED_NO_MATCHING_ELEMENT and no matching element could be 
retrieved before, the Dcm shall send a positive response with the number of DTCs 
set to 0x00.⌋() 
 
7.4.3.6 Service $04 – Clear/reset emission-related diagnostic information 
[SWS_Dcm_00246] ⌈ The Dcm module shall implement OBD Service $04 
(Clear/reset emission-related diagnostic information) in compliance to all provisions 
of the OBD standard.⌋(SWS_BSW_04082, SWS_BSW_04001)

<!-- page 180 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
180 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
An external test tool can request an emission–related ECU to clear the error memory 
by sending the request $04. 
[SWS_Dcm_00004] ⌈ When receiving a request for OBD Service $04, the Dcm 
module shall call the operation DcmClearDTC with the following parameter values: 
DTC = DEM_DTC_GROUP_ALL_DTCS  
DTCFormat: DEM_DTC_FORMAT_OBD                                                          
DTCOrigin = DEM_DTC_ORIGIN_PRIMARY_MEMORY⌋(SRS_Diag_04010, 
SWS_BSW_04058, SWS_BSW_04065)  
[SWS_Dcm_00413] ⌈ In case Dem_DcmClearDTC() returns DEM_CLEAR_OK, 
the Dcm module shall send a positive response.⌋(SRS_Diag_04010)  
[SWS_Dcm_00703] ⌈ In case Dem_DcmClearDTC() returns 
DEM_CLEAR_PENDING, the Dcm shall invoke Dem_DcmClearDTC() on next 
Dcm_MainFunction call again. It is up to the DCM to send NRC 78 to respect the 
response behaviour⌋()  
[SWS_Dcm_00704] ⌈ In case Dem_DcmClearDTC() returns 
DEM_CLEAR_FAILED, the Dcm shall send a negative response 0x22 – 
conditionsNotCorrect.⌋()  
[SWS_Dcm_00967] ⌈ In case Dem_DcmClearDTC() returns DEM_CLEAR_BUSY, 
the Dcm shall send a negative response 0x22 – ConditionsNotCorrect.⌋()  
[SWS_Dcm_01067]⌈ In case Dem_DcmClearDTC() returns 
DEM_CLEAR_MEMORY_ERROR, the DCM module shall send a negative response 
0x22 - ConditionNotCorrect.⌋() 
 
 
7.4.3.7 Service $06 – Request On-Board Monitoring Test-results for Specific 
Monitored Systems 
7.4.3.7.1 General requirements 
[SWS_Dcm_00414] ⌈ The DCM module shall implement OBD Service $06 
(Request On-Board Monitoring Test-results for Specific Monitored Systems) in 
compliance to all provisions of the OBD standard.⌋(SWS_BSW_04082, 
SWS_BSW_04001)  
Using Service $06, an external test tool can request an emission-related ECU to 
return the DTR’s associated with the OBDMID or to return the supported OBDMIDs. 
OBD reserves certain OBDMIDs for the special purpose of obtaining the list of 
supported OBDMIDs in a certain range.  These OBDMIDs are called “availability 
OBDMIDs” and are $00, $20, $40, $60, $80, $A0, $C0 an $E0.

<!-- page 181 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
181 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
A tester request for supported OBDMIDs may contain up to six (6) “availability 
OBDMIDs”. 
[SWS_Dcm_00945] ⌈ On reception of an OBD Service $06 request with “availability 
OBDMIDs” together with other OBDMIDs as parameter, the DCM module shall 
ignore the request.⌋() 
[SWS_Dcm_00956] ⌈ On reception of an OBD Service $06 request with multiple 
non-availability OBDMIDs, the DCM module shall ignore the request.⌋() 
7.4.3.7.2 Test results obtained via DEM interaction 
The maintenance of the DTRs lies within the responsibility of the DEM. SW-Cs 
reporting DTRs use dedicated interfaces offered by the DEM. Upon requests from 
the tester the DCM retrieves the information from the DEM using dedicated DEM 
interfaces. There is no direct interaction between the DCM and SW-Cs. 
 
[SWS_Dcm_00957] ⌈On reception of an OBD Service $06 request with only 
“availability OBDMID(s)” as parameter(s), the DCM module shall obtain the 
supported OBDMIDs by calling the DEM interface 
Dem_DcmGetAvailableOBDMIDs()for each “availability OBDMID ($00, $20, …)” 
contained within the request  and concatenate the results within the response 
message.⌋() 
[SWS_Dcm_00958] ⌈ On reception of an OBD Service $06 request with an 
OBDMID that is not an “availability OBDMID”, the DCM module shall call the DEM 
interface Dem_DcmGetNumTIDsOfOBDMID() to obtain the TIDs available for the 
requested OBDMID and then recurrently call the interface Dem_DcmGetDTRData() 
for the number of reported TIDs to obtain the associated DTR data. ⌋() 
7.4.3.8 Service $08 – Request Control of On-Board System, Test or Component 
[SWS_Dcm_00417] ⌈ The DCM module shall implement OBD Service $08 
(Request Control of On-Board System, Test or Component) in compliance to all 
provisions of the OBD standard.⌋(SWS_BSW_04082, SWS_BSW_04001)  
Using Service $08, an external test tool can control an on-board system, test or 
component using a TID.  OBD reserves certain TIDs for the special purpose of 
obtaining the list of supported TIDs in a certain range.  These TIDs are called 
“availability TIDs” and are $00, $20, $40, $60, $80, $A0, $C0 an $E0. 
 
The DCM module’s configuration defines the TIDs that are available on the ECU for 
the purpose of OBD Service $08.  The configuration defines for each such TID (see 
configuration parameter DcmDspRequestControlTestId): 
 the name of the port the DCM uses to access the RequestControlServices 
interface (see configuration parameter DcmDspRequestControl) 
 the number of bytes this function takes as input (see  configuration parameter 
DcmDspRequestControlInBufferSize)

<!-- page 182 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
182 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 the number of bytes this function writes as output (see configuration 
parameter DcmDspRequestControlOutBufferSize) 
 
 
To provide OBD Service $08, the DCM relies on external functions configured per 
TID 
[SWS_Dcm_00418] ⌈ On reception of an OBD Service $08 request with one or 
more “availability TIDs” as parameter, the DCM module shall respond with the 
corresponding supported (=configured) TIDs.⌋()  
[SWS_Dcm_00947] ⌈ On reception of an OBD Service $08 request “availability 
TIDs” together with other TIDs as parameter, the DCM module shall ignore the 
request.⌋() 
[SWS_Dcm_00419] ⌈ On reception of an OBD Service $08 request with a TID that 
is not an “availability TID”, the DCM module shall invoke the configured 
Xxx_RequestControl() function with the following parameters values: 
InBuffer: data contained in the OBD request (the size of which must correspond to 
the size configured in the DCM module’s configuration) 
OutBuffer: space in which the RequestControl function can store its result (the size of 
the buffer is taken from the DCM module’s configuration)⌋()  
[SWS_Dcm_00420] ⌈ After the execution of SWS_Dcm_00419, the Dcm module 
shall respond to the service request using the data stored by the RequestControl 
function in the OutBuffer.⌋()  
[SWS_Dcm_00948] ⌈ As specified in [20], unused data bytes shall be filled with 
$00.⌋() 
[SWS_Dcm_01192]⌈ If Xxx_RequestControl() doesn't return E_OK, the Dcm 
shall return NRC 0x22.⌋() 
 
7.4.3.9 Service $09 – Request Vehicle Information 
[SWS_Dcm_00421] ⌈ The DCM module shall implement OBD Service $09 
(Request Vehicle Information) in compliance to all provisions of the OBD 
standard.⌋(SWS_BSW_04082, SWS_BSW_04001)  
Using Service $09, an external test tool can request vehicle information or can obtain 
lists of supported vehicle information.  OBD reserves certain InfoTypes for the 
special purpose of obtaining the list of supported InfoTypes in a certain range.  
These Infotypes are called “availability InfoTypes” and are $00, $20, $40, $60, $80, 
$A0, $C0 an $E0.

<!-- page 183 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
183 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
The DCM module’s configuration defines the InfoTypes and associated data that are 
available on one or several SW-C.  The configuration defines for each such 
InfoType: 
 The value of InfoType (see configuration parameter 
DcmDspVehInfoInfoType) 
 For every data of the InfoType: 
o The position of this data in the InfoType (see configuration parameter 
DcmDspVehInfoDataOrder) 
o the size of the value of the InfoType data (see configuration parameter 
DcmDspVehInfoDataSize) 
o the function that the DCM module must call to obtain the value for this 
InfoType data OR the port-name through which the DCM module can 
obtain the value for this InfoType data (see configuration parameter 
DcmDspVehInfoDataReadFnc and DcmDspVehInfoDataUsePort).  
 
To provide OBD Service $09, the DCM relies on external functions that allow it to 
obtain the value of an InfoType data.  There is one such function per InfoType data 
that is needed by the DCM. 
When invoking a Xxx_GetInfotypeValueData() function, the DCM module 
provides a buffer of the correct size in which the value of the InfoType data can be 
stored. The entity providing the actual implementation of the 
Xxx_GetInfotypeValueData() function for a specific InfoType data might be a 
SW-C or another basic software module.  The origin of the function is part of the 
DCM module’s configuration. 
Certain InfoTypes needed by the DCM to provide Service $09 are provided by the 
DEM.  This is handled in the DCM configuration. 
[SWS_Dcm_00422] ⌈ On reception of an OBD Service $09 request with one or 
more “availability InfoTypes” as parameter, the DCM module shall respond with the 
corresponding supported (=configured) InfoTypes.⌋()  
[SWS_Dcm_00949] ⌈ On reception of an OBD Service $09 request “availability 
InfoTypes” together with other InfoTypes as parameter, the DCM module shall ignore 
the request.⌋() 
[SWS_Dcm_00423] ⌈ On reception of an OBD Service $09 request for an InfoType 
that is not an “availability InfoType”, the DCM module shall obtain the value of this 
InfoType by invoking all the configured Xxx_GetInfotypeValueData() function 
for every data of this InfoType and shall return the value as response to Service 
$09⌋()  
[SWS_Dcm_00684] ⌈ In case DcmDspVehInfoNODIProvResp is set to FALSE, in 
addition to collect the available InfoType value contributions from the individual SW-
C, the Dcm shall compute the data byte NofDataItems in the diagnostic response, 
which defines the number of DataItems included in one InfoType.⌋()

<!-- page 184 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
184 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Note: The Calculation of the Calibration Identification (CAL-ID) and Calibration 
Verification Number (CVN) is not a BSW Task and will not handled within the DCM. 
[SWS_Dcm_01167] ⌈ In case DcmDspVehInfoNODIProvResp is set to TRUE, the 
Dcm shall take over the value returned by the provider and report it as NofDataItems 
in the diagnostic response.⌋()  
[constr_6045] ⌈ In case the responsibility is on provider side 
(DcmDspVehInfoNODIProvResp is set to TRUE), only one DcmDspVehInfoData 
container shall be allowed.⌋() 
[constr_6046] ⌈ In case DcmDspVehInfoDataUsePort is set to FALSE and  
DcmDspVehInfoDataReadFnc is set to either Dem_DcmInfoTypeValue08 or 
Dem_DcmInfoTypeValue0B then DcmDspVehInfoNODIProvResp shall be set to 
TRUE.⌋()  
Note : The integrator has to make sure that the buffer determined by the 
DcmDspVehInfoDataSize is sufficiently sized to receive the data returned by the 
provider of the data. 
[SWS_Dcm_01191]⌈ If Xxx_GetInfoTypeValueData() doesn't return E_OK 
or E_PENDING, the Dcm shall return NRC 0x12.⌋() 
7.4.4 Interaction usecases 
 
The Dcm shall be able to manage a jump to the bootloader / jump due to ECUReset 
request. Due to the diversity of possibility to realize this jump, this will be done using 
callout call. 
 
7.4.4.1  Jump to Bootloader 
 
4 different use cases have been identified for the jump to the bootloader, if all 
preconditions are fulfilled and assuming the ‘suppressPosRspMsgIndicationBit ‘ flag 
is set to ‘false’: 
 
1. The application immediately sends a final positive response and then jumps to 
the bootloader 
 
2. The application first sends a NRC 0x78 response, then the final positive 
response and afterwards jumps to the bootloader 
 
3. The application immediately jumps to the bootloader and the bootloader 
sends the final positive response 
 
4. The application first sends a NRC 0x78 response, then jumps to the 
bootloader and the bootloader sends the final positive response

<!-- page 185 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
185 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
Note: In case the ‘suppressPosRspMsgIndicationBit’ flag is set to ‘true’, use case ‘1’ 
and use case ‘3’ will not issue a positive response. 
 
 [SWS_Dcm_00532] ⌈ On reception of service DiagnosticSessionControl if the 
provided session is used to jump to OEM bootloader (parameter 
DcmDspSessionForBoot set to DCM_OEM_BOOT or 
DCM_OEM_BOOT_RESPAPP) the Dcm shall prepare the jump to the OEM 
bootloader (see SWS_Dcm_00535) by triggering the mode switch of 
ModeDeclarationGroupPrototype DcmEcuReset to 
JUMPTOBOOTLOADER.⌋(SWS_BSW_04098)  
Note: By this mode switch the DCM informs the BswM to prepare the jump to the 
bootloader. 
 
[SWS_Dcm_00592] ⌈ On reception of service DiagnosticSessionControl if the 
provided session is used to jump to System Supplier bootloader (parameter 
DcmDspSessionForBoot set to DCM_SYS_BOOT or 
DCM_SYS_BOOT_RESPAPP) the Dcm shall prepare the jump to the System 
Supplier bootloader (see SWS_Dcm_00535) by triggering the mode switch of 
ModeDeclarationGroupPrototype DcmEcuReset to  
JUMPTOSYSSUPPLIERBOOTLOADER ⌋(SWS_BSW_04098)  
Note: By this mode switch the DCM informs the BswM to prepare the jump to the 
bootloader. 
 
[SWS_Dcm_01164] ⌈ In case the service DiagnosticSessionControl implies an 
ECU reset, the Dcm shall ignore all further requests while that reset is being 
processed. ⌋() 
[SWS_Dcm_00654] ⌈In case the ModeDeclarationGroupPrototype DcmEcuReset 
is switched to mode JUMPTOBOOTLOADER or 
JUMPTOSYSSUPPLIERBOOTLOADER and the configuration parameter 
DcmSendRespPendOnTransToBoot is set to TRUE, the DCM shall trigger 
transmission of NRC 0x78 – RCR-RP.⌋(SRS_Diag_04098) 
Note: This final transmission of NRC 0x78 before switching to Bootloader shall 
reload the P2* timeout in the client. 
[SWS_Dcm_01175]⌈ In case the ModeDeclarationGroupPrototype DcmEcuReset 
can not be switched JUMPTOBOOTLOADER or 
JUMPTOSYSSUPPLIERBOOTLOADER, the Dcm shall answer negatively to the 
request with NRC 0x22 (Conditions not correct).⌋()

<!-- page 186 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
186 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_00535] ⌈ If the jump to bootloader is requested (see 
[SWS_Dcm_00532], [SWS_Dcm_00592], the configuration parameter 
DcmSendRespPendOnTransToBoot is set to TRUE (see [SWS_Dcm_00654]) and 
the configuration parameter DcmDspSessionForBoot is set to DCM_OEM_BOOT 
or DCM_SYS_BOOT, the Dcm shall call Dcm_SetProgConditions() after a 
successful transmission of NRC 0x78 (Response pending).⌋(SRS_Diag_04098)  
This will allow to store all relevant information prior to jumping to the bootloader. 
 
Note: It is up to the software integrator to decide where to store that data. Usually it 
will be stored in non-volatile memory like e.g. data flash. It is also acceptable to 
"store" this data in a RAM section which is not initialized out of reset.  
 
[SWS_Dcm_01163] ⌈In the context of a request to jump to the bootloader (see 
[SWS_Dcm_00532] and [SWS_Dcm_00592]), after Dcm_SetProgConditions() 
returns E_OK according to [SWS_Dcm_00535], the Dcm shall trigger the mode 
switch of the ModeDeclarationGroupPrototype DcmEcuReset to 
EXECUTE.⌋(SRS_Diag_04098) 
[SWS_Dcm_01177]⌈ If the jump to bootloader is requested (see 
[SWS_Dcm_00532], [SWS_Dcm_00592], the configuration parameter 
DcmSendRespPendOnTransToBoot is set to TRUE (see [SWS_Dcm_00654]), 
and the configuration parameter DcmDspSessionForBoot is set to 
DCM_OEM_BOOT_RESPAPP or DCM_SYS_BOOT_RESPAPP, the Dcm shall 
initiate the final response after a successful transmission of NRC 0x78 (Response 
pending).⌋(SRS_Diag_04098) 
[SWS_Dcm_00995] ⌈If the NRC 0x78 (Response Pending) response in 
SWS_Dcm_00535 is not sent successfully the Dcm shall cancel the current 
request.⌋()  
[SWS_Dcm_00997] ⌈If the NRC 0x78 (Response Pending) response in 
[SWS_Dcm_00535 is not sent successfully no jump to the bootloader shall be 
performed ⌋() 
Note: If the NRC 0x78 request has not been sent correctly the Dcm will stay in the 
application and wait for the next request from the Client. 
 
[SWS_Dcm_01178]⌈ In case the ModeDeclarationGroupPrototype DcmEcuReset 
is switched to mode JUMPTOBOOTLOADER or 
JUMPTOSYSSUPPLIERBOOTLOADER, the configuration parameter 
DcmSendRespPendOnTransToBoot is set to FALSE and the configuration 
parameter DcmDspSessionForBoot is set to DCM_OEM_BOOT_RESPAPP or 
DCM_SYS_BOOT_RESPAPP , the Dcm shall initiate the final response⌋()

<!-- page 187 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
187 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[SWS_Dcm_01179]⌈ In case the final response has been successfully sent 
according to [SWS_Dcm_01177] or [SWS_Dcm_01178], the Dcm shall call 
Dcm_SetProgConditions()⌋() 
[SWS_Dcm_01180]⌈ If Dcm_SetProgConditions() returns E_OK according to 
[SWS_Dcm_01179], the Dcm shall trigger the mode switch of the 
ModeDeclarationGroupPrototype DcmEcuReset to EXECUTE.⌋() 
[SWS_Dcm_01181]⌈ If Dcm_SetProgConditions() returns E_NOT_OK 
according to [SWS_Dcm_01179], the Dcm shall not request any reset, shall not 
perform the jump to bootloader, and shall not switch the 
ModeDeclarationGroupPrototype DcmEcuReset to EXECUTE.⌋() 
[SWS_Dcm_00720] ⌈In case the ModeDeclarationGroupPrototype DcmEcuReset 
is switched to mode JUMPTOBOOTLOADER or 
JUMPTOSYSSUPPLIERBOOTLOADER, the configuration parameter 
DcmSendRespPendOnTransToBoot is set to FALSE and the configuration 
parameter DcmDspSessionForBoot it set to DCM_OEM_BOOT or 
DCM_SYS_BOOT, the Dcm shall call Dcm_SetProgConditions() immediately. 
(see [SWS_Dcm_00532] and [SWS_Dcm_00592])⌋() 
[SWS_Dcm_00719] ⌈If Dcm_SetProgConditions() returns E_OK according to 
[SWS_Dcm_00720], the Dcm shall shall trigger the mode switch of the 
ModeDeclarationGroupPrototype DcmEcuReset to EXECUTE  without sending a 
NRC 0x78.⌋()  
In case of [SWS_Dcm_00719], the exact response handling depends on the state of 
the ‘suppressPosRspMsgIndicationBit’ (TRUE or FALSE) in the request message. 
 
[SWS_Dcm_00715] ⌈ If the jump to bootloader is requested (see 
[SWS_Dcm_00532 and [SWS_Dcm_00592) and if the call to 
Dcm_SetProgConditions() returns E_NOT_OK (see [SWS_Dcm_00535 and 
[SWS_Dcm_00720]), no further action shall be taken by the Dcm and negative 
response NRC 0x22 (Conditions not correct) shall be returned.⌋()

<!-- page 188 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
188 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.4.4.2 Jump due to ECUReset 
 
On reception of an ECUReset Service 0x11 request, if the configuration parameter 
DcmResponseToEcuReset is set to AFTER_RESET, the Dcm will set the 
ResponseRequired flag by calling Dcm_SetProgConditions(). 
 
7.4.4.3 Jump from Bootloader / ECUReset 
 
[SWS_Dcm_00536] ⌈ At DCM initialization, the DCM shall call 
Dcm_GetProgConditions() to know if the initialization is the consequence of a jump 
from the bootloader / ECUReset.⌋(SWS_BSW_04098)  
Note: It is the responsibility of the software integrator to ensure that the data 
contained in Dcm_ProgConditionsType is valid when Dcm_Init is called. E.g. if this 
data is stored in non-volatile memory, it may take some time to make it available 
after an ECU reset. This has to be taken into account when designing the ECU's 
startup process.  
 
[SWS_Dcm_00537] ⌈ If the initialization of the DCM is the consequence of a jump 
from the bootloader / ECUReset (see [SWS_Dcm_00536, the DCM shall call 
ComM_DCM_ActiveDiagnostic(NetworkId) to request the ComManager for the full 
communication mode.⌋() 
[SWS_Dcm_00767] ⌈ When the ComM reports full communication to the Dcm, the 
Dcm shall send the Response to the Service Id passed in the 
Dcm_ProgConditionsType. ⌋(SWS_BSW_04098) 
[SWS_Dcm_00768] ⌈ If the initialization of the DCM is the consequence of a jump 
from the bootloader (see [SWS_Dcm_00536 and  the application is updated by an 
FLASH download (Dcm_ProgConditionsType.ApplUpdated == True), the DCM shall 
call BswM_Dcm_ApplicationUpdated() to notify the BswM that the application was 
updated.⌋()

<!-- page 189 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
189 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.4.4.4 Flags management 
 
 
7.4.4.4.1 Jump to Bootloader 
 
[SWS_Dcm_01182] ⌈ On reception of a UDS Service 0x10 request (Diagnostic 
Session Control) with subfunction 0x02 (Start Programming Session), the Dcm shall 
set the ReprogramingRequest flag and, if indicated for this service, the 
ResponseRequired flag by calling Dcm_SetProgConditions().⌋() 
[SWS_Dcm_01183] ⌈ On reception of a UDS Service 0x10 request (Diagnostic 
Session Control) with subfunction 0x02 (Start Programming Session), the Dcm shall 
set the ReprogramingRequest flag and, if indicated for this service, the 
ResponseRequired flag by calling Dcm_SetProgConditions().⌋() 
[SWS_Dcm_01184] ⌈ The Dcm_SetProgConditions() API shall be called again 
in the next Dcm main function cycle if previous return status was E_PENDING.⌋() 
[SWS_Dcm_01185] ⌈ In case that, during jump to Bootloader, the 
Dcm_SetProgConditions() API returns E_NOT_OK, a DET error shall be 
reported (DCM_E_SET_PROG_CONDITIONS_FAIL) and normal functionality shall 
resume.⌋() 
 
7.4.4.4.2 Jump from Bootloader 
 
After successful reprograming of the application software, the bootloader will update 
the ApplUpdated flag and the ResponseRequired flags. 
 
After an ECU reset, when the newly programmed application is started for the first 
time, the Dcm will read the ApplUpdated and ResponseRequired flag by calling 
Dcm_GetProgConditions(). During this function call the ApplUpdated and 
ResponseRequired flags are cleared by the integration code.

<!-- page 190 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
190 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.5 Error classification 
This section describes how the DCM module has to treat the several error classes 
that may happen during the life cycle of the DCM module. 
 
Diagnostic-Communication-Errors are handled directly in the ISO-Protocols by 
NRCs. 
7.5.1 Development Errors 
[SWS_Dcm_00044] ⌈ The used return values shall be the same for development 
and production. Only the values given by the DCM SWS shall be 
used.⌋(SWS_BSW_00369)  
[SWS_Dcm_00040] ⌈ The following errors and exceptions shall be detectable by 
the DCM module depending on its build version (development/production 
mode).⌋(SWS_BSW_00338)

<!-- page 191 -->

| Type or error                                                                                                                                       | Relevance   | Related error code                             | Value |
| --------------------------------------------------------------------------------------------------------------------------------------------------- | ----------- | ---------------------------------------------- | ----- |
| Interface: Timeout occurred during interaction with another module (e.g. maximum number of response pending is reached, refer to SWS Dcm 00120) _ _ | Development | DCM E INTERFACE TIMEOUT _ _ _                  | 0x01  |
| Interface return-value is out of range                                                                                                              | Development | DCM E INTERFACE RETURN VALUE _ _ _ _           | 0x02  |
| Interface: Boundary check of buffers provided by the Dcm failed during interaction with another module (application, Dem, PduR, etc.)               | Development | DCM E INTERFACE BUFFER OVERFL _ _ _ _ OW       | 0x03  |
| Internal: DCM not initialized                                                                                                                       | Development | DCM E UNINIT _ _                               | 0x05  |
| DCM API function with invalid input parameter                                                                                                       | Development | DCM E PARAM _ _                                | 0x06  |
| DCM API service invoked with NULL POINTER as parameter                                                                                              | Development | DCM E PARAM POINTER _ _ _                      | 0x07  |
| Dcm initialisation failed                                                                                                                           | Development | DCM E INIT FAILED                              | 0x08  |
| Storing the ProgConditions failed                                                                                                                   | Development | _ _ _ DCM E SET PROG CONDITIONS FAIL _ _ _ _ _ | 0x09  |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
191 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
Type or error 
Relevance 
Related error code 
Value 
Interface: 
Timeout occurred during 
interaction with another 
module (e.g. maximum 
number of response 
pending is reached, refer 
to SWS_Dcm_00120) 
Development 
DCM_E_INTERFACE_TIMEOUT 
0x01 
Interface return-value is 
out of range 
Development 
DCM_E_INTERFACE_RETURN_VALUE 
0x02 
Interface: 
Boundary check of 
buffers provided by the 
Dcm failed during 
interaction with another 
module (application, 
Dem, PduR, etc.) 
 
Development 
DCM_E_INTERFACE_BUFFER_OVERFL
OW 
0x03 
Internal: 
DCM not initialized  
Development 
DCM_E_UNINIT 
0x05 
DCM API function with 
invalid input parameter 
Development 
DCM_E_PARAM 
0x06 
DCM API service 
invoked with NULL 
POINTER as parameter 
Development 
DCM_E_PARAM_POINTER 
0x07 
Dcm initialisation failed 
Development 
DCM_E_INIT_FAILED 
0x08 
Storing the 
ProgConditions failed 
Development 
DCM_E_SET_PROG_CONDITIONS_FAIL 0x09 
 
7.5.2 Runtime Errors 
There are no runtime errors. 
7.5.3 Transient Faults 
There are no transient faults. 
7.5.1 Production Errors 
There are no production errors.

<!-- page 192 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
192 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
7.5.1 Extended Production Errors 
There are no extended production errors. 
7.6 Error notification 
The Default Error Tracer module is just help for BSW development and integration. It 
must not be contained inside the production code. The API is defined, but the 
functionality can be chosen and implemented according to the development needs 
(e.g. errors count, send error information via a serial interface to an external logger, 
and so on). 
[SWS_Dcm_00052] ⌈ The header file of the DCM, DCM.h, shall provide a module 
ID called DCM_MODULE_ID set to the value 0x35.⌋()  
7.7 Debugging 
 [SWS_Dcm_00506]{OBSOLETE} ⌈ The current status of diagnostic activity (linked 
to ComM_DCM_InactiveDiagnostic(NetworkId) and 
ComM_DCM_ActiveDiagnostic(NetworkId) call) shall be available for 
debugging.⌋(SWS_BSW_00442)  
[SWS_Dcm_00507]{OBSOLETE} ⌈ The current security level shall be available for 
debugging.⌋(SWS_BSW_00442)  
[SWS_Dcm_00508]{OBSOLETE} ⌈ The current session state shall be available for 
debugging.⌋(SWS_BSW_00442)  
[SWS_Dcm_00509]{OBSOLETE} ⌈ The current protocol shall be available for 
debugging.⌋(SWS_BSW_00442)  
7.8 Synchronous and Asynchronous implementation 
 
The Dcm can access data using an R-Port requiring either a synchronous or an 
asynchronous ClientServertInterface DataServices_{Data}. In the DCM SWS, the 
parameter DcmDspDataUsePort is set to USE_DATA_SYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR. 
 
In case of USE_DATA_SYNCH_CLIENT_SERVER, the interface shall be compatible 
with the Dem interface "DataServices_< Data>" (no OpStatus parameter).

<!-- page 193 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
193 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
The parameter OpStatus and return parameter DCM_E_PENDING shall only be 
available in case of USE_DATA_ASYNCH_CLIENT_SERVER or 
USE_DATA_ASYNCH_CLIENT_SERVER_ERROR. 
 
Note: a Dcm implementation using AsynchronousServerCallPoint or 
SynchronousServerCallPoint when calling service processors is completely an 
implementation decision. This only indicates that the operation uses the status of the 
operation to allow an asynchronous processing by the SW-C (initiating a request, 
checking if a request is still pending, or cancelling a pending request, see 
SWS_Dcm_00686). 
There is no correlation to the operation signature (i.e. existence of OpStatus 
parameter and DCM_E_PENDING return code) that demands 
AsynchronousServerCallPoint or SynchronousServerCallPoint usage. 
 
[SWS_Dcm_01187]⌈ If an asynchronous interface is used, the Dcm shall consider 
the Output data (OUT) only valid after the last call to the interface that returns E_OK. 
⌋() 
[SWS_Dcm_01188]⌈ If an asynchronous interface is used, the Dcm shall consider 
the OUT-parameter ErrorCode only valid after the last call to the interface that 
returns E_NOT_OK ⌋() 
Note : The "last call" to the interface is the call that returns with a value that indicates 
that processing has finished, i.e. E_OK or E_NOT_OK. 
 
Note : INOUT parameter are a combination of the requirements above, i.e. on each 
call of the interface the parameters shall have a valid in-value, and the Dcm 
considers the out-value valid only after the last call of the interface. 
[SWS_Dcm_01189]⌈ If an asynchronous interface is used, the Dcm shall provide 
the values originating from the request for the Input data (IN) on every call to the 
interface. ⌋() 
Note: Requirements [SWS_Dcm_01187], [SWS_Dcm_01188] and 
[SWS_Dcm_01189] do not apply for functions where a deviant behaviour is explicitly 
specified. 
7.9 DID configuration 
The configuration of the DCM contains a list of supported DIDs wich can be 
configured in two ways: 
 
 
 The individual DID configuration,which required one connection (either via a 
port or a c-function) per configured data element of the respective DID to 
access to the data (reading, writing and controlling). The interface 
DataServices should be used for each DID in this case.

<!-- page 194 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
194 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 The DID range configuration, used to handle a set of DIDs sharing the same 
behavior uniformly in one SW-C with only one port-connection. The interface 
DataServices_DIDRange_{Range} should be used in this case. Using this 
configuration allows an interface optimization. 
The following parameters shall be configured in order to use the DIDRange 
optimization: DcmDspDidRangeIdentifierLowerLimit  and 
DcmDspDidRangeIdentifierUpperLimit which delimited the range of the 
DIDs. DcmDspDidRangeMaxDataLength  and DcmDspDidRangeHasGaps 
. 
7.9.1 Did ranges 
 
DID ranges are in general the same as the 'normal' DID read and write function, 
except that the DID is also passed as a parameter. 
This allows to treat the DID range in a switch/case in the read or the write function. 
 
The ranges can be applied for reading (ReadDataByIdentifier 0x22) and writing 
(WriteDataByIdentifier 0x2E) DIDs.  
 
The ranges can be configured in ECUC_Dcm_00937 :  DcmDspDidRange. 
Each configured range is by default accessible by service 0x22 and 0x2E.  
In case the range should be limited to reading or writing, the referenced 
DcmDspDidInfo container should be defined accordingly. 
 
It is also possible to define gaps within the range (DcmDspDidRangeHasGaps). By 
activating this feature, the Dcm invokes each time a DID is requested within the 
configured range, the operation IsDidAvailable has to check the current availability. 
And as the DIDs of the specified range can have different length, the length of the 
longest DID has to be configured (DcmDspDidRangeMaxDataLength) in order to 
reserve enough buffer passed to the respective function. 
 
In general, the range functionality can also be used for a single DID if you specifically 
want to pass the DID as a parameter. Then lower DID and upper DID should be the 
same. 
 
ReadDidRangeDataLength operation allows to request the application to return the 
data length of a DID Range 
 
[constr_6020] Definition of allowed DID access ⌈ Any defined range shall only 
reference via DcmDspDidRangeInfoRef. The sub-containers DcmDspDidControl 
and DcmDspDidDefineinDcmDspDidInfo shall not be used] .⌋()

<!-- page 195 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
195 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
[constr_6021] DID ranges cannot be mapped on DDDIDs, because service 0x2C 
DDDID do not support the range feature. Practically 
DcmDspDidRangeIdentifierLowerLimit and 
DcmDspDidRangeIdentifierUpperLimit should not include DIDs of the range 
0xF200 till 0xF3FF. ⌈ Any defined range shall only reference DcmDspDidInfo via 
DcmDspDidRangeInfoRef, having set DcmDspDidDynamicallyDefined == 
False.⌋()
