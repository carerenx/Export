---
source: AUTOSAR_SWS_DiagnosticCommunicationManager.pdf
doc_short: DCM R4.2.2
category: autosar
chapter: 9
title: 9 Sequence diagrams
pages: 363-387
generated: 2026-06-12
---

# 9 Sequence diagrams

[Original PDF pages 363-387]


<!-- page 363 -->

|              |                      |                                     | StartProtocol(Std ReturnTy |            |     |     | pe,                                                                                   |                              |                                                 |     |
| ------------ | -------------------- | ----------------------------------- | -------------------------- | ---------- | --- | --- | ------------------------------------------------------------------------------------- | ---------------------------- | ----------------------------------------------- | --- |
|              |                      |                                     | _ Dcm ProtocolType)        |            |     |     |                                                                                       |                              |                                                 |     |
|              |                      | _ Dcm Star _                        |                            |            |     |     | tProtocol()                                                                           |                              |                                                 |     |
|              |                      |                                     |                            | Dcm Star _ |     |     | tProtocol()                                                                           |                              |                                                 |     |
|              |                      |                                     |                            |            |     |     |                                                                                       |                              |                                                 |     |
| alt protocol | allowed?             | Data Indication functionality() _ _ |                            |            |     |     | <Module> <DiagnosticService _ Dcm OpStatusType, const Dc _ Dcm NegativeResponseCode _ |                              | >(Std ReturnType, _ m MsgContextType*, _ Type*) |     |
| [E OK] _     |                      |                                     |                            |            |     |     |                                                                                       |                              |                                                 |     |
|              |                      |                                     |                            |            |     |     |                                                                                       | <Module> <DiagnosticService  | >(Std ReturnType,                               |     |
|              |                      | Data Indication functionality() _ _ |                            |            |     |     |                                                                                       |                              |                                                 |     |
|              |                      |                                     |                            |            |     |     |                                                                                       | _ Dcm OpStatusType, const Dc | _ m MsgContextType*,                            |     |
|              |                      |                                     |                            |            |     |     |                                                                                       | _ Dcm NegativeResponseCode _ | _ Type*)                                        |     |
|              |                      |                                     |                            |            |     |     |                                                                                       |                              |                                                 |     |
|              |                      |                                     |                            |            |     |     |                                                                                       |                              |                                                 |     |
|              |                      |                                     |                            |            |     |     |                                                                                       |                              |                                                 |     |
| [E PROTO _   | COL NOT ALLOWED] _ _ |                                     |                            |            |     |     |                                                                                       |                              |                                                 |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
363 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
Sequence diagrams 
9.1 Overview 
For clarification, the following sequence diagrams don’t represent the full 
communication mechanism between the DCM module and the PduR module. This is 
to keep the sequence diagrams simple.  
Before the Dcm_TpRxIndication() call, the PduR module will ask the DCM 
module for a buffer by calling Dcm_StartOfReception()and 
Dcm_CopyRxData(). This exchange is not shown on the next sequence diagrams. 
After a PduR_DcmTransmit() request from the DCM module to the PduR module, 
data exchanges with Dcm_CopyTxData() service, are not shown in the sequence 
diagrams. 
The function Xxx_StartProtocol() shall be called with the very first diagnostic 
request. 
9.2 DSL (Diagnostic Session Layer) 
9.2.1 Start Protocol 
«module»
Dsl
Dcm User
«module»
Dsd
«module»
PduR
External Module
alt protocol allowed?
[E_OK]
[E_PROTOCOL_NOT_ALLOWED]
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
StartProtocol(Std_ReturnType,
Dcm_ProtocolType)
Dcm_StartProtocol()
Data_Indication_functionality()
<Module>_<DiagnosticService>(Std_ReturnType,
Dcm_OpStatusType, const Dcm_MsgContextType*,
Dcm_NegativeResponseCodeType*)
Data_Indication_functionality()
Dcm_TpRxIndication()

<!-- page 364 -->

| Request                            |       | Dcm TpRxIndication(PduIdType, _ Std ReturnType) _        |                                                                         |                  |     | <Module> <DiagnosticService _ Dcm OpStatusType, const Dc _ Dcm NegativeResponseCodeT _ |                 |     | >(Std ReturnType, _ m MsgContextType*, _ ype*) |     |
| ---------------------------------- | ----- | -------------------------------------------------------- | ----------------------------------------------------------------------- | ---------------- | --- | -------------------------------------------------------------------------------------- | --------------- | --- | ---------------------------------------------- | --- |
|                                    |       | Dcm TpRxIndication() _                                   |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    |       |                                                          |                                                                         |                  |     |                                                                                        |                 |     | >(Std ReturnType, _                            |     |
|                                    |       |                                                          | Data Indication functionality() _ _ Data Indication functionality() _ _ |                  |     |                                                                                        |                 |     | m MsgContextType*,                             |     |
|                                    |       |                                                          |                                                                         |                  |     |                                                                                        |                 |     | _ ype*)                                        |     |
|                                    |       |                                                          |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    |       |                                                          |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    |       |                                                          |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
| alt response?                      |       | ponse: RC=0x78]                                          | {0..P2ServerMax} e, {0..P2*ServerMax} e,                                | {0..P2ServerMax} |     |                                                                                        |                 |     |                                                |     |
| [negative res PduR const Pdu const |       |                                                          |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    | PduR  | DcmTransmit(Std ReturnType, PduIdTyp                     |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    | const | _ _ PduInfoType*) :Std ReturnType                        |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    |       |                                                          |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    |       | PduR DcmTransmit() _                                     |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    | Pdu   | R DcmTransmit(Std ReturnType, PduIdTyp                   |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    | const | _ _ PduInfoType*) :Std ReturnType                        |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    |       |                                                          |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    |       | PduR DcmTransmit() _                                     |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
| [positive resp                     |       | onse] Dcm TpTxConfirmation(PduIdType, _ NotifResultType) | Data Confirmation functionality() _ _                                   |                  |     | DspInternal DcmConfirmatio _ PduIdType, Dcm Confirmati _                               |                 |     | n(Dcm IdContextType, _ onStatusType)           |     |
|                                    |       | Dcm TpTxConfirmation() _                                 |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    |       |                                                          |                                                                         |                  |     |                                                                                        |                 |     |                                                |     |
|                                    |       |                                                          | Data Confirmation functionality() _ _                                   |                  |     |                                                                                        |                 |     |                                                |     |
|                                    |       |                                                          |                                                                         |                  |     |                                                                                        |                 |     | n(Dcm IdContextType,                           |     |
|                                    |       |                                                          |                                                                         |                  |     |                                                                                        |                 |     | _ onStatusType)                                |     |
|                                    |       |                                                          |                                                                         |                  |     | DspInternal Dcm                                                                        |                 |     | Confirmation()                                 |     |
|                                    |       |                                                          |                                                                         |                  |     |                                                                                        | DspInternal Dcm |     | Confirmation(                                  |     |
|                                    |       |                                                          |                                                                         |                  |     | _                                                                                      |                 |     |                                                |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
364 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.2.2 Process Busy behavior 
«module»
PduR
«module»
Dsl
«module»
Dsd
«module»
Dsp
External Module
{0..P2ServerMax}
{0..P2*ServerMax}
alt response?
[negative response: RC=0x78]
[positive response]
Request
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
<Module>_<DiagnosticService>(Std_ReturnType,
Dcm_OpStatusType, const Dcm_MsgContextType*,
Dcm_NegativeResponseCodeType*)
Data_Indication_functionality()
Dcm_TpRxIndication()
PduR_DcmTransmit(Std_ReturnType, PduIdType,
const PduInfoType*) :Std_ReturnType
PduR_DcmTransmit()
PduR_DcmTransmit(Std_ReturnType, PduIdType,
const PduInfoType*) :Std_ReturnType
PduR_DcmTransmit()
Dcm_TpTxConfirmation(PduIdType,
NotifResultType)
Data_Confirmation_functionality()
DspInternal_DcmConfirmation(Dcm_IdContextType,
PduIdType, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
Data_Confirmation_functionality()
Dcm_TpTxConfirmation()
 
Internally, the DSL submodule calculates the time to response the tester. In the case 
that the external module processing the request doesn’t close the request by 
returning E_OK or E_NOT_OK to <Module>_<DiagnosticService>() or 
<Module>_<DiagnosticService>_<SubService>() APIs call (in case of 
normal response handling) or DsdInternal_ProcessPage() (in case of paged-
buffer handling) during the P2ServerMax and/or P2*ServerMax, the DSL submodule 
sends a negative response (requestCorectlyReceived-ResponsePending) 
independently.

<!-- page 365 -->

| Request in a non default session | Dcm TpRxIndication(PduIdType _ Std ReturnType)                          |     | , Data Indication functionality() _ _     | <Module> <DiagnosticService>( _ Dcm OpStatusType, const Dcm _ _ Dcm NegativeResponseCodeTyp _ ) DspInternal DcmConfirmation(D _ PduIdType, Dcm Confirmation _ DspInternal DcmC _ |                                 | Std ReturnType, _ MsgContextType*, e*) cm IdContextType, _ StatusType) |     |
| -------------------------------- | ----------------------------------------------------------------------- | --- | ----------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- | ---------------------------------------------------------------------- | --- |
|                                  |                                                                         |     |                                           |                                                                                                                                                                                  |                                 |                                                                        |     |
|                                  | _ Dcm TpRxIndication() _ Dcm TpTxConfirmation(PduIdT _ NotifResultType) |     |                                           |                                                                                                                                                                                  |                                 |                                                                        |     |
|                                  |                                                                         |     | Data Indication functionality() _ _       |                                                                                                                                                                                  |                                 |                                                                        |     |
|                                  |                                                                         |     | ype, Data Confirmation functionality( _ _ |                                                                                                                                                                                  |                                 |                                                                        |     |
|                                  |                                                                         |     | ype,                                      |                                                                                                                                                                                  |                                 |                                                                        |     |
|                                  |                                                                         |     |                                           |                                                                                                                                                                                  |                                 |                                                                        |     |
|                                  | {S3 Server} _ Dcm TpTxConfirmation() _                                  |     |                                           |                                                                                                                                                                                  |                                 |                                                                        |     |
|                                  |                                                                         |     | Data Confimation functionality() _ _      |                                                                                                                                                                                  |                                 |                                                                        |     |
|                                  |                                                                         |     |                                           |                                                                                                                                                                                  | DspInternal DcmConfirmation(D   | cm IdContextType                                                       |     |
|                                  |                                                                         |     |                                           |                                                                                                                                                                                  | _ PduIdType, Dcm Confirmation _ | _ StatusType                                                           |     |
|                                  |                                                                         |     |                                           |                                                                                                                                                                                  |                                 | onfirmation()                                                          |     |
|                                  |                                                                         |     |                                           |                                                                                                                                                                                  |                                 |                                                                        |     |
|                                  |                                                                         |     |                                           |                                                                                                                                                                                  |                                 |                                                                        |     |

| <Module> <DiagnosticService>(   |     | Std ReturnType,    |
| ------------------------------- | --- | ------------------ |
| _ Dcm OpStatusType, const Dcm   |     | _ MsgContextType*, |
| _ _ Dcm NegativeResponseCodeTyp |     | e*)                |
|                                 |     |                    |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
365 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.2.3 Update Diagnostic Session Control when timeout occurs 
«module»
PduR
«module»
Dsl
«module»
Dsd
«module»
Dsp
External Module
{S3_Server}
Request in a 
non default 
session
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
<Module>_<DiagnosticService>(Std_ReturnType,
Dcm_OpStatusType, const Dcm_MsgContextType*,
Dcm_NegativeResponseCodeType*)
Data_Indication_functionality()
Dcm_TpRxIndication()
Dcm_TpTxConfirmation(PduIdType,
NotifResultType)
Data_Confirmation_functionality()
DspInternal_DcmConfirmation(Dcm_IdContextType,
PduIdType, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
Data_Confimation_functionality()
Dcm_TpTxConfirmation()
 
The DSL submodule resets session control value to default, if in a non-default 
session S3server timeout occurs. S3server timeout timer will be started with every 
data confirmation from the PduR module.

<!-- page 366 -->

|                   |      |                                                                          |     |                                                                        |                         |                          | ref |      | Receive a request message                                                              |     | ... - synchronous                                      |                           |     |      |
| ----------------- | ---- | ------------------------------------------------------------------------ | --- | ---------------------------------------------------------------------- | ----------------------- | ------------------------ | --- | ---- | -------------------------------------------------------------------------------------- | --- | ------------------------------------------------------ | ------------------------- | --- | ---- |
|                   | A pr | request "ReadDataByPeriodicId" is ocessed. For details, please refer to  |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          | ref |      | Receive a request message                                                              |     | ... - asynchronous                                     |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      | esponses. The e (one cycle).                                                           |     |                                                        |                           |     |      |
|                   | W fo | ithin the Dspa scheduler is started f llowing sequence chart shows the t |     | or a cyclic transmission of single r ransmission of one single respons |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
| Simulate Request  |      |                                                                          |     | DslInternal ResponseOnO                                                |                         |                          |     |      | neDataByPeriodicId(uint8)                                                              |     | terpreter() ReadData(Did specific typ Std ReturnType _ |                           |     | e) : |
|                   |      |                                                                          |     |                                                                        | DslInternal ResponseOnO |                          |     |      | neDataByPeriodicId(uint8)                                                              |     |                                                        |                           |     |      |
|                   |      |                                                                          |     | _ Data Indication functionality() _ _                                  |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      | ReadDataByIdentifier service in                                                        |     | terpreter(                                             |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        | ReadData(Did specific typ |     | e) : |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        | Std ReturnType _          |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
| Response Dcm Noti |      | TpTxConfirmation(PduIdType,                                              |     | DspI Data Indication functionality() _ _                               |                         |                          |     |      |                                                                                        |     | er() Dcm IdContextType, _ StatusType) )                |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     | DspI | nternal DcmReadDataByIdentifi                                                          |     | er()                                                   |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      | _ OneDataByPeriodicId() ) DspInternal DcmConfirmation( _ PduIdType, Dcm Confirmation _ |     |                                                        |                           |     |      |
|                   |      |                                                                          |     | DslInternal ResponseOn _                                               |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         | DslInternal ResponseOn _ |     |      | OneDataByPeriodicId()                                                                  |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   | Dcm  |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   | Noti | _ fResultType)                                                           |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      | Dcm TpTxConfirmation() _                                                 |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     | Data Confirmation functionality(                                       |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     | _ _                                                                    |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     | Dcm IdContextType,                                     |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     | _ StatusType)                                          |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      | DspInternal DcmConfirmation( _                                                         |     |                                                        |                           |     |      |
|                   |      |                                                                          |     | Data Confirmation functionality()                                      |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     | _ _                                                                    |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |
|                   |      |                                                                          |     |                                                                        |                         |                          |     |      |                                                                                        |     |                                                        |                           |     |      |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
366 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.2.4 Process single response of ReadDataByPeriodicIdentifier 
«module»
Dsd
«module»
Dsl
«module»
PduR
Dcm User
«module»
Dsp
Response
A request "ReadDataByPeriodicId" is received and 
processed. For details, please refer to:
Within the Dspa scheduler is started for a cyclic transmission of single responses. The 
following sequence chart shows the transmission of one single response (one cycle).
Simulate 
Request
Response
Request
ref
Receive a request message ...  - synchronous
ref
Receive a request message ... - asynchronous
DslInternal_ResponseOnOneDataByPeriodicId(uint8)
Data_Indication_functionality()
ReadDataByIdentifier service interpreter()
ReadData(Did specific type) :
Std_ReturnType
DspInternal_DcmReadDataByIdentifier()
Data_Indication_functionality()
DslInternal_ResponseOnOneDataByPeriodicId()
Dcm_TpTxConfirmation(PduIdType,
NotifResultType)
Data_Confirmation_functionality()
DspInternal_DcmConfirmation(Dcm_IdContextType,
PduIdType, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
Data_Confirmation_functionality()
Dcm_TpTxConfirmation()
 
 
The DSP submodule requests sampling and transmission of Periodic Identifier data, 
when an event to Periodic Identifier occurs (i. e. a given time period is over). The 
DSP submodule initiates the sending of one periodic identifier calling the function 
ResponseOnOneDataByPeriodicId() provided by the DSL submodule. 
Within this function the DSL submodule simulates a “ReadDataByIdentifier” request 
for the given PeriodicId. The High byte of the DataIdentifier shall be set to 0xF2 as 
specified in [11]) and the low byte is set to value of the PeriodicId. 
The ReadData interfaces of the corresponding Datas of the DID are called to get the 
DID value. 
The DCM module is not able to receive for the same periodic identifier another  
event request from the DSP submodule, unless the confirmation of the current

<!-- page 367 -->

|                  |                                                                                                              |     |                                                                              | ref Recei             |      | ve a request message ... - synch                                          |     | ronous                                          |     |
| ---------------- | ------------------------------------------------------------------------------------------------------------ | --- | ---------------------------------------------------------------------------- | --------------------- | ---- | ------------------------------------------------------------------------- | --- | ----------------------------------------------- | --- |
|                  | request "ResponseOnEvent" is eceived and processed. For details, lease refer to:                             |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              | ref Recei             |      | ve a request message ... - async                                          |     | hronous                                         |     |
|                  |                                                                                                              |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
|                  | Within the Dsp an event manager is f single responses. The following se f one single event-triggered respons |     | started for event-driven transmission quence chart shows the transmission e. |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
| Simulate Request |                                                                                                              |     | DslInternal ResponseOnOneE _ Dcm MsgLenType, sourceAdd _                     |                       |      |                                                                           |     | m MsgType, _ interpreter()                      | ) : |
|                  |                                                                                                              |     |                                                                              |                       |      | vent(Dcm StatusType, const Dc                                             |     | m MsgType,                                      |     |
|                  |                                                                                                              |     |                                                                              |                       |      | ress)                                                                     | _   |                                                 |     |
|                  |                                                                                                              |     | Data Indication functionality() _ _                                          |                       |      | ReadDataByIdentifier service                                              |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              |                       |      |                                                                           |     | ReadData(Did specific type Std ReturnType _     | ) : |
|                  |                                                                                                              |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
| Response         |                                                                                                              |     | DspI Data Indication functionality() _ _                                     |                       |      |                                                                           |     | ier() n(Dcm IdContextType, _ ationStatusType) ) |     |
|                  |                                                                                                              |     |                                                                              |                       | DspI | nternal DcmReadDataByIdentif                                              |     | ier()                                           |     |
|                  |                                                                                                              |     |                                                                              |                       |      | _ eOnOneEvent() DspInternal DcmConfirmatio _ sourceAddress, Dcm Confirm _ |     |                                                 |     |
|                  |                                                                                                              |     | DslInternal Respons _                                                        |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              | DslInternal Respons _ |      | eOnOneEvent()                                                             |     |                                                 |     |
|                  |                                                                                                              |     | ess,                                                                         |                       |      |                                                                           |     |                                                 |     |
|                  | Dcm TpTxConfirmation(sourceAddr                                                                              |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
|                  | _ NotifResultType)                                                                                           |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
|                  | Dcm TpTxConfirmation() _                                                                                     |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     | Data Confirmation functionality() _ _                                        |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              |                       |      | DspInternal DcmConfirmation( _                                            |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     | Data Confirmation functionality()                                            |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     | _ _                                                                          |                       |      |                                                                           |     |                                                 |     |
|                  |                                                                                                              |     |                                                                              |                       |      |                                                                           |     |                                                 |     |

|     | interpreter() |
| --- | ------------- |
|     |               |

|     | n(Dcm IdContextType, |
| --- | -------------------- |
|     | _ ationStatusType    |
|     |                      |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
367 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
transmission is received. 
9.2.5 Process single event-triggered response of ResponseOnEvent 
 
This sequence diagram shows an example for ResponseOnEvent. 
ResponseOnEvent is setup and started for onDTCStatusChange. Event changes are 
reported to the Dcm which will trigger a serviceToRespondTo.  
 
«module»
Dsd
«module»
Dsl
«module»
PduR
Dcm User
«module»
Dsp
Request
Response
Simulate 
Request
Response
A request "ResponseOnEvent" is 
received and processed. For details, 
please refer to:
Within the Dsp an event manager is started for event-driven transmission 
of single responses. The following sequence chart shows the transmission 
of one single event-triggered response.
ref
Receive a request message ... - synchronous
ref
Receive a request message ... - asynchronous
DslInternal_ResponseOnOneEvent(Dcm_StatusType, const Dcm_MsgType,
Dcm_MsgLenType, sourceAddress)
Data_Indication_functionality()
ReadDataByIdentifier service interpreter()
ReadData(Did specific type) :
Std_ReturnType
DspInternal_DcmReadDataByIdentifier()
Data_Indication_functionality()
DslInternal_ResponseOnOneEvent()
Dcm_TpTxConfirmation(sourceAddress,
NotifResultType)
Data_Confirmation_functionality()
DspInternal_DcmConfirmation(Dcm_IdContextType,
sourceAddress, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
Data_Confirmation_functionality()
Dcm_TpTxConfirmation()

<!-- page 368 -->

| Request                           |     |                                                                                        |     | IdType,                               |     | lity() <Module> <DiagnosticS _ Dcm OpStatusType, con _ Dcm NegativeResponseC _ |                 | ervice>(Std ReturnType, _ st Dcm MsgContextType*, _ odeType*) |                                              |     |      |
| --------------------------------- | --- | -------------------------------------------------------------------------------------- | --- | ------------------------------------- | --- | ------------------------------------------------------------------------------ | --------------- | ------------------------------------------------------------- | -------------------------------------------- | --- | ---- |
|                                   |     | Dcm TpRxIndication(Pdu                                                                 |     | IdType,                               |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     | _ Std ReturnType) _                                                                    |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     | Data Indication functiona             |     | lity()                                                                         |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     | _ _                                   |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 | _ odeType*)                                                   |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
| OBD Request Pdu                   |     |                                                                                        |     | IdType, Data Indication function _ _  |     | ality() Stop Protocol                                                          |                 | functionality()                                               | StopProtocol(Std ReturnT _ Dcm ProtocolType) |     | ype, |
|                                   |     | Dcm TpRxIndication(Pdu                                                                 |     | IdType,                               |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     | _ Std ReturnType) _                                                                    |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     | ality(                                                                         |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     | Indication functionality() _ _ uest() |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                | Stop Protocol   | functionality()                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     | _ Stop Protocol _                                                              |                 | _ functionality() _                                           |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               |                                              |     | ype, |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               | _ Dcm StopProtocol() _                       |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                | Stop Protocol _ | functionality() _                                             |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   | Pdu | R DcmCancelTransmitReq                                                                 |     | uest()                                |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     | _                                                                                      |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
| OBD Response                      |     | PduR DcmTransmit(Std _ _ PduIdType, const PduInf Std ReturnType _ PduR DcmTransmit() _ |     | ReturnType, oType*) :                 |     |                                                                                |                 | vice>()                                                       |                                              |     |      |
|                                   |     | Dcm TpRxIndication() _ DCM PROTOCOL PREEMPT TIMEOUT D Dcm TpRxIndication() _           |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     | <Module> <DiagnosticSer                                                        |                 | vice>()                                                       |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     | _ y()                                                                          |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     | ata Indication functionalit _ _       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
| 2nd OBD Request (incomplete flow) |     | Dcm TpRxIndication(Pdu _ Std ReturnType)                                               |     | IdType, Data Indication function _ _  |     | ality()                                                                        |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     | IdType,                               |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        | )   |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     | _                                                                                      |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     | ality()                                                                        |                 |                                                               |                                              |     |      |
|                                   |     |                                                                                        |     |                                       |     |                                                                                |                 |                                                               |                                              |     |      |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
368 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.2.6 Process concurrent requests 
«module»
Dsp
«module»
Dsd
«module»
Dsl
«module»
PduR
Dcm User
External Module
Request
OBD
Request
OBD
Response
2nd OBD
Request
(incomplete
flow)
DCM 
PROTOCOL 
PREEMPT 
TIMEOUT
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
<Module>_<DiagnosticService>(Std_ReturnType,
Dcm_OpStatusType, const Dcm_MsgContextType*,
Dcm_NegativeResponseCodeType*)
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
Stop_Protocol_functionality()
StopProtocol(Std_ReturnType,
Dcm_ProtocolType)
Dcm_StopProtocol()
Stop_Protocol_functionality()
Data_Indication_functionality()
PduR_DcmCancelTransmitRequest()
PduR_DcmTransmit(Std_ReturnType,
PduIdType, const PduInfoType*) :
Std_ReturnType
PduR_DcmTransmit()
Dcm_TpRxIndication()
<Module>_<DiagnosticService>()
Data_Indication_functionality()
Dcm_TpRxIndication()
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
 
 
On reception of OBD request in parallel to processing of a normal diagnostic request 
(e.g enhanced diagnostic protocol, customer diagnostic protocol), running diagnostic 
request will be preempted. This is due to the configured higher priority of OBD 
protocol (see configuration parameter DcmDslProtocolPriority). 
The following is processed on reception of 1st OBD request: 
- The Application is informed of the protocol stop (done with 
Xxx_StopProtocol()) and resets to a stable state (e.g. switch of digital Ios,..). 
- Lower Layer is requested to cancel ongoing transmission on the same N-PDU 
(done with PduR_DcmCancelTransmitRequest()).

<!-- page 369 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
369 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
- If the DCM is not able to switch fast enough from non OBD to OBD protocol, the 
DSL submodule responses with a negative response “BusyRepeatRequest” (NRC 
0x21) to OBD tester. 
It is in the responsibility of the system designer to ensure that the legislative timings 
are satisfied. 
- Timeout tracking of the Application finishes is started (timeout value configured in 
parameter DcmDslProtocolPreemptTimeout of the preempting protocol (here OBD 
protocol)). 
As long as the external module processing the request is not finished (finish is 
indicated by returning E_OK or E_NOT_OK to 
<Module>_<DiagnosticService>()/<Module>_<DiagnosticService>_<Su
bService>() API call) or no timeout occurs, the DSL submodule responses with 
negative response “BusyRepeatRequest”. 
With receiving E_OK or E_NOT_OK from the external module to 
<Module>_<DiagnosticService>()/<Module>_<DiagnosticService>_<Su
bService>() API call, the DSL submodule will not transmit a response to old 
request. There will also not given any negative response to inform first tester about 
preemption of diagnostic request. 
If the external module processing the request never returns E_OK or E_NOT_OK to 
<Module>_<DiagnosticService>()/<Module>_<DiagnosticService>_<S
ubService>() API call, the DSL submodule runs into timeout and switches 
directly to further processing of preempting protocol.

<!-- page 370 -->

| Request  | Dcm TpRxIndication(PduIdType, _ Std ReturnType)    |     | ComM DCM ActiveDiagnostic(Net _ _                                                                                                  |                                |       |     | workHandleType) d ReturnType, _ sgContextType*, *) |     |     |
| -------- | -------------------------------------------------- | --- | ---------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ | ----- | --- | -------------------------------------------------- | --- | --- |
|          | _ Dcm TpRxIndication() _                           |     |                                                                                                                                    |                                |       |     |                                                    |     |     |
|          |                                                    |     |                                                                                                                                    |                                |       |     | workHandleType)                                    |     |     |
|          |                                                    |     | ComM DCM ActiveDiagnostic() _ _ <Module> <DiagnosticService>(St _ Dcm OpStatusType, const Dcm M _ _ Dcm NegativeResponseCodeType _ |                                |       |     |                                                    |     |     |
|          |                                                    |     |                                                                                                                                    |                                |       |     |                                                    |     |     |
|          |                                                    |     |                                                                                                                                    |                                |       |     |                                                    |     |     |
|          |                                                    |     |                                                                                                                                    |                                |       |     |                                                    |     |     |
| Response | Dcm TpTxConfirmation(PduIdType, _ NotifResultType) |     | DspInternal DcmConfirmation(Dc _ PduIdType, Dcm ConfirmationS                                                                      |                                |       |     | m IdContextType, _ tatusType)                      |     |     |
|          |                                                    |     |                                                                                                                                    |                                |       |     |                                                    |     |     |
|          | Dcm TpTxConfirmation() _                           |     |                                                                                                                                    |                                |       |     |                                                    |     |     |
|          |                                                    |     |                                                                                                                                    | DspInternal DcmConfirmation(Dc |       |     | m IdContextType,                                   |     |     |
|          |                                                    |     |                                                                                                                                    | _ PduIdType, Dcm ConfirmationS |       |     | _ tatusType)                                       |     |     |
|          |                                                    |     | _ DspIn                                                                                                                            |                                |       |     | ternal DcmConfirmation() _                         |     |     |
|          |                                                    |     |                                                                                                                                    |                                | DspIn |     | ternal DcmConfirmation( _                          |     |     |
|          |                                                    |     | ComM DCM InactiveDiagnostic(Ne _ _                                                                                                 |                                |       |     | tworkHandleType)                                   |     |     |
|          |                                                    |     |                                                                                                                                    |                                |       |     | tworkHandleType)                                   |     |     |
|          |                                                    |     |                                                                                                                                    |                                |       |     |                                                    |     |     |
|          |                                                    |     | ComM DCM InactiveDiagnostic() _ _                                                                                                  |                                |       |     |                                                    |     |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
370 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.2.7 Interface to ComManager  
9.2.7.1 Handling in Default Session 
«module»
ComM
«module»
Dcm
«module»
PduR
«module»
Dsp
External Module
Request
Response
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
ComM_DCM_ActiveDiagnostic(NetworkHandleType)
ComM_DCM_ActiveDiagnostic()
<Module>_<DiagnosticService>(Std_ReturnType,
Dcm_OpStatusType, const Dcm_MsgContextType*,
Dcm_NegativeResponseCodeType*)
Dcm_TpRxIndication()
Dcm_TpTxConfirmation(PduIdType,
NotifResultType)
DspInternal_DcmConfirmation(Dcm_IdContextType,
PduIdType, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
ComM_DCM_InactiveDiagnostic(NetworkHandleType)
ComM_DCM_InactiveDiagnostic()
Dcm_TpTxConfirmation()

<!-- page 371 -->

| Request  | Dcm TpRxIndication(PduIdType,                      | <Module> <DiagnosticService>(S _ Dcm OpStatusType, const Dcm M _ _ Dcm NegativeResponseCodeTyp _ |                                   |                        | td ReturnType, _ sgContextType*, e*) |     |     |     |
| -------- | -------------------------------------------------- | ------------------------------------------------------------------------------------------------ | --------------------------------- | ---------------------- | ------------------------------------ | --- | --- | --- |
|          | _ Std ReturnType)                                  |                                                                                                  |                                   |                        |                                      |     |     |     |
|          | _ Dcm TpRxIndication() _                           |                                                                                                  |                                   |                        |                                      |     |     |     |
|          |                                                    |                                                                                                  | <Module> <DiagnosticService>(S    |                        | td ReturnType,                       |     |     |     |
|          |                                                    |                                                                                                  | _ Dcm OpStatusType, const Dcm M   |                        | _ sgContextType*,                    |     |     |     |
|          |                                                    |                                                                                                  | _ _ Dcm NegativeResponseCodeTyp _ |                        | e*)                                  |     |     |     |
|          |                                                    |                                                                                                  |                                   |                        |                                      |     |     |     |
|          |                                                    |                                                                                                  |                                   |                        |                                      |     |     |     |
|          |                                                    |                                                                                                  |                                   |                        |                                      |     |     |     |
| Response | Dcm TpTxConfirmation(PduIdType, _ NotifResultType) | DspInternal DcmConfir _ PduIdType, Dcm Confi                                                     |                                   |                        |                                      |     | ,   |     |
|          | Dcm TpTxConfirmation() _                           |                                                                                                  |                                   |                        |                                      |     |     |     |
|          |                                                    |                                                                                                  |                                   | DspInternal DcmConfir  | mation(Dcm IdContextType             |     |     |     |
|          |                                                    |                                                                                                  |                                   | _ PduIdType, Dcm Confi | _ rmationStatusType)                 |     |     |     |
|          |                                                    | _ DspInt                                                                                         |                                   |                        | ernal DcmConfirmation() _            |     |     |     |
|          |                                                    |                                                                                                  |                                   |                        |                                      |     |     |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
371 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.2.7.2 Handling in Non-Default Session 
«module»
Dcm
«module»
ComM
«module»
PduR
«module»
Dsp
External Module
Request
Response
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
<Module>_<DiagnosticService>(Std_ReturnType,
Dcm_OpStatusType, const Dcm_MsgContextType*,
Dcm_NegativeResponseCodeType*)
Dcm_TpRxIndication()
Dcm_TpTxConfirmation(PduIdType,
NotifResultType)
DspInternal_DcmConfirmation(Dcm_IdContextType,
PduIdType, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
Dcm_TpTxConfirmation()
 
 
 
9.2.7.3 Session transitions

<!-- page 372 -->

| Default to Non- Default |     | Session transition: Default to Non-Default() ComM DCM ActiveDiagnostic(NetworkHandleType) |     |     |
| ----------------------- | --- | ----------------------------------------------------------------------------------------- | --- | --- |
|                         |     |                                                                                           |     |     |
|                         |     | _ _ ComM DCM ActiveDiagnostic() _ _                                                       |     |     |
|                         |     | Session transition: Non-default to Default()                                              |     |     |
| Non-Default to Default  |     | ComM DCM InactiveDiagnostic(NetworkHandleType)                                            |     |     |
|                         |     | _ _ ComM DCM InactiveDiagnostic() _ _                                                     |     |     |

| No Communication State     | Dcm ComM NoComModeEntered(uint8) _ _ | Disable Transmission of ROE and PeriodicID() Disable normal Transmission (receive and transmit) (PduR DcmTransmit) _ |
| -------------------------- | ------------------------------------ | -------------------------------------------------------------------------------------------------------------------- |
|                            | Dcm ComMNoComModeEntered() _         |                                                                                                                      |
|                            |                                      |                                                                                                                      |
| Silent Communication State | Dcm ComM SilentComModeEntered(uint8) | Disable Transmission of ROE and PeriodicID() Disable normal transmission (transmit) (PduR DcmTransmit) _             |
|                            | _ _ Dcm ComMSilentComModeEntered() _ |                                                                                                                      |
|                            |                                      |                                                                                                                      |
| Full Communication State   | Dcm ComM FullComModeEntered(uint8)   | Enable Transmission of ROE and PeriodicID() Enable normal Transmission (PduR DcmTransmit) _                          |
|                            | _ _ Dcm ComMFullComModeEntered() _   |                                                                                                                      |

|     | Disable Transmission of ROE |
| --- | --------------------------- |
|     | and PeriodicID              |

|     | Disable normal Transmission               |
| --- | ----------------------------------------- |
|     | (receive and transmit) (PduR DcmTransmit) |

|     | Disable Transmission of ROE |
| --- | --------------------------- |
|     | and PeriodicID              |

|     | Disable normal transmission |
| --- | --------------------------- |
|     |                             |
|     | (transmit)                  |
|     | (PduR DcmTransmit) _        |

|     | Enable Transmission of ROE |
| --- | -------------------------- |
|     | and PeriodicID             |

|     | Enable normal Transmission |
| --- | -------------------------- |
|     | (PduR DcmTransmit)         |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
372 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
«module»
ComM
«module»
Dsl
Default to Non-
Default
Non-Default to 
Default
Session transition: Default to
Non-Default()
ComM_DCM_ActiveDiagnostic(NetworkHandleType)
ComM_DCM_ActiveDiagnostic()
Session transition:
Non-default to Default()
ComM_DCM_InactiveDiagnostic(NetworkHandleType)
ComM_DCM_InactiveDiagnostic()
 
 
9.2.7.4 Communication States 
«module»
Dcm
«module»
ComM
No Communication 
State
Silent 
Communication 
State
Full 
Communication 
State
Dcm_ComM_NoComModeEntered(uint8)
Disable Transmission of ROE
and PeriodicID()
Disable normal Transmission
(receive and transmit)
(PduR_DcmTransmit)
Dcm_ComMNoComModeEntered()
Dcm_ComM_SilentComModeEntered(uint8)
Disable Transmission of ROE
and PeriodicID()
Disable normal transmission
(transmit)
(PduR_DcmTransmit)
Dcm_ComMSilentComModeEntered()
Dcm_ComM_FullComModeEntered(uint8)
Enable Transmission of ROE
and PeriodicID()
Enable normal Transmission
(PduR_DcmTransmit)
Dcm_ComMFullComModeEntered()

<!-- page 373 -->

| Request  | Dcm TpRxIndication(PduIdType, _ Std ReturnType)                           | Data Indication functionality() _ _                                     |     | <Module> <DiagnosticServic _ Dcm OpStatusType, const Dc _ Dcm NegativeResponseCode _ |                     |                   |     | e>(Std ReturnType, _ m MsgContextType*, _ Type*) |     |     |
| -------- | ------------------------------------------------------------------------- | ----------------------------------------------------------------------- | --- | ------------------------------------------------------------------------------------ | ------------------- | ----------------- | --- | ------------------------------------------------ | --- | --- |
|          | _                                                                         |                                                                         |     |                                                                                      |                     |                   |     |                                                  |     |     |
|          |                                                                           |                                                                         |     |                                                                                      |                     |                   |     | e>(Std ReturnType,                               |     |     |
|          |                                                                           |                                                                         |     |                                                                                      |                     |                   |     | _ m MsgContextType*,                             |     |     |
|          |                                                                           |                                                                         |     |                                                                                      |                     |                   |     | _ Type*)                                         |     |     |
|          |                                                                           |                                                                         |     |                                                                                      |                     |                   |     |                                                  |     |     |
|          |                                                                           |                                                                         |     |                                                                                      |                     |                   |     |                                                  |     |     |
|          |                                                                           |                                                                         |     |                                                                                      |                     |                   |     |                                                  |     |     |
| Response | Dcm TpRxIndication() _ Dcm TpTxConfirmation(PduIdType, _ NotifResultType) | Data Indication functionality() _ _ Data Confirmation functionality _ _ |     |                                                                                      |                     |                   |     |                                                  |     | e,  |
|          |                                                                           |                                                                         |     | () DspInternal DcmCon _ PduIdType, Dcm Co                                            |                     |                   |     |                                                  |     |     |
|          | Dcm TpTxConfirmation() _                                                  |                                                                         |     |                                                                                      |                     |                   |     |                                                  |     |     |
|          |                                                                           |                                                                         |     |                                                                                      |                     |                   |     |                                                  |     |     |
|          |                                                                           |                                                                         |     |                                                                                      |                     |                   |     |                                                  |     |     |
|          |                                                                           |                                                                         |     |                                                                                      | DspInternal DcmCon  |                   |     | firmation(Dcm IdContextTyp                       |     | e,  |
|          |                                                                           |                                                                         |     |                                                                                      | _ PduIdType, Dcm Co |                   |     | _ nfirmationStatusType)                          |     |     |
|          |                                                                           |                                                                         |     | _ DspInternal Dcm _                                                                  |                     |                   |     | Confirmation()                                   |     |     |
|          |                                                                           |                                                                         |     |                                                                                      |                     | DspInternal Dcm _ |     | Confirmation()                                   |     |     |
|          |                                                                           |                                                                         |     |                                                                                      |                     |                   |     |                                                  |     |     |
|          |                                                                           | Data Confirmation functionality() _ _                                   |     |                                                                                      |                     |                   |     |                                                  |     |     |
|          |                                                                           |                                                                         |     |                                                                                      |                     |                   |     |                                                  |     |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
373 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
DSD (Diagnostic Service Dispatcher) 
Receive a request message and transmit a positive response message – 
synchronous transmission 
 
«module»
Dsp
«module»
Dsd
«module»
Dsl
«module»
PduR
External Module
Request
Response
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
<Module>_<DiagnosticService>(Std_ReturnType,
Dcm_OpStatusType, const Dcm_MsgContextType*,
Dcm_NegativeResponseCodeType*)
Data_Indication_functionality()
Dcm_TpRxIndication()
Dcm_TpTxConfirmation(PduIdType,
NotifResultType)
Data_Confirmation_functionality()
DspInternal_DcmConfirmation(Dcm_IdContextType,
PduIdType, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
Data_Confirmation_functionality()
Dcm_TpTxConfirmation()
 
 
Receive a request message and transmit a positive response message – 
asynchronous transmission

<!-- page 374 -->

| Request  | Dcm TpRxIndication(PduIdType, _ Std ReturnType) _  | Data Indication functionality() _ _ |     |                                 |                     |     | Std ReturnType, _ MsgContextType*, pe*) |     |
| -------- | -------------------------------------------------- | ----------------------------------- | --- | ------------------------------- | ------------------- | --- | --------------------------------------- | --- |
|          | Dcm TpRxIndication(PduIdType,                      |                                     |     |                                 |                     |     |                                         |     |
|          | _ Std ReturnType _                                 |                                     |     |                                 |                     |     |                                         |     |
|          | Dcm TpRxIndication() _                             |                                     |     |                                 |                     |     |                                         |     |
|          |                                                    | _ _                                 |     | <Module> <DiagnosticService>(   |                     |     | Std ReturnType,                         |     |
|          |                                                    | Data Indication functionality() _ _ |     | _ Dcm OpStatusType, const Dcm   |                     |     | _ MsgContextType*,                      |     |
|          |                                                    |                                     |     | _ _ Dcm NegativeResponseCodeTy  |                     |     | pe*)                                    |     |
|          |                                                    |                                     |     | _                               |                     |     |                                         |     |
|          |                                                    |                                     |     |                                 |                     |     |                                         |     |
|          |                                                    |                                     |     |                                 |                     |     |                                         |     |
|          |                                                    |                                     |     |                                 |                     |     |                                         |     |
| Response | Dcm TpTxConfirmation(PduIdType, _ NotifResultType) |                                     |     | ()                              |                     |     | m IdContextType, _ atusType)            |     |
|          | Dcm TpTxConfirmation(PduIdType,                    |                                     |     |                                 |                     |     |                                         |     |
|          | _ NotifResultType)                                 |                                     |     |                                 |                     |     |                                         |     |
|          | D Dcm TpTxConfirmation() _                         |                                     |     |                                 |                     |     |                                         |     |
|          |                                                    | Data Confirmation functionality     |     |                                 |                     |     |                                         |     |
|          |                                                    | _ _                                 |     |                                 |                     |     |                                         |     |
|          |                                                    |                                     |     |                                 |                     |     |                                         |     |
|          |                                                    |                                     |     | DspInternal DcmConfirmation(Dc  |                     |     | m IdContextType,                        |     |
|          |                                                    |                                     |     | _ PduIdType, Dcm ConfirmationSt |                     |     | _ atusType                              |     |
|          |                                                    |                                     |     | _ DspInternal DcmCo _           |                     |     | nfirmation()                            |     |
|          |                                                    |                                     |     |                                 | DspInternal DcmCo _ |     | nfirmation()                            |     |
|          |                                                    |                                     |     |                                 |                     |     |                                         |     |
|          |                                                    | ata Confirmation functionality()    |     |                                 |                     |     |                                         |     |
|          |                                                    | _ _                                 |     |                                 |                     |     |                                         |     |

| Request  | Dcm TpRxIndication(PduIdType, _ Std ReturnType) _ | Data Indication functionality( _ _ | ) <Module> <DiagnosticS _ Dcm OpStatusType, con _ Dcm NegativeResponseC _ | ervice>(Std ReturnType, _ st Dcm MsgContextType*, _ odeType*) |     |
| -------- | ------------------------------------------------- | ---------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------- | --- |
|          |                                                   |                                    |                                                                           |                                                               |     |
| Response | Dcm TpRxIndication() _                            | Data Indication functionality( _ _ | )                                                                         |                                                               |     |

| <Module> <DiagnosticS     | ervice>(Std ReturnType,  |
| ------------------------- | ------------------------ |
| _ Dcm OpStatusType, con   | _ st Dcm MsgContextType* |
| _ Dcm NegativeResponseC _ | _ odeType*)              |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
374 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
«module»
Dsp
«module»
Dsd
«module»
Dsl
«module»
PduR
External Module
Request
Response
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
<Module>_<DiagnosticService>(Std_ReturnType,
Dcm_OpStatusType, const Dcm_MsgContextType*,
Dcm_NegativeResponseCodeType*)
Data_Indication_functionality()
Dcm_TpRxIndication()
Dcm_TpTxConfirmation(PduIdType,
NotifResultType)
Data_Confirmation_functionality()
DspInternal_DcmConfirmation(Dcm_IdContextType,
PduIdType, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
Data_Confirmation_functionality()
Dcm_TpTxConfirmation()
 
 
Receive a request message and suppress a positive response 
 
«module»
Dsp
«module»
Dsd
«module»
Dsl
«module»
PduR
External Module
Request
Response
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
<Module>_<DiagnosticService>(Std_ReturnType,
Dcm_OpStatusType, const Dcm_MsgContextType*,
Dcm_NegativeResponseCodeType*)
Data_Indication_functionality()
Dcm_TpRxIndication()

<!-- page 375 -->

| Request  | Dcm TpRxIndication(PduIdType, _ Std ReturnType) _                       | Data Indication functionality() _ _                                  |     | <Module> <DiagnosticService                                                                  |                    |     | >(Std ReturnType, _ m MsgContextType*, _ ype*) |     |
| -------- | ----------------------------------------------------------------------- | -------------------------------------------------------------------- | --- | -------------------------------------------------------------------------------------------- | ------------------ | --- | ---------------------------------------------- | --- |
|          | Dcm TpRxIndication(PduIdType,                                           |                                                                      |     |                                                                                              |                    |     |                                                |     |
|          | _ Std ReturnType) _                                                     |                                                                      |     |                                                                                              |                    |     |                                                |     |
|          |                                                                         |                                                                      |     |                                                                                              |                    |     |                                                |     |
|          |                                                                         |                                                                      |     | _ Dcm OpStatusType, const Dc _ Dcm NegativeResponseCodeT _                                   |                    |     | _ m MsgContextType*,                           |     |
|          |                                                                         |                                                                      |     |                                                                                              |                    |     | _ ype*)                                        |     |
|          |                                                                         |                                                                      |     |                                                                                              |                    |     |                                                |     |
|          |                                                                         |                                                                      |     |                                                                                              |                    |     |                                                |     |
|          |                                                                         |                                                                      |     |                                                                                              |                    |     |                                                |     |
| Response | Dcm RxIndication() _ Dcm TpTxConfirmation(PduIdType, _ NotifResultType) | Data Indication functionality() _ _ Data Confirmation functional _ _ |     | <Module> <DiagnosticService _ ity() DspInternal DcmConfirmation _ PduIdType, Dcm Confirmatio |                    |     | >() (Dcm IdContextType, _ nStatusType)         |     |
|          | D Dcm TpTxConfirmation() _                                              |                                                                      |     |                                                                                              |                    |     |                                                |     |
|          |                                                                         |                                                                      |     | ity()                                                                                        |                    |     |                                                |     |
|          |                                                                         |                                                                      |     |                                                                                              |                    |     |                                                |     |
|          |                                                                         |                                                                      |     |                                                                                              |                    |     |                                                |     |
|          |                                                                         |                                                                      |     |                                                                                              |                    |     | (Dcm IdContextType,                            |     |
|          |                                                                         |                                                                      |     |                                                                                              |                    |     | _ nStatusType)                                 |     |
|          |                                                                         |                                                                      |     | _ DspInternal DcmC _                                                                         |                    |     | onfirmation()                                  |     |
|          |                                                                         |                                                                      |     |                                                                                              | DspInternal DcmC _ |     | onfirmation()                                  |     |
|          |                                                                         |                                                                      |     | )                                                                                            |                    |     |                                                |     |
|          |                                                                         | ata Confirmation functionality(                                      |     |                                                                                              |                    |     |                                                |     |
|          |                                                                         | _ _                                                                  |     |                                                                                              |                    |     |                                                |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
375 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.2.8 Receive request message and transmit negative response message 
 
«module»
Dsp
«module»
Dsd
«module»
Dsl
«module»
PduR
External Module
Request
Response
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
<Module>_<DiagnosticService>(Std_ReturnType,
Dcm_OpStatusType, const Dcm_MsgContextType*,
Dcm_NegativeResponseCodeType*)
<Module>_<DiagnosticService>()
Data_Indication_functionality()
Dcm_RxIndication()
Dcm_TpTxConfirmation(PduIdType,
NotifResultType)
Data_Confirmation_functionality()
DspInternal_DcmConfirmation(Dcm_IdContextType,
PduIdType, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
Data_Confirmation_functionality()
Dcm_TpTxConfirmation()

<!-- page 376 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
376 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.2.9 Process Service Request with paged-buffer

<!-- page 377 -->

| Request                                                                                                                  |                |                             |             |         |                                                                |     |     | , Data Indication functionality _ _                                    | () service interpreter call()                                       |     |     |      |
| ------------------------------------------------------------------------------------------------------------------------ | -------------- | --------------------------- | ----------- | ------- | -------------------------------------------------------------- | --- | --- | ---------------------------------------------------------------------- | ------------------------------------------------------------------- | --- | --- | ---- |
|                                                                                                                          |                |                             |             |         | Dcm TpRxIndication(PduIdType                                   |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         | _ Std ReturnType) _                                            |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
| Response Start of PduR process PduId_ Std R _ Dcm Copy _ PduInfoTy Dc loop transmit Dc Dcm Cop _ PduInfoT End of process |                |                             |             |         | Dcm TpRxIndication() _ DcmTransmit(Std ReturnType,             |     |     |                                                                        | DsdInternal StartPagedProcessing(const _ Dcm MsgContextType*) _     |     |     | ype, |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | DspInternal DcmUpdatePage(Dcm MsgType, _ _ Dcm MsgLenType)          |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     | _   |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | _ DspInternal DcmUpdatePage() _                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | DspInternal StartPagedProcessing() _                                |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | service interpreter call()                                          |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | DsdInternal ProcessPage(Dcm MsgLenType) _ _                         |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     | Data Indication functionality() _ _                                    |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     | Transmit functionality() _ Transmit functionality() _ IdType, pe*) Y() |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | DsdInternal ProcessPage()                                           |     |     |      |
|                                                                                                                          |                |                             |             | PduR    |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             | _ PduId | _ Type, const PduInfoType*) :                                  |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             | Std R   | eturnType                                                      |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | _                                                                   |     |     |      |
|                                                                                                                          |                |                             | Dcm Copy    |         | TxData(BufReq ReturnType, Pdu                                  |     |     | IdType,                                                                |                                                                     |     |     |      |
|                                                                                                                          |                |                             | _ PduInfoTy |         | _ pe*, RetryInfoType*, PduLengthTy                             |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         | m CopyTxData=BUFREQ E BUS                                      |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         | _ _ _                                                          |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          | loop tra       | nsmit Dc Dcm Cop _ PduInfoT |             |         | Dcm CopyTxData(BufReq Retu _ _ PduInfoType*, RetryInfoType*, P |     |     | rnType, PduIdType, duLengthType*) Data Confirmation functiona _ _      | lity() DspInternal DcmUpdatePage(Dcm MsgType, _ _ Dcm MsgLenType) _ |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     | rnType, PduIdType,                                                     |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     | duLengthType*)                                                         |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         | D                                                              |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     | _   |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | DspInternal DcmUpdatePage() _                                       |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | () DsdInternal ProcessPage(Dcm MsgLenType) _ _                      |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     | ata Confirmation functionality _ _                                     |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     | Y() Transmit functionality() _ uIdType, ype*) ype,                     |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         | m CopyTxData=BUFREQ E BUS _ _ _                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             | Dcm Cop     |         | yTxData(BufReq ReturnType, Pd                                  |     |     | uIdType,                                                               |                                                                     |     |     |      |
|                                                                                                                          |                |                             | _ PduInfoT  |         | _ ype*, RetryInfoType*, PduLengthT                             |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         | Dcm CopyTxData=BUFREQ OK()                                     |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         | _ _ Dcm TpTxConfirmation(PduIdT _ NotifResultType)             |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         | Da Dcm TpTxConfirmation() _                                    |     |     | Data Confirmation functiona _ _                                        | lity()                                                              |     |     |      |
|                                                                                                                          | End of process |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | DspInternal DcmConfirmation(Dcm IdContextT                          |     |     | ype, |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | _ _ PduIdType, Dcm ConfirmationStatusType) _                        |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | DspInternal DcmConfirmation()                                       |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     |                                                                        | _ )                                                                 |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     | ta Confirmation functionality(                                         |                                                                     |     |     |      |
|                                                                                                                          |                |                             |             |         |                                                                |     |     | _ _                                                                    |                                                                     |     |     |      |

| Start of process |     |
| ---------------- | --- |
|                  |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
377 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
«module»
Dsd
«module»
Dsl
«module»
PduR
«module»
Dsp
Request
Response
Start of 
process
loop transmit
End of 
process
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
service interpreter call()
DsdInternal_StartPagedProcessing(const
Dcm_MsgContextType*)
DspInternal_DcmUpdatePage(Dcm_MsgType,
Dcm_MsgLenType)
DspInternal_DcmUpdatePage()
DspInternal_StartPagedProcessing()
service interpreter call()
Data_Indication_functionality()
Dcm_TpRxIndication()
DsdInternal_ProcessPage(Dcm_MsgLenType)
Transmit_functionality()
PduR_DcmTransmit(Std_ReturnType,
PduIdType, const PduInfoType*) :
Std_ReturnType
PduR_DcmTransmit()
Transmit_functionality()
DsdInternal_ProcessPage()
Dcm_CopyTxData(BufReq_ReturnType, PduIdType,
PduInfoType*, RetryInfoType*, PduLengthType*)
Dcm_CopyTxData=BUFREQ_E_BUSY()
Dcm_CopyTxData(BufReq_ReturnType, PduIdType,
PduInfoType*, RetryInfoType*, PduLengthType*)
Data_Confirmation_functionality()
DspInternal_DcmUpdatePage(Dcm_MsgType,
Dcm_MsgLenType)
DspInternal_DcmUpdatePage()
Data_Confirmation_functionality()
Dcm_CopyTxData=BUFREQ_E_BUSY()
DsdInternal_ProcessPage(Dcm_MsgLenType)
Transmit_functionality()
Dcm_CopyTxData(BufReq_ReturnType, PduIdType,
PduInfoType*, RetryInfoType*, PduLengthType*)
Dcm_CopyTxData=BUFREQ_OK()
Dcm_TpTxConfirmation(PduIdType,
NotifResultType)
Data_Confirmation_functionality()
DspInternal_DcmConfirmation(Dcm_IdContextType,
PduIdType, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
Data_Confirmation_functionality()
Dcm_TpTxConfirmation()

<!-- page 378 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
378 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
The following flow is processed in case no error occurs on the Application side: 
 
Start of process: 
4) DsdInternal_StartPagedProcessing(): With this API, the DSP submodule 
gives the complete response length to the DCM module and starts paged-buffer 
handling. This API starts no transmission! 
5) UpdatePage(): The DCM module requests data to be transmitted. 
6) DsdInternal_ProcessPage(): With this API, the DSP submodule requests 
transmission of the current page. 
8) PduR_DcmTransmit(): The DCM module requests transmission to the lower 
layers. 
9) Dcm_CopyTxData(): The buffer is filled and the DCM module shall return 
“BUFREQ_OK”(10). 
 
Start of the loop: 
11) Dcm_CopyTxData(): The PduR module requests the buffer but the buffer is 
not filled by the DSP submodule. 
12 + 13) UpdatePage: The DCM module requests the DSP submodule to fill the next 
page. 
14) By returning “BUFREQ_E_BUSY”, the DCM module indicates that the buffer has 
to be filled by the DSP submodule. 
15) DsdInternal_ProcessPage(): With this API, the DSP submodule requests 
transmission of the current page. 
17) Then, on the next call of Dcm_CopyTxData() the buffer is filled and the DCM 
module shall return “BUFREQ_OK” (18). 
 
LOOP: The flow 10 to 18 is repeated as long data can be sent. 
End of the loop: 
n-2 -> n) Dcm_TpTxConfirmation() When all data is send, the PduR module 
indicates the sending with a confirmation, which is given to the DSP submodule. 
The APIs 4, 5 and 6 are needed only for paged-buffer transmission. 
Page buffer timeout handling: 
 
The DCM module reacts in the following described way, when the DSP submodule 
starts paged-buffer handling, but is not able to process further on filling the response 
data. E.g. there are problems to access data from an EEPROM device. 
When providing the Pagebuffer to the DSP submodule (13: UpdatePage()), the DCM 
module starts a timeout supervision. If timeout (value configured in 
DcmPagedBufferTimeout) occurs, before the DSP submodule requests next page 
(DsdInternal_ProcessPage()) following error handling is carried out in the DCM 
module: 
- 
The DCM module stops further processing of paged-buffer (item 15), 
- 
The DCM module requests the DSP submodule (14: 
DspInternal_CancelPagedBufferProcessing()) to stop further 
processing of PagedBuffer, and 
- 
The DCM module will cancel ongoing transmission in lower layers (done with 
return value BUFREQ_E_NOT_OK in next Dcm_CopyTxData() request, 
item 17).

<!-- page 379 -->

| Request                                                      |                  |     |                    | Dcm_TpRxIndication(PduIdType, StdReturnType)                                                                                             |     | DataIndicationfunctionality()                                                                                          |                          |           |                                          |     | extType)  |
| ------------------------------------------------------------ | ---------------- | --- | ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- | --- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------ | --------- | ---------------------------------------- | --- | --------- |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     |                    | _                                                                                                                                        |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     | _ _ DspInter                                                                                                           |                          |           |                                          |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          | DspInter  | nal Dcm<DiagnosticService>(Dcm MsgCont   |     | extType)  |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          |           | _ _                                      |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          | DsdIntern | al_StartPagedProcessing(const            |     |           |
| Response Start of processPd Pd St loop tran Abort of process |                  |     |                    | Dcm_TpRxIndication() smit(Std_ReturnType, st PduInfoType*) : e PduR_DcmTransmit() xData(BufReq_ReturnType, PduInfoType*, RetryInfoType*, |     | Dcm_Msg DspInterna Dcm_MsgL Data_Indication_functionality() Transmitfunctionality()                                    |                          | Dcm Msg   | ContextType*)                            |     | ) g() g() |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          |           | DsdInternal ProcessPage(Dcm MsgLenType   |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          |           | _ _ DsdInternal_ProcessPage()            |     |           |
|                                                              |                  |     | uRDcmTran          |                                                                                                                                          |     | _ Transmit_functionality()                                                                                             |                          |           |                                          |     |           |
|                                                              |                  |     | _ uIdType, con     | _ st PduInfoType*) :                                                                                                                     |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     | dReturnTyp         |                                                                                                                                          |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     | _                  |                                                                                                                                          |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     | Dcm CopyT          | xData(BufReqReturnType,                                                                                                                  |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     | _ PduIdType,       | _ PduInfoType*, RetryInfoType*,                                                                                                          |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     | PduLengthT         | ype*)                                                                                                                                    |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     |                    | Dcm_CopyTxData=BUFREQ_OK()                                                                                                               |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              | loop tran        |     | Dc smit Pdu Pdu Dc | m_CopyTxData(BufReq_ReturnType IdType, PduInfoType*, RetryInfoTy                                                                         |     | , pe*, DataConfirmationfunctionality()                                                                                 |                          |           | l DcmUpdatePage(Dcm MsgType,             |     | g() g()   |
|                                                              |                  |     |                    | LengthType*)                                                                                                                             |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     | _ _ DspInterna Dcm_MsgL Data_Confirmation_functionality() () D {DCM_ PAGEDBUFFER_ D TIMEOUT} DataFailedFunctionality() |                          |           |                                          |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          | spInterna | l DcmUpdatePage(Dcm MsgType,             |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          | cm MsgL   | _ enType)                                |     |           |
|                                                              |                  |     |                    | m_CopyTxData=BUFREQ_E_BUSY                                                                                                               |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     |                    | xData(BufReq_ReturnType, PduInfoType*, RetryInfoType*,                                                                                   |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          |           | spInternal_DcmCancelPagedBufferProcessin |     | g()       |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          |           | spInternal DcmCancelPagedBufferProcessin |     | g()       |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        |                          |           | _                                        |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     | _ _ Data_Failed_Functionality() K() ,                                                                                  |                          |           |                                          |     |           |
|                                                              |                  |     | Dcm CopyT          | xData(BufReqReturnType,                                                                                                                  |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     | _ PduIdType,       | _ PduInfoType*, RetryInfoType*,                                                                                                          |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     | PduLengthT         | ype*)                                                                                                                                    |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     | Dcm                |                                                                                                                                          |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     |                    | _CopyTxData=BUFREQ_E_NOT_O                                                                                                               |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              |                  |     |                    | Dcm_TpTxConfirmation(PduIdType                                                                                                           |     |                                                                                                                        |                          |           |                                          |     |           |
|                                                              | Abort of process |     |                    | NotifResultType) Dcm_TpTxConfirmation()                                                                                                  |     | DataConfirmationfunctionality()                                                                                        |                          |           | ation(Dcm IdContextType,                 |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     | _ _ DspInternal_DcmConfirm PduIdType, Dcm_Confirm Data_Confirmation_functionality()                                    |                          |           |                                          |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        | DspInternal DcmConfirm   |           | ation(Dcm IdContextType,                 |     |           |
|                                                              |                  |     |                    |                                                                                                                                          |     |                                                                                                                        | _ PduIdType, Dcm Confirm |           | _ ationStatusType)                       |     |           |

| spInterna | l DcmUpdatePage(Dcm MsgType, |
| --------- | ---------------------------- |
| cm MsgL   | _ enType)                    |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
379 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
«module»
Dsd
«module»
Dsl
«module»
PduR
«module»
Dsp
Request
Response
loop transmit
{DCM_
PAGEDBUFFER_
TIMEOUT}
Start of 
process
Abort of 
process
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
DspInternal_Dcm<DiagnosticService>(Dcm_MsgContextType)
DsdInternal_StartPagedProcessing(const
Dcm_MsgContextType*)
DspInternal_DcmUpdatePage(Dcm_MsgType,
Dcm_MsgLenType)
DspInternal_DcmUpdatePage()
DsdInternal_StartPagedProcessing()
DspInternal_Dcm<DiagnosticServices>()
Data_Indication_functionality()
Dcm_TpRxIndication()
DsdInternal_ProcessPage(Dcm_MsgLenType)
Transmit_functionality()
PduR_DcmTransmit(Std_ReturnType,
PduIdType, const PduInfoType*) :
Std_ReturnType
PduR_DcmTransmit()
Transmit_functionality()
DsdInternal_ProcessPage()
Dcm_CopyTxData(BufReq_ReturnType,
PduIdType, PduInfoType*, RetryInfoType*,
PduLengthType*)
Dcm_CopyTxData=BUFREQ_OK()
Dcm_CopyTxData(BufReq_ReturnType,
PduIdType, PduInfoType*, RetryInfoType*,
PduLengthType*)
Data_Confirmation_functionality()
DspInternal_DcmUpdatePage(Dcm_MsgType,
Dcm_MsgLenType)
DspInternal_DcmUpdatePage()
Data_Confirmation_functionality()
Dcm_CopyTxData=BUFREQ_E_BUSY()
DspInternal_DcmCancelPagedBufferProcessing()
DspInternal_DcmCancelPagedBufferProcessing()
Data_Failed_Functionality()
Data_Failed_Functionality()
Dcm_CopyTxData(BufReq_ReturnType,
PduIdType, PduInfoType*, RetryInfoType*,
PduLengthType*)
Dcm_CopyTxData=BUFREQ_E_NOT_OK()
Dcm_TpTxConfirmation(PduIdType,
NotifResultType)
Data_Confirmation_functionality()
DspInternal_DcmConfirmation(Dcm_IdContextType,
PduIdType, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
Data_Confirmation_functionality()
Dcm_TpTxConfirmation()

<!-- page 380 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
380 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
 
 
 
9.2.10 Process copy data in reception 
 
 
Please refer to Figure 9 “CanTp I-PDU reception” in PduR SWS [2] 
 
 
9.2.11 Process copy data in transmission 
 
Please refer to Figure 14 “CanTp I-PDU transmission” in PduR SWS [2] 
9.3 DSP (Diagnostic Service Processing) 
9.3.1 Interface DSP – DEM (service 0x19, 0x14, 0x85) 
Please refer to Section 9. In [7].

<!-- page 381 -->

|     | _ Dcm TpRxIndication() _ Dcm TpTxConfirmation(PduIdType _ Std ReturnType) _ |     |
| --- | --------------------------------------------------------------------------- | --- |
|     |                                                                             |     |

| DiagnosticSessionControl serv |     |     | ice |
| ----------------------------- | --- | --- | --- |
| interpreter()                 |     |     |     |
|                               |     |     |     |

| DspInternal    | DcmConfirmation(Dcm IdContex   |     | tType, |
| -------------- | ------------------------------ | --- | ------ |
| _ PduIdType, D | _ cm ConfirmationStatusType) _ |     |        |
|                |                                |     |        |
|                | DspInternal DcmConfirmation()  |     |        |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
381 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
 
9.3.2 Interface special services 
9.3.2.1 Process Diagnostic Session Control 
 
 
«module»
Dsp
«module»
Dsd
«module»
Dsl
«module»
PduR
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
DiagnosticSessionControl service
interpreter()
Data_Indication_functionality()
Dcm_TpRxIndication()
Dcm_TpTxConfirmation(PduIdType,
Std_ReturnType)
Data_Confirmation_functionality()
DspInternal_DcmConfirmation(Dcm_IdContextType,
PduIdType, Dcm_ConfirmationStatusType)
DspInternal_DcmConfirmation()
Data_Confirmation_functionality()
Dcm_TpTxConfirmation()
Above sequence diagram shows processing of Diagnostic Session Control request 
from a tester. 
Note that the new diagnostic session and timing parameters only apply after the 
transmission confirmation of the server positive response

<!-- page 382 -->

| Tester Present with positive response | Dcm TpRxIndication(PduIdType, _ Std ReturnType) _ | Data Indication functionality() _ _ | TesterPresent service interpreter() |     |
| ------------------------------------- | ------------------------------------------------- | ----------------------------------- | ----------------------------------- | --- |
|                                       | Dcm TpRxIndication() _                            |                                     |                                     |     |
|                                       |                                                   | Data Indication functionality() _ _ |                                     |     |
|                                       |                                                   |                                     | TesterPresent service interpreter() |     |
|                                       |                                                   |                                     |                                     |     |
|                                       |                                                   |                                     |                                     |     |
|                                       |                                                   |                                     |                                     |     |
| Tester Present with negative response | Dcm TpRxIndication(PduIdType, _ Std ReturnType)   | Data Indication functionality() _ _ | TesterPresent service interpreter() |     |
|                                       | _ Dcm TpRxIndication() _                          |                                     |                                     |     |
|                                       |                                                   | Data Indication functionality() _ _ |                                     |     |
|                                       |                                                   |                                     | TesterPresent service interpreter() |     |
|                                       |                                                   |                                     |                                     |     |
|                                       |                                                   |                                     |                                     |     |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
382 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.3.2.2 Process Tester Present 
 
«module»
Dsp
«module»
Dsd
«module»
Dsl
«module»
PduR
Tester 
Present with 
positive 
response
Tester 
Present with 
negative 
response
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
TesterPresent service
interpreter()
TesterPresent service
interpreter()
Data_Indication_functionality()
Dcm_TpRxIndication()
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
TesterPresent service
interpreter()
TesterPresent service
interpreter()
Data_Indication_functionality()
Dcm_TpRxIndication()
 
Above sequence diagram shows processing of TesterPresent commands, which are 
not of type functional addressed with subfunction 0x80. These TesterPresent 
commands are interpreted in the DSL submodule (more details can be found in 
Section 7.2.4.3 Concurrent “TesterPresent” (“keep alive logic”)) 
All the other TesterPresent commands are processed in the following way: 
On a command TesterPresent the DSD submodule calls the DSP submodule with 
the function TesterPresent(). The sequence chart also shows the case when an error 
occurs and a negative response is sent.

<!-- page 383 -->

| Request Seed | Dcm TpRxIndication(PduI _ Std ReturnType) _ |                         |     | dType,                                |                 |       |     | y() SecurityAccess service interpreter()   |                  |                                                          |                               |     |     |                |
| ------------ | ------------------------------------------- | ----------------------- | --- | ------------------------------------- | --------------- | ----- | --- | ------------------------------------------ | ---------------- | -------------------------------------------------------- | ----------------------------- | --- | --- | -------------- |
|              |                                             | Dcm TpRxIndication(PduI |     | dType,                                |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
|              |                                             | _ Std ReturnType) _     |     |                                       |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     | Data Indication functionalit          |                 |       |     | y()                                        |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     | _ _                                   |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     | GetSeed(Std _ Dcm Negative _               |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            | GetSeed(Std      | ReturnType, uint8*, Dcm OpStatu                          |                               |     |     | sType, uint8*, |
|              |                                             |                         |     |                                       |                 |       |     |                                            | _ Dcm Negative _ | ResponseCodeType*)                                       |                               | _   |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            |                  | GetSeed()                                                |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
| Compare Key  | Dcm TpRxIndication(PduI _ Std ReturnType) _ |                         |     | dType, Data Indication functional _ _ |                 |       |     | ity() SecurityAccess service interpreter() |                  | CompareKey(Std ReturnType, _ uint8*, Dcm OpStatusType) _ |                               |     |     |                |
|              |                                             | Dcm TpRxIndication(PduI |     | dType,                                |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
|              |                                             | _ Std ReturnType) _     |     |                                       |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     | ity()                                      |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     | Dcm SetSecurity                       |                 |       |     |                                            |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     | Level(Dcm SecLevelType)                    |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            |                  |                                                          | CompareKey(Std ReturnType,    |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            |                  |                                                          | _ uint8*, Dcm OpStatusType) _ |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            |                  | Dcm CompareKey()                                         |                               |     |     |                |
|              |                                             |                         |     |                                       |                 |       |     |                                            |                  | _                                                        |                               |     |     |                |
|              |                                             |                         |     |                                       | Dcm SetSecurity |       |     | Level(Dcm SecLevelType)                    |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     | _ Dcm S                               |                 |       |     | _ etSecurityLevel()                        |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     |                                       |                 | Dcm S |     | etSecurityLevel()                          |                  |                                                          |                               |     |     |                |
|              |                                             |                         |     | _                                     |                 |       |     |                                            |                  |                                                          |                               |     |     |                |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
383 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.3.2.3 Process Security Access 
«module»
Dsp
«module»
Dsd
«module»
Dsl
«module»
PduR
Dcm User
Request 
Seed
Compare Key
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
SecurityAccess service
interpreter()
GetSeed(Std_ReturnType, uint8*, Dcm_OpStatusType, uint8*,
Dcm_NegativeResponseCodeType*)
GetSeed()
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
SecurityAccess service
interpreter()
CompareKey(Std_ReturnType,
uint8*, Dcm_OpStatusType)
Dcm_CompareKey()
Dcm_SetSecurityLevel(Dcm_SecLevelType)
Dcm_SetSecurityLevel()
 
To get the security access, the DSD submodule has to call the DSP submodule to 
get the seed value from the application. If no error is detected, the seed value is sent 
in the positive response. 
In a second step, the DSP submodule gets the key calculated by the tester and 
requests the application to compare this key with the internal calculated key. If no 
error occurs, the new access type is set in the DSL submodule and a positive 
response is sent.

<!-- page 384 -->

|                |                                                                          | )   |                                                                         |                                   |                                                                             |                                                               |                                       |     |
| -------------- | ------------------------------------------------------------------------ | --- | ----------------------------------------------------------------------- | --------------------------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------- | --- |
|                |                                                                          |     |                                                                         |                                   |                                                                             |                                                               |                                       |     |
|                |                                                                          |     | Data Indication functionality() _ _ Data Indication functionality() _ _ |                                   |                                                                             |                                                               |                                       |     |
|                |                                                                          |     |                                                                         |                                   | ResponseOnEvent service interpreter() ResponseOnEvent service interpreter() |                                                               |                                       |     |
|                | Dcm TpRxIndication() _ Dcm TpRxIndication(PduIdType, _ Std ReturnType) _ |     |                                                                         |                                   |                                                                             |                                                               |                                       |     |
|                |                                                                          |     |                                                                         |                                   |                                                                             |                                                               | Configure Event(                      |     |
|                |                                                                          |     |                                                                         |                                   |                                                                             | configuration of D ServiceToRespon StartResponseOn subservice |                                       |     |
|                |                                                                          |     |                                                                         |                                   |                                                                             |                                                               |                                       |     |
|                |                                                                          |     | Data Indication functionality() _ _                                     |                                   |                                                                             |                                                               |                                       |     |
|                |                                                                          |     |                                                                         |                                   | ResponseOnEvent service interpreter()                                       |                                                               |                                       |     |
|                | Dcm TpRxIndication() _                                                   |     |                                                                         |                                   |                                                                             |                                                               | Internal activatio status supervision |     |
|                |                                                                          |     |                                                                         |                                   |                                                                             | Dcm DemTriggerOnDTC _                                         |                                       |     |
|                |                                                                          |     |                                                                         |                                   |                                                                             |                                                               |                                       |     |
|                |                                                                          |     |                                                                         |                                   |                                                                             |                                                               | Check DTC and                         |     |
|                |                                                                          |     |                                                                         |                                   |                                                                             | Status()                                                      | Status()                              |     |
| alt If DTC and | Status fit to ROE configuration                                          |     | DslInternal ResponseOnOneEvent( _                                       |                                   | MsgPtr,MsgLen,DcmRxPduId)                                                   |                                                               |                                       | s() |
| [TRUE]         |                                                                          |     |                                                                         | DslInternal ResponseOnOneEvent( _ |                                                                             |                                                               |                                       |     |
|                |                                                                          |     | Data Indication functionality()                                         |                                   | ReadDTCInformation service interpreter()                                    |                                                               |                                       |     |
|                |                                                                          |     | _ _                                                                     |                                   |                                                                             |                                                               |                                       |     |
|                |                                                                          |     |                                                                         |                                   | Dc                                                                          |                                                               |                                       |     |
|                |                                                                          |     |                                                                         |                                   |                                                                             | m DemTriggerOnDTCStatu                                        |                                       |     |
|                |                                                                          |     |                                                                         |                                   |                                                                             | _                                                             |                                       |     |
| [FALSE]        |                                                                          |     |                                                                         |                                   |                                                                             |                                                               |                                       |     |
|                | Dcm TpRxIndication(PduIdType, _ Std ReturnType) _                        |     | Data Indication functionality() _ _                                     |                                   | ResponseOnEvent service interpreter()                                       |                                                               |                                       |     |
|                | _ Std ReturnType) _                                                      |     |                                                                         |                                   |                                                                             |                                                               |                                       |     |
|                | Dcm TpRxIndication()                                                     |     |                                                                         |                                   |                                                                             |                                                               |                                       |     |
|                |                                                                          |     |                                                                         |                                   | interpreter()                                                               |                                                               |                                       |     |

|     | Internal deactiva | tion of |
| --- | ----------------- | ------- |
|     | DTC status super  | vision( |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
384 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.3.2.4 Process ResponseOnEvent OnDtcChange 
 
 
«module»
Dsp
«module»
Dsd
«module»
Dsl
Dcm User
«module»
PduR
alt If DTC and Status fit to ROE configuration
[TRUE]
[FALSE]
OnDTCStatusChange 
subservice
configuration of DID and 
ServiceToRespondTo
StartResponseOnEvent 
subservice
StopResponseOnEvent 
subservice
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
ResponseOnEvent service
interpreter()
ResponseOnEvent service
interpreter()
Data_Indication_functionality()
Dcm_TpRxIndication()
Configure Event()
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
ResponseOnEvent service
interpreter()
ResponseOnEvent service
interpreter()
Data_Indication_functionality()
Dcm_TpRxIndication()
Internal activation of DTC
status supervision()
Dcm_DemTriggerOnDTCStatus()
Check DTC and
Status()
DslInternal_ResponseOnOneEvent(MsgPtr,MsgLen,DcmRxPduId)
Data_Indication_functionality()
ReadDTCInformation
service interpreter()
Dcm_DemTriggerOnDTCStatus()
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
ResponseOnEvent service
interpreter()
ResponseOnEvent service
interpreter()
Data_Indication_functionality()
Dcm_TpRxIndication()
Internal deactivation of
DTC status supervision()
 
Above sequence diagram shows processing of ResponseOnEvent service for sub-
service OnDtcChange. 
After configuration and activation of the event by the service  ResponseOnEvent, the 
DCM checks the status of the configured DTC on every call to interface 
Dcm_DemTriggerOnDTCStatus() in order to identify if the event shall be trigger. This

<!-- page 385 -->

|                                                                          |     |
| ------------------------------------------------------------------------ | --- |
| Dcm TpRxIndication() _                                                   |     |
| Dcm TpRxIndication(PduIdType,                                            |     |
| _ Std ReturnType) _                                                      |     |
| Dcm TpRxIndication() _ Dcm TpRxIndication(PduIdType, _ Std ReturnType) _ |     |
|                                                                          | )   |

| Data Indication functionality() _ _ Data Indication functionality()      |                                 |           |     |                                                                             |           |
| ------------------------------------------------------------------------ | ------------------------------- | --------- | --- | --------------------------------------------------------------------------- | --------- |
|                                                                          |                                 |           |     | ResponseOnEvent service interpreter() ResponseOnEvent service interpreter() |           |
| _ _ Data Indication functionality() _ _ DslInternal ResponseOnOneEvent(M |                                 |           |     |                                                                             |           |
|                                                                          |                                 |           |     | ResponseOnEvent service interpreter() sgPtr, MsgLen, DcmRxPduId)            |           |
|                                                                          | slInternal ResponseOnOneEvent(M |           |     | sgPtr, MsgLen, DcmRxPduId                                                   |           |
| _ Data Indication functionality()                                        |                                 |           |     |                                                                             |           |
|                                                                          | Data Indication functionality() |           |     |                                                                             |           |
| _ _ DspIntern Data Indication functionality() _ _                        |                                 |           |     |                                                                             |           |
|                                                                          |                                 | DspIntern |     | al DcmReadDataByIdentifier(pM                                               | sgContext |
|                                                                          |                                 |           |     | _ ResponseOnEvent service interpreter()                                     |           |

|                                                                   |     |                                      |
| ----------------------------------------------------------------- | --- | ------------------------------------ |
| configuration of DI ServiceToRespond StartResponseOnEv subservice |     | configuration of DI ServiceToRespond |
| Dcm TriggerOnEvent(Eventid                                        |     |                                      |
|                                                                   | _   |                                      |
| sgContext) Xxx ReadData()                                         |     |                                      |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
385 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
interface is called by DEM for any DTC status change and independing of the 
activation/unactivation of ResponseOnEvent. 
 
9.3.2.5 Process ResponseOnEvent OnChangeOfDataIdentifier 
 
«module»
Dsp
«module»
Dsd
«module»
Dsl
Dcm User
«module»
PduR
OnChangeOfDataIdentifier 
subservice

StartResponseOnEvent 
subservice
StopResponseOnEvent 
subservice
configuration of DID and 
ServiceToRespondTo
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
ResponseOnEvent service
interpreter()
ResponseOnEvent service
interpreter()
Data_Indication_functionality()
Dcm_TpRxIndication()
Configure Event()
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
ResponseOnEvent service
interpreter()
ResponseOnEvent service
interpreter()
Data_Indication_functionality()
Dcm_TpRxIndication()
Dcm_TriggerOnEvent(Eventid)
DslInternal_ResponseOnOneEvent(MsgPtr, MsgLen, DcmRxPduId)
Data_Indication_functionality()
DspInternal_DcmReadDataByIdentifier(pMsgContext)
Xxx_ReadData()
Xxx_ReadData()
Dcm_TriggerOnEvent()
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
ResponseOnEvent service
interpreter()
ResponseOnEvent service
interpreter()
Data_Indication_functionality()
Dcm_TpRxIndication()
Above sequence diagram shows processing of ResponseOnEvent service for sub-
service OnChangeOfDataIdentifier in the case the event is externally managed (The 
event can be internally managed, but is not describe in this diagram).

<!-- page 386 -->

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
386 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
After configuration and etxernal activation of the event by the service  
ResponseOnEvent, the DCM wait to be trigger by the external module managing this 
DID.

<!-- page 387 -->

| ty() DiagnosticSessionCon interpreter() |     |               |
| --------------------------------------- | --- | ------------- |
| DiagnosticSessionCo interpreter()       |     |               |
|                                         |     | ntrol service |
|                                         |     |               |

| Dcm | TpRxIndication(Pdu | IdType, |
| --- | ------------------ | ------- |
| Std | _ ReturnType)      |         |

|          |     | Dat Da Dcm TpRxIndicatio _                          |     |     |                                               |     |     |                                                          |     |     |                          |                    |
| -------- | --- | --------------------------------------------------- | --- | --- | --------------------------------------------- | --- | --- | -------------------------------------------------------- | --- | --- | ------------------------ | ------------------ |
|          |     |                                                     | D   | at  | a Indication functionali                      |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     | _ _                                           |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     | D   | a   | ta Indication functiona                       |     | li  |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     | _ _ n()                                       |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     | o   |                                               |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     |                          |                    |
| alt if R | es  | et allowed Dcm TpTxConfirma _ NotifResultType) Data |     |     | tion(PduIdType, Data Confirmation fun _ _ Dsp |     |     | ctionality() DspInternal DcmConf _ Dcm ConfirmationSta _ |     |     |                          | pe, PduIdType, s() |
| [TRUE] D |     |                                                     |     |     |                                               |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     | tion(PduIdType,                               |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     |                                               |     |     | ctionality()                                             |     |     |                          |                    |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     | irmation(Dcm IdContextTy | pe, PduIdType,     |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     | tusType)                 |                    |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     |                          |                    |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     | Dcm SetProgConditions()  |                    |
|          |     |                                                     |     |     |                                               |     |     |                                                          |     |     | _ on()                   |                    |
|          |     |                                                     |     |     |                                               | Ds  | p   | Internal DcmConfirma                                     |     | ti  | on()                     |                    |
|          |     |                                                     |     |     |                                               |     |     | _                                                        |     |     |                          |                    |
|          |     |                                                     | Dat | a   | Confirmation function                         |     | a   | lity()                                                   |     |     |                          |                    |
|          |     |                                                     |     |     | _ _                                           |     |     |                                                          |     |     |                          |                    |
|          | D   | cm TpTxConfirmatio                                  |     | n   |                                               |     |     |                                                          |     |     |                          |                    |
|          |     | _                                                   |     |     |                                               |     |     |                                                          |     |     |                          |                    |
| [FALSE]  |     |                                                     |     |     |                                               |     |     |                                                          |     |     |                          |                    |

Specification of Diagnostic Communication Manager 
AUTOSAR Release 4.2.2 
 
387 of 523 
Document ID 018: AUTOSAR_SWS_DiagnosticCommunicationManager 
- AUTOSAR confidential - 
9.3.2.6 Process Jump to Bootloader 
«module»
Dsd
«module»
Dsl
«module»
Dsp
«module»
PduR
«module»
Dcm_Callouts
alt if Reset allowed
[TRUE]
[FALSE]
Dcm_TpRxIndication(PduIdType,
Std_ReturnType)
Data_Indication_functionality()
DiagnosticSessionControl service
interpreter()
DiagnosticSessionControl service
interpreter()
Data_Indication_functionality()
Dcm_TpRxIndication()
Dcm_TpTxConfirmation(PduIdType,
NotifResultType)
Data_Confirmation_functionality()
DspInternal_DcmConfirmation(Dcm_IdContextType, PduIdType,
Dcm_ConfirmationStatusType)
Dcm_SetProgConditions()
Dcm_SetProgConditions()
DspInternal_DcmConfirmation()
Data_Confirmation_functionality()
Dcm_TpTxConfirmation()
Above sequence diagram shows processing of a jump to bootloader on reception of 
DiagnosticSessionControl. 
On reception of DiagnosticSessionControl, the DCM checks if the requested session 
is configured to trigger a jump to bootloader. In positive case, the DCM start the jump 
to bootloader process: 
- 
Transmission of NRC 0x78 (ResponsePending) 
- 
On confirmation of transmission of NRC 0x78, the DCM calls the callout 
DcmSetProgConditions to store all information needed for the bootloader
