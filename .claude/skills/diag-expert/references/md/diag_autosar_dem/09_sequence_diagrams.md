---
source: AUTOSAR_SWS_DiagnosticEventManager.pdf
doc_short: DEM R4.2.2
category: autosar
chapter: 9
title: 9 Sequence Diagrams
pages: 345-351
generated: 2026-06-12
---

# 9 Sequence Diagrams

[Original PDF pages 345-351]


<!-- page 345 -->

| Generic Scan Tool |                                                                                                |                                                                                   | «module» Dem |     |
| ----------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | ------------ | --- |
|                   |                                                                                                |                                                                                   |              |     |
|                   | Positive or negative response() Request: ControlDTCSetting(on) Positive or negative response() |                                                                                   |              |     |
|                   |                                                                                                | Dem_DcmEnableDTCSetting(Dem_ReturnControlDTCSettingType, uint32, Dem_DTCKindType) |              |     |
|                   |                                                                                                |                                                                                   |              |     |

| Generic Scan Tool |                                 |                                               | «module» Dem |     |
| ----------------- | ------------------------------- | --------------------------------------------- | ------------ | --- |
|                   |                                 |                                               |              |     |
|                   | Positive or negative response() |                                               |              |     |
|                   |                                 | Dem_DcmClearDTC(Dem_ReturnClearDTCType,       |              |     |
|                   |                                 | uint32, Dem_DTCFormatType, Dem_DTCOriginType) |              |     |
|                   |                                 |                                               |              |     |
|                   |                                 |                                               |              |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Sequence Diagrams
9.1
ControlDTCSetting
Generic Scan Tool
«module»
Dcm
«module»
Dem
Request: ControlDTCSetting(off)
Dem_DcmDisableDTCSetting(Dem_ReturnControlDTCSettingType,
uint32, Dem_DTCKindType)
Positive or negative response()
Request: ControlDTCSetting(on)
Dem_DcmEnableDTCSetting(Dem_ReturnControlDTCSettingType,
uint32, Dem_DTCKindType)
Positive or negative response()
Figure 9.1: Sequence diagram of ControlDTCSetting
9.2
Dem_DcmClearDTC
Generic Scan Tool
«module»
Dcm
«module»
Dem
Request: ClearDTCInformation(DTC)
Dem_DcmClearDTC(Dem_ReturnClearDTCType,
uint32, Dem_DTCFormatType, Dem_DTCOriginType)
Positive or negative response()
Figure 9.2: Sequence diagram of Dem_DcmClearDTC
345 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 346 -->

| «module» Dcm |                                                                                                                                                                                                                                                       |                                                                                                                | Mode Requesting SW-C |       |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | -------------------- | ----- |
|              |                                                                                                                                                                                                                                                       |                                                                                                                |                      |       |
|              | Comment: for all relevant EventIDs related to the DTC Comment: a) for all EventIDs related to the DTC b) optional call depending if Prestored Freezeframe Data is available Comment: for all relevant EventIDs related to the DTC loop Dem_ClearDTC() |                                                                                                                |                      |       |
|              |                                                                                                                                                                                                                                                       | ClearSignalEvents Clear FreezeFrame data() Comment: Optional calls to the SW-Comp                              |                      | onent |
|              |                                                                                                                                                                                                                                                       | <Module>_DemInitMonitorFor<EventName>(Std_ReturnType, Dem_InitMonitorReasonType) Xxx_DemInitMonitor{EventId}() |                      |       |
|              |                                                                                                                                                                                                                                                       |                                                                                                                |                      |       |

| Dem_DcmClearDTC(Dem_ReturnClearDT | CType, |
| --------------------------------- | ------ |
| uint32, Dem_DTCFormatType,        |        |
| Dem DTCOriginType)                |        |

| Generic Scan Tool |                                                           |              |                                                       |     | «module» Dem |        |
| ----------------- | --------------------------------------------------------- | ------------ | ----------------------------------------------------- | --- | ------------ | ------ |
|                   |                                                           |              |                                                       |     |              | eType, |
|                   | Dem DcmGet _ Dem DTCReq _ Positive or negative response() |              |                                                       |     |              |        |
|                   |                                                           | Dem DcmGet _ | DTCByOccurrenceTime(Dem ReturnGetDTCByOccurrenceTim _ |     |              | eType, |
|                   |                                                           | Dem DTCReq _ | uestType, uint32*)                                    |     |              |        |
|                   |                                                           |              |                                                       |     |              |        |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Mode Requesting SW-C
«module»
Dcm
«module»
Dem
Comment:
for all relevant EventIDs 
related to the DTC
Comment:
a) for all EventIDs related to the 
DTC
b) optional call depending if 
Prestored Freezeframe Data is 
available
Comment:
for all relevant EventIDs 
related to the DTC
Comment:
Optional calls to the SW-Component
loop ClearSignalEvents
Dem_DcmClearDTC(Dem_ReturnClearDTCType,
uint32, Dem_DTCFormatType,
Dem_DTCOriginType)
Process / delete events of
EventBuffer()
Dem_ResetEventStatus(Std_ReturnType,
Dem_EventIdType)
Dem_ClearPrestoredFreezeFrame(Std_ReturnType,
Dem_EventIdType)
Clear FreezeFrame data()
<Module>_DemInitMonitorFor<EventName>(Std_ReturnType,
Dem_InitMonitorReasonType)
Xxx_DemInitMonitor{EventId}()
Dem_ClearDTC()
Figure 9.3:
Sequence diagram of Dem_DcmClearDTC clearing a single DTC Dem-
internally
9.3
Dem_DcmGetDTCByOccurrenceTime
Generic Scan Tool
«module»
Dcm
«module»
Dem
Request: ReadDTCInformation(reportFirstTestFailedDTC/
reportFirstConfirmedDTC/reportMostRecentTestFailedDTC/
reportMostRecentConfirmedDTC)
Dem_DcmGetDTCByOccurrenceTime(Dem_ReturnGetDTCByOccurrenceTimeType,
Dem_DTCRequestType, uint32*)
Positive or negative response()
Figure 9.4: Sequence diagram of Dem_DcmGetDTCByOccurenceTime
346 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 347 -->

| Generic Scan Tool «module» «module» Dcm Dem Request: ReadDTCInformation(reportDTCExtendedDataRecordByDTCNumber/ reportMirrorMemoryDTCExtendedDataRecordByDTCNumber) opt Dem_DcmGetSizeOfExtendedDataRecordByDTC(Dem_ReturnGetSizeOfDataByDTCType, uint32, Dem_DTCOriginType, uint8, uint16*) loop Dem_DcmGetExtendedDataRecordByDTC(Dem_ReturnGetExtendedDataRecordByDTCType, uint32, Dem_DTCOriginType, uint8, uint8*, uint16*) Positive or negative response() |                                                                                    |                             |            |     |                                                       |     |     |               |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | --------------------------- | ---------- | --- | ----------------------------------------------------- | --- | --- | ------------- |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             |            |     |                                                       |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Request:                                                                           |                             |            |     |                                                       |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | ReadDTCInformation(reportDTCExtendedDataRecordByDTCNum                             |                             |            |     | ber/                                                  |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | reportMirrorMemoryDTCExtendedDataRecordByDTCNumber)                                |                             |            |     |                                                       |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | opt Dem_Dcm uint32, De loop Dem_DcmGe uint32, Dem_ Positive or negative response() |                             |            |     |                                                       |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    | opt Dem_Dcm uint32, De      |            |     |                                                       |     |     | ataByDTCType, |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             | Dem_Dcm    |     | GetSizeOfExtendedDataRecordByDTC(Dem_ReturnGetSizeOfD |     |     | ataByDTCType, |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             | uint32, De |     | m_DTCOriginType, uint8, uint16*)                      |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             |            |     |                                                       |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             |            |     |                                                       |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             |            |     |                                                       |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    | loop Dem_DcmGe uint32, Dem_ |            |     |                                                       |     |     | ordByDTCType, |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             | em_DcmGe   |     | tExtendedDataRecordByDTC(Dem_ReturnGetExtendedDataRec |     |     | ordByDTCType, |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             | nt32, Dem_ |     | DTCOriginType, uint8, uint8*, uint16*)                |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             |            |     |                                                       |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             |            |     |                                                       |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             |            |     |                                                       |     |     |               |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                                    |                             |            |     |                                                       |     |     |               |

| Generic Scan Tool |                                         |                                                                                        | «module» Dem |     |
| ----------------- | --------------------------------------- | -------------------------------------------------------------------------------------- | ------------ | --- |
|                   |                                         |                                                                                        |              |     |
|                   | Dem Dem Positive or negative response() |                                                                                        |              |     |
|                   |                                         | Dem_DcmGetStatusOfDTC(Dem_ReturnGetStatusOfDTCType, uint32, Dem_DTCOriginType, uint8*) |              |     |
|                   |                                         |                                                                                        |              |     |
|                   |                                         |                                                                                        |              |     |

| em  | _DcmGetDTCStatusAvailabilityMask(Std_ReturnType, |
| --- | ------------------------------------------------ |
| em  | UdsStatusByteType*)                              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
9.4
Dem_DcmGetExtendedDataRecordByDTC
Generic Scan Tool
«module»
Dcm
«module»
Dem
opt 
loop 
Request:
ReadDTCInformation(reportDTCExtendedDataRecordByDTCNumber/
reportMirrorMemoryDTCExtendedDataRecordByDTCNumber)
Dem_DcmGetSizeOfExtendedDataRecordByDTC(Dem_ReturnGetSizeOfDataByDTCType,
uint32, Dem_DTCOriginType, uint8, uint16*)
Dem_DcmGetExtendedDataRecordByDTC(Dem_ReturnGetExtendedDataRecordByDTCType,
uint32, Dem_DTCOriginType, uint8, uint8*, uint16*)
Positive or negative response()
Figure 9.5: Sequence diagram of Dem_DcmGetExtendedDataRecordByDTC
9.5
Dem_DcmGetStatusOfDTC
Generic Scan Tool
«module»
Dcm
«module»
Dem
Request:
ReadDTCInformation(reportDTCByStatusMask)
Dem_DcmGetDTCStatusAvailabilityMask(Std_ReturnType,
Dem_UdsStatusByteType*)
Dem_DcmGetStatusOfDTC(Dem_ReturnGetStatusOfDTCType,
uint32, Dem_DTCOriginType, uint8*)
Positive or negative response()
Figure 9.6: Sequence diagram of Dem_DcmGetStatusOfDTC
347 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 348 -->

| opt Dem_ uint32         |            |        |                                                       |     |     | yDTCType,  |
| ----------------------- | ---------- | ------ | ----------------------------------------------------- | --- | --- | ---------- |
|                         |            | Dem_   | DcmGetSizeOfFreezeFrameByDTC(Dem_ReturnGetSizeOfDataB |     |     | yDTCType,  |
|                         |            | uint32 | , Dem_DTCOriginType, uint8, uint16*)                  |     |     |            |
|                         |            |        |                                                       |     |     |            |
|                         |            |        |                                                       |     |     |            |
|                         |            |        |                                                       |     |     |            |
| loop Dem_Dcm uint32, De |            |        |                                                       |     |     | ByDTCType, |
|                         | Dem_Dcm    |        | GetFreezeFrameDataByDTC(Dem_ReturnGetFreezeFrameData  |     |     | ByDTCType  |
|                         | uint32, De |        | m_DTCOriginType, uint8, uint8*, uint16*)              |     |     |            |
|                         |            |        |                                                       |     |     |            |
|                         |            |        |                                                       |     |     |            |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
9.6
Dem_DcmGetFreezeFrameDataByDTC
Generic Scan Tool
«module»
Dcm
«module»
Dem
opt 
loop 
Request:
ReadDTCInformation(reportDTCSnapshotRecordByDTCNumber)
Dem_DcmGetSizeOfFreezeFrameByDTC(Dem_ReturnGetSizeOfDataByDTCType,
uint32, Dem_DTCOriginType, uint8, uint16*)
Dem_DcmGetFreezeFrameDataByDTC(Dem_ReturnGetFreezeFrameDataByDTCType,
uint32, Dem_DTCOriginType, uint8, uint8*, uint16*)
Positive or negative response()
Figure 9.7: Sequence diagram of Dem_DcmGetFreezeFrameDataByDTC
348 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 349 -->

| Generic Scan Tool |                                                                                                              |                                              |          |       |     |                                                                                                                                                                                                   |     | «module» Dem |     |          |
| ----------------- | ------------------------------------------------------------------------------------------------------------ | -------------------------------------------- | -------- | ----- | --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ | --- | -------- |
| Se                |                                                                                                              |                                              |          |       |     |                                                                                                                                                                                                   |     |              |     |          |
|                   | Dem_Dc uint16*) Positive Response to Service S01 with PID S01() Service S03: Request emission related DTCs() |                                              |          |       |     |                                                                                                                                                                                                   |     |              |     |          |
|                   |                                                                                                              |                                              |          |       |     | Dem_DcmSetDTCFilter()                                                                                                                                                                             |     |              |     |          |
|                   |                                                                                                              |                                              | Dem_Dc   |       |     | mGetNumberOfFilteredDTC(Dem_ReturnGetNumberOfFiltered                                                                                                                                             |     |              |     | DTCType, |
|                   |                                                                                                              |                                              | uint16*) |       |     |                                                                                                                                                                                                   |     |              |     |          |
|                   |                                                                                                              |                                              |          |       |     | Dem_DcmGetNumberOfFilteredDTC() Dem_DcmSetDTCFilter(Dem_ReturnSetFilterType, Dem_UdsStatusByteType, Dem_DTCKindType, Dem_DTCFormatType, Dem_DTCOriginType, boolean, Dem_DTCSeverityType, boolean) |     |              |     |          |
|                   | loop Get DTCs [Repeat until functi Dem uint3 Positive Response to Service S03()                              |                                              |          |       |     |                                                                                                                                                                                                   |     |              |     |          |
|                   |                                                                                                              |                                              |          |       |     | Dem_DcmSetDTCFilter()                                                                                                                                                                             |     |              |     |          |
|                   |                                                                                                              | loop Get DTCs [Repeat until functi Dem uint3 |          |       |     | on returns "NoMatchingDTCs"]                                                                                                                                                                      |     |              |     | Type,    |
|                   |                                                                                                              |                                              |          | Dem   |     | _DcmGetNextFilteredDTC(Dem_ReturnGetNextFilteredElement                                                                                                                                           |     |              |     | Type,    |
|                   |                                                                                                              |                                              |          | uint3 |     | 2*, Dem_UdsStatusByteType*)                                                                                                                                                                       |     |              |     |          |
|                   |                                                                                                              |                                              |          |       |     | Dem_DcmGetNextFilteredDTC() Assemble response message()                                                                                                                                           |     |              |     |          |
|                   |                                                                                                              |                                              |          |       |     | 0()                                                                                                                                                                                               |     |              |     | C)       |
|                   | rvice S02: Request Powertrain freeze frame data PID S02, FF: S0                                              |                                              |          |       |     |                                                                                                                                                                                                   |     |              |     |          |
|                   |                                                                                                              |                                              |          |       |     |                                                                                                                                                                                                   |     |              |     |          |
|                   | D Positive response to Service S02, PID S02()                                                                |                                              |          |       |     |                                                                                                                                                                                                   |     |              |     |          |
|                   |                                                                                                              |                                              |          |       |     | em DcmGetDTCOfOBDFreezeFrame(FrameNumber=0x00, DT                                                                                                                                                 |     |              |     |          |
|                   |                                                                                                              |                                              |          |       |     | _                                                                                                                                                                                                 |     |              |     |          |
|                   |                                                                                                              |                                              |          |       |     | Dem_DcmGetDTCOfOBDFreezeFrame()                                                                                                                                                                   |     |              |     |          |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
9.7
GetOBDFaultInformation
Generic Scan Tool
«module»
Dcm
«module»
Dem
loop Get DTCs
[Repeat until function returns "NoMatchingDTCs"]
Service S01: RequestVehicleInformation PID S01()
Dem_DcmSetDTCFilter(Dem_ReturnSetFilterType,
Dem_UdsStatusByteType, Dem_DTCKindType,
Dem_DTCFormatType, Dem_DTCOriginType, boolean,
Dem_DTCSeverityType, boolean)
Dem_DcmSetDTCFilter()
Dem_DcmGetNumberOfFilteredDTC(Dem_ReturnGetNumberOfFilteredDTCType,
uint16*)
Dem_DcmGetNumberOfFilteredDTC()
Positive Response to Service S01 with PID S01()
Service S03: Request emission related DTCs()
Dem_DcmSetDTCFilter(Dem_ReturnSetFilterType,
Dem_UdsStatusByteType, Dem_DTCKindType,
Dem_DTCFormatType, Dem_DTCOriginType, boolean,
Dem_DTCSeverityType, boolean)
Dem_DcmSetDTCFilter()
Dem_DcmGetNextFilteredDTC(Dem_ReturnGetNextFilteredElementType,
uint32*, Dem_UdsStatusByteType*)
Dem_DcmGetNextFilteredDTC()
Assemble response
message()
Positive Response to Service S03()
Service S02: Request Powertrain freeze frame data PID S02, FF: S00()
Dem_DcmGetDTCOfOBDFreezeFrame(FrameNumber=0x00, DTC)
Dem_DcmGetDTCOfOBDFreezeFrame()
Positive response to Service S02, PID S02()
Figure 9.8: Sequence diagram of GetOBDFaultInformation
349 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 350 -->

| Generic Scan Tool |                                                                               |                       |      |                                                        |     |     | «module» Dem |            |
| ----------------- | ----------------------------------------------------------------------------- | --------------------- | ---- | ------------------------------------------------------ | --- | --- | ------------ | ---------- |
|                   |                                                                               |                       |      |                                                        |     |     |              |            |
|                   | Request:                                                                      |                       |      |                                                        |     |     |              |            |
|                   | ReadDTCInformation(ReportDTCSnapshotRecordByDTCNumber                         |                       |      |                                                        |     |     |              |            |
|                   | Dem Dem Dem loop Get DT [Repeat unt Dem uint3 Positive or negative response() |                       |      |                                                        |     |     |              |            |
|                   |                                                                               |                       |      |                                                        |     |     |              |            |
|                   |                                                                               |                       |      |                                                        |     |     |              |            |
|                   |                                                                               |                       | Dem  | _DcmSetDTCFilter(Dem_ReturnSetFilterType, Dem_UdsStatu |     |     |              | sByteType, |
|                   |                                                                               |                       | Dem  | _DTCKindType, Dem_DTCFormatType, Dem_DTCOriginType     |     |     |              | , boolean, |
|                   |                                                                               |                       | Dem  | _DTCSeverityType, boolean                              | )   |     |              |            |
|                   |                                                                               |                       |      |                                                        |     |     |              |            |
|                   |                                                                               |                       |      |                                                        |     |     |              |            |
|                   |                                                                               | loop Get DT           |      | Cs il function returns "NoMatchingDTCs"]               |     |     |              | ntType,    |
|                   |                                                                               | [Repeat unt Dem uint3 |      |                                                        |     |     |              |            |
|                   |                                                                               |                       | Dem  | _DcmGetNextFilteredDTC(Dem_ReturnGetNextFilteredEleme  |     |     |              | ntType,    |
|                   |                                                                               |                       | int3 | 2*, Dem_UdsStatusByteType*)                            |     |     |              |            |
|                   |                                                                               |                       |      |                                                        |     |     |              |            |
|                   |                                                                               |                       |      | Assemble response()                                    |     |     |              |            |
|                   |                                                                               |                       |      |                                                        |     |     |              |            |

|     | Assemble   |
| --- | ---------- |
|     | response() |

| «module» Dem |     |                                                               | «module» FiM |     |
| ------------ | --- | ------------------------------------------------------------- | ------------ | --- |
|              |     |                                                               |              |     |
|              |     | Fim DemTriggerOnEventStatus() _                               |              |     |
|              |     | FiM GetFunctionPermission(Std ReturnType, _ _                 |              |     |
|              |     | FiM FunctionIdType, boolean*) _ Fim GetFunctionPermission() _ |              |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
9.8
ReportDTCByStatusMask
Generic Scan Tool
«module»
Dcm
«module»
Dem
loop Get DTCs
[Repeat until function returns "NoMatchingDTCs"]
Request:
ReadDTCInformation(ReportDTCSnapshotRecordByDTCNumber)
Dem_DcmGetDTCStatusAvailabilityMask(Std_ReturnType,
Dem_UdsStatusByteType*)
Dem_DcmSetDTCFilter(Dem_ReturnSetFilterType, Dem_UdsStatusByteType,
Dem_DTCKindType, Dem_DTCFormatType, Dem_DTCOriginType, boolean,
Dem_DTCSeverityType, boolean)
Dem_DcmGetNextFilteredDTC(Dem_ReturnGetNextFilteredElementType,
uint32*, Dem_UdsStatusByteType*)
Assemble
response()
Positive or negative response()
Figure 9.9: Sequence diagram of ReportDTCStatusMask
9.9
FiM_DemTriggerOnEventStatus
«module»
Dem
SW-C (Functionality)
«module»
FiM
FiM_DemTriggerOnEventStatus(Dem_EventIdType,
Dem_UdsStatusByteType, Dem_UdsStatusByteType)
Fim_DemTriggerOnEventStatus()
FiM_GetFunctionPermission(Std_ReturnType,
FiM_FunctionIdType, boolean*)
Fim_GetFunctionPermission()
Figure 9.10: Sequence diagram of FiM_DemTriggerOnEventStatus
350 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 351 -->

| «module» FiM |        |                                                                        |          |                                                                                                                                                                                                     | Mode Requesting SW-C |     |
| ------------ | ------ | ---------------------------------------------------------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------- | --- |
| opt if       |        |                                                                        |          |                                                                                                                                                                                                     |                      |     |
|              |        |                                                                        | opt opti | onal Dem_PrestoreFreezeFrame(Std_ReturnType, Dem_EventIdType)                                                                                                                                       |                      |     |
|              |        |                                                                        |          |                                                                                                                                                                                                     |                      |     |
|              |        |                                                                        |          | Dem_PrestoreFreezeFrame() Process Prestored Freezeframes, Event()                                                                                                                                   |                      |     |
|              |        |                                                                        |          | Dem_SetEventStatus(Std_ReturnType, Dem_EventIdType, Dem_EventStatusType)                                                                                                                            |                      |     |
|              |        |                                                                        |          | Dem_SetEventStatus() Process Freezeframes, Events, Counters, etc.() store current EventStatus to EventStatusNew() Dem_EventIdType, UdsStatusByteType) store current EventStatus to EventStatusOld() |                      |     |
|              | opt if | FiM available FiM_DemTriggerOnEventStatus( Dem_UdsStatusByteType, Dem_ |          | Dem_EventIdType, UdsStatusByteType)                                                                                                                                                                 |                      |     |
|              |        |                                                                        |          |                                                                                                                                                                                                     |                      |     |
|              |        |                                                                        |          | Dem_EventIdType,                                                                                                                                                                                    |                      |     |
|              |        |                                                                        |          | UdsStatusByteType)                                                                                                                                                                                  |                      |     |
|              |        | Fim_DemTriggerOnEventStatus()                                          |          |                                                                                                                                                                                                     |                      |     |
|              |        |                                                                        |          |                                                                                                                                                                                                     |                      |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
9.10
ProcessEvent (Example)
«module»
FiM
«module»
Dem
Mode Requesting SW-C
opt optional
opt if FiM available
Dem_PrestoreFreezeFrame(Std_ReturnType,
Dem_EventIdType)
Dem_PrestoreFreezeFrame()
Process Prestored Freezeframes, Event()
Dem_SetEventStatus(Std_ReturnType, Dem_EventIdType,
Dem_EventStatusType)
Dem_SetEventStatus()
Process Freezeframes, Events, Counters, etc.()
store current EventStatus to EventStatusNew()
FiM_DemTriggerOnEventStatus(Dem_EventIdType,
Dem_UdsStatusByteType, Dem_UdsStatusByteType)
Fim_DemTriggerOnEventStatus()
store current EventStatus to EventStatusOld()
Figure 9.11: Sequence diagram for an example of ProcessEvent Dem-internally
351 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager
