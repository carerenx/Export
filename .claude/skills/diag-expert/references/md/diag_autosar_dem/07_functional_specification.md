---
source: AUTOSAR_SWS_DiagnosticEventManager.pdf
doc_short: DEM R4.2.2
category: autosar
chapter: 7
title: 7 Functional specification
pages: 44-188
generated: 2026-06-12
---

# 7 Functional specification

[Original PDF pages 44-188]


<!-- page 44 -->

| AUTOSARParameterDefinition : EcucDefinitionCollection |         |     |            |                                             |
| ----------------------------------------------------- | ------- | --- | ---------- | ------------------------------------------- |
| (from ECUCPara +module                                |         |     |            |                                             |
|                                                       | +module |     |            |                                             |
| Dem :EcucModuleDef                                    |         |     |            |                                             |
| upperMultiplicity = 1 lowerMultiplicity = 0           |         |     |            |                                             |
|                                                       |         |     |            | DemGeneral :EcucParamConfContainerDef       |
|                                                       |         |     | +container | upperMultiplicity = 1 lowerMultiplicity = 1 |
|                                                       |         |     |            |                                             |
|                                                       |         |     |            |                                             |

|               | DemDTC :EcucParamConfContainerDef               |
| ------------- | ----------------------------------------------- |
| +subContainer |                                                 |
|               | upperMultiplicity = 65535 lowerMultiplicity = 0 |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Functional speciﬁcation
The Diagnostic Event Manager (Dem) handles and stores the events detected by di-
agnostic monitors in both Software Components (SW-Cs) and Basic software (BSW)
modules. The stored event information is available via an interface to other BSW mod-
ules or SW-Cs.
Figure 7.1 shows the Dem conﬁguration. DemGeneral contains the global part of the
conﬁguration and DemConﬁgSet contains the multiple conﬁguration part.
AUTOSARParameterDefinition :
EcucDefinitionCollection
(from ECUCParameterDefinitions)
DemGeneral :EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 1
Dem :EcucModuleDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemConfigSet :EcucParamConfContainerDef
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
DemDTC :EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
+module
+container
+container
+subContainer
+subContainer
Figure 7.1: Top-level view of Dem conﬁguration
7.1
Startup behavior
[SWS_Dem_00169] ⌈The Dem module shall distinguish between a pre-initialization
mode and a full-initialized mode (operation mode). ⌋(SRS_BSW_00406)
[SWS_Dem_00180] ⌈The function Dem_PreInit (refer to chapter 8.3.2.1) shall ini-
tialize the internal states of the Dem module necessary to process events and reset
debounce counters reported by BSW modules by using Dem_ReportErrorStatus
(refer to chapter 7.7) and Dem_ResetEventDebounceStatus (refer to chapter 7.6.3).
⌋()
The function Dem_PreInit is called by the ECU State Manager during the startup phase
of the ECU before the NVRAM Manager is initialized. For all operation cycles having
a autostart functionality by conﬁguration parameter DemOperationCycleAutostart, the
BSW modules can start reporting of related events via Dem_ReportErrorStatus (refer
to [SWS_Dem_00854], [SWS_Dem_00851], [SWS_Dem_00167]).
The function Dem_Init (refer to [SWS_Dem_00340]and chapter 8.3.2.2) is called during
the startup phase of the ECU, after the NVRAM Manager has ﬁnished the restore
44 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 45 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
of NVRAM data. SW-Components including monitors are initialized afterwards. The
function Dem_Init is also used to reinitialize the Dem module after the Dem_Shutdown
was called.
Caveats of Dem_Init: The Dem module is not functional until the Dem module’s envi-
ronment has called the function Dem_Init.
7.2
Monitor re-initialization
The primary initialization of the monitors in the application is done via Rte_Start. The
initialization of the event-speciﬁc part of the monitor can be triggered by the Dem.
[SWS_Dem_00003] ⌈The Dem module shall provide the interface InitMonitorForEvent
to trigger the initalization of a diagnostic monitor (refer also to chapter 7.6.3 and
[SWS_Dem_00573]). ⌋()
The function parameter InitMonitorReason indicates the reason / trigger of initialization.
Note: The Dem module does not evaluate the return value (e.g. if other than E_OK) of
this callback function.
Note: The conﬁguration container DemCallbackInitMForE (in DemEventParameter) is
used to specify the related port or c-callback per event.
[SWS_Dem_00679] ⌈The API Dem_SetOperationCycleState (refer to chapter 7.6.8)
shall trigger the callback function InitMonitorForEvent of the related event(s) in case
of starting or restarting the operation cycle of the event(s). The InitMonitorReason
parameter shall be set to DEM_INIT_MONITOR_RESTART. ⌋(SRS_Diag_04117)
[SWS_Dem_00680] ⌈Any Dem_<...>ClearDTC API (refer to chapter 7.6.2.2) shall
trigger the callback function InitMonitorForEvent of the related event(s) in case
of clearing the event(s).
The InitMonitorReason parameter shall be set to
DEM_INIT_MONITOR_CLEAR. ⌋(SRS_Diag_04117)
[SWS_Dem_00681] ⌈The API Dem_SetEnableCondition (refer to chapter 7.6.6) shall
trigger the callback function InitMonitorForEvent of the related event(s) in case an
enable condition of the event(s) is changed to fulﬁlled and thus all enable condi-
tions of the event(s) are fulﬁlled. The InitMonitorReason parameter shall be set to
DEM_INIT_MONITOR_REENABLED. ⌋(SRS_Diag_04125)
[SWS_Dem_00682] ⌈The API Dem_DcmEnableDTCSetting (refer to chapter 7.10.2.4)
shall trigger the callback function InitMonitorForEvent of the related event(s) in case
ControlDTCSetting of the event(s) is re-enabled. The InitMonitorReason parameter
shall be set to DEM_INIT_MONITOR_REENABLED. ⌋(SRS_Diag_04125)
[SWS_Dem_01113] ⌈The API Dem_SetStorageCondition (refer to chapter 7.6.6) shall
trigger the callback function InitMonitorForEvent of the related event(s) in case a stor-
age condition of the event(s) is changed to fulﬁlled and thus all storage conditions of
the event(s) are fulﬁlled. Furthermore the callback shall only be called, if the event did
45 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 46 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
report FAILED or PASSED while the storage condition was disabled. The InitMonitor-
Reason parameter shall be set to DEM_INIT_MONITOR_STORAGE_REENABLED.
⌋(SRS_Diag_04095)
The following ﬁgures show two examples:
 
Figure 7.2: Use-case of the interface InitMonitorForEvent for a speciﬁc event
 
Figure 7.3: Use-case of the interface InitMonitorForEvent for a speciﬁc event
The initialization of any function (which may relate to the monitor) can also be triggered
by the Dem.
46 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 47 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: The Dem module does not evaluate the return value (e.g. if other than E_OK) of
this callback function.
Example: Adaptations may be initialized in case of clearing the Dem module (on ser-
vice 04/ISO 15031-5[13] request).
[SWS_Dem_01046] ⌈In case multiple triggers for DemInitMonitorForEvent oc-
cur simultaneously, the InitMforE shall only be called once.
The reason shall
be selected by following priority:
DEM_INIT_MONITOR_CLEAR (highest priority),
DEM_INIT_MONITOR_RESTART, DEM_INIT_MONITOR_REENABLED (lowest prior-
ity) (refer to Dem_InitMonitorReasonType). ⌋()
7.3
Diagnostic event deﬁnition
A ‘Diagnostic Event’ deﬁnes the atomic unit that can be handled by the Dem module.
The status of a ‘Diagnostic Event’ represents the result of a monitor (refer to chap-
ter 7.3.5). The Dem receives the result of a monitor from SW-C via the RTE or other
BSW modules.
The Dem module uses the EventId to manage the status of the ‘Diagnostic Event’ of
a system and performs the required actions for individual test results, e.g. stores the
freeze frame.
[SWS_Dem_00153] ⌈The Dem module shall represent each Diagnostic Event by an
EventId and the related EventName. ⌋(SRS_Diag_04061, SRS_Diag_04063)
All monitors and BSW modules use the EventId as a symbolic EventName. The Dem
conﬁguration tool replaces the symbolic names by numbers.
[SWS_Dem_00154] ⌈The EventId and the related EventName shall be unique per
Dem module represented by the ECU conﬁguration (refer to
[SWS_Dem_00126]).
⌋(SRS_Diag_04063)
The Dem is not designed to be able to handle the case where more than one monitor
shares a single EventId.
The Dem module may use an internal event status. However, when requested by the
Dcm, the extended event status will be reported.
The Dem module supports several event-speciﬁc conﬁguration parameters as shown
in the following ﬁgures. For a detailed description, refer to chapter 10 Conﬁguration
speciﬁcation.
47 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 48 -->

| DemEventParameter :                             | +parameter | DemEventId :EcucIntegerParamDef              |
| ----------------------------------------------- | ---------- | -------------------------------------------- |
| EcucParamConfContainerDef                       |            | max = 65535 min = 1 symbolicNameValue = true |
| upperMultiplicity = 65535 lowerMultiplicity = 1 |            |                                              |

|               |                                                  |            | DemCallbackInitMForEFnc : EcucFunctionNameDef |
| ------------- | ------------------------------------------------ | ---------- | --------------------------------------------- |
|               | DemCallbackInitMForE : EcucParamConfContainerDef | +parameter | lowerMultiplicity = 0 upperMultiplicity = 1   |
| +subContainer |                                                  |            |                                               |
|               | lowerMultiplicity = 0 upperMultiplicity = 1      |            |                                               |

|                                                          |            | DemCallbackClearEventAllowedFnc :           |
| -------------------------------------------------------- | ---------- | ------------------------------------------- |
|                                                          |            | EcucFunctionNameDef                         |
| DemCallbackClearEventAllowed : EcucParamConfContainerDef | +parameter | lowerMultiplicity = 0 upperMultiplicity = 1 |
| upperMultiplicity = 1 lowerMultiplicity = 0              |            |                                             |

|         | DemClearEventAllowedBehavior : EcucEnumerationParamDef                               |                                                       |          |     |
| ------- | ------------------------------------------------------------------------------------ | ----------------------------------------------------- | -------- | --- |
|         | upperMultiplicity = 1 lowerMultiplicity = 1 defaultValue = DEM_NO_STATUS_BYTE_CHANGE |                                                       |          |     |
|         | +literal DEM_NO_STATUS_BYTE_CHANGE : EcucEnumerationLiteralDef l                     |                                                       |          |     |
|         |                                                                                      |                                                       | +literal |     |
|         |                                                                                      | DEM_NO_STATUS_BYTE_CHANGE : EcucEnumerationLiteralDef |          |     |
| +litera |                                                                                      |                                                       |          |     |

|            |           | DemEventFailureCycleCounterThreshold : EcucIntegerParamDef                     |
| ---------- | --------- | ------------------------------------------------------------------------------ |
|            | parameter | min = 0 max = 255 defaultValue = 0 lowerMultiplicity = 1 upperMultiplicity = 1 |
| +reference |           |                                                                                |
|            |           | DemEnableConditionGroupRef : EcucReferenceDef                                  |
|            |           | lowerMultiplicity = 0 upperMultiplicity = 1                                    |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemEventId :EcucIntegerParamDef
max = 65535
min = 1
symbolicNameValue = true
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
DemCallbackInitMForE :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemCallbackEventStatusChanged :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = *
A
DemEventKind :
EcucEnumerationParamDef
upperMultiplicity = 1
lowerMultiplicity = 1
DEM_EVENT_KIND_SWC :
EcucEnumerationLiteralDef
DEM_EVENT_KIND_BSW :
EcucEnumerationLiteralDef
DemCallbackEventStatusChangedFnc :
EcucFunctionNameDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemCallbackInitMForEFnc :
EcucFunctionNameDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemCallbackClearEventAllowed :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemCallbackClearEventAllowedFnc :
EcucFunctionNameDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemClearEventAllowedBehavior :
EcucEnumerationParamDef
upperMultiplicity = 1
lowerMultiplicity = 1
defaultValue = DEM_NO_STATUS_BYTE_CHANGE
DEM_NO_STATUS_BYTE_CHANGE :
EcucEnumerationLiteralDef
DEM_ONLY_THIS_CYCLE_AND_READINESS :
EcucEnumerationLiteralDef
DemEventAvailable :
EcucBooleanParamDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemOperationCycleRef :
EcucReferenceDef
DemEventFailureCycleCounterThreshold :
EcucIntegerParamDef
min = 0
max = 255
defaultValue = 0
lowerMultiplicity = 1
upperMultiplicity = 1
DemEnableConditionGroupRef :
EcucReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemEnableConditionGroup :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemOperationCycle :
EcucParamConfContainerDef
upperMultiplicity = 256
lowerMultiplicity = 1
+parameter
+parameter
+parameter
+parameter
+subContainer
+reference
+subContainer
+subContainer
+parameter
+reference
+destination
+parameter
+literal
+literal
+parameter
+literal
+literal
+destination
+parameter
Figure 7.4: Event parameter conﬁguration (part 1)
48 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 49 -->

| DemEventParameter : EcucParamConfContainerDef   |               | DemDebounceAlgorithmClass : EcucChoiceContainerDef |
| ----------------------------------------------- | ------------- | -------------------------------------------------- |
|                                                 | +subContainer |                                                    |
| upperMultiplicity = 65535 lowerMultiplicity = 1 |               | lowerMultiplicity = 1 upperMultiplicity = 1        |

| DemCallbackEventDataChanged : r EcucParamConfContainerDef |            | DemCallbackEventDataChangedFnc : EcucFunctionNameDef |
| --------------------------------------------------------- | ---------- | ---------------------------------------------------- |
|                                                           | +parameter |                                                      |
| upperMultiplicity = 1 lowerMultiplicity = 0               |            | lowerMultiplicity = 0 upperMultiplicity = 1          |

|              | +reference | DemOBDGroupingAssociativeEventsRef : EcucReferenceDef |
| ------------ | ---------- | ----------------------------------------------------- |
| +destination |            |                                                       |
|              |            | lowerMultiplicity = 0 upperMultiplicity = 1           |

|            | DemReportBehavior :EcucEnumerationParamDef                                    |
| ---------- | ----------------------------------------------------------------------------- |
| +parameter | upperMultiplicity = 1 lowerMultiplicity = 0 defaultValue = REPORT_BEFORE_INIT |

|              | DemComponent : EcucParamConfContainerDef    |
| ------------ | ------------------------------------------- |
| +destination |                                             |
|              | lowerMultiplicity = 0 upperMultiplicity = * |

| +paramete |                                                               |
| --------- | ------------------------------------------------------------- |
|           | min = 0 max = 255 lowerMultiplicity = 0 upperMultiplicity = 1 |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
DemCallbackEventDataChanged :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemCallbackEventDataChangedFnc :
EcucFunctionNameDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemOBDGroupingAssociativeEventsRef :
EcucReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemDebounceAlgorithmClass :
EcucChoiceContainerDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemFFPrestorageSupported :
EcucBooleanParamDef
DemStorageConditionGroupRef :
EcucReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemIndicatorAttribute :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemDTCRef :EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDTC :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemStorageConditionGroup :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemIndicatorRef :
EcucReferenceDef
DemIndicatorBehaviour :
EcucEnumerationParamDef
DemIndicator :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemReportBehavior :EcucEnumerationParamDef
upperMultiplicity = 1
lowerMultiplicity = 0
defaultValue = REPORT_BEFORE_INIT
REPORT_BEFORE_INIT :
EcucEnumerationLiteralDef
REPORT_AFTER_INIT :
EcucEnumerationLiteralDef
DemComponentClassRef :
EcucReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemComponent :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = *
DemComponentPriority :
EcucIntegerParamDef
min = 0
max = 255
lowerMultiplicity = 0
upperMultiplicity = 1
+reference
+subContainer
+reference
+destination
+subContainer
+parameter
+reference
+parameter
+subContainer
+parameter
+destination
+parameter
+reference
+parameter
+destination
+destination
+destination
+literal
+literal
+reference
Figure 7.5: Event parameter conﬁguration (part 2)
49 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 50 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.3.1
Event priority
Event priority is deﬁned as a ranking of events based upon level of importance. It is
used to determine which fault entries may be removed from the event memory in
case the number of stored events exceeds the maximum number of memory entries
(event memory is full).
[SWS_Dem_00382] ⌈Each supported event shall have a priority assigned to it
(refer to parameter DemDTCPriority in DemDTCAttributes).
⌋(SRS_Diag_04118,
SRS_Diag_04071)
[SWS_Dem_00383] ⌈A priority value of 1 shall be the highest priority. Larger priority
value shall deﬁne lower importance. ⌋(SRS_Diag_04118, SRS_Diag_04071)
7.3.2
Event occurrence
[SWS_Dem_00011] ⌈The Dem module shall provide an occurrence counter per
event memory entry. ⌋(SRS_Diag_04067)
[SWS_Dem_00523] ⌈The Dem module shall initialize the occurrence counter with
the value one if the related event is entered in the respective event memory.
⌋(SRS_Diag_04067)
[SWS_Dem_00524] ⌈If the conﬁguration parameter DemOccurrenceCounterProcess-
ing (refer to DemGeneral) is DEM_PROCESS_OCCCTR_TF , the Dem module shall
increment the occurrence counter by one, triggered by each UDS DTC status bit 0
(TestFailed) transition from 0 to 1, if the related event is already stored in the event
memory. ⌋(SRS_Diag_04067)
[SWS_Dem_00580] ⌈If the conﬁguration parameter DemOccurrenceCounterProcess-
ing (refer to DemGeneral) is DEM_PROCESS_OCCCTR_CDTC, the Dem module
shall increment the occurrence counter by one, triggered by each UDS DTC status
bit 0 (TestFailed) transition from 0 to 1, if the related event is already stored in the
event memory and the UDS DTC Status bit 3 (ConﬁrmedDTC) is equal to 1 (refer to
chapter 0). ⌋(SRS_Diag_04105)
[SWS_Dem_00625] ⌈The Dem module shall not increment the event-speciﬁc oc-
currence counter anymore, if it has reached its maximum value (255, refer to
[SWS_Dem_00471]). ⌋(SRS_Diag_04125)
7.3.3
Event kind
There are two different types of events:
• BSW-related events (reported via C-API - Dem_ReportErrorStatus)
• SW-C-related events (reported via RTE operation - SetEventStatus)
50 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 51 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
This kind is conﬁgurable per event (refer to DemEventKind in DemEventParameter).
This is necessary because BSW-events may be reported prior to full Dem initialization
and need to be buffered (refer to chapter 7.7).
7.3.4
Event destination
The conﬁguration parameter DemMemoryDestinationRef (refer to DemDTCAttributes)
deﬁnes the dedicated storage location(s) of the event and its related data (refer to
chapter 7.6.7).
The “permanent event memory” assignment is implicitly derived from the related DTC
kind (refer to chapter 7.4.1). Emission-related events are automatically assigned to
the permanent event memory, since the storage of an event as “permanent DTC” is
dynamically derived from its current status (handling is described in chapter 7.8.5.8).
In this context the term “permanent” relates to an attribute of emission-related events
and does not relate only to persistent storage via NvM, which is done for each event
memory type anyway.
The deﬁnition and use of the different memory types is OEM speciﬁc.
For the Dcm-Dem interface the parameter DTCOrigin is used to distinguish between
the different memory areas. The intention is to allow speciﬁc operations on the different
memory areas (primary, user deﬁned, permanent and mirror memory).
[constr_6104] ⌈Limitations on DemMemoryDestinationRef - If DemMirrorMemory is
conﬁgured as DemMemoryDestinationRef, another DemMemoryDestinationRef on the
same event of either DemPrimaryMemory or DemUserDeﬁnedMemory shall be con-
ﬁgured as a prerequisite. The same event shall not be conﬁgured two destinations if
one is not DemMirrorMemory. ⌋()
7.3.5
Diagnostic monitor deﬁnition
A diagnostic monitor is a routine entity determining the proper functionality of a compo-
nent. This monitoring function identiﬁes a speciﬁc fault type (e.g. short to ground, open
load, etc.) for a monitoring path. A monitoring path represents the physical system or a
circuit, that is being monitored (e.g. sensor input). Each monitoring path is associated
with exactly one diagnostic event.
51 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 52 -->

| R 1 (p ) R2 (t) R3 (t) Diagnostic Monitor R 4 (p ) R 6 (p ) R5 (t ) |     |     |     |     |     |     |     |     |     |     |
| ------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SW-C ... ... ...                                                    |     |     |     |     |     |     |     |     |     |     |
|                                                                     | ... |     | ... |     | ... |     |     |     |     |     |
|                                                                     |     |     |     |     |     |     |     |     |     |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
 
 
 
SW- C
 
Diagnostic Monitor
 
R 1 (p )
 
R 4 (p )
 
R 6 (p )
 
R3 (t )
 
R2 (t )
 R5 (t )
  ... 
  
  ...
 Runnable Entity
(p ) 
(t) triggered (e .g . on operation invoked event )
 
  
  ...
Figure 7.6: Example for a monitor embedded within a SW-C
If the monitor debounces on its own, the reporting API is called only after a qualiﬁed
result (passed or failed) is available. A report is necessary at least if the result changes.
However, usually it is computationally more efﬁcient for the monitor to always call the
Dem and should therefore be preferred. Hence, it is implementation speciﬁc for the
Dem to deal with reports of unchanged results.
If the monitor uses the Dem-internal debouncing mechanism (refer to chapter 7.6.3),
the reporting API is called whenever the code with the functional check is executed.
7.3.6
Event dependencies
The priority of events within the assigned DemComponent and furthermore the depen-
dency relation between the DemComponents is used for ﬁltering the storage of error
reports to the failure memory.
[SWS_Dem_01126] ⌈Whenever an event reports FAILED, it shall be considered as
CONSECUTIVE FAULT, if any other event with higher priority at the same DemCom-
ponent already is FAILED. ⌋(SRS_Diag_04142)
[SWS_Dem_01127] ⌈Whenever an event reports FAILED, it shall be considered as
CONSECUTIVE FAULT, if any parent DemComponent is FAILED. ⌋(SRS_Diag_04142)
52 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 53 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_01128] ⌈The Dem shall allow to ignore the priority of events of a Dem-
ComponentIgnoresPriority). In this case, the event shall only be considered as CON-
SECUTIVE FAULT if any parent component is FAILED (other events FAILED status at
the same component shall be ignored).] ⌋(SRS_Diag_04142)
[SWS_Dem_01129] ⌈If a reported failure is not considered as consecutive fault,
it shall be considered as CAUSAL FAULT. Causal faults shall be handled normally.
⌋(SRS_Diag_04142)
[SWS_Dem_01130] ⌈A failure which is considered as consecutive fault shall not be
stored to the failure memory. (The handling shall be analogous to storage condition not
fulﬁlled). ⌋(SRS_Diag_04142)
[SWS_Dem_01131] ⌈The Dem shall provide the interface Dem_GetComponentFailed,
which allows querying a DemComponents FAILED status. ⌋(SRS_Diag_04142)
[SWS_Dem_01132] ⌈If DemTriggerFimReports (refer to DemGeneral) is enabled, the
Dem shall notify the FiM module [8] on each change of DemComponent failed status
by calling the function FiM_DemTriggerOnComponentStatus. ⌋(SRS_Diag_04142)
[SWS_Dem_01133] ⌈The Dem shall allow deﬁning a callback per DemComponent
(DemComponent FailedCallbackFnc;
<Module>_DemTriggerOnComponentStatus),
which
shall
be
called
on
a
change
of
the
components
FAILED
status.
⌋(SRS_Diag_04142)
7.3.7
Component availability
[SWS_Dem_01134] ⌈The Dem shall support the availability of DemComponents. Com-
ponents which are not available shall be treated as if they are not included in the system
(e.g. Dem_GetComponentFailed will return E_NOT_OK). ⌋(SRS_Diag_04142)
[SWS_Dem_01135] ⌈The interface Dem_SetComponentAvailable shall be available
to set the availability state of a component. ⌋(SRS_Diag_04142)
[SWS_Dem_01136] ⌈With setting a DemComponent to not available, all assigned
events shall also be set as not available. ⌋(SRS_Diag_04142)
7.4
Diagnostic trouble code deﬁnition
A ‘Diagnostic trouble code’ deﬁnes a unique identiﬁer (shown to the diagnostic tester)
mapped to a ‘Diagnostic event’ of the Dem module. The Dem provides the status of
‘Diagnostic trouble codes’ to the Dcm module (refer to chapter 7.10.2).
53 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 54 -->

| DemConfigSet : EcucParamConfContainerDef        |               |
| ----------------------------------------------- | ------------- |
| +subContainer                                   |               |
|                                                 | +subContainer |
| DemDTC : EcucParamConfContainerDef              |               |
| upperMultiplicity = 65535 lowerMultiplicity = 0 |               |

| +subContainer | DemEventParameter : EcucParamConfContainerDef   |
| ------------- | ----------------------------------------------- |
|               | upperMultiplicity = 65535 lowerMultiplicity = 1 |

|            | DemDtcValue :EcucIntegerParamDef                                   |
| ---------- | ------------------------------------------------------------------ |
| +parameter | max = 16777214 min = 1 upperMultiplicity = 1 lowerMultiplicity = 0 |
|            |                                                                    |

| +literal | DEM_SEVERITY_MAINTENANCE_ONLY : EcucEnumerationLiteralDef   |
| -------- | ----------------------------------------------------------- |
|          | DEM_SEVERITY_CHECK_AT_NEXT_HALT : EcucEnumerationLiteralDef |

|          | DEM_DTC_WWHOBD_CLASS_NOCLASS : EcucEnumerationLiteralDef |
| -------- | -------------------------------------------------------- |
| +literal | DEM_DTC_WWHOBD_CLASS_A : EcucEnumerationLiteralDef       |

|          | +literal | DEM_DTC_WWHOBD_CLASS_B1 : EcucEnumerationLiteralDef |
| -------- | -------- | --------------------------------------------------- |
| +literal |          |                                                     |
|          | +literal | DEM_DTC_WWHOBD_CLASS_B2 : EcucEnumerationLiteralDef |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemDTCAttributes :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemDTC :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemDtcValue :EcucIntegerParamDef
max = 16777214
min = 1
upperMultiplicity = 1
lowerMultiplicity = 0
DemConfigSet :
EcucParamConfContainerDef
DemDTCSeverity :EcucEnumerationParamDef
upperMultiplicity = 1
lowerMultiplicity = 0
defaultValue = DEM_DTC_SEV_NO_SEVERITY
DemDTCFunctionalUnit :EcucIntegerParamDef
max = 255
min = 0
upperMultiplicity = 1
lowerMultiplicity = 0
DemObdDTCRef :EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemObdDTC :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemDTCAttributesRef :EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 1
DEM_SEVERITY_NO_SEVERITY :
EcucEnumerationLiteralDef
DEM_SEVERITY_MAINTENANCE_ONLY :
EcucEnumerationLiteralDef
DEM_SEVERITY_CHECK_AT_NEXT_HALT :
EcucEnumerationLiteralDef
DEM_SEVERITY_CHECK_IMMEDIATELY :
EcucEnumerationLiteralDef
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
DemDTCRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemWWHOBDDTCClass :
EcucEnumerationParamDef
upperMultiplicity = 1
lowerMultiplicity = 0
DEM_DTC_WWHOBD_CLASS_NOCLASS :
EcucEnumerationLiteralDef
DEM_DTC_WWHOBD_CLASS_A :
EcucEnumerationLiteralDef
DEM_DTC_WWHOBD_CLASS_B1 :
EcucEnumerationLiteralDef
DEM_DTC_WWHOBD_CLASS_B2 :
EcucEnumerationLiteralDef
DEM_DTC_WWHOBD_CLASS_C :
EcucEnumerationLiteralDef
+parameter
+literal
+literal
+literal
+destination
+reference
+destination
+parameter
+parameter
+reference
+literal
+destination
+literal
+parameter
+subContainer
+subContainer
+subContainer
+subContainer
+literal
+literal
+literal
+literal
+reference
Figure 7.7: DTC conﬁguration
54 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 55 -->

| DemConfigSet : DemDTC : EcucParamConfContainerDef +subContainer EcucParamConfContainerDef upperMultiplicity = 65535 lowerMultiplicity = 0 +subContainer +reference DemObdDTC :EcucParamConfContainerDef DemObdDTCRef : +destination EcucReferenceDef upperMultiplicity = 65535 lowerMultiplicity = 0 upperMultiplicity = 1 lowerMultiplicity = 0 DemDtcValue :EcucIntegerParamDef +parameter min = 1 max = 65535 lowerMultiplicity = 0 upperMultiplicity = 1 DemConsiderPtoStatus :EcucBooleanParamDef +parameter DemEventOBDReadinessGroup : EcucEnumerationParamDef +parameter lowerMultiplicity = 0 upperMultiplicity = 1 DemJ1939DTCValue :EcucIntegerParamDef +parameter max = 16777214 min = 1 upperMultiplicity = 1 lowerMultiplicity = 0 |               |              |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------- | ------------ |
| +subContainer                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |               |              |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | +subContainer |              |
| DemObdDTC :EcucParamConfContainerDef                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |               |              |
| upperMultiplicity = 65535 lowerMultiplicity = 0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |               | +destination |

| +subContainer | DemDTC : EcucParamConfContainerDef              |
| ------------- | ----------------------------------------------- |
|               | upperMultiplicity = 65535 lowerMultiplicity = 0 |

|            | DemDtcValue :EcucIntegerParamDef                                |
| ---------- | --------------------------------------------------------------- |
| +parameter | min = 1 max = 65535 lowerMultiplicity = 0 upperMultiplicity = 1 |

|            | DemEventOBDReadinessGroup : EcucEnumerationParamDef |
| ---------- | --------------------------------------------------- |
| +parameter |                                                     |
|            | lowerMultiplicity = 0 upperMultiplicity = 1         |

|            | DemJ1939DTCValue :EcucIntegerParamDef                              |
| ---------- | ------------------------------------------------------------------ |
| +parameter | max = 16777214 min = 1 upperMultiplicity = 1 lowerMultiplicity = 0 |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemConfigSet :
EcucParamConfContainerDef
DemObdDTC :EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemDtcValue :EcucIntegerParamDef
min = 1
max = 65535
lowerMultiplicity = 0
upperMultiplicity = 1
DemConsiderPtoStatus :EcucBooleanParamDef
DemEventOBDReadinessGroup :
EcucEnumerationParamDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemObdDTCRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDTC :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemJ1939DTCValue :EcucIntegerParamDef
max = 16777214
min = 1
upperMultiplicity = 1
lowerMultiplicity = 0
+reference
+parameter
+parameter
+parameter
+destination
+parameter
+subContainer
+subContainer
Figure 7.8: OBD-DTC conﬁguration
7.4.1
DTC kind
There are two different kinds of DTCs:
• non OBD-relevant DTCs (UDS DTCs)
• OBD-relevant DTCs
This kind is derived implicitly from the DemDTCAttributes conﬁguration. If the parame-
ter DemObdDTC exists, the DTC and all releated events are OBD-relevant.
Note: The DTC kind (refer to chapter 8.2.1.10) is relevant for the selection of sev-
eral DTCs used by the diagnostic service ReadDTCInformation and some OBD ser-
vices (0x19/$03/$07/$0A, refer to Dem_DcmSetDTCFilter), as well as for the diag-
nostic service ControlDTCSetting (0x85, refer to Dem_DcmDisableDTCSetting and
Dem_DcmEnableDTCSetting).
55 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 56 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.4.2
DTC format
[SWS_Dem_00013] ⌈The Dem module shall support DTC formats for DemDTC ac-
cording to:
• ISO-14229-1[1]
• SAE J2012 OBD DTC (aka 2-byte DTC) [14]
• SAE J1939-73[15]
• ISO 11992-4[16]
• SAE J2012 WWH-OBD DTC (aka 3-byte DTC) [14]
⌋(SRS_Diag_04000)
The conﬁguration parameter DemTypeOfDTCSupported (refer to DemGeneral) is used
to select one of the supported DTC formats deﬁned in [SWS_Dem_00013] of the ECU
(refer to Dem_DcmGetTranslationType). This is required to determine the DTC format
value to be reported for ISO-14229-1[1] service Read DTC Information (0x19).
[SWS_Dem_00645] ⌈The Dem module shall support different DTC numbers for
UDS, OBD, and J1939 DTCs based on separate conﬁguration parameters (refer
to parameters DemDTC and DemObdDTC in DemConﬁgSet). ⌋(SRS_Diag_04010,
SRS_Diag_04000, SRS_Diag_04001, SRS_Diag_04112)
A DTC can have any combination of the three formats (UDS, OBD, and J1939), i.e.
one, two, or three formats at the same time. The Dem will therefore handle three DTC
value lists internally. The reported format depends on the Dem_DTCFormatType (refer
to chapter 8.2.1.11) or is deﬁned by the context of the related API.
[SWS_Dem_00277] ⌈The Dem shall report DTC values as a uint32 with byte 0 =
LowByte, byte 1 = MiddleByte, byte 2 = HighByte and byte 3 is unused. For OBD DTC
format there are only two bytes (HighByte, LowByte) used. The Dem services shall
report these DTCs as a uint32 with byte 1 = LowByte, byte 2 = HighByte, byte 3 is
unused and byte 0 = 0x00. ⌋(SRS_Diag_04010)
unused
DTC MiddleByte
DTC LowByte
DTC HighByte
unused
DTC LowByte
0x00
DTC HighByte
Byte 3        
Byte 0        
Byte 1        
Byte 2        
OBD
non OBD
Figure 7.9: DTC Byte Order
[SWS_Dem_00921] ⌈The SPN of the J1939DTC shall be represented as Intel for
all 19 bits in conjunction with the SPN Conversion Method Version 4 (CM = 0).
⌋(SRS_Diag_04113) Refer chapter 5.7.1.11 SPN Conversion Method in [15] for de-
tails.
56 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 57 -->

|                                             |            |               |     | DemGroupOfDTC : EcucParamConfContainerDef     | +parameter | DemGroupDTCs : EcucIntegerParamDef                |
| ------------------------------------------- | ---------- | ------------- | --- | --------------------------------------------- | ---------- | ------------------------------------------------- |
|                                             |            |               |     | upperMultiplicity = 255 lowerMultiplicity = 0 |            | max = 16776959 min = 256 symbolicNameValue = true |
| +container                                  |            |               |     |                                               |            |                                                   |
|                                             | +container |               |     |                                               |            |                                                   |
| DemGeneral :EcucParamConfContainerDef       |            |               |     |                                               |            |                                                   |
|                                             |            | +subContainer |     |                                               |            |                                                   |
| upperMultiplicity = 1 lowerMultiplicity = 1 |            |               |     |                                               |            |                                                   |
|                                             |            |               |     |                                               |            |                                                   |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_01180] ⌈The Dem shall report DTC values as a uint32 with byte 0 = Low-
Byte, byte 1 = MiddleByte, byte 2 = HighByte and byte 3 is unused. For WWH-OBD
DTC format there are only three bytes (HighByte, MiddleByte and LowByte) used. The
Dem services shall report these DTCs as a uint32 with byte 1 = LowByte, byte 2 =
HighByte, byte 0 is used as FTB (as of SAE J2012-DA) [14]. ⌋(SRS_Diag_04113)
[SWS_Dem_00269] ⌈The function Dem_GetDTCOfEvent shall get the DTC which is
mapped to EventId by the Dem conﬁguration. ⌋()
7.4.3
DTC groups
In addition to single DTC values, groups of DTCs can be conﬁgured (refer to Dem-
GroupOfDTC), as deﬁned by ISO 14229-1 [1] - Annex D.1. Each DTC group has its
own DTC group value assigned (which must be unique to any other DTC and DTC
group value). When requesting operations on DTC groups (like ClearDTC and Dis-
able/Enable DTC), the DTCGroup is selected by the DTC value.
[SWS_Dem_01059] ⌈The DemGroupOfDTC shall represent the values of the DTC
Group boundaries. ⌋(SRS_Diag_04065) Note: A group with the global boundaries
0x000100 and 0xfffe00 does not need to be conﬁgured, as the group ALL is automati-
cally deﬁned.
[SWS_Dem_01061] ⌈All the DTCs in the range between the dtc-code of the requested
group and the next higher dtcgroup-code shall be treated as belonging to the group.
⌋(SRS_Diag_04065)
Note:
DTC groups are relevant for the diagnostic service ClearDiagnosticIn-
formation
(0x14,
refer
to
Dem_DcmClearDTC),
as
well
as
for
the
diagnos-
tic service ControlDTCSetting (0x85, refer to Dem_DcmDisableDTCSetting and
Dem_DcmEnableDTCSetting).
The following DTC groups are provided:
• ‘all DTCs’ DTC group (mandatory, ﬁxed value = 0xFFFFFF)
• Emission related DTCs for WWH-OBD (0xFFFF33)
Note, that the DTC group ‘all DTCs’ will not be conﬁgured in DemGroupOfDTC, be-
cause it has always to be provided by the Dem module.
Dem :EcucModuleDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemGroupOfDTC :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemGroupDTCs :
EcucIntegerParamDef
max = 16776959
min = 256
symbolicNameValue = true
DemGeneral :EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 1
+parameter
+subContainer
+container
Figure 7.10: DTC group conﬁguration
57 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 58 -->

| powertrain DTC group –> 0x3FFF00 | DTC1 –> 0x3FFF04 DTC2 –> 0x3FFF06 . . . DTCn –> 0x3FFF0E |
| -------------------------------- | -------------------------------------------------------- |
| body DTC group –> 0x7FFF0F       | ... DTCs in the body DTC group ...                       |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Taking into consideration that 0xFFFFFF is an unconﬁgurable value meaning “all DTCs
group”, each of the DTCs conﬁgured for a group “X” let’s say, shall have their ids in the
open interval (ID_of_group_X, ID_of_next_conﬁgured_group) e.g.:
powertrain DTC group –> 0x3FFF00
DTC1 –> 0x3FFF04
DTC2 –> 0x3FFF06
.
.
.
DTCn –> 0x3FFF0E
body DTC group –> 0x7FFF0F
...
DTCs in the body DTC group
...
As a conﬁguration constraint of the above mentioned approach on DTC groups, if there
is one or more DTC groups conﬁgured, there is no way to conﬁgure group independent
DTCs.
7.4.4
DTC severity
[SWS_Dem_00033] ⌈The Dem module shall provide a severity value per DTC
(regarding
the
importance
of
the
speciﬁc
events)
according
to
ISO
14229-
1, Annex D.3 “DTCSeverityMask and DTCSeverity bit deﬁnitions” [1] (refer to
Dem_DcmGetSeverityOfDTC and Dem_DcmGetNextFilteredDTCAndSeverity), only if
conﬁgured for at least one DTC. ⌋(SRS_Diag_04071)
The severity is only available for ISO-14229-1[1] DTCs. It is conﬁgurable per DTC
optionally (refer to DemDTCSeverity in DemDTCAttributes).
Note: ISO-14229-1[1], Annex D deﬁnes the following severity levels: no severity avail-
able, Maintenance, Check at next Halt, Check immediately.
The function Dem_DcmSetDTCFilter (refer to [SWS_Dem_00057]) allows ﬁltering for
DTCs with severity information.
7.4.5
Functional unit
[SWS_Dem_00593] ⌈The Dem module shall provide a functional unit value per DTC
(refer to Dem_DcmGetFunctionalUnitOfDTC), only if conﬁgured for at least one DTC.
⌋(SRS_Diag_04057)
The functional unit value is conﬁgurable per DTC (refer to DemDTCFunctionalUnit in
DemDTCAttributes).
Note: The functional unit values are required by the Dcm.
58 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 59 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.4.6
DTC signiﬁcance
There are two different signiﬁcance levels of DTCs:
• fault: classiﬁes a failure, which relates to the component/ECU itself (and requires
for example a repair action)
• occurrence: classiﬁes an issue, which indicates additional information concerning
insufﬁcient system behavior (and relates for example to a condition out of the
ECU’s control)
This signiﬁcance level is conﬁgurable per event (refer to DemDTCSigniﬁcance
in
DemDTCAttributes)
and
can
be
mapped
as
a
data
element
(refer
to
DEM_SIGNIFICANCE).
7.4.7
Suppress DTC output
This chapter describes the dynamic suppression of events/ DTCs during runtime via
API call. A suppressed DTC behaves in a way that it is not visible for the tester but can
be processed continuously by the diagnostic monitor.
An exemplary use-case could be that the decision to hide a DTC in a certain market is
done by the SW-C at runtime.
The conﬁguration parameter DemSuppressionSupport (refer to DemGeneral) controls
the availability of the DTC suppression functionality
[SWS_Dem_00586] ⌈The function Dem_SetDTCSuppression is available if the con-
ﬁguration parameter DemSuppressionSupport is set to DEM_DTC_SUPPRESSION.
⌋(SRS_Diag_04126)
[SWS_Dem_00915] ⌈The Dem shall suppress a DTC if all related events of this DTC
are not available (refer to chapter 7.4.8) ⌋()
If there is a one to one relationship between DTC and event, the DTC is suppressed if the
related event is not available. If the DTC is a combined DTC, the DTC is suppressed if
all combined events are not available.
Concerning output and query functions, suppressed DTCs are treated as if they are
not conﬁgured in the system.
[SWS_Dem_01100] ⌈A suppressed DTC shall not be visible for the following DCM
query-functions, in that case the following APIs shall return the given return code:
• Dem_DcmGetStatusOfDTC
return DEM_STATUS_WRONG_DTC
• Dem_DcmGetSeverityOfDTC
return DEM_GET_SEVERITYOFDTC_WRONG_DTC
59 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 60 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
• Dem_DcmGetFunctionalUnitOfDTC
return DEM_GET_FUNCTIONALUNITOFDTC_WRONG_DTC
• Dem_DcmGetFreezeFrameDataByDTC
return DEM_GET_FFDATABYDTC_WRONG_DTC
• Dem_DcmGetSizeOfFreezeFrameByDTC
return DEM_GETSIZEBYDTC_WRONG_DTC
• Dem_DcmGetExtendedDataRecordByDTC
return DEM_RECORD_WRONG_DTC
• Dem_DcmGetSizeOfExtendedDataRecordByDTC
return DEM_GETSIZEBYDTC_WRONG_DTC
• Dem_DcmClearDTC
return DEM_CLEAR_WRONG_DTC
⌋()
[SWS_Dem_01101] ⌈A suppressed DTC shall not be visible for the following Dcm
query-functions; therefore the following functions shall treat the DTC as if ﬁlter is not
matching:
• Dem_DcmSetDTCFilter
• Dem_DcmGetNextFilteredDTC
• Dem_DcmGetNextFilteredDTCAndFDC
• Dem_DcmGetNextFilteredDTCAndSeverity
• Dem_DcmGetNextFilteredRecord
• Dem_DcmGetDTCByOccurrenceTime
• Dem_DcmGetDTCOfOBDFreezeFrame
• Dem_DcmReadDataOfOBDFreezeFrame
• Dem_DcmGetInfoTypeValue08
• Dem_DcmGetInfoTypeValue0B
• Dem_DcmReadDataOfPID01
• Dem_DcmGetFreezeFrameDataByDTC
• Dem_DcmGetSizeOfFreezeFrameByDTC
• Dem_DcmGetExtendedDataRecordByDTC
• Dem_DcmGetSizeOfExtendedDataRecordByDTC
• Dem_J1939DcmClearDTC
• Dem_J1939DcmFirstDTCwithLampStatus
60 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 61 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
• Dem_J1939DcmGetNextDTCwithLampStatus
• Dem_J1939DcmGetNextFreezeFrame
• Dem_J1939DcmSetDTCFilter
• Dem_J1939DcmGetNumberOfFilteredDTC
• Dem_J1939DcmGetNextFilteredDTC
• Dem_J1939DcmSetRatioFilter
• Dem_J1939DcmGetNextFilteredRatio
• Dem_J1939DcmReadDiagnosticReadiness1
• Dem_J1939DcmReadDiagnosticReadiness2
• Dem_J1939DcmReadDiagnosticReadiness3
• Dem_DcmGetDTRData
⌋()
Note: This means, the (external) reporting (e.g. DTC number, DTC status, DTC ex-
tended data records, DTC statistical data, IUMPR, ...) of the DTC is suppressed.
[SWS_Dem_01102] ⌈DTC suppression shall not stop event processing of the corre-
sponding DTC. ⌋()
Note: This means that e.g. event qualification, update of environmental data
and functional degradation is still processed within the Dem.
Note: If DTC/freeze frame should not be stored in the fault memory storage condi-
tions should be used in addition.
7.4.8
Availability of events (visibility and computation)
This chapter describes a method to mark events as not available without removing
them from the actual conﬁguration. An event which is not available is treated as if it
was not included in the Dem conﬁguration.
An exemplary use-case could be that a control unit and its software support differ-
ent kind of hardware to be controlled. Hardware variants vary in certain parts being
available or not available. Still the same control unit and software shall be applied.
1. One calibration set is generated per hardware variant. The application engineers
set up a post-build conﬁguration to make sure the software behaves correctly for
the hardware. For certain parts not included in a hardware variant, this means
that related Events need to be shut down, suppressed. These events shall be-
have completely neutral, never set their LastFailed, not cause limp-home modes,
not be visible to garage services.
61 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 62 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
=> ECUC parameter DemEventAvailable
2. One calibration covers multiple hardware variants. During production, or even at
run-time when hardware is changed (by the garage) some coding bits are written
to the control unit, or some network message is received, to change the behavior
of the software in accordance with the changes in hardware. As in 1a, certain
Events need to be suppressed.
=> Interface Dem_SetEventAvailable
[SWS_Dem_00687] ⌈The Dem shall provide the functionality to treat events
as if they were not conﬁgured as DemEventParameter.
The conﬁguration pa-
rameter DemAvailabilitySupport is used to enable the functionality (including API
Dem_SetEventAvailable). ⌋(SRS_Diag_04126)
[SWS_Dem_01103] ⌈Unavailable events shall not be considered for computation of
service $01 PID $41. ⌋(SRS_Diag_04126)
[SWS_Dem_01104] ⌈IUMPR ratios referring to an unavailable event shall neither be
computed nor reported. ⌋(SRS_Diag_04126)
[SWS_Dem_01105] ⌈DTRs referring to the event shall neither be computed nor re-
ported (Dem_SetDTR). ⌋(SRS_Diag_04126)
[SWS_Dem_01106] ⌈The Dem shall not provide the function Dem_SetEventAvailable
in VARIANT-POST-BUILD. Rational: In VARIANT-POST-BUILD the initial values are not
valid before Dem_Init (postbuild initialization time). ⌋(SRS_Diag_04126)
[SWS_Dem_01107] ⌈The value of the conﬁguration parameter DemEventAvailable
shall be used as initial value for availability of an event and may be changed dynami-
cally via API Dem_SetEventAvailable. ⌋(SRS_Diag_04126)
Note: Dem_SetEventAvailable is available before Dem_Init to “pre-conﬁgure” the Dem
in advance of the application start.
Note: If an events availability is changed by Dem_SetEventAvailable and the ECU
is powered down and up again.
The desired status has to be set again by using
Dem_SetEventAvailable.
[SWS_Dem_01108] ⌈If an event is set to unavailable, the corresponding event shall
be treated as if it is not conﬁgured in the system (e.g.
Dem_SetEventStatus and
Dem_GetEventStatus shall return E_NOT_OK). The following APIs are affected:
• Dem_ReportErrorStatus
• Dem_SetEventStatus
• Dem_GetEventStatus
• Dem_ResetEventDebounceStatus
• Dem_ResetEventStatus
• Dem_PrestoreFreezeFrame
62 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 63 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
• Dem_ClearPrestoredFreezeFrame
• Dem_GetEventFailed
• Dem_GetEventTested
• Dem_GetDebouncingOfEvent
• Dem_GetDTCOfEvent
• Dem_GetFaultDetectionCounter
• Dem_GetEventFreezeFrameDataEx
• Dem_GetEventExtendedDataRecordEx
• Dem_ClearDTC
• Dem_DcmGetDTRData
• Dem_RepIUMPRFaultDetect
• Dem_RepIUMPRDenLock
• Dem_RepIUMPRDenRelease
• Dem_SetWIRStatus
• Dem_DltGetMostRecentFreezeFrameRecordData
• Dem_DltGetAllExtendedDataRecords
⌋(SRS_Diag_04126)
Note: The availability of an event may also impact the suppression of a DTC (see
[SWS_Dem_00915]).
[SWS_Dem_01109] ⌈The API Dem_SetEventAvailable shall reject the request and
return E_NOT_OK, if an event memory entry exists already or testfailed is set to 1.
⌋(SRS_Diag_04126)
[SWS_Dem_01110] ⌈In case an event changes its state to unavailable (availabil-
ity==false) (via call of Dem_SetEventAvailable) the event status shall be set to 0x00.
⌋(SRS_Diag_04126)
Note: Due to event status change the EventStatusChanged callbacks are called to
properly provide the status to the users (e.g. Fim_DemTriggerOnEventStatus to trigger
recalculation of inhibitions).
[SWS_Dem_01111] ⌈In case an event changes its state to available (availabil-
ity==true) (via call of Dem_SetEventAvailable) the event status shall be set to 0x50.
⌋(SRS_Diag_04126)
Note: Due to event status change the EventStatusChanged callbacks are called to
properly provide the status to the users (e.g. Fim_DemTriggerOnEventStatus to trigger
recalculation of inhibitions).
63 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 64 -->

|     | Gradient |
| --- | -------- |
|     |          |
|     | Range    |
|     |          |
|     | Plaus    |

|     | Gradient |
| --- | -------- |
|     | Range    |
|     | Plaus    |

|     | Gradient |
| --- | -------- |
|     | Range    |
|     | Plaus    |

|     | Gradient |
| --- | -------- |
|     | Range    |
|     | Plaus    |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_01112] ⌈If development error detection is enabled and any instance
calls any Dem API, excluding Dem_ReportErrorStatus,
Dem_ResetEventStatus,
Dem_SetEventAvailable and Dem_GetVersionInfo, before the Dem was fully initialized,
the Dem module shall set the error code DEM_E_UNINIT. ⌋(SRS_BSW_00406)
7.5
Monitored Component Deﬁnition
A monitored component is a part of the system, which is relevant for being checked
for proper operation. Malfunctions of the component need to be reported and docu-
mented. For this, usually one or multiple monitorings are deﬁned and assigned to the
component.
Furthermore the status of such components is relevant and used for inﬂuencing the
system behavior (status of components may be used in Fim) and error documentation
(ﬁltering of consecutive failure entries).
The Dem allows to explicitly deﬁne the monitored components as DemComponent,
deﬁning the relation between DemEvents and Components and ﬁnally allows to de-
ﬁne the relation in-between the components.
RAM 
RAM 
ROM 
ROM 
Gradient 
Gradient 
Range 
Range 
Plaus 
Plaus 
Gradient 
Gradient 
Range 
Range 
Plaus 
Plaus 
HWC1 
Gradient 
Gradient 
Range 
Range 
Plaus 
Plaus 
HWC2 
Gradient 
Gradient 
Range 
Range 
Plaus 
Plaus 
HWC3 
ECU 
BusOff 
BusOff 
MSGFailure 
MSGFailure 
CAN 
Gradient 
Gradient 
Range 
Range 
Plaus 
Plaus 
Signal2 
S3_Gradient 
S3_Gradient 
S3_Range 
S3_Range 
S3_Plaus 
S3_Plaus 
Signal3 
Signal1 
Figure 7.11: Event dependencies
64 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 65 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.5.1
Deﬁnition of components and dependencies
[SWS_Dem_01118] ⌈The Dem shall represent monitored components as DemCom-
ponent with a unique identiﬁer, which is used in interfaces to identify the component.
⌋(SRS_Diag_04142)
[SWS_Dem_01119] ⌈Each DemComponent shall have a boolean status FAILED,
which represents the information whether the component has errors or not.
⌋(SRS_Diag_04142)
[SWS_Dem_01120] ⌈The Dem shall allow deﬁning relations between DemCompo-
nents. The relations are directed, which means one component is depending on an-
other component (DemImmediateChildComponentRef). Any component which has a
directed relation (also over multiple components) is considered as parent component.
⌋(SRS_Diag_04142)
Example: a -> b -> c -> d
a and b are parents of c
c and d are depending on b
[constr_6106] ⌈Only directed acyclic graph structures are supported for the
dependencies of DemComponents. ⌋()
[SWS_Dem_01121] ⌈The Dem shall allow to assign events to DemComponents.
⌋(SRS_Diag_04142)
[constr_6107] ⌈Events may be assigned to exactly one DemComponent for which the
monitoring is testing the error conditions. Multiple events may be assigned to the same
component. ⌋()
[SWS_Dem_01122] ⌈The Dem shall allow sorting the events assigned to a Dem-
Component by priority. The priority is deﬁned per event as DemComponentPriority.
⌋(SRS_Diag_04142)
[SWS_Dem_01123] ⌈On reporting an error (eventstatus FAILED) for an event, the
assigned DemComponent shall be set as FAILED. ⌋(SRS_Diag_04142)
[SWS_Dem_01124] ⌈On setting a DemComponent to FAILED, all dependent compo-
nents shall be set as FAILED. ⌋(SRS_Diag_04142)
[SWS_Dem_01125] ⌈A DemComponent shall be set to NOT FAILED, when all
assigned events are NOT FAILED and all parent components are NOT FAILED.
⌋(SRS_Diag_04142)
65 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 66 -->

| Event Memory primary mirror ... Event Memory Layout event counter Ex 1st a entry 2ndm entry ... nth entrp y le 1st entry EventId 2nd entry nth entry Freeze Frame 1 Freeze Frame 2* Extended Data milage milage condition byte abs. time abs. time frequency counter 1 Refer to 1st Refer to 1st FF Data 1 FF Data 1 : entry entry : FF Data 2 FF Data 2 but: ... but: : : ev. rel. data o ev. rel. data p : : FF Data m FF Data m |                                                     |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| Exam 1st entry EventId Freeze Frame 1 Freeze Frame 2* Extended Data milage milage condition byte abs. time abs. time frequency counter 1 FF Data 1 FF Data 1 : : FF Data 2 FF Data 2 : : : : FF Data m FF Data m                                                                                                                                                                                                                   | e nth entry Refer to 1st entry but: ev. rel. data p |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.6
Event memory description
The ‘event memory’ is deﬁned as a set of event records located in a dedicated mem-
ory block. The event record includes at least the extended event status and the event
related data.
[SWS_Dem_00010] ⌈The Dem module shall support the primary event memory.
⌋(SRS_Diag_04066)
[SWS_Dem_00548] ⌈If conﬁgured (refer to
[SWS_Dem_00162]) the Dem mod-
ule shall support the additional event memories (user deﬁned, mirror, permanent).
⌋(SRS_Diag_04066)
The size of the different event memories is conﬁgurable in the Dem conﬁguration.
[SWS_Dem_00162] ⌈The [Dem] shall provide conﬁguration parameters to adapt the
fault memory size to the ECU memory space available (refer to conﬁguration parame-
ters DemMaxNumberEventEntry<...> in DemGeneral). ⌋(SRS_Diag_04066)
[SWS_Dem_00329] ⌈For storing to non-volatile memory the Dem shall use the
NVRAM Manager (refer to chapter 7.10.5). ⌋(SRS_Diag_04077)
The following ﬁgure shows an example of a logical Dem event memory layout.
primary
1st entry
2nd entry
nth entry
...
Event Memory Layout
2nd entry
Freeze Frame 1
FF Data m
Extended Data
1st entry
Freeze Frame 2*
milage
FF Data 1
FF Data 2
1 frequency (occurrence) counter only increments
frequency counter 1
Event Memory
...
Refer to 1st 
entry
but:
ev. rel. data o
Refer to 1st 
entry
but:
ev. rel. data p
nth entry
* only at the second appearance, up to the maximal number of freeze frames
condition byte
:
:
EventId
abs. time
mirror
event counter
...
:
:
FF Data m
milage
FF Data 1
FF Data 2
abs. time
:
:
Example
Figure 7.12: Example of a logical Dem event memory layout
If there are limitations of the memory size, it is necessary to provide overﬂow indication
of the event memory and a displacement strategy (refer to chapter 7.6.2).
66 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 67 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.6.1
Event status management
The ‘Event Status Management’ is the Dem’s ability to record and retain events, event
status and associated data.
[SWS_Dem_00330] ⌈The Dem module shall provide the capability to report the
status of an event allowing a diagnostic monitor to inform the Dem about the re-
sult of the internal diagnostic test (refer to chapter 8.3.3.3 and [SWS_Dem_00107]).
⌋(SRS_Diag_04067)
The monitors,
which are located in the application,
should call the function
(Dem_SetEventStatus) to report an event status as soon as a new test result is avail-
able. This will be done independently of the current state of the Dem module (refer to
Figure 11).
Figure 7.13: Example for using Dem_SetEventStatus
[SWS_Dem_00331] ⌈The Dem module shall provide the capability to reset the
failed status of an event without reporting a passed result (refer to chapter 8.3.3.5).
⌋(SRS_Diag_04030)
Note: Dem_ResetEventStatus does not mean an event status report (like done by
Dem_SetEventStatus)). After the call, the event status is not qualiﬁed or tested.
Monitors will use the function Dem_ResetEventStatus in order to deactivate limp home
and switch back to normal operation. At this point in time, the monitor has typically not
been OK-tested and therefore Dem_SetEventStatus) with tested and passed cannot
be used.
[SWS_Dem_00187] ⌈The function Dem_ResetEventStatus shall set the UDS DTC
status bit 0 (TestFailed) to 0 and reset the Dem-internal debounce algorithm to initial
values if conﬁgured. ⌋(SRS_Diag_04067)
Note: The function Dem_ResetEventStatus does not change the UDS DTC status
bit 6 (TestNotCompletedThisOperationCycle) and does not clear the pre-stored freeze
frame.
67 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 68 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00638] ⌈The function Dem_ResetEventStatus shall return E_NOT_OK,
if the event was already tested this operation cycle (UDS DTC status bit 6 - TestNot-
CompletedThisOperationCycle is set to 0). ⌋(SRS_Diag_04067)
[SWS_Dem_00051] ⌈The Dem module shall provide the capability to retrieve
the current UDS DTC status byte of a speciﬁc event (refer to chapter 8.3.3.13).
⌋(SRS_Diag_04067)
Note:
The function Dem_GetEventStatus is provided to be used by SW-Cs or
other BSW modules (e.g.
FiM) on event-level.
The Dcm uses the function
Dem_DcmGetStatusOfDTC on DTC-level instead.
[SWS_Dem_00333] ⌈The Dem module shall be able to provide the current event failed
status (refer to chapter 8.3.3.14) and the current event tested status (refer to chap-
ter 8.3.3.15). ⌋(SRS_Diag_04067, SRS_Diag_04096)
[SWS_Dem_00052] ⌈The function Dem_GetEventFailed shall report the UDS DTC
status bit 0 (TestFailed) of the requested diagnostic event. ⌋(SRS_Diag_04067)
[SWS_Dem_00053] ⌈The function Dem_GetEventTested shall read the negated UDS
DTC status bit 6 (TestNotCompletedThisOperationCycle) of the requested diagnostic
event. ⌋(SRS_Diag_04067, SRS_Diag_04096)
[SWS_Dem_00844] ⌈The Dem shall provide a function Dem_GetDebouncingOfEvent
() that reports the debounce status of an event. The outparameter ‘DebouncingState’
returns the debouncing incl. intermediate states. One particular OBD speciﬁc bit shall
support the DTR update trigger if test is complete and debouncing is at its limit while
the enable and storage conditions are met. ⌋()
7.6.1.1
Status bit support
[SWS_Dem_00006] ⌈The Dem module shall by default implement the current set of all
UDS DTC status bits according to the deﬁnition in ISO-14229-1[1] for each diagnostic
event. ⌋(SRS_Diag_04096)
Note: For this speciﬁcation, the UDS DTC status byte of ISO-14229-1[1] for events
is represented by the Dem data type Dem_UdsStatusByteType (deﬁned in chap-
ter 8.2.1.7). If particular DTC status bits do not need to be supported (refer also to
[SWS_Dem_00060]), such optimizations or limitations may be implemented vendor-
speciﬁc.
7.6.1.2
Status bit update
It is a system design decision if synchronous or asynchronous event processing is used
[SWS_Dem_00036] ⌈In case an event is qualifying, either by reporting (passed
/ failed) or by reaching the debounce counter thresholds, the Dem shall per-
68 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 69 -->

| SW-C or BSW |     |                                        |        |                                 |     |     |                                                        |
| ----------- | --- | -------------------------------------- | ------ | ------------------------------- | --- | --- | ------------------------------------------------------ |
|             |     |                                        |        |                                 |     |     |                                                        |
|             |     | SW-C or BSW Task Update event status() |        |                                 |     |     | Dem main function Start internal event processing()    |
|             |     |                                        |        |                                 |     |     |                                                        |
|             |     |                                        |        |                                 |     |     |                                                        |
|             |     |                                        |        |                                 |     |     |                                                        |
|             |     |                                        |        |                                 |     |     |                                                        |
|             |     |                                        |        |                                 |     |     |                                                        |
|             |     | Update                                 |        | SW-C or BSW Task event status() |     |     | Start internal event processing() synchronous behavior |
|             |     |                                        | Update | event status(                   |     |     |                                                        |
|             |     |                                        |        |                                 |     |     |                                                        |
|             |     |                                        |        |                                 |     |     |                                                        |
|             |     |                                        |        |                                 |     |     |                                                        |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
form the event status transition synchronously in the reporting function (e.g.
Dem_SetEventStatus)) at least for the following status bits:
• Bit 0 TestFailed
• Bit 1 TestFailedThisOperationCycle
• Bit 6 TestNotCompletedThisOperationCycle
⌋(SRS_Diag_04096)
[SWS_Dem_00379] ⌈Depending on the design decision (synchronous or asyn-
chronous event processing) the status update of the following bits:
• Bit 2 PendingDTC
• Bit 3 ConﬁrmedDTC
• Bit 7 WarningIndicatorRequested
may occur at a later point in time. ⌋(SRS_Diag_04096)
Rationale: the immediate status updates may be relevant for immediate fault reactions
like update of the function inhibition (FIM).
Note: If the status update of the bits described in [SWS_Dem_00379] is implemented
asynchronously, a queuing mechanism is needed which ensures that all the changes
applied to bit 0, 1, 4, 5 and 6 will be considered when calculating bit 2, 3 and 7. Simi-
larly, all processing and data storage associated with bit 2, 3 and 7 needs to be queued
(refer to Figure 12 describing different approaches of synchronous and asynchronous
event processing design).
SW-C or BSW Task
Dem main function
SW-C or BSW Task
SW-C or BSW
Dem queuing
(asynchronous)
Dem processing
synchronous behavior
asynchronous behavior
Update event status()
Ask for queued events()
Start internal event processing()
Update event status()
Start internal event processing()
Figure 7.14: Synchronous and asynchronous event processing
69 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 70 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: Refer to chapter 7.6.2 for the event memory management.
[SWS_Dem_01064] ⌈The mirror memory is not relevant for calculation of the extended
event status. ⌋(SRS_Diag_04131)
7.6.1.3
Status bit transitions
This section describes the behavior of the individual status bits of the UDS DTC status
byte (refer to ISO-14229-1[1], UDS Status Byte - bit transitions).
[SWS_Dem_00385] ⌈After a clear command has been applied to a speciﬁc DTC (refer
to chapter 7.6.2.2) the Dem module shall set the UDS status byte to 0x50 (Readiness
bits 4 and 6 set to 1, and all others are set to zero). ⌋(SRS_Diag_04096)
Note: The value of the UDS status byte after a clear command has been applied
represents the delivery status (initial state) of this byte as well.
[SWS_Dem_00386] ⌈The Dem module shall implement the status bit transitions for
UDS DTC status bit 0 (TestFailed) according to ﬁgure 7.15. ⌋(SRS_Diag_04096)
[SWS_Dem_00387] ⌈The Dem module shall support the conﬁguration parameter
DemStatusBitStorageTestFailed (refer to DemGeneral) to determine whether the in-
formation for UDS DTC status bit 0 (TestFailed) is stored volatile or non-volatile.
⌋(SRS_Diag_04096)
[SWS_Dem_00388] ⌈If the conﬁguration parameter DemStatusBitStorageTestFailed
is set to False, the Dem module shall not retain the information for UDS DTC status bit
0 (TestFailed) over power cycles (volatile) ⌋(SRS_Diag_04096)
[constr_6113] Conﬁguration of the test failed status bit storage ⌈For WWH-OBD
ECU the DemStatusBitStorageTestFailed shall be set to True. ⌋()
[SWS_Dem_00525] ⌈If the conﬁguration parameter DemStatusBitStorageTestFailed
is set to True, the Dem module shall retain the information for UDS DTC status bit 0
(TestFailed) over power cycles (non-volatile). ⌋(SRS_Diag_04096)
TestFailed =
FALSE
TestFailed =
TRUE
Initial
state
[A]Dem_[SetEvent|ReportError]Status(EventId, EventStatus = DEM_EVENT_STATUS_PASSED) OR
[SWS_Dem_00187]Dem_ResetEventStatus(EventId) OR
[SWS_Dem_00385]Dem_<…>ClearDTC(DTC, DTCFormat, DTCOrigin)
[B]Dem_[SetEvent|ReportError]Status(EventId, EventStatus = DEM_EVENT_STATUS_FAILED)
Dem_[SetEvent|ReportError]Status
(EventId, EventStatus =
DEM_EVENT_STATUS_PASSED)
Bit 0
Dem_[SetEvent|ReportError]Status
(EventId, EventStatus =
DEM_EVENT_STATUS_FAILED)
Figure 7.15: DTC status bit 0 TestFailed logic
[SWS_Dem_00389] ⌈The Dem module shall implement the status bit transition
for UDS DTC status bit 1 (TestFailedThisOperationCycle) according to ﬁgure
7.16.
⌋(SRS_Diag_04096)
70 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 71 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: The information for UDS DTC status bit 1 (TestFailedThisOperationCycle) is
non-volatile, if the PendingDTC bit is used (refer to [SWS_Dem_00006]) or if the Dem
module supports operation cycles over power cycles (refer to DemOperationCycleSta-
tusStorage).
TestFailed
ThisOperationCycle =
FALSE
TestFailed
ThisOperationCycle =
TRUE
[B]Dem_[SetEvent|ReportError]Status(EventId, EventStatus = DEM_EVENT_STATUS_FAILED)
[A]Dem_SetOperationCycleState(OperationCycleId, CycleState = DEM_CYCLE_STATE_START) OR
[SWS_Dem_00385]Dem_<…>ClearDTC(DTC, DTCFormat, DTCOrigin)
Dem_[SetEvent|ReportError]Status
(EventId, EventStatus =
DEM_EVENT_STATUS_[FAILED|PASSED])
Initial
state
Bit 1
Dem_[SetEvent|ReportError]Status
(EventId, EventStatus =
DEM_EVENT_STATUS_PASSED)
Figure 7.16: DTC status bit 1 TestFailedThisOperationCycle logic
[SWS_Dem_00390] ⌈The Dem module shall implement the status bit transition for
UDS DTC status bit 2 (PendingDTC) according to ﬁgure 7.17. ⌋(SRS_Diag_04096)
[SWS_Dem_01183] ⌈The information for UDS DTC status bit 2 (PendingDTC) needs
to be stored non-volatile ⌋(SRS_Diag_04141)
PendingDTC =
FALSE
PendingDTC =
TRUE
[B]Dem_[SetEvent|ReportError]Status(EventId, EventSatus = DEM_EVENT_STATUS_FAILED)
[A]( NOT TestFailedThisOperationCycle AND
NOT TestNotCompletedThisOperationCycle AND
Dem_SetOperationCycleState(OperationCycleId, CycleState = DEM_CYCLE_STATE_END|RESTART) ) OR
[SWS_Dem_00385]Dem_<…>ClearDTC(DTC, DTCFormat, DTCOrigin)  OR
[SWS_Dem_00409]FaultRecordOverwritten
Initial
state
Bit 2
Dem_[SetEvent|ReportError]Status
(EventId, EventStatus =
DEM_EVENT_STATUS_FAILED)
Dem_[SetEvent|ReportError]Status
(EventId, EventStatus =
DEM_EVENT_STATUS_PASSED)
Figure 7.17: DTC status bit 2 PendingDTC logic
[SWS_Dem_00391] ⌈The Dem module shall implement the status bit transition for
UDS DTC status bit 3 (ConﬁrmedDTC) according to ﬁgure 7.18. ⌋(SRS_Diag_04096)
Note: The information for UDS DTC status bit 3 (ConﬁrmedDTC) is non-volatile (but it
is also calculable based on the respective event memory entry).
ConfirmedDTC =
TRUE
ConfirmedDTC =
FALSE
Dem_(SetEvent|ReportError)Status[EventStatus = DEM_EVENT_STATUS_FAILED &&
failure counter >= DemEventFailureCycleCounterThreshold] /failure counter = 0
Dem_SetOperationCycleState[OperationCycleId == DemOperationCycleRef && CycleState ==  
DEM_CYCLE_STATE_START && AgingCriteriaFulfilled] OR
[SWS_Dem_00409]FaultRecordOverwritten OR
[SWS_Dem_00385]Dem_<…>ClearDTC[this DTC]
Initial
state
Bit 3
Dem_SetOperationCycleState[OperationCycleId 
== DemOperationCycleRef && 
testFailedThisOperationCycle == 1] /failure 
counter = 1
Dem_SetOperationCycleState[OperationCycleId 
== DemOperationCycleRef && 
testFailedThisOperationCycle == 0 && 
testNotCompleteThisOperationCycle == 0] /
failure counter = 0
Figure 7.18: DTC status bit 3 ConﬁrmedDTC logic
Note: The “AgingCriteriaFulﬁlled” condition is speciﬁed by [SWS_Dem_00498]. The
“FaultRecordOverwritten” condition is speciﬁed by [SWS_Dem_00409].
71 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 72 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00392] ⌈The Dem module shall implement the status bit transition for
UDS DTC status bit 4 (TestNotCompletedSinceLastClear) according to ﬁgure 7.19.
⌋(SRS_Diag_04096)
Note: The information for UDS DTC status bit 4 (TestNotCompletedSinceLastClear) is
non-volatile.
TestNotCompleted
SinceLastClear =
TRUE
TestNotCompleted
SinceLastClear =
FALSE
[A]Dem_[SetEvent|ReportError]Status(EventId, EventStatus = DEM_EVENT_STATUS_[FAILED|PASSED])
[SWS_Dem_00385]Dem_<…>ClearDTC(DTC, DTCFormat, DTCOrigin)
Initial
state
Bit 4
Dem_[SetEvent|ReportError]Status
(EventId, EventStatus =
DEM_EVENT_STATUS_[FAILED|PASSED])
Figure 7.19: DTC status bit 4 TestNotCompletedSinceLastClear logic
[SWS_Dem_00393] ⌈The Dem module shall implement the status bit transition
for UDS DTC status bit 5 (TestFailedSinceLastClear) according to ﬁgure
7.20 .
⌋(SRS_Diag_04096)
Note: The information for UDS DTC status bit 5 (TestFailedSinceLastClear) is non-
volatile.
TestFailed
SinceLastClear =
TRUE
TestFailed
SinceLastClear =
FALSE
[A]Dem_[SetEvent|ReportError]Status(EventId, EventStatus = DEM_EVENT_STATUS_FAILED)
[SWS_Dem_00498]AgingCriteriaFulfilled (optional) OR
[SWS_Dem_00409]FaultRecordOverwritten (optional) OR
[SWS_Dem_00385]Dem_<…>ClearDTC(DTC, DTCFormat, DTCOrigin)
Initial
state
Bit 5
Dem_[SetEvent|ReportError]Status
(EventId, EventStatus =
DEM_EVENT_STATUS_[FAILED|PASSED])
Dem_[SetEvent|ReportError]Status
(EventId, EventStatus =
DEM_EVENT_STATUS_PASSED)
Figure 7.20: DTC status bit 5 TestFailedSinceLastClear logic
Note:
The
relevance
of
“AgingCriteriaFulﬁlled”
condition
(speciﬁed
by
[SWS_Dem_00498])
and
“FaultRecordOverwritten”
condition
(speciﬁed
by
[SWS_Dem_00409])
depends
on
the
conﬁguration
parameter
DemStatus-
BitHandlingTestFailedSinceLastClear (refer to DemGeneral).
[SWS_Dem_00394] ⌈The Dem module shall implement the status bit transition for
UDS DTC status bit 6 (TestNotCompleteThisOperationCycle) according toﬁgure 7.21.
⌋(SRS_Diag_04096)
Note:
The information for UDS DTC status bit 6 (TestNotCompleteThisOpera-
tionCycle) needs to be stored non-volatile, if the PendingDTC bit is used (refer to
[SWS_Dem_00006]), or if the Dem module supports operation cycles over power cy-
cles (refer to DemOperationCycleStatusStorage).
72 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 73 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
TestNotCompleted
ThisOperationCycle =
FALSE
TestNotCompleted
ThisOperationCycle =
TRUE
[B]Dem_[SetEvent|ReportError]Status(EventId, EventStatus = DEM_EVENT_STATUS_[FAILED|PASSED])
[A]Dem_SetOperationCycleState(OperationCycleId, CycleState = DEM_CYCLE_STATE_START) OR
[SWS_Dem_00385]Dem_<…>ClearDTC(DTC, DTCFormat, DTCOrigin)
Initial
state
Bit 6
Dem_[SetEvent|ReportError]Status
(EventId, EventStatus =
DEM_EVENT_STATUS_[FAILED|PASSED])
Figure 7.21: DTC status bit 6 TestNotCompleteThisOperationCycle logic
[SWS_Dem_00395] ⌈The Dem module shall implement the status bit transition
for UDS DTC status bit 7 (WarningIndicatorRequested) according to ﬁgure
7.22.
⌋(SRS_Diag_04096)
Note: The information for UDS DTC status bit 7 (WarningIndicatorRequested) may be
volatile (because it is calculated based on the assigned warning indicator states).
WarningIndicator
Requested =
FALSE
WarningIndicator
Requested =
TRUE
[B]( Dem_[SetEvent|ReportError]Status(EventId, EventStatus = DEM_EVENT_STATUS_FAILED) AND
WarningIndicatorOnCriteriaFulfilled )
( [SWS_Dem_00385]Dem_<…>ClearDTC(DTC, DTCFormat, DTCOrigin) OR
[A/SWS_Dem_00533]WarningIndicatorOffCriteriaFulfilled )
AND (warning indicator not requested on due to Latched failsafe for particular DTC)
Initial
state
Bit 7
Figure 7.22: DTC status bit 7 WarningIndicatorRequested logic
Note: The “WarningIndicatorOffCriteriaFulﬁlled” and the “WarningIndicatorOnCriteri-
aFulﬁlled” condition are speciﬁed in chapter 7.6.11.
Note: ISO-14229-1[1] additionally speciﬁes “warning indicator not requested on due to
latched failsafe for particular DTC” as condition. This has to be ensured by the monitor.
7.6.1.4
Active/Passive status
If an event gets qualiﬁed as failed, it becomes active. If the event gets qualiﬁed as
passed, it becomes passive. This status can be derived from the UDS DTC status
byte.
As the TestFailed bit (UDS DTC status bit 0) is conﬁgurable in persistent storage ability
(refer to conﬁguration parameter DemStatusBitStorageTestFailed), also the meaning
of active/passive is inﬂuenced:
• If the TestFailed bit is stored non-volatile, “event active” equals to TestFailed = 1
and “event passive” equals to TestFailed = 0.
• If the TestFailed bit is only stored volatile, additionally the information, if the event
was already tested/reported this power cycle, is required. As long, as this infor-
mation is not present, the active/passive status is undeﬁned.
73 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 74 -->

| DemEventParameter : EcucParamConfContainerDef   | DemCallbackEventStatusChanged : DemCallbackEventStatusChangedFnc : +subContainer EcucParamConfContainerDef +parameter EcucFunctionNameDef |                                                        |
| ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
|                                                 |                                                                                                                                           | DemCallbackEventStatusChangedFnc : EcucFunctionNameDef |
| upperMultiplicity = 65535 lowerMultiplicity = 1 |                                                                                                                                           |                                                        |
|                                                 | lowerMultiplicity = 0 lowerMultiplicity = 0 upperMultiplicity = * A upperMultiplicity = 1                                                 | lowerMultiplicity = 0 upperMultiplicity = 1            |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note:
For
events,
which
are
assigned
to
the
operation
cycle
type
DEM_OPCYC_POWER,
the
inverted
TestNotCompletedThisOperationCycle
bit
represents the information about “already tested/reported this power cycle”.
Note: There are also ECUs, where all monitors run during startup phase. In this case,
it is also sufﬁcient, to map the active/passive status directly to the TestFailed bit.
7.6.1.5
Notiﬁcation of status bit changes
The Dem module can inform the monitor and/or other components about the status
change of the event or DTC.
Note: For asynchronous event processing (refer to
[SWS_Dem_00379]), the Dem
module will trigger the respective notiﬁcation functions twice per event/DTC qualiﬁca-
tion.
[SWS_Dem_00016] ⌈The Dem module shall trigger the event-speciﬁc callback-
function EventStatusChanged (refer to chapter 8.4.3.2) on each event status change.
⌋(SRS_Diag_04067)
Note: The Dem module does not evaluate the return value (e.g. if other than E_OK) of
this callback function.
Note: The conﬁguration container DemCallbackEventStatusChanged (in DemEvent-
Parameter) is used to specify one or more ports/c-callbacks per event.
Note: The respective callback-functions for FiM and Dlt are speciﬁed in chapter 7.9.
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
DemCallbackEventStatusChanged :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = *
A
DemCallbackEventStatusChangedFnc :
EcucFunctionNameDef
lowerMultiplicity = 0
upperMultiplicity = 1
+parameter
+subContainer
Figure 7.23: EventStatusChanged callback conﬁguration
[SWS_Dem_00284] ⌈The Dem module shall trigger the callback function conﬁgured
in DemCallbackDTCStatusChanged on every DemDTC status change. ⌋()
[SWS_Dem_00986] ⌈The Dem module shall trigger the callback function conﬁgured
in DemCallbackOBDDTCStatusChanged on every DemObdDTC status change. ⌋()
[SWS_Dem_00987] ⌈The Dem module shall trigger the callback function conﬁgured
in DemCallbackJ1939DTCStatusChanged on every DemJ1939DTC status change. ⌋()
Note: The Dem module does not evaluate the return value (e.g. if other than E_OK) of
this callback function.
Note: The result of EventStatusChanged may only be different to the result of DTCSta-
tusChanged in case of event combination (refer to chapter 7.6.5).
74 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 75 -->

| DemGeneral :EcucParamConfContainerDef       |     | DemCallbackDTCStatusChanged : DemCallbackDTCStatusChangedFnc : +subContainer EcucParamConfContainerDef +parameter EcucFunctionNameDef |                                                              |            |                                             |
| ------------------------------------------- | --- | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | ---------- | ------------------------------------------- |
|                                             |     |                                                                                                                                       | DemCallbackDTCStatusChanged : EcucParamConfContainerDef      |            | DemCallbackDTCStatusChangedFnc :            |
| upperMultiplicity = 1 lowerMultiplicity = 1 |     | +subContainer                                                                                                                         |                                                              | +parameter | EcucFunctionNameDef                         |
|                                             |     |                                                                                                                                       | lowerMultiplicity = 0 upperMultiplicity = *                  |            | lowerMultiplicity = 0 upperMultiplicity = 1 |
|                                             |     |                                                                                                                                       |                                                              |            |                                             |
| +subContainer                               |     |                                                                                                                                       |                                                              |            |                                             |
| DemGeneralJ1939 : EcucParamConfContainerDef |     |                                                                                                                                       | DemCallbackJ1939DTCStatusChanged : EcucParamConfContainerDef |            | DemCallbackDTCStatusChangedFnc :            |
|                                             |     | +subContainer                                                                                                                         |                                                              | +parameter | EcucFunctionNameDef                         |
| upperMultiplicity = 1 lowerMultiplicity = 0 |     |                                                                                                                                       | lowerMultiplicity = 0 upperMultiplicity = *                  |            | lowerMultiplicity = 0 upperMultiplicity = 1 |

|               | DemCallbackOBDDTCStatusChanged :            |
| ------------- | ------------------------------------------- |
| +subContainer | EcucParamConfContainerDef                   |
|               | lowerMultiplicity = 0 upperMultiplicity = * |

|            | DemCallbackDTCStatusChangedFnc :            |
| ---------- | ------------------------------------------- |
| +parameter | EcucFunctionNameDef                         |
|            | lowerMultiplicity = 0 upperMultiplicity = 1 |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: The conﬁguration containers DemCallbackDTCStatusChanged (in DemGen-
eral), DemCallbackOBDDTCStatusChanged (in DemGeneralOBD), and DemCall-
backJ1939DTCStatusChanged (in DemGeneralJ1939) are used to specify one or more
ports/c-callbacks for the Dem module globally.
DemGeneral :EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemCallbackDTCStatusChanged :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = *
DemCallbackDTCStatusChangedFnc :
EcucFunctionNameDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemCallbackOBDDTCStatusChanged :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = *
DemCallbackJ1939DTCStatusChanged :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = *
DemCallbackDTCStatusChangedFnc :
EcucFunctionNameDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemCallbackDTCStatusChangedFnc :
EcucFunctionNameDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemGeneralOBD :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemGeneralJ1939 :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
+subContainer
+subContainer
+parameter
+parameter
+subContainer
+subContainer
+subContainer
+parameter
Figure 7.24: DTCStatusChanged callback conﬁguration
7.6.2
Event memory management
The event memory management deﬁnes as the process of adding, updating and
removing event memory entries in and out of the Dem module. The Dem mod-
ule determines if the event memory entry is new or currently exists in the event
memory.
Note: The requirements in this section do not determine the software implementation
but describe the behavior of the ECU towards requests from the test tool.
[SWS_Dem_01063] ⌈The user deﬁned memory shall have the same behavior
as the primary memory(event retention, event prioritization, aging, displacement).
⌋(SRS_Diag_04131)
Note: The mirror memory may have a different behaviour which is project speciﬁc and
is not described in this document.
75 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 76 -->

| [ Dem_SetEventStatus( PREFAILED | PRE | PASSED | FAILED | PASSED ) or |
| ------------------------------------- | ----------------------------- |
| Dem ReportErrorStatus( PREFAILED | PR | EPASSED | FAILED | PASSED ) ] |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Check validity
of operation
cycle & enable
conditions
Process event debouncing
Check for
event
qualification
TestFailed bit = 1, 
TestFailedThisOpCycle = 1, 
TestNotCompleteThisOpCycle = 0; 
TestNotCompleteSinceLastClear = 0, 
(TestFailedSinceLastClear = 1)*
Check
validity of
storage
conditions
PendingDTC bit = 1, 
(TestFailedSinceLastClear = 1)*
ConfirmedDTC bit = 1
WarningIndicatorRequest bit = 1
TestFailed bit = 0, 
TestNotCompleteThisOpCycle = 0; 
TestNotCompleteSince LastClear = 0,
Process event retention
Check
WarningIndicatorOnCondition
Check retention result
* TestFailedSinceLastClear depends on 
DemStatusBitHandlingTestFailedSinceLastClear
[confirmedLevel reached]
[fullfilled OR DemResetConfirmedBitOnOverflow == False]
[not fullfilled AND
DemResetConfirmedBitOnOverflow == True]
[PASSED]
[PREFAILED or PREPASSED]
[FAILED]
[FALSE]
[TRUE]
[fullfilled]
[confirmedLevel not reached]
[not fulfilled]
[fulfilled]
[qualified as PASSED]
[qualified as FAILED]
[not qualified]
[not fullfilled]
[ Dem_SetEventStatus( PREFAILED  |  PREPASSED  |  FAILED  |  PASSED ) or
Dem_ReportErrorStatus( PREFAILED  |  PREPASSED  |  FAILED  |  PASSED ) ]
Figure 7.25: General diagnostic event storage processing
76 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 77 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.6.2.1
Event retention
Event retention deﬁnes the ability of the Dem module to record and handle events
(DTCs), DTC status information and event related data (e.g. freeze frames, extended
data).
Check
event
memory
for free
entry
Event memory entry 
storage
not
fullfilled
fullfilled
Check
displacement
result
Process event 
displacement
Check if
event is
already
stored
[memory entry available]
[memory full]
[new event memory entry not possible]
[old event memory entry removed]
[stored]
[not stored]
Figure 7.26: General diagnostic event retention processing
There are several different strategies in the market when to allocate an event mem-
ory entry. Therefore, the Dem module has the capability to conﬁgure the primary
trigger (refer DemEventMemoryEntryStorageTrigger) to allocate an event memory
entry.
Beside the primary trigger there might be secondary triggers (refer Dem-
FreezeFrameRecordTrigger) mainly to update content of event event memory (e.g.
to have most recent update FreezeFrames).
[SWS_Dem_00783] ⌈If an event
1. gets qualiﬁed as failed (UDS DTC status bit 0 changes from 0 to 1) and
2. the conﬁguration parameter DemEventMemoryEntryStorageTrigger is set to
DEM_TRIGGER_ON_TEST_FAILED and
3. no event memory entry exist,
the Dem module shall try to allocate according ﬁgure 7.26 an event mem-
ory entry in its conﬁgured event memory (refer to DemMemoryDestinationRef).
⌋(SRS_Diag_04105)
[SWS_Dem_00784] ⌈If an event
77 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 78 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
1. gets pending (UDS DTC status bit 2 changes from 0 to 1) and
2. the conﬁguration parameter DemEventMemoryEntryStorageTrigger is set to
DEM_TRIGGER_ON_PENDING and
3. no event event memory is existing,
the Dem module shall try to allocate according ﬁgure 7.26 an event mem-
ory entry in its conﬁgured event memory (refer to DemMemoryDestinationRef).
⌋(SRS_Diag_04105)
[SWS_Dem_00922] ⌈If an event
1. is pending (UDS DTC status bit 2 is set to 1) and gets re-qualiﬁed as failed (UDS
DTC status bit 0 changes from 0 to 1) and
2. the conﬁguration parameter DemEventMemoryEntryStorageTrigger is set to
DEM_TRIGGER_ON_PENDING and
3. no event memory entry is existing,
the Dem module shall try to allocate according ﬁgure 7.26 an event mem-
ory entry in its conﬁgured event memory (refer to DemMemoryDestinationRef).
⌋(SRS_Diag_04105)
[SWS_Dem_00785] ⌈If an event
1. gets conﬁrmed (UDS DTC status bit 3 changes from 0 to 1) and
2. the conﬁguration parameter DemEventMemoryEntryStorageTrigger is set to
DEM_TRIGGER_ON_CONFIRMED and
3. no event memory entry is existing,
the Dem module shall try to allocate according ﬁgure 7.26 an event mem-
ory entry in its conﬁgured event memory (refer to DemMemoryDestinationRef).
⌋(SRS_Diag_04105)
[SWS_Dem_00923] ⌈If an event
1. is conﬁrmed (UDS DTC status bit 3 is set to 1) and gets re-qualiﬁed as failed
(UDS DTC status bit 0 changes from 0 to 1) and
2. the conﬁguration parameter DemEventMemoryEntryStorageTrigger is set to
DEM_TRIGGER_ON_CONFIRMED and
3. no event event memory exists and
4. if DemResetConﬁrmedBitOnOverﬂow is set to false,
the Dem module shall try to allocate according
Figure 7.26 an event mem-
ory entry in its conﬁgured event memory (refer to DemMemoryDestinationRef).
⌋(SRS_Diag_04105)
[SWS_Dem_00786] ⌈If an event
78 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 79 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
1. has DemDebounceAlgorithmClass set to DemDebounceCounterBased and
2. the internal debounce counter reaches the DemEventMemoryEntryFdc-
ThresholdStorageValue by a positive increment via EventStatus set to preFailed
and
3. the conﬁguration parameter DemEventMemoryEntryStorageTrigger is set to
DEM_TRIGGER_ON_FDC_THRESHOLD and
4. no event event memory exists,
the Dem module shall try to allocate according
Figure 7.26 an event mem-
ory entry in its conﬁgured event memory (refer to DemMemoryDestinationRef).
⌋(SRS_Diag_04105)
Note: In case the event memory entry already exists, there might be other triggers
to update content of event memory entry(refer chapter 7.6.7 “Event related data”).
7.6.2.2
Clearing event memory entries
The event memory entries of the Dem module can be cleared DTC-based via
various diagnostic services (e.g. service 0x14 ClearDiagnosticInformation or service
$04 Clear/Reset emission-related diagnostic information). Therefore, the Dem offers
separate APIs for different users:
• Dem_ClearDTC (to CDDs, refer below)
• Dem_DcmClearDTC (for UDS to the Dcm, refer to chapter 7.10.2.3)
• Dem_SetClearDTC (for OBD to SW-Cs, refer to chapter 7.8.5.4)
• Dem_J1939DcmClearDTC (for J1939 to the J1939Dcm [7], refer to chap-
ter 7.9.2).
[SWS_Dem_00659] ⌈The Dem module shall provide the API Dem_ClearDTC to com-
plex device drivers for deleting single DTCs, DTC groups, and all DTCs from the event
memory. This shall trigger also initializing of related SW-Cs / BSW modules according
to [SWS_Dem_00003]. ⌋(SRS_Diag_04122)
Note: Dem_ClearDTC typically triggers further callbacks through the RTE. To indicate
the respective call-tree for these runnables, a work-around is used: The respective
CDD must trigger the DTC deletion using the Dem interface CddIf (operation ClearDTC,
refer to chapter 8.6.2.11) instead of a direct C call.
[SWS_Dem_00660] ⌈The API Dem_ClearDTC shall clear the status of all event(s)
related to the speciﬁed DTC(s), as well as all associated event memory entries
for these event(s). ⌋(SRS_Diag_04122)
Note: Exceptions may apply due to [SWS_Dem_00514].
79 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 80 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
The clearing process can be started by the different users using their related
Dem_<...>ClearDTC interface. Whenever one of these interfaces starts the clearing
process, the Dem-internal clearing mechanism is locked until the clear request is ﬁn-
ished and the result is returned to the requesting user.
[SWS_Dem_00661]
⌈
The
ﬁrst
call
of
any
Dem_<...>ClearDTC
API
(e.g.
Dem_ClearDTC) while the clearing process is not locked shall lock the clearing pro-
cess for all other callers. ⌋(SRS_Diag_04065, SRS_Diag_04122)
[SWS_Dem_00662] ⌈Any call of a Dem_<...>ClearDTC API (e.g. Dem_ClearDTC)
while the clearing process is locked by another instance (e.g. Dem_DcmClearDTC)
shall return DEM_CLEAR_BUSY. ⌋(SRS_Diag_04065, SRS_Diag_04122)
[SWS_Dem_00663] ⌈If the clearing process is locked,
any subsequent call
of the same Dem_<...>ClearDTC API with the same set of parameters shall
either return DEM_CLEAR_PENDING while DTC clearing is in progress,
or
return DEM_CLEAR_OK in case DTC clearing has ﬁnished with no errors.
⌋(SRS_Diag_04065, SRS_Diag_04122)
Note: Also the interface Dem_ClearDTC is designed to have only one caller. If for
example two users are using the same set of clear parameters, the clearing may be
performed twice and it is not deﬁned which clear requester gets DEM_CLEAR_OK ﬁrst.
[SWS_Dem_00664] ⌈If the clearing process is locked,
any subsequent call
of any Dem_<...>ClearDTC API with a different set of parameters shall return
DEM_CLEAR_BUSY. ⌋(SRS_Diag_04065, SRS_Diag_04122)
[SWS_Dem_00670] ⌈If the conﬁguration parameter DemClearDTCLimitation is set
to DEM_ONLY_CLEAR_ALL_DTCS, the APIs Dem_<...>ClearDTC shall only ac-
cept the DTC group DEM_DTC_GROUP_ALL_DTCS for UDS (DTCFormat equals
DEM_DTC_FORMAT_UDS) and shall return DEM_CLEAR_WRONG_DTC in case
any other DTC group or DTC value is requested. ⌋(SRS_Diag_04117)
[SWS_Dem_00569] ⌈The Dem module shall provide a conﬁguration parameter Dem-
ClearDTCBehavior (refer to DemGeneral) to deﬁne the clearing process of diagnos-
tic information concerning volatile and non-volatile memory and the positive response
handling for the Dcm/Cdd module. ⌋(SRS_Diag_04065, SRS_Diag_04122)
Note: The interaction with the NvRAM Manager is described in chapter 7.10.5. Due
to the hardware design in some cases, the direct access to the non-volatile memory is
only possible during shutdown phase.
[SWS_Dem_00570] ⌈If the Dem module is requested to clear diagnostic in-
formation
and
the
conﬁguration
parameter
DemClearDTCBehavior
is
set
to
DEM_CLRRESP_VOLATILE, the Dem module shall return DEM_CLEAR_OK after the
volatile memory is cleared. ⌋(SRS_Diag_04065, SRS_Diag_04122)
[SWS_Dem_00571]
⌈
If
the
Dem
module
is
requested
to
clear
diagnos-
tic information and the conﬁguration parameter DemClearDTCBehavior is set
to
DEM_CLRRESP_NONVOLATILE_TRIGGER,
the
Dem
module
shall
return
DEM_CLEAR_OK (refer to chapter 8.2.2.12) after the volatile memory is cleared
80 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 81 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
and
clearing
of
the
non-volatile
memory
is
triggered.
⌋(SRS_Diag_04065,
SRS_Diag_04122)
[SWS_Dem_00572]
⌈
If
the
Dem
module
is
requested
to
clear
diagnostic
information
and
the
conﬁguration
parameter
DemClearDTCBehavior
is
set
to
DEM_CLRRESP_NONVOLATILE_FINISH,
the
Dem
module
shall
return
DEM_CLEAR_OK (refer tochapter 8.2.2.12) after the volatile memory and the
non-volatile memory is cleared. ⌋(SRS_Diag_04065, SRS_Diag_04122)
Note: The Dem implementation is responsible for consistency of the persistant data.
(See SWS_NvM_00698: Contents of RAM buffer passed to NvM_WriteBlock may not
change while the NvM processes the job). How to ensure data consistency (UDS status
byte, freeze frame data and all other related information) is implementation speciﬁc
(depends on the implemented NvM strategy). Options include, but are not restricted
to, additional RAM mirrors and queuing of changes until the RAM area can be modiﬁed
again.
Note:
If the Dcm module receives the return type DEM_CLEAR_OK of the API
Dem_DcmClearDTC, the Dcm module sends the positive response (refer to [10]).
[SWS_Dem_01057]
⌈
If
the
Dem
module
is
requested
to
clear
diagnostic
information
and
the
conﬁguration
parameter
DemClearDTCBehavior
is
set
to
DEM_CLRRESP_NONVOLATILE_FINISH,
the
Dem
module
shall
return
DEM_CLEAR_MEMORY_ERROR
(refer
to
Dem_ReturnClearDTCType)
if
the
clearing of the non-volatile memory fails. ⌋(SRS_Diag_04065)
[SWS_Dem_00573] ⌈The Dem module shall provide the conﬁguration parameter
DemTriggerMonitorInitBeforeClearOk. If DemTriggerMonitorInitBeforeClearOk is set to
TRUE, the Dem_<...>ClearDTC shall not return DEM_CLEAR_OK until the events in-
tialization is triggered (callback function InitMonitorForEvent is called). If DemTrigger-
MonitorInitBeforeClearOk is set to FALSE, DEM_CLEAR_OK is not considering Event
initialization (InitMonitorForEvent). ⌋(SRS_Diag_04065, SRS_Diag_04122)
[SWS_Dem_00514] ⌈The Dem module shall be able to suppress the DTC-deletion in
Dem_<...>ClearDTC. The callback DemClearEventAllowed, which is conﬁgurable/op-
tional per event, shall realize this suppression handling.
⌋(SRS_Diag_04092,
SRS_Diag_04122)
Note: Event displacement (mainly controlled by the event priority) and aging are not
inﬂuenced by this callback.
This functionality is intended for some special events, which must never be cleared
from event memory within speciﬁc states, like for example special operation modes
of the ECU (e.g. assembly-, transport-, or ﬂash-mode) or Dcm sessions (which can be
determined, using API Dcm_GetSesCtrType).
It is conﬁgurable per event (refer to DemCallbackClearEventAllowed), whether a SW-C
/ BSW module shall be requested about the event-deletion allowance from this callback
function. One callback (representing a speciﬁc condition) can be assigned per event.
If multiple conditions apply, they need to be summarized by one callback individually.
81 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 82 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00515] ⌈The Dem module shall call the callback ClearEventAllowed for
each event it is conﬁgured for, before clearing this event (via Dem_<...>ClearDTC).
⌋(SRS_Diag_04092, SRS_Diag_04122)
[SWS_Dem_00667] ⌈If the out-parameter ‘Allowed’ of the callback ClearEventAllowed
returns “false” (and the return value is equal to E_OK) after the execution of this call-
back function, the respective event memory entry and Dem-internal data values
must not be cleared. ⌋(SRS_Diag_04092, SRS_Diag_04122)
[SWS_Dem_00668] ⌈If the out-parameter ‘Allowed’ of the callback ClearEventAllowed
returns “false” and the conﬁguration parameter DemClearEventAllowedBehavior (re-
fer to DemCallbackClearEventAllowed) is set to DEM_NO_STATUS_BYTE_CHANGE,
the
related
event
status
byte
shall
not
be
modiﬁed.
⌋(SRS_Diag_04092,
SRS_Diag_04122)
[SWS_Dem_00669]
⌈
If
the
out-parameter
‘Allowed’
of
the
callback
ClearEventAllowed
returns
“false”
and
the
conﬁguration
parameter
Dem-
ClearEventAllowedBehavior
(refer
to
DemCallbackClearEventAllowed)
is
set
to
DEM_ONLY_THIS_CYCLE_AND_READINESS,
the
related
event
status
bits
(TestFailedThisOperationCycle),
(TestNotCompletedSinceLastClear),
(Test-
FailedSinceLastClear), and 6 (TestNotCompletedThisOperationCycle) shall be reset.
⌋(SRS_Diag_04092, SRS_Diag_04122)
[SWS_Dem_00516] ⌈If the return value of the callback ClearEventAllowed is equal
to E_NOT_OK, the return value shall not be changed and event-deletion is allowed.
⌋(SRS_Diag_04092, SRS_Diag_04122)
7.6.2.3
Event memory overﬂow indication
[SWS_Dem_00397] ⌈The Dem module shall indicate for each event memory if the
event memory is full and there was an attempt to store an additional event in this
event memory. ⌋(SRS_Diag_04093)
This overﬂow indication can be used to trigger further internal behavior of the Dem
module (e.g. displacement strategy). Furthermore, it can be used for additional fault
analysis in workshops.
[SWS_Dem_00398]
⌈
The
Dem
module
shall
provide
the
API
Dem_GetEventMemoryOverﬂow (refer to chapter 8.3.3.26) to provide access to
the event memory overﬂow indication status of the respective event memory.
⌋(SRS_Diag_04093)
Note: This API can be used for vendor-speciﬁc Diagnostic Services or other vendor-
speciﬁc handling, and is provided to SW-Cs, as well as complex device drivers.
[SWS_Dem_00651]
⌈
The
Dem
module
shall
provide
the
API
Dem_GetNumberOfEventMemoryEntries (refer to chapter 8.3.3.27) to return the
number of event memory entries currently stored in the event memory.
⌋(SRS_Diag_04109)
82 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 83 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: For the reported number all events are considered independently of the fault
conﬁrmation.
[SWS_Dem_00399] ⌈The event memory overﬂow indication of the respective event
memory shall be reset, if all DTCs of this memory are deleted by Dem_<...>ClearDTC.
⌋(SRS_Diag_04093)
Note: In case of aging and deleting single DTCs, the overﬂow indication of the event
memory is not reset to keep this status information until the ECU receives an explicit
clear command of this speciﬁc event memory. The ECU itself should not change this
status information during normal operation (because it is used in workshops).
7.6.2.4
Event displacement
Event displacement means, that the most insigniﬁcant, already existing event mem-
ory entry is replaced by a new event memory entry, which needs to be stored.
During displacement, the most insigniﬁcant entry gets lost.
[SWS_Dem_00400] ⌈If the event retention want to allocate a new event memory
entry and there is no free event memory entry available, the Dem module shall
check according [SWS_Dem_00406] for allocated event memory entries to be
displaced by the new event memory entry. ⌋(SRS_Diag_04118)
Note: If the event memory size is conﬁgured to cover all possible events, no displace-
ment will occur.
[SWS_Dem_00401] ⌈The Dem module provides the conﬁguration parameter De-
mEventDisplacementStrategy (refer to DemGeneral deﬁning whether the existing
event memory entry can be displaced or not. ⌋(SRS_Diag_04118)
[SWS_Dem_00402] ⌈If event displacement is disabled (DemEventDisplacementStrat-
egy selects DEM_DISPLACEMENT_NONE), the Dem module shall not displace exist-
ing event memory entries if the event memory is full. ⌋(SRS_Diag_04118)
[SWS_Dem_00406] ⌈If event displacement is enabled (DemEventDisplacementStrat-
egy selects DEM_DISPLACEMENT_FULL or DEM_DISPLACEMENT_PRIO_OCC),
the Dem module shall perform the following sequence by combination of the different
displacement criteria (refer to ﬁgure 7.27):
1. Priority (refer [SWS_Dem_00403])
2. Active/Passive status (conﬁgurable, only for DEM_DISPLACEMENT_FULL) (refer
[SWS_Dem_00404])
3. Occurrence (refer [SWS_Dem_00405])
⌋(SRS_Diag_04118)
Note: Priority needs to have Fuel system/Misﬁre over the rest (US/EU5) and Class A
before B1,B2, C (Euro VI).
83 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 84 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00403] ⌈If displacement strategy is DEM_DISPLACEMENT_FULL or
DEM_DISPLACEMENT_PRIO_OCC, the Dem module shall displace lower prioritized
events by higher prioritized events. ⌋(SRS_Diag_04118)
[SWS_Dem_00404] ⌈If displacement strategy is DEM_DISPLACEMENT_FULL, the
Dem module shall displace passive events preferably (refer to chapter 7.6.1.4).
⌋(SRS_Diag_04118)
[SWS_Dem_00405] ⌈If displacement strategy is DEM_DISPLACEMENT_FULL
or
DEM_DISPLACEMENT_PRIO_OCC,
the
Dem
module
shall
displace
older
stored events in the chronological order prior to newer stored events (refer
[SWS_Dem_00412] and [SWS_Dem_00787]). ⌋(SRS_Diag_04118)
84 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 85 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Search entries with lowest 
priority
Priority of reported
event > priority of
found entries?
Ignore found entries with:
PriooldEvent is emission-related AND
for PriooldEvent [Service $02 FreezeFrame
exist OR PendingDTC==1 OR
MIL ON
Found entries with
lowest priority left?
Priority of reported event
>= pririty of found entries
Search passive entries of 
found entries
Passive memory
entries found?
Priority of reported
event > priority of
found entries?
PriooldEvent
[TestNotCompletedThis
OperationCycle bit == 1]
Displace oldest found entry 
with reported event
Displace no entry
This Block is enabled if
DemOBDEventDisplacement == TRUE
Old event memory entry
removed
New event memory
entry not possible
No
Yes
NO
Yes
No
Yes
Yes
No
Yes
Figure 7.27: Combined displacement criteria processing
[SWS_Dem_00407] ⌈If no event memory entry for displacement was identiﬁed,
the Dem module shall discard the storage request. ⌋(SRS_Diag_04118)
85 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 86 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00692] ⌈If an event memory entry has the same priority like the
reported event and the existing event is not tested in this OperationCycle (TestNot-
CompletedThisOperationCycle bit == 1) the Dem module shall displace this event.
⌋(SRS_Diag_04118, SRS_Diag_04071)
[SWS_Dem_00693] ⌈If an event memory entry has the same priority like the re-
ported event and the existing event is tested in this OperationCycle (TestNotComplet-
edThisOperationCycle bit == 0) the Dem shall discard the reported event because the
TestFailed status of the existing event is not veriﬁed. ⌋(SRS_Diag_04076)
[SWS_Dem_00695] ⌈If the conﬁguration parameter DemOBDEventDisplacement is
set to TRUE all emission related events with the following conditions shall not be con-
sidered during the displacement mechanism and shall not displaced from error mem-
ory:
Eventold is emission related
AND
(Eventold triggers MIL indicator
OR (Eventold holds legislative Freeze Frame AND has equal or higher priority)
OR Pending-DTC==1) ⌋(SRS_Diag_04102)
[SWS_Dem_00696] ⌈If the conﬁguration parameter DemOBDEventDisplacement is
set to FALSE the Dem module shall process the displacement without the OBD-
behavior (refer to ﬁgure 7.27). ⌋(SRS_Diag_04102)
[SWS_Dem_00408] ⌈If the event memory entry for displacement was identiﬁed,
the Dem module shall remove this event memory entry from the event memory.
⌋(SRS_Diag_04118)
Note: This removed event memory entry should now used for the pending storage
trigger.
[SWS_Dem_00409] ⌈
If an event memory entry was removed during displacement, the Dem module shall
reset the UDS status bit 2 (PendingDTC) and UDS status bit 3 (ConﬁrmedDTC) to 0 if
the conﬁguration parameter DemResetConﬁrmedBitOnOverﬂow (refer to DemGeneral)
is set to true. ⌋(SRS_Diag_04067, SRS_Diag_04096, SRS_Diag_04118)
[SWS_Dem_01186]
⌈
If
an
event memory entry
was
removed
during
displacement,
the
UDS
status
bit
(TestFailedSinceLastClear)
shall
be
re-
set
to
in
case
of
DemStatusBitHandlingTestFailedSinceLastClear
is
set
to
DEM_STATUS_BIT_AGING_AND_DISPLACEMENT
and
DemResetCon-
ﬁrmedBitOnOverﬂow
is
set
to
true.
⌋(SRS_Diag_04067,
SRS_Diag_04096,
SRS_Diag_04118)
7.6.2.5
Reporting order of event memory entries
[SWS_Dem_00410] ⌈The Dem module shall report DTCs in the chronological order of
the event storage (refer to API Dem_DcmGetNextFilteredDTC), if:
86 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 87 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
• the DTCStatus parameter has the“pending DTC” or “conﬁrmed DTC” bit or both
bits set
• all other bits of the DTCStatus parameter are set to false
• DemResetConﬁrmedBitOnOverﬂow is set to true
⌋(SRS_Diag_04070)
Note: The chronological order is for reporting purposes only and does not imply explicit
memory structure, which is implementation speciﬁc.
Note: The reporting order may vary with the customer speciﬁc attributes used by the al-
gorithm for sorting the DTC records in case of not conﬁrmed or pending. If the chrono-
logical order is required for further DTC status mask parameters, additional resources
may be necessary.
[SWS_Dem_00787] ⌈If an ‘stored event’ gets re-qualiﬁed as failed (UDS DTC sta-
tus bit 0 changes from 0 to 1) and a respective event memory entry exists, the
Dem module shall update the chronological order of the event storage by setting the
particular event as most recent event memory entry. ⌋(SRS_Diag_04070)
[SWS_Dem_00411] ⌈If the Dem module is requested to report in chronological order,
the most recent event memory entry shall be reported at ﬁrst. ⌋(SRS_Diag_04102)
[SWS_Dem_00412] ⌈New added event memory entries shall be always stored as the
most recent memory entries to keep the chronological order. In case of an update of a
event memory location (e.g. event reports again) the chronological order of this event
memory entry shall remain the same. ⌋(SRS_Diag_04070, SRS_Diag_04102)
Note: If there are multiple event memory entries stored at the same point in time
the chronological reporting order of these elements is undeﬁned. It depends on the
implementation which of these entries is reported or displaced ﬁrst..
7.6.3
Debouncing of diagnostic events
In general, an ECU may implement several types of debouncing improving signal qual-
ity. This section describes methods, how the Dem module shall implement basic algo-
rithms used for fault maturation (diagnostic event debouncing).
If the Dem module is conﬁgured to implement the debounce algorithm for a speciﬁc
event, one of the following debounce algorithms are to be performed Dem-internally.
Otherwise, the respective monitor implemented in a SW-C or BSW will report the sta-
tus of a certain event, after diagnostic event debouncing has been completed. For
interaction between the Dem and SW-C or BSW please refer to the API InitMonitor-
ForEvent (refer to chapter 7.2).
If there are any requirements to get the passed or failed status within a certain amount
of time, the diagnostic monitor is responsible.
87 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 88 -->

| DemEventParameter : EcucParamConfContainerDef +subContainer |               | DemDebounceAlgorithmClass : EcucChoiceContainerDef | +choice                                                                                                    |         | DemDebounceTimeBase : EcucParamConfContainerDef        |
| ----------------------------------------------------------- | ------------- | -------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------ |
|                                                             |               |                                                    |                                                                                                            | +choice |                                                        |
|                                                             |               | lowerMultiplicity = 1 upperMultiplicity = 1        | upperMultiplicity = 1 lowerMultiplicity = 0 DemDebounceCounterBased : EcucParamConfContainerDef +choice    |         | upperMultiplicity = 1 lowerMultiplicity = 0            |
| DemEventParameter : EcucParamConfContainerDef               |               |                                                    |                                                                                                            |         | DemDebounceCounterBased : EcucParamConfContainerDef    |
|                                                             | +subContainer |                                                    |                                                                                                            | +choice |                                                        |
| upperMultiplicity = 65535 lowerMultiplicity = 1             |               |                                                    | upperMultiplicity = 1 lowerMultiplicity = 0 DemDebounceMonitorInternal : +choice EcucParamConfContainerDef |         | upperMultiplicity = 1 lowerMultiplicity = 0            |
|                                                             |               |                                                    |                                                                                                            |         | DemDebounceMonitorInternal : EcucParamConfContainerDef |
|                                                             |               |                                                    |                                                                                                            |         | upperMultiplicity = 1 lowerMultiplicity = 0            |

| DemDebounceAlgorithmClass : EcucChoiceContainerDef  |        |                                                                                             |              |                                                          |
| --------------------------------------------------- | ------ | ------------------------------------------------------------------------------------------- | ------------ | -------------------------------------------------------- |
| lowerMultiplicity = 1 upperMultiplicity = 1         |        |                                                                                             |              |                                                          |
| +choice                                             |        |                                                                                             |              |                                                          |
|                                                     | choice |                                                                                             |              |                                                          |
| DemDebounceCounterBased : EcucParamConfContainerDef |        |                                                                                             |              |                                                          |
|                                                     |        |                                                                                             |              | DemDebounceCounterBasedClass : EcucParamConfContainerDef |
|                                                     |        |                                                                                             | +destination |                                                          |
| upperMultiplicity = 1 lowerMultiplicity = 0         |        | upperMultiplicity = 1 upperMultiplicity = 65535 lowerMultiplicity = 1 lowerMultiplicity = 0 |              | upperMultiplicity = 65535 lowerMultiplicity = 0          |

|            | DemDebounceCounterBasedClassRef : EcucReferenceDef |
| ---------- | -------------------------------------------------- |
| +reference |                                                    |
|            | upperMultiplicity = 1 lowerMultiplicity = 1        |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00413] ⌈The Dem module shall support the event-speciﬁc conﬁguration
of debounce algorithms by using the conﬁguration container DemDebounceAlgorithm-
Class. ⌋(SRS_Diag_04068)
Note: That means for each individual event a speciﬁc algorithm can be speciﬁed.
DemDebounceTimeBase :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDebounceCounterBased :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDebounceMonitorInternal :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDebounceAlgorithmClass :
EcucChoiceContainerDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
+subContainer
+choice
+choice
+choice
Figure 7.28: Event-speciﬁc debounce algorithms
7.6.3.1
Counter based debounce algorithm
[SWS_Dem_00526] ⌈The Dem module shall provide a conﬁguration parameter
DemDebounceCounterBasedSupport (refer to DemGeneral) to enable or disable the
Dem-internal counter based debouncing. ⌋(SRS_Diag_04068)
[SWS_Dem_00414] ⌈If the conﬁguration container DemDebounceAlgorithmClass
is set to DemDebounceCounterBased, the Dem module shall provide an inter-
nal debounce counter for each individual event, to qualify the reported event.
⌋(SRS_Diag_04068)
For huge debounce ranges, the maximal range of the internal debounce counter is
deﬁned as sint16. This does not imply any explicit implementation.
DemDebounceCounterBased :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDebounceAlgorithmClass :
EcucChoiceContainerDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemDebounceCounterBasedClassRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemDebounceCounterBasedClass :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
+choice
+destination
+reference
Figure 7.29: Counter based debounce algorithm
[SWS_Dem_00415] ⌈The Dem module shall calculate the fault detection counter (-
128 ... +127 according to UDS) based on the value and range of the internal de-
88 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 89 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
bounce counter to map the internal counter values linearly to the external values.
⌋(SRS_Diag_04010)
[SWS_Dem_00416] ⌈The Dem module shall provide the conﬁguration parameter
DemDebounceCounterFailedThreshold used to deﬁne the event-speciﬁc limit indicat-
ing the failed status (active). ⌋(SRS_Diag_04068)
[SWS_Dem_00417] ⌈The Dem module shall provide the conﬁguration parameter
DemDebounceCounterFailedThreshold used to deﬁne the event-speciﬁc limit indicat-
ing the passed status (passive). ⌋(SRS_Diag_04010, SRS_Diag_04068)
[SWS_Dem_00418] ⌈The Dem module shall increment the internal debounce
counter with its conﬁgured step-size (refer to DemDebounceCounterIncrementStep-
Size), when the monitor reports DEM_EVENT_STATUS_PREFAILED (refer to chap-
ter 8.2.1.4). ⌋(SRS_Diag_04068)
[SWS_Dem_00419] ⌈The Dem module shall decrement the internal debounce
counter with its conﬁgured step-size (refer to DemDebounceCounterDecrementStep-
Size), when the monitor reports DEM_EVENT_STATUS_PREPASSED (refer to chap-
ter 8.2.1.4). ⌋(SRS_Diag_04068)
[SWS_Dem_00420] ⌈If the monitor reports DEM_EVENT_STATUS_FAILED, the Dem
module shall set the internal debounce counter value to its conﬁgured threshold
being the failed criteria. ⌋(SRS_Diag_04068)
[SWS_Dem_00421] ⌈If the monitor reports DEM_EVENT_STATUS_PASSED, the
Dem module shall set the internal debounce counter value to its conﬁgured thresh-
old being the passed criteria. ⌋(SRS_Diag_04096, SRS_Diag_04068)
[SWS_Dem_00422]
⌈
The
Dem
module
shall
provide
the
conﬁguration
pa-
rameter DemDebounceCounterJumpDown for enabling the jump-down behavior.
⌋(SRS_Diag_04068)
[SWS_Dem_00423] ⌈If the jump-down behavior is enabled, the Dem module shall
provide the conﬁguration parameter DemDebounceCounterJumpDownValue deﬁning
the new internal debounce counter init value.
Each reporting of a pre-passed
value while the current debounce counter value is greater than the DemDe-
bounceCounterJumpDownValue shall ﬁrst reset the debounce counter to DemDe-
bounceCounterJumpDownValue before performing the pre-passed debounce event
( [SWS_Dem_00419]). ⌋(SRS_Diag_04068)
Note: This will only happen if the counting direction changes from incrementing to
decrementing.
[SWS_Dem_00424]
⌈
The
Dem
module
shall
provide
the
conﬁguration
pa-
rameter
DemDebounceCounterJumpUp
for
enabling
the
jump-up
behavior.
⌋(SRS_Diag_04068)
[SWS_Dem_00425] ⌈If the jump-up behavior is enabled, the Dem module shall pro-
vide the conﬁguration parameter DemDebounceCounterJumpUpValue deﬁning the
new internal debounce counter init value.
Each reporting of a pre-failed value
89 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 90 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
while the current debounce counter value is smaller than the DemDebounceCoun-
terJumpUpValue shall ﬁrst reset the debounce counter to DemDebounceCounter-
JumpUpValue before performing the pre-failed debounce event ( [SWS_Dem_00418]).
⌋(SRS_Diag_04068)
Note: This will only happen if the counting direction changes from decrementing to
incrementing.
Failed
Passed
Fault 
Detection 
Counter
Event 
status
Reports
Failed
PREFAILED
Passed
PREPASSED
t
FDC min
FDC max
jump down
PASSED
FAILED
jump up
jump down value
jump up value
step up
step down
don't jump
jump down
jump down
jump up
Figure 7.30: Example of counter based debouncing (including jump behaviour)
Note: In Figure 28, the value of Fault Detection Counter maps linearly to the internal
debounce counter value.
The
action
DEM_DEBOUNCE_STATUS_FREEZE
of
the
API
Dem_ResetEventDebounceStatus is not relevant for counter-base debouncing. The
action DEM_DEBOUNCE_STATUS_RESET of the Dem_ResetEventDebounceStatus
is covered by [SWS_Dem_00684].
The
DemDebounceBehavior
DEM_DEBOUNCE_FREEZE
is
covered
in
chap-
ter 7.6.6.
The DemDebounceBehavior DEM_DEBOUNCE_RESET is covered by
[SWS_Dem_00654] and [SWS_Dem_00677]. This is shown in Figure 29.
90 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 91 -->

|     |                                                                 |     |
| --- | --------------------------------------------------------------- | --- |
|     |                                                                 |     |
|     | Enable Condition(s) not fulfilled OR ControlDTCSetting disabled |     |
|     |                                                                 |     |

|     |                                                                 |
| --- | --------------------------------------------------------------- |
|     | Enable Condition(s) not fulfilled OR ControlDTCSetting disabled |
|     |                                                                 |
|     |                                                                 |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Enable Condition(s) not fulfilled OR
ControlDTCSetting disabled
Failed / 
Passed
Fault 
Detection 
Counter
Reports
PREFAILED / 
PREPASSED
t
FDC max/min (+127/-128)
FAILED / 
PASSED
Enable Condition(s) not fulfilled OR
ControlDTCSetting disabled
Failed / 
Passed
Fault 
Detection 
Counter
Reports
PREFAILED / 
PREPASSED
t
FDC max/min (+127/-128)
FAILED / 
PASSED
DemDebounceBehavior = FREEZE
DemDebounceBehavior = RESET
Figure 7.31: Counter based debouncing behavior on enable conditions
[SWS_Dem_00674] ⌈If the conﬁguration parameter DemDebounceCounterStorage is
set to True, the Dem module shall store the current value of the internal debounce
counter non-volatile (refer to [SWS_Dem_00341]). ⌋(SRS_Diag_04124)
91 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 92 -->

| DemDebounceAlgorithmClass : EcucChoiceContainerDef |        |
| -------------------------------------------------- | ------ |
| lowerMultiplicity = 1 upperMultiplicity = 1        |        |
| +choice                                            |        |
|                                                    | choice |
| DemDebounceTimeBase : EcucParamConfContainerDef    |        |
| upperMultiplicity = 1 lowerMultiplicity = 0        |        |

|              | DemDebounceTimeBaseClass : EcucParamConfContainerDef |
| ------------ | ---------------------------------------------------- |
| +destination |                                                      |
|              | upperMultiplicity = 65535 lowerMultiplicity = 0      |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: DemDebounceCounterStorage is not supported for time based debouncing.
[SWS_Dem_00675] ⌈If the conﬁguration parameter DemDebounceCounterStorage is
set to True, the Dem module shall re-store the current value of the internal debounce
counter during each startup (latest in Dem_Init). ⌋(SRS_Diag_04124)
Note: BSW events using non-volatile storage of the internal debounce counter can-
not be reported before Dem_Init, because the value needs ﬁrst to be restored.
[SWS_Dem_00676]
⌈
If
development
error
detection
is
enabled
and
Dem_ReportErrorStatus
or
Dem_ResetEventDebounceStatus
is
called
be-
fore Dem_Init or after Dem_Shutdown for events which have DemDebounce-
CounterStorage
set
to
True,
the
Dem
module
shall
set
the
error
code
DEM_E_WRONG_CONDITION. ⌋(SRS_Diag_04124)
7.6.3.2
Time based debounce algorithm
[SWS_Dem_00527] ⌈The Dem module shall provide a conﬁguration parameter
DemDebounceTimeBasedSupport (refer to DemGeneral) to enable or disable the
Dem-internal time based debouncing. ⌋(SRS_Diag_04068)
[SWS_Dem_00426] ⌈If the conﬁguration container DemDebounceAlgorithmClass is
set to DemDebounceTimeBased, the Dem module shall provide an internal debounce
timer for each individual event, to qualify the reported event. ⌋(SRS_Diag_04068)
For long debounce periods, the maximal range of the internal debounce timer is deﬁned
as sint16. This does not imply any explicit implementation.
DemDebounceTimeBase :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDebounceAlgorithmClass :
EcucChoiceContainerDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemDebounceTimeBaseClass :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemDebounceTimeBaseRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 1
+destination
+choice
+reference
Figure 7.32: Time based debounce algorithm
[SWS_Dem_00427] ⌈The Dem module shall calculate the fault detection counter (-
128 ... +127 according to UDS) based on the value and range of the internal debounce
timer, to map the internal timer values linearly to the external values (refer to Figure
31). ⌋(SRS_Diag_04068)
[SWS_Dem_00428] ⌈The Dem module shall calculate the fault detection counter (-
128 ... +127 according to UDS) based on the value and range of the internal debounce
92 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 93 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
timer, to map the internal timer values linearly to the external values (refer to Figure
31). ⌋(SRS_Diag_04068)
[SWS_Dem_00429] ⌈If the internal debounce timer of a speciﬁc event was already
triggered as pre-failed or the event is qualiﬁed as failed, and the monitor reports
consecutively DEM_EVENT_STATUS_PREFAILED again, the Dem module shall not
restart the internal debounce timer. ⌋(SRS_Diag_04068)
[SWS_Dem_00430] ⌈If the internal debounce timer of a speciﬁc event was already
triggered as pre-failed or the event is qualiﬁed as failed, and the monitor reports
consecutively DEM_EVENT_STATUS_PREFAILED again, the Dem module shall not
restart the internal debounce timer. ⌋(SRS_Diag_04068)
[SWS_Dem_00431] ⌈If the monitor reports DEM_EVENT_STATUS_FAILED, the Dem
module shall set the internal debounce timer value to its conﬁgured threshold being
the failed criteria (refer to DemDebounceTimeFailedThreshold). ⌋(SRS_Diag_04096,
SRS_Diag_04068)
[SWS_Dem_00432]
⌈
The
Dem
module
shall
start
the
internal
debounce
timer
to
qualify
the
reported
event
as
passed
when
the
monitor
reports
DEM_EVENT_STATUS_PREPASSED (refer to chapter 8.2.1.4). ⌋(SRS_Diag_04068)
[SWS_Dem_00433] ⌈If the internal debounce timer of a speciﬁc event was already
triggered as pre-passed or the event is qualiﬁed as passed, and the monitor reports
consecutively DEM_EVENT_STATUS_PREPASSED again, the Dem module shall not
restart the internal debounce timer. ⌋(SRS_Diag_04068)
[SWS_Dem_00434] ⌈The Dem module shall provide the conﬁguration parameter
DemDebounceTimePassedThreshold used to deﬁne the event-speciﬁc delay indicat-
ing the passed status (not active). ⌋(SRS_Diag_04068)
[SWS_Dem_00435] ⌈If the monitor reports DEM_EVENT_STATUS_PASSED the
Dem
module
shall
set
the
internal
debounce
timer
value
to
its
conﬁgured
threshold being the passed criteria (refer to DemDebounceTimePassedThreshold).
⌋(SRS_Diag_04068)
93 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 94 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Failed
Passed
Fault 
Detection 
Counter
Event 
status
Reports
Failed
PREFAILED
Passed
PREPASSED
t
FDC min (-128)
FDC max (+127)
PASSED
FAILED
t failed
t passed
t failed
t passed
t failed
t failed
Figure 7.33: Example of time based debouncing
[SWS_Dem_00685] ⌈If the API Dem_ResetEventDebounceStatus (refer to chap-
ter 8.3.3.4) is called with DEM_DEBOUNCE_STATUS_FREEZE, it shall freeze the
related internal debounce timer. ⌋()
The
action
DEM_DEBOUNCE_STATUS_RESET
of
the
API
Dem_ResetEventDebounceStatus is covered by [SWS_Dem_00684].
[SWS_Dem_00655] ⌈If the conﬁguration parameter DemDebounceBehavior is set
to DEM_DEBOUNCE_FREEZE, the Dem module shall freeze the internal debounce
timer when at least one enable condition for the related event is set to not fulﬁlled.
⌋(SRS_Diag_04125)
[SWS_Dem_00678] ⌈If the conﬁguration parameter DemDebounceBehavior is set
to DEM_DEBOUNCE_FREEZE, the Dem module shall freeze the internal de-
94 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 95 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
bounce timer when ControlDTCSetting is set to disabled for the related event.
⌋(SRS_Diag_04125)
[SWS_Dem_00656] ⌈If an internal debounce timer is frozen and a new (valid)
(debouncing-)result is reported for this event (as per
[SWS_Dem_00428] /
[SWS_Dem_00432]), the Dem module shall continue running the internal debounce
timer (from current value). ⌋(SRS_Diag_04125)
The
DemDebounceBehavior
DEM_DEBOUNCE_RESET
is
covered
by
[SWS_Dem_00654] and [SWS_Dem_00677].
95 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 96 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Enable Condition(s) not fulfilled OR
ControlDTCSetting disabled
Failed / 
Passed
Fault 
Detection 
Counter
Reports
PREFAILED / 
PREPASSED
t
FDC max/min (+127/-128)
FAILED / 
PASSED
Enable Condition(s) not fulfilled OR
ControlDTCSetting disabled
Failed / 
Passed
Fault 
Detection 
Counter
Reports
PREFAILED / 
PREPASSED
t
FDC max/min (+127/-128)
FAILED / 
PASSED
DemDebounceBehavior = FREEZE
DemDebounceBehavior = RESET
Figure 7.34: Time based debouncing behavior on enable conditions
96 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 97 -->

| DemDebounceAlgorithmClass :                 | +choice |         | DemDebounceMonitorInternal : EcucParamConfContainerDef | +subContainer |               | DemCallbackGetFDC : EcucParamConfContainerDef |            |     |
| ------------------------------------------- | ------- | ------- | ------------------------------------------------------ | ------------- | ------------- | --------------------------------------------- | ---------- | --- |
| EcucChoiceContainerDef                      |         | +choice |                                                        |               | +subContainer |                                               |            |     |
| lowerMultiplicity = 1 upperMultiplicity = 1 |         |         | upperMultiplicity = 1 lowerMultiplicity = 0            |               |               | lowerMultiplicity = 0 upperMultiplicity = 1   |            |     |
|                                             |         |         |                                                        |               |               |                                               |            |     |
|                                             |         |         |                                                        |               |               |                                               | +parameter |     |
|                                             |         |         |                                                        |               |               | DemCallbackGetFDCFnc : EcucFunctionNameDef    |            |     |
|                                             |         |         |                                                        |               |               | lowerMultiplicity = 0 upperMultiplicity = 1   |            |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.6.3.3
Further speciﬁc debounce algorithms
The Dem module may be extended with other speciﬁc debounce algorithms, if an ap-
plication requires particular debounce algorithms implemented Dem-internally.
[SWS_Dem_00436] ⌈If the Dem module implements application-speciﬁc de-
bounce
algorithms,
the
event
states
DEM_EVENT_STATUS_PREFAILED
and
DEM_EVENT_STATUS_PREPASSED shall be used within Dem_SetEventStatus) in-
dicating the maturation process. ⌋(SRS_Diag_04068)
7.6.3.4
Monitor internal debounce algorithm
[SWS_Dem_00437] ⌈If the conﬁguration container DemDebounceAlgorithmClass
is set to DemDebounceMonitorInternal, the Dem module shall not use a Dem-
internal debounce mechanism for each individual event, to qualify the reported event.
⌋(SRS_Diag_04068)
Note:
The
monitor
is
not
allowed
to
report
the
event
states
DEM_EVENT_STATUS_PREFAILED
and
DEM_EVENT_STATUS_PREPASSED
for monitor internal debouncing.
DemDebounceMonitorInternal :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemCallbackGetFDCFnc :
EcucFunctionNameDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemDebounceAlgorithmClass :
EcucChoiceContainerDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemCallbackGetFDC :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = 1
+subContainer
+choice
+parameter
Figure 7.35: Monitor internal debounce algorithm
7.6.3.5
Debounce algorithm initialization and reset conditions
[SWS_Dem_00438] ⌈If Dem-internal debouncing is conﬁgured, the Dem module
shall reset the Dem-internal debounce algorithm when Dem_PreInit has been called.
⌋(SRS_Diag_04068)
[SWS_Dem_00343] ⌈After receiving a command for clearing the event mem-
ory (refer to chapter 7.6.2.2), the Dem-internal debounce algorithm shall be re-
set, presuming event debouncing is handled Dem-internally. ⌋(SRS_Diag_04117,
SRS_Diag_04068)
[SWS_Dem_00684] ⌈If the API Dem_ResetEventDebounceStatus is called with
DEM_DEBOUNCE_STATUS_RESET, it shall reset the related fault detection counter.
⌋(SRS_Diag_04068, SRS_Diag_04068)
97 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 98 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: The internal debounce counter is reset to zero.
The reset of an internal
debounce timer will also stop this timer.
[SWS_Dem_00344] ⌈If Dem-internal debouncing is conﬁgured, the Dem module shall
reset the Dem-internal debounce algorithm upon starting a new operation cycle (refer
to chapter 7.6.8). ⌋(SRS_Diag_04068)
Note: Resetting the debounce algorithm will also lead to a fault detection counter value
of 0 (zero).
[SWS_Dem_00654] ⌈If the conﬁguration parameter DemDebounceBehavior is set to
DEM_DEBOUNCE_RESET and the function Dem_SetEnableCondition (refer to chap-
ter 7.6.6) sets one conﬁgured enable condition for the event to not fulﬁlled, it shall reset
the related fault detection counter(s). ⌋(SRS_Diag_04125)
[SWS_Dem_00677] ⌈If the conﬁguration parameter DemDebounceBehavior is set to
DEM_DEBOUNCE_RESET, the function Dem_DcmDisableDTCSetting (refer to chap-
ter 7.10.2.4) shall reset the related fault detection counter(s).⌋(SRS_Diag_04125)
7.6.3.6
Fault detection counter retrieval
[SWS_Dem_00204] ⌈The event-speciﬁc fault detection counter shall be accessi-
ble by using the API Dem_GetFaultDetectionCounter (refer to chapter 8.3.3.20).
⌋(SRS_Diag_04068, SRS_Diag_04010)
The fault detection counter can be:
1. located inside the Dem, if Dem-internal debouncing is conﬁgured (refer to chap-
ter 7.6.3.1 and chapter 7.6.3.2).
2. located inside the monitor, if debouncing is performed by the monitor (refer to
[SWS_Dem_00264], [SWS_Dem_00439], [SWS_Dem_00513]).
[SWS_Dem_00264] ⌈If debouncing is performed by a SW-C (not handled Dem inter-
nally), the Dem module shall retrieve the current value of the fault detection counter for
the requested event by using the method deﬁned in DemCallbackGetFDC container.
⌋(SRS_Diag_04068, SRS_Diag_04010)
Note: The conﬁguration container DemCallbackGetFDC (in DemDebounceMonitorIn-
ternal) is used to specify the related port or c-callback per event.
[SWS_Dem_00439] ⌈If the callback-function GetFaultDetectionCounter returns
other
than
E_OK,
this
return
value
shall
also
be
returned
by
the
API
Dem_GetFaultDetectionCounter. ⌋(SRS_Diag_04068, SRS_Diag_04010)
Note: For resetting the fault detection counter implemented in a monitor, the Dem
module uses the callback-function InitMonitorForEvent (refer to chapter 7.2 and Init-
MonitorForEvent).
98 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 99 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00671] ⌈If the callback-function GetFaultDetectionCounter is not con-
ﬁgured (refer to conﬁguration container DemCallbackGetFDC) for a given event,
the API Dem_GetFaultDetectionCounter shall return DEM_E_NO_FDC_AVAILABLE.
⌋(SRS_Diag_04010)
7.6.3.7
Fault detection counter reporting
The maximum value the DTC Fault Detection Counter has reached during current op-
eration cycle.
[SWS_Dem_00788]
⌈
If
the
maximum
FDC
during
current
operation
cy-
cle is mapped to an extended data record (DemInternalDataElement set to
DEM_MAX_FDC_DURING_CURRENT_CYCLE), it shall be available for all events ref-
erencing a UDS DTC. ⌋(SRS_Diag_04125)
[SWS_Dem_00789] ⌈If the UDS DTC of [ [SWS_Dem_00788]] is referenced by multi-
ple events or an combined DTC, the event with the highest maximum FDC value shall
be used to report. ⌋(SRS_Diag_04125)
[SWS_Dem_00790] ⌈The maximum FDC during current operation cycle shall be
reset to zero with each (re-)start operation cycle (refer to DemOperationCycleRef).
⌋(SRS_Diag_04125)
[SWS_Dem_00791] ⌈The maximum FDC during current operation cycle shall be up-
date if the current fault detection counter value is greater than the current value of the
maximum FDC during current operation cycle.⌋(SRS_Diag_04125)
The maximum value the DTC Fault Detection Counter has reached since the last time
DTC information was cleared.
[SWS_Dem_00792]
⌈
If
the
maximum
FDC
since
last
clear
is
mapped
to
an
extended
data
record
(DemInternalDataElement
set
to
DEM_MAX_FDC_SINCE_LAST_CLEAR), it shall be available for all events ref-
erencing a UDS DTC. ⌋(SRS_Diag_04125)
[SWS_Dem_00793] ⌈If the UDS DTC of [SWS_Dem_00793] is referenced by multiple
events or an combined DTC, the event with the highest maximum FDC value shall be
used to report. ⌋(SRS_Diag_04125)
[SWS_Dem_00794] ⌈The maximum FDC since last clear shall be reset to zero with
each clear DTC command affecting this particular event. ⌋(SRS_Diag_04125)
[SWS_Dem_00795] ⌈The maximum FDC since last clear shall be update if the current
fault detection counter value is greater than the current value of the maximum FDC
since last clear. ⌋(SRS_Diag_04125)
99 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 100 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.6.4
Fault conﬁrmation
After reporting, a fault and entering the pending status, the fault conﬁrmation process
begins within the Dem (refer to Figure 7.25 General diagnostic event storage process-
ing).
This fault conﬁrmation process results in the conﬁrmed state. For that purpose, re-
spective counter thresholds and counter types are speciﬁed.
[SWS_Dem_00528] ⌈The Dem module shall provide the conﬁguration parameter De-
mEventFailureCycleCounterThreshold per event (refer to DemEventParameter) deﬁn-
ing the maximum number of tested and failed cycles, before the event becomes “con-
ﬁrmed”, i.e. enters the conﬁrmed state. ⌋(SRS_Diag_04082)
[SWS_Dem_00529] ⌈The conﬁguration parameter DemOperationCycleRef (refer
to DemEventParameter) shall be used for calculating the trip counter according
ISO14229-1[1] (see ﬁgure 7.18). ⌋(SRS_Diag_04067)
Note: This cycle type could be for example equal to DEM_OPCYC_OBD_DCY or to
DEM_OPCYC_POWER and the combination of handling the counters for a speciﬁc
cycle type is called “fault conﬁrmation”.
The healing conﬁrmation process (described in chapter 7.6.10) handles reported OK /
passed results, which yields in the deactivation of a speciﬁc warning indicator. For that
purpose, respective counter thresholds and counter types are speciﬁed.
Note: If the fault conﬁrmation of an event is disabled, its UDS DTC status bit 3 (Con-
ﬁrmedDTC) is set during the qualiﬁcation to failed (according to [SWS_Dem_00391]
and [SWS_Dem_00379]).
7.6.4.1
Method for grouping of association of events for OBD purpose
[SWS_Dem_00965] ⌈The Dem module shall provide a conﬁguration parameter De-
mOBDGroupingAssociativeEventsRef for each event to reference a representive event
to one group of associate events. ⌋()
Note: One event is only allowed to be referenced to only one group of associate events.
A referenced event must refer to it self.
[SWS_Dem_00967] ⌈For each report of a Malfunction within in a group of events Dem
shall proceed cycle counter towards MIL activation, either by processing a common
cycle counter or by counting the respective counter of the reported event referenceing
to the event with the counter value “closest to MIL ON”. ⌋(SRS_Diag_04069)
[SWS_Dem_00968] ⌈The healing / aging for each event shall to be performed indi-
vidually. ⌋(SRS_Diag_04076)
100 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 101 -->

| Unique EventId | Event status | DTC status | Assinged DTC | Freeze frame | .... |
| -------------- | ------------ | ---------- | ------------ | ------------ | ---- |
| Event[1]       | S1           | S1|S2|S3   | DTC[1]       | FF[28]       |      |
| Event[2]       | S2           | S1|S2|S3   | DTC[1]       | FF[28]       |      |
| Event[3]       | S3           | S1|S2|S3   | DTC[1]       | FF[28]       |      |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.6.5
Event Combination
Event combination deﬁnes the ability of the Dem module to merge several events to
one DTC. It is used to adapt different monitor results to one signiﬁcant fault, which is
clearly evaluable in a service station. The essential part of implementing a combined
DTC is the calculation of its status information. The combined DTC status byte results
from a bitwise logical operation of all associated events.
[SWS_Dem_00536] ⌈The following event combination types are supported:
1. Combination on storage: conﬁguration parameter DemEventCombinationSup-
port is set to DEM_EVCOMB_ONSTORAGE. The combined DTC is stored and
updated in a single event memory entry.
2. Combination on retrieval: conﬁguration parameter DemEventCombinationSup-
port is set to DEM_EVCOMB_ONRETRIEVAL. Each event is stored in a separate
event memory location.
3. Disabled:
conﬁguration parameter DemEventCombinationSupport is set to
DEM_EVCOMB_DISABLED and event combination is not used
⌋()
[SWS_Dem_00024] ⌈In case DemEventCombinationSupport by referencing from
each event to the same DTC.⌋(SRS_Diag_04073)
Note: For OBD it is also possible to assign multiple time the same DTC number via
DemObdDTCRef. But as a difference to UDS and J1939 DTCs the OBD DTCs are
reported multiple times to the Dcm.
Based on the conﬁguration of the event related data the Dem module allows two dif-
ferent types of event combination (assign event related data to the combine even-
t/DTC or to the sub-events).
Note: The primary use-case of event combination is to map more than one event
(represented by an EventId) to only one DTC number. If combination “on storage” is
used, the Dem module uses only one event memory entry and its related data
for all events combined to the DTC. If combination on retrieval is used, each event is
stored in a separate event memory location with its own set of event related data.
The Dem module handles the combined DTC in consideration of its related event
memory entries.
Table 7.1 shows an example of a Dem conﬁguration table including combined DTCs.
Several events are mapped to the same DTC. The combination on storage is repre-
sented by the DTC[1]. The DTC[2] shows an example of the combination on retrieval.
The freeze frame data is stored individual for each event.
Unique
EventId
Event
status
DTC status
Assinged
DTC
Freeze
frame
....
Event[1]
S1
S1|S2|S3
DTC[1]
FF[28]
Event[2]
S2
S1|S2|S3
DTC[1]
FF[28]
Event[3]
S3
S1|S2|S3
DTC[1]
FF[28]
101 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 102 -->

| Event[4] | S4   | S1|S2|S3 | DTC[2] | FF[74] |      |
| -------- | ---- | -------- | ------ | ------ | ---- |
| Event[5] | S5   | S1|S2|S3 | DTC[2] | FF[77] |      |
| Event[6] | S6   | S1|S2|S3 | DTC[2] | FF[75] |      |
| Event[7] | S7   | S7       | DTC[3] | FF[89] |      |
| Event[8] | S8   | S8       | DTC[4] | FF[67] |      |
| ....     | .... | ....     | ....   | ....   | .... |

| DTC status bit description |                                       | Combined DTC status information logical equation                                         |
| -------------------------- | ------------------------------------- | ---------------------------------------------------------------------------------------- |
| 0                          | TestFailed                            | CbDTC = Event[1] | Event[2] | ... |Event[n] Bit0 Bit0 Bit0 Bit0                          |
| 1                          | TestFailedThis OperationCy- cle       | CbDTC = Event[1] | Event[2] | ... |Event[n] Bit1 Bit1 Bit1 Bit1                          |
| 2                          | PendingDTC                            | CbDTC = Event[1] | Event[2] | ... |Event[n] Bit2 Bit2 Bit2 Bit2                          |
| 3                          | ConfirmedDTC                          | CbDTC = Event[1] | Event[2] | ... |Event[n] Bit3 Bit3 Bit3 Bit3                          |
| 4                          | TestNotCompleted SinceLastClear       | CbDTC = ( Event[1] | Event[2] | ... |Event[n] ) & ! Bit4 Bit4 Bit4 Bit4 CbDTC Bit5       |
| 5                          | TestFailedSince LastClear             | CbDTC = Event[1] | Event[2] | ... |Event[n] Bit5 Bit5 Bit5 Bit5                          |
| 6                          | TestNotCompleted ThisOpera- tionCycle | CbDTC = ( Event[1] | Event[2] | ... |Event[n] ) & ! Bit6 Bit6 Bit6 Bit6 CbDTC CbDTC Bit1 |
| 7                          | WarningIndicator Requested            | CbDTC = Event[1] | Event[2] | ... |Event[n] Bit7 Bit7 Bit7 Bit7                          |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Event[4]
S4
S1|S2|S3
DTC[2]
FF[74]
Event[5]
S5
S1|S2|S3
DTC[2]
FF[77]
Event[6]
S6
S1|S2|S3
DTC[2]
FF[75]
Event[7]
S7
S7
DTC[3]
FF[89]
Event[8]
S8
S8
DTC[4]
FF[67]
....
....
....
....
....
....
Table 7.1: Example of a Dem conﬁguration table including combined DTCs
[SWS_Dem_00441] ⌈The Dem module shall implement the status bit calculations for
the combined DTC status byte according to Table 7.2. ⌋()
DTC status bit
description
Combined DTC status information logical equation
TestFailed
CbDTCBit0 = Event[1]Bit0
|
Event[2]Bit0
|
...
|Event[n]Bit0
TestFailedThis
OperationCy-
cle
CbDTCBit1 = Event[1]Bit1
|
Event[2]Bit1
|
...
|Event[n]Bit1
PendingDTC
CbDTCBit2 = Event[1]Bit2
|
Event[2]Bit2
|
...
|Event[n]Bit2
ConﬁrmedDTC
CbDTCBit3 = Event[1]Bit3
|
Event[2]Bit3
|
...
|Event[n]Bit3
TestNotCompleted
SinceLastClear
CbDTCBit4 = ( Event[1]Bit4
|
Event[2]Bit4
|
...
|Event[n]Bit4 ) & !
CbDTCBit5
TestFailedSince
LastClear
CbDTCBit5 = Event[1]Bit5
|
Event[2]Bit5
|
...
|Event[n]Bit5
TestNotCompleted
ThisOpera-
tionCycle
CbDTCBit6 = ( Event[1]Bit6
|
Event[2]Bit6
|
...
|Event[n]Bit6 ) & !
CbDTCBit1CbDTC
WarningIndicator
Requested
CbDTCBit7 = Event[1]Bit7
|
Event[2]Bit7
|
...
|Event[n]Bit7
Table 7.2: Calculation of combined status byte
In the table above the following logical operators are used:
• ! = logical negation (NOT)
• | = logical bitwise OR-operation
• & logical bitwise AND-operation
[SWS_Dem_00440] ⌈If the Dem module is requested to clear a combined DTC (re-
fer to Dem_<...>ClearDTC), the Dem module shall clear all related events (refer to
[SWS_Dem_01049] and [SWS_Dem_01050]) ⌋()
[SWS_Dem_01049] ⌈If the Dem module is requested to report the status of a com-
bined DTC (refer e.g. Dem_GetStatusOfDTC or Dem_GetNextFilteredDTC), the cal-
culation of the status byte shall be performed according [SWS_Dem_00441]. ⌋()
[SWS_Dem_01050] ⌈Each time the status of an event is updated, the combined
DTC status shall be calculated. If the combined DTC status has changed the rel-
evant callbacks shall be invoked; refer to [SWS_Dem_00284], [SWS_Dem_00986],
[SWS_Dem_00987] and [SWS_Dem_00828]. ⌋()
102 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 103 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00672] ⌈The fault detection counter of the combined DTC shall be the
maximum fault detection counter value of the sub-events. ⌋()
Note:
The
combined
fault
detection
counter
value
is
required
for
Dem_DcmGetNextFilteredDTCAndFDC (in UDS Service 0x19 14).
[constr_6103] ⌈In case the event combination is disabled, it is not allowed to
reference from multiple events to the same dtc. ⌋()
7.6.5.1
Combination On Storage
The following section describes the behavior of the Dem module in case the combina-
tion on storage is conﬁgured.
[SWS_Dem_00163] ⌈If the Dem module is requested to support combination on stor-
age, the DTC status bit transitions of the combined DTC (refer [SWS_Dem_00441])
shall be used as trigger source for the allocation of the event memory entry, as
well as the collection or update of its related data (freeze frames or extended data
records). ⌋(SRS_Diag_04073)
[SWS_Dem_01051] ⌈For combination on storage, the event which allocated (or re-
allocate) the event memory entry shall be the only event, which has the conﬁrmed
bit set. ⌋(SRS_Diag_04073)
[SWS_Dem_01052] ⌈For combination on storage, an event that cannot set the con-
ﬁrmed bit due to [SWS_Dem_01051] shall still generate warningIndicatorOnCriteria
according to [SWS_Dem_00501]. ⌋(SRS_Diag_04073)
[SWS_Dem_01053] ⌈If the Dem module is requested to support combination on stor-
age, the aging shall be calculated based on the combined DTC status (refer to
[SWS_Dem_00408]) ⌋(SRS_Diag_04073)
[SWS_Dem_00442] ⌈If a combined DTC (combination on storage) is aged,
the Dem module shall remove this event memory entry and reset the status
bytes of all sub-events according to [SWS_Dem_00823], [SWS_Dem_00824] and
[SWS_Dem_00498]. ⌋(SRS_Diag_04073, SRS_Diag_04133)
[SWS_Dem_00443] ⌈If a combined DTC (combination on storage) is displaced,
the Dem module shall remove this event memory entry and reset the status
bytes of all sub-events according to [SWS_Dem_00409] and [SWS_Dem_01186].
⌋(SRS_Diag_04118)
7.6.5.2
Combination On Retrieval
The section below describes the behavior of combination on retrieval.
[SWS_Dem_00539] ⌈If the Dem module is requested to support combination on
retrieval , the status bit transition of each event shall trigger the collection, update
103 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 104 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
and storage of the related data (freeze frame / extended data). ⌋(SRS_Diag_04073,
SRS_Diag_04096)
[SWS_Dem_00540] ⌈If the Dem module is requested to report data of a combined
DTC (combination on retrieval ), the Dem module shall return the event related data of
all assigned events. ⌋()
[SWS_Dem_00541] ⌈Aging of each event of a combined DTC (combination on
retrieval ) shall be processed individually according to [SWS_Dem_00493] and
[SWS_Dem_00498]. ⌋(SRS_Diag_04073)
[SWS_Dem_00542] ⌈For combination on retrieval, the displacement algorithm
for
each
event
of
a
combined DTC
shall
be
treated
individually
(refer
to
[SWS_Dem_00408]). ⌋()
7.6.6
Enable and storage conditions of diagnostic events
In certain cases, the event retention depends on parameters, which are available on
operation system level. These parameters are combined to groups and deﬁne a certain
number of checks (e.g. correct voltage range) before the event report is accepted or the
event gets qualiﬁed. The checks are done by software components. The Dem module
provides the ability to consider the reported result (a speciﬁc condition is fulﬁlled or
not) during the event handling. There are two different types of conditions: enable
conditions and storage conditions.
The strategy how to use the conditions (e.g. suppression of subsequent faults) and
especially the assigning matrix of conditions to the events depends on the OEM.
The enable conditions are deﬁned as a set of parameters, which are assigned to a
speciﬁc condition.
As long as this condition is not fulﬁlled, the event reports (re-
fer to Dem_ReportErrorStatus and Dem_SetEventStatus) are not valid and there-
fore will not be accepted.
It has no impact on Dem_ResetEventDebounceStatus,
Dem_ResetEventStatus and Dem_<...>ClearDTC. A similar functionality is used for
the function inhibition. In contrast to the mutual exclusion matrix of the FiM, which is
based on events, the enable conditions are based on system parameters (e.g. ignition
status, local voltage).
The storage conditions are deﬁned as a set of parameters, which are assigned to a
speciﬁc condition. As long as this condition is not fulﬁlled, the Dem module does not
store the event to the event memory.
The following requirements introduce the handling of the enable conditions.
[SWS_Dem_00202] ⌈If the Dem module is requested to support enable conditions, the
Dem module shall provide the API Dem_SetEnableCondition (refer to chapter 8.3.3.18)
receiving the current status (condition fulﬁlled or not) of a speciﬁc enable condition.
⌋(SRS_Diag_04095)
104 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 105 -->

| DemEventParameter : EcucParamConfContainerDef   | +reference |            | DemEnableConditionGroupRef : EcucReferenceDef |
| ----------------------------------------------- | ---------- | ---------- | --------------------------------------------- |
|                                                 |            | +reference |                                               |
| upperMultiplicity = 65535 lowerMultiplicity = 1 |            |            | lowerMultiplicity = 0 upperMultiplicity = 1   |

| DemGeneral :EcucParamConfContainerDef       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |                                                |     |            | DemEnableConditionRef : EcucReferenceDef       |
| ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- | --- | ---------- | ---------------------------------------------- |
|                                             |                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |                                                |     | +reference |                                                |
| upperMultiplicity = 1 lowerMultiplicity = 1 | upperMultiplicity = 255 lowerMultiplicity = 1 lowerMultiplicity = 0 upperMultiplicity = 255 +destination DemEnableCondition : DemEnableConditionId : EcucParamConfContainerDef EcucIntegerParamDef +parameter upperMultiplicity = 255 max = 255 lowerMultiplicity = 0 min = 0 lowerMultiplicity = 1 +subContainer upperMultiplicity = 1 symbolicNameValue = true DemEnableConditionStatus : +parameter EcucBooleanParamDef lowerMultiplicity = 1 upperMultiplicity = 1 |                                                |     |            | lowerMultiplicity = 1 upperMultiplicity = 255  |
|                                             |                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | DemEnableCondition : EcucParamConfContainerDef |     |            |                                                |
|                                             |                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | upperMultiplicity = 255 lowerMultiplicity = 0  |     |            |                                                |
|                                             |                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |                                                |     |            |                                                |
|                                             |                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |                                                |     |            | DemEnableConditionStatus : EcucBooleanParamDef |
|                                             |                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |                                                |     | +parameter |                                                |
|                                             |                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |                                                |     |            | lowerMultiplicity = 1 upperMultiplicity = 1    |

|               | DemEnableConditionGroup : EcucParamConfContainerDef |
| ------------- | --------------------------------------------------- |
| +subContainer |                                                     |
|               | upperMultiplicity = 255 lowerMultiplicity = 0       |

|            | DemEnableConditionId : EcucIntegerParamDef                                             |
| ---------- | -------------------------------------------------------------------------------------- |
| +parameter | max = 255 min = 0 lowerMultiplicity = 1 upperMultiplicity = 1 symbolicNameValue = true |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00446] ⌈If the Dem module is requested to support enable conditions,
the Dem module shall provide the ability to assign one enable condition group (refer to
DemEnableConditionGroup), which includes one or several enable conditions (refer to
DemEnableCondition) to a speciﬁc event. ⌋(SRS_Diag_04095)
Note: The enable condition groups are introduced to improve the conﬁguration method-
ology of the Dem module. If a signiﬁcant number of events depend always on the same
enable conditions, it is less effort to select one of the deﬁned enable condition groups
instead of assigning several enable conditions to each of those events.
[SWS_Dem_00447] ⌈If the Dem module is requested to support enable condi-
tions, the Dem module shall check the assigned enable conditions after the diag-
nostic monitor reports an event (passed/failed or pre-passed/pre-failed, refer to APIs
Dem_ReportErrorStatus and Dem_SetEventStatus)). ⌋(SRS_Diag_04095)
[SWS_Dem_00449] ⌈If one enable condition is not fulﬁlled, all status reports from
SWCs (Dem_SetEventStatus)) and BSW modules (Dem_ReportErrorStatus) for those
events being assigned to this condition shall be ignored (no change of UDS DTC status
byte) by the Dem. ⌋(SRS_Diag_04095)
Note: In case of Dem-internal debouncing the related fault detection counter will be
frozen or reset (refer to chapter Figure 29 and Figure 32).
[SWS_Dem_00450]
⌈
If
all
event-speciﬁc
enable
conditions
are
fulﬁlled,
all
status
reports
from
SW-Cs
(Dem_SetEventStatus))
and
BSW
modules
(Dem_ReportErrorStatus) for those events being assigned to these conditions
shall be accepted by the Dem from this point in time on. ⌋(SRS_Diag_04095)
DemGeneral :EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemEnableCondition :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemEnableConditionId :
EcucIntegerParamDef
max = 255
min = 0
lowerMultiplicity = 1
upperMultiplicity = 1
symbolicNameValue = true
DemEnableConditionRef :
EcucReferenceDef
lowerMultiplicity = 1
upperMultiplicity = 255
DemEnableConditionStatus :
EcucBooleanParamDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemEnableConditionGroup :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemEnableConditionGroupRef :
EcucReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
+reference
+parameter
+parameter
+destination
+subContainer
+subContainer
+destination
+reference
Figure 7.36: Enable condition assignment conﬁguration
The following requirements introduce the handling of the storage conditions.
105 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 106 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00543] ⌈If the Dem module is requested to support storage condi-
tions, the Dem module shall provide the API Dem_SetStorageCondition (refer to chap-
ter 8.3.3.19) receiving the current status (condition fulﬁlled or not) of a speciﬁc storage
condition. ⌋(SRS_Diag_04095)
[SWS_Dem_00453] ⌈If the Dem module is requested to support storage conditions,
the Dem module shall provide the ability to assign one storage condition group (refer to
DemStorageConditionGroup), which includes one or several storage conditions (refer
to DemStorageConditionGroup) to a speciﬁc event. ⌋(SRS_Diag_04095)
Note:
The storage condition groups are introduced to improve the conﬁguration
methodology of the Dem module. If a signiﬁcant number of events depend always on
the same storage conditions, it is less effort to select one of the deﬁned storage condi-
tion groups instead of assigning several storage conditions to each of those events.
[SWS_Dem_00455] ⌈If the Dem module is requested to support storage conditions,
the Dem module shall check the assigned storage conditions after the event gets qual-
iﬁed as failed (UDS DTC status bit 0 changes from 0 to 1). ⌋(SRS_Diag_04095)
[SWS_Dem_00458] ⌈If one storage condition is not fulﬁlled and no respective event
memory entry exists, the Dem module shall not enter the reported event into the
event memory. ⌋(SRS_Diag_04095)
[SWS_Dem_00591] ⌈If one storage condition is not fulﬁlled and a respective event
memory entry exists, the Dem module shall not update the event memory of the
reported event. ⌋(SRS_Diag_04095)
[SWS_Dem_00459] ⌈If all event-speciﬁc storage conditions are fulﬁlled, the Dem mod-
ule shall permit the storage of the reported event. ⌋(SRS_Diag_04095)
106 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 107 -->

| DemGeneral : EcucParamConfContainerDef      |               | DemStorageCondition : EcucParamConfContainerDef |                                                                                                                  |            | DemStorageConditionId :EcucIntegerParamDef                |
| ------------------------------------------- | ------------- | ----------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ---------- | --------------------------------------------------------- |
| upperMultiplicity = 1 lowerMultiplicity = 1 |               | upperMultiplicity = 255 lowerMultiplicity = 0   | +parameter symbolicNameValue = true min = 0 max = 255 DemStorageConditionStatus : +parameter EcucBooleanParamDef |            | symbolicNameValue = true min = 0 max = 255                |
|                                             |               |                                                 |                                                                                                                  |            | DemStorageConditionStatus : EcucBooleanParamDef           |
|                                             | +subContainer |                                                 |                                                                                                                  | +parameter |                                                           |
|                                             |               |                                                 | upperMultiplicity = 1 lowerMultiplicity = 1 DemStorageConditionReplacementEventRef : +reference EcucReferenceDef |            | upperMultiplicity = 1 lowerMultiplicity = 1               |
|                                             |               |                                                 |                                                                                                                  |            | DemStorageConditionReplacementEventRef : EcucReferenceDef |
|                                             |               |                                                 |                                                                                                                  |            | lowerMultiplicity = 0 upperMultiplicity = 1               |

|               | DemStorageConditionGroup : EcucParamConfContainerDef |
| ------------- | ---------------------------------------------------- |
| +subContainer |                                                      |
|               |                                                      |
|               | upperMultiplicity = 255 lowerMultiplicity = 0        |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemGeneral :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemStorageConditionId :EcucIntegerParamDef
symbolicNameValue = true
min = 0
max = 255
DemStorageCondition :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemStorageConditionStatus :
EcucBooleanParamDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemStorageConditionRef :
EcucReferenceDef
lowerMultiplicity = 1
upperMultiplicity = 255
DemStorageConditionGroup :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemStorageConditionGroupRef :
EcucReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
DemStorageConditionReplacementEventRef :
EcucReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 1
+reference
+destination
+destination
+reference
+destination
+parameter
+parameter
+reference
+subContainer
+subContainer
Figure 7.37: Storage condition assignment conﬁguration
[SWS_Dem_01085] ⌈For each storage condition a replacement event may be de-
ﬁned (see DemStorageConditionReplacementEventRef). This replacement event will
be used as a replacement failure info. ⌋(SRS_Diag_04137)
[SWS_Dem_01086] ⌈When a storage condition is deactivated, the replacement event
shall be set (status FAILED) as soon as a failure is reported and ﬁltered by the storage
condition (storage condition not fulﬁlled). Note: As long as the storage condition is not
fulﬁlled and no event assigned to the storage condition reports FAILED, the replace-
ment event shall not be set. ⌋(SRS_Diag_04137)
[SWS_Dem_01087]
⌈
The
replacement
error
has
an
EventStatus
(Dem_UdsStatusByteType) as every other event. ⌋(SRS_Diag_04137)
[SWS_Dem_01088] ⌈The status/behavior of the ﬁltered event (ﬁltered by the storage-
condition) is not affected by the replacement event (meaning: the failure which is ﬁl-
107 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 108 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
tered by the storage condition behaves identical in case of having a replacement event
or in case of NOT having a replacement event conﬁgured for the storage condition).
⌋(SRS_Diag_04137)
[SWS_Dem_01089] ⌈The replacement event is reset (status PASSED), when the stor-
age condition is fulﬁlled (on enabling the storage condition). ⌋(SRS_Diag_04137)
[SWS_Dem_01090] ⌈constraints for the replacement event:
• must not be mapped to an storage condition
• must not be conﬁgured to use debouncing
• must not have an InitMForE callback/ clearEventAllowed
• must not be conﬁgured for enableConditions
• must be conﬁgured as DEM_EVENT_KIND_BSW
⌋(SRS_Diag_04137)
[SWS_Dem_01091] ⌈Dem_ReportErrorStatus shall ignore the replacement event.
⌋(SRS_Diag_04137)
7.6.7
Event related data
‘Event related data’ are additional data, e.g. sensor values or time stamp/mileage,
which are stored in case of an event. ISO-14229-1[1] deﬁnes two different types of
event related data: snapshot data (freeze frames) and extended data. The number or
sets of stored event related data are strongly OEM / failure speciﬁc and are therefore
conﬁgurable. This data is provided by SW-C or other BSW modules.
[SWS_Dem_00796] ⌈Each event memory entry shall support the capability to
store the conﬁgured ‘Event related data’ (freeze frame data (DTCSnapshot) or DTCEx-
tendedData according to chapter 7.6.7.4). ⌋(SRS_Diag_04074)
Note: The presence of a Conﬁrmed DTC status does not necessarily mean that ‘Event
related data’ is available as well.
The Dem module is not in charge of validity of event related data. Time consistency of
event related data is depending on data source and storage time.
The Dem module provides a conﬁguration table to combine event related data (freeze
frames & extended data) with a speciﬁc DTC number, etc. (refer to chapter 7.6.7.4).
Note: This does not deﬁne a speciﬁc implementation (e.g. look-up table, matrix, etc.).
Furthermore it relates to the link between the conﬁgured data. An event is character-
ized by its event Id, DTC value, conﬁgured freeze frames and extended data records,
etc.
108 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 109 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.6.7.1
Storage of freeze frame data
[SWS_Dem_00039] ⌈The Dem module shall support event-speciﬁc freeze frame stor-
age. ⌋(SRS_Diag_04074)
In general, there are two options for freeze frame conﬁguration: (1) Non-emission re-
lated freeze frames are conﬁgured speciﬁc to one particular event. The freeze frame
records can be addressed by using relative numbers (calculated or conﬁgured), so
the record numbers are unique to an event (not globally). (2) Emission related freeze
frames are conﬁgured globally for a particular ECU (OBD legislation requires one sin-
gle freeze frame class only). The freeze frame record can be addressed per event by
using the value 0x00.
[SWS_Dem_00040] ⌈The Dem module shall support the storage of one or several
DIDs per freeze frame record assigned by conﬁguration (refer to DemFreezeFrame-
Class). ⌋(SRS_Diag_04074)
Note: A freeze frame is represented as a list of DIDs (refer to DemDidClass ) or PIDs
(refer to DemPidClass).
Note: Due to implementation reasons, the Dem usually needs to reserve memory for
the maximum freeze frame size multiplied by the number of freeze frames.
[SWS_Dem_00337] ⌈If the Dem module uses calculated record numbers (refer
to DemTypeOfFreezeFrameRecordNumeration), the Dem module shall be capable
to store the conﬁgured number of freeze frames (refer to DemMaxNumberFreeze-
FrameRecords). ⌋(SRS_Diag_04127)
[SWS_Dem_00581] ⌈If the Dem module uses calculated record numbers, the Dem
module shall numerate the event-speciﬁc freeze frame records consecutively starting
by 1, based on their chronological order. ⌋(SRS_Diag_04127)
[SWS_Dem_00582] ⌈If the Dem module uses dedicated, conﬁgured record numbers
(refer to DemTypeOfFreezeFrameRecordNumeration), the Dem module shall be capa-
ble to store per event memory entry all conﬁgured freeze frame records for this
particular event (refer to DemFreezeFrameRecNumClassRef ). ⌋(SRS_Diag_04074)
[SWS_Dem_00797] ⌈If the FreezeFrame uses dedicated, conﬁgured record num-
bers (refer to DemFreezeFrameRecNumClassRef) and an event memory entry ex-
ists, the Dem module shall capture the FreezeFrame on the conﬁgured trigger (re-
fer to DemFreezeFrameRecordTrigger) and store it to the event memory entry.
⌋(SRS_Diag_04127)
In case, the storage trigger was not able to allocate an event memory entry (due
to event retention) there might meanwhile the possibility (due to aging) to have suit-
able memory entries Therefore the FreezeFrame trigger should try again to allocate an
event memory entry.
[SWS_Dem_00798] ⌈If the FreezeFrame uses dedicated, conﬁgured record num-
bers (refer to DemFreezeFrameRecNumClassRef) and no event memory en-
try exists, the Dem module shall ﬁrst try to allocate an event memory entry
109 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 110 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
as described in
[SWS_Dem_00783],
[SWS_Dem_00784],
[SWS_Dem_00785]
and
[SWS_Dem_00786].
Afterwards requirement
[SWS_Dem_00797] applies.
⌋(SRS_Diag_04127)
[SWS_Dem_00799]
⌈
If
the
DemFreezeFrameRecordTrigger
is
set
to
DEM_TRIGGER_ON_FDC_THRESHOLD,
the
FreezeFrame
shall
be
captured
(as allowed by
[SWS_Dem_00797]) each time the conﬁgured FDC threshold (re-
fer to DemEventMemoryEntryFdcThresholdStorageValue is reached (by a positive
increment), but at most once per operation cycle. ⌋(SRS_Diag_04127)
[SWS_Dem_01068]
⌈
If
the
DemFreezeFrameRecordTrigger
is
set
to
DEM_TRIGGER_ON_FDC_THRESHOLD
and
the
event
reports
DEM_EVENT_STATUS_FDC_THRESHOLD_REACHED (monitor-internal debounced
event), the FreezeFrame shall be captured (refer [SWS_Dem_00797]), but at most
once per operation cycle. ⌋(SRS_Diag_04127)
[SWS_Dem_00800]
⌈
If
the
DemFreezeFrameRecordTrigger
is
set
to
DEM_TRIGGER_ON_TEST_FAILED, the FreezeFrame shall be captured (as al-
lowed by [SWS_Dem_00797]) each time the TestFailed UDS DTC status bit 0 is set
(changing from 0 to 1). ⌋(SRS_Diag_04127)
[SWS_Dem_00801]
⌈
If
the
DemFreezeFrameRecordTrigger
is
set
to
DEM_TRIGGER_ON_PENDING, the FreezeFrame shall be captured (as allowed
by [SWS_Dem_00797]) each time the Pending UDS DTC status bit 2 is set (changing
from 0 to 1). ⌋(SRS_Diag_04127)
[SWS_Dem_00802]
⌈
If
the
DemFreezeFrameRecordTrigger
is
set
to
DEM_TRIGGER_ON_CONFIRMED, the FreezeFrame shall be captured (as al-
lowed by [SWS_Dem_00797]) each time the Conﬁrmed UDS DTC status bit 3 is set
(changing from 0 to 1). ⌋(SRS_Diag_04127)
[SWS_Dem_00803] ⌈If the FreezeFrame uses dedicated, conﬁgured record numbers
(refer to DemFreezeFrameRecNumClass) and DemFreezeFrameRecordUpdate is set
to DEM_UPDATE_RECORD_NO, the FreezeFrame shall be stored only if the Freeze-
Frame is currently not stored in this event memory entry. ⌋(SRS_Diag_04127)
[SWS_Dem_00804] ⌈If the FreezeFrame uses dedicated, conﬁgured record numbers
(refer to DemFreezeFrameRecNumClass) and DemFreezeFrameRecordUpdate is set
to DEM_UPDATE_RECORD_YES, the FreezeFrame shall be updated with each trig-
ger (refer to DemFreezeFrameRecordTrigger). ⌋(SRS_Diag_04127)
[SWS_Dem_00461]
⌈
If
the
conﬁguration
parameter
De-
mEnvironmentDataCapture
(refer
to
DemGeneral)
is
set
to
DEM_CAPTURE_ASYNCHRONOUS_TO_REPORTING,
event-speciﬁc
freeze
frame data shall be captured latest in the next cycle of the Dem_MainFunction.
⌋(SRS_Diag_04127)
[SWS_Dem_00805]
⌈
If
the
conﬁguration
parameter
De-
mEnvironmentDataCapture
(refer
to
DemGeneral)
is
set
to
DEM_CAPTURE_SYNCHRONOUS_TO_REPORTING,
event-speciﬁc
freeze
110 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 111 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
frame data shall be captured within the reporting function (i.e. in the context of the
SetEventStatus/ReportErrorStatus function). ⌋(SRS_Diag_04127)
Note: [SWS_Dem_00461] and [SWS_Dem_00805] does not apply if a pre-stored
freeze frame is available; see also SWS_Dem_00464.
[SWS_Dem_01081]
⌈
If
the
conﬁguration
parameter
De-
mEnvironmentDataCapture
(refer
to
DemGeneral)
is
set
to
DEM_CAPTURE_ASYNCHRONOUS_TO_REPORTING,
event-speciﬁc
extended
data
shall
be
captured
latest
in
the
next
cycle
of
the
Dem_MainFunction.
⌋(SRS_Diag_04127)
[SWS_Dem_01082]
⌈
If
the
conﬁguration
parameter
De-
mEnvironmentDataCapture
(refer
to
DemGeneral)
is
set
to
DEM_CAPTURE_SYNCHRONOUS_TO_REPORTING,
event-speciﬁc
extended
data shall be captured within the reporting function (i.e.
in the context of the
SetEventStatus/ReportErrorStatus function). ⌋(SRS_Diag_04127)
If DemEnvironmentDataCapture is equal to DEM_CAPTURE_SYNCHRONOUS_TO
_REPORTING, a queue could be used to store the environment data until the data is
transferred to the event memory. To not loose any reporting, the queue size needs
to be conﬁgured to store all reporting between two cycles of Dem_MainFunction.
[SWS_Dem_01083]
⌈
If
DemEnvironmentDataCapture
is
equal
to
DEM_CAPTURE_SYNCHRONOUS_TO_REPORTING,
the
Dem
module
shall
queue the environmental data from the reporting (see [SWS_Dem_00805] and
[SWS_Dem_01082]) till the next call of the Dem_MainFunction.
The Dem shall at
minimum queue the conﬁgured size (refer DemMaxNumberEventEntryEventBuffer). In
case the queue is full, the reporting function shall return E_NOT_OK (SetEventStatus)
or ignore the reporting (ReportErrorStatus). ⌋(SRS_Diag_04127)
[SWS_Dem_00261] ⌈The Dem module shall use the C-callback ReadDataElement (re-
fer to chapter 8.4.3.3.4) respectively the operation ReadData of the interface DataSer-
vices_<Data> (refer to chapter 8.6.2.13) to collect all conﬁgured data elements of the
respective freeze frame. ⌋()
[SWS_Dem_00806] ⌈The Dem module may invoke the data collection according
[SWS_Dem_00261] from Dem_MainFunction and not within the reporting functions.
Note: To ensure a synchronous data collection the prestore freeze frame feature should
be used. ⌋(SRS_Diag_04127)
[SWS_Dem_00463] ⌈If the SW-C or BSW module cannot not provide the re-
quested data (ReadDataElement returns other than E_OK), the Dem shall ﬁll
the missing data with the padding value 0xFF, reports the development er-
ror DEM_E_NODATAAVAILABLE to the Det and continues its normal operation.
⌋(SRS_Diag_04085)
[SWS_Dem_00585] ⌈If the Dem module uses calculated record numbers, and if
more than one freeze frame record is conﬁgured for a speciﬁc event, and this
111 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 112 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
event is updated in the event memory, and all available freeze frame record slots
for this event are occupied, the Dem module shall update the most recent record.
⌋(SRS_Diag_04074)
Note: The ﬁrst freeze frame record slot will always represent the ﬁrst occurrence.
7.6.7.2
Pre-storage of freeze frame data
The pre-storage of freeze frames can be used for events with highly volatile freeze
frame data. With the ﬁrst indication of the appearance of a speciﬁc event, even if the
event is not yet de-bounced or qualiﬁed, the freeze frame data is captured (e.g. be-
cause of rapid changing of event related data during running failure monitoring phase).
The pre-stored freeze frame functionality is used by monitors.
[SWS_Dem_00002] ⌈The Dem module shall provide the conﬁguration parameter
DemFFPrestorageSupported (refer to DemEventParameter) to enable or disable pre-
storage handling of freeze frames per event. ⌋(SRS_Diag_04127)
Note: If DemMaxNumberPrestoredFF (refer to DemGeneral) is set to 0, DemFF-
PrestorageSupported can not be enabled for any DTC.
[SWS_Dem_00334] ⌈If any event is conﬁgured to use pre-storage of freeze frames
(refer to DemFFPrestorageSupported), the Dem module shall provide the API
Dem_PrestoreFreezeFrame and Dem_ClearPrestoredFreezeFrame. Otherwise they
are not provided. ⌋(SRS_Diag_04127)
[SWS_Dem_00189]
⌈
The
Dem
module
shall
provide
the
API
Dem_PrestoreFreezeFrame to capture the pre-storage data of an event-speciﬁc
freeze frame regardless of the UDS DTC status bit changes.⌋(SRS_Diag_04074)
Note: If a request to prestore a freeze frame (Dem_PrestoreFreezeFrame) is inter-
rupted by reporting an event status (Dem_SetEventStatus/Dem_ReportErrorStatus) or
a call to Dem_ClearPrestoredFreezeFrame of the same EventId the detailed behavior
is implementation speciﬁc. The freeze frame which is requested to be prestored
might be used immediately or might be stored and used with next upcoming event
report or vice versa.
[SWS_Dem_00807] ⌈The capture (sampling) of data (using
[SWS_Dem_00261])
shall be synchronous in the call of Dem_PrestoreFreezeFrame. ⌋(SRS_Diag_04074)
[SWS_Dem_00808] ⌈The API Dem_PrestoreFreezeFrame shall return E_NOT_OK if
no memory is available (see DemMaxNumberPrestoredFF). ⌋(SRS_Diag_04127)
[SWS_Dem_00464] ⌈If a pre-stored freeze frame is available, the Dem module
shall use the data of the pre-stored freeze frame instead of the current data at the
point in time when the event related date is captured (refer to [SWS_Dem_00461].
⌋(SRS_Diag_04074)
112 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 113 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00969] ⌈The pre-stored freeze frame shall be released after the data
event has been stored (event retention was successfull) or discarded (event retention
failed). ⌋(SRS_Diag_04074)
[SWS_Dem_00191] ⌈If no pre-stored freeze frame is available, the Dem mod-
ule shall behave according to chapter 7.6.7.1 Storage of freeze frame data.
⌋(SRS_Diag_04074)
Note: The captured data while using pre-stored freeze frames can differ from the data,
which is collected using the UDS DTC status bit transitions as a trigger.
Note: To ensure absence of reaction to stored freeze frames of qualiﬁed events an
additional freeze frame buffer should be used. Due to restrictions in hardware usage,
the amount of possible entries can be restricted. Therefore, a replacement strategy
could be required.
Figure 7.38: Example to use Dem_PrestoreFreezeFrame to prestore freeze frame data
[SWS_Dem_00050]
⌈
The
Dem
module
shall
provide
the
API
Dem_ClearPrestoredFreezeFrame to release the pre-stored freeze frame for the
speciﬁc event. ⌋()
[SWS_Dem_00465] ⌈If an event gets qualiﬁed as passed (UDS DTC status bit 0
changes from 1 to 0) the Dem module shall release the pre-stored freeze frame for the
speciﬁc event. ⌋(SRS_Diag_04074)
7.6.7.3
Storage of extended data
An extended data record contains additional information associated to a speciﬁc event
that is not contained in a freeze frame (extended data, e.g. frequency counters, Ag-
ing counters, etc.). According to the DID- or PID-based conﬁguration of freeze
frame data, extended data are divided in extended data records deﬁned by its record
numbers.
[SWS_Dem_00809] ⌈If an event memory entry exists, the Dem module shall
capture the ExtendedDataRecord on the conﬁgured trigger (refer to DemExtended-
DataRecordTrigger) and store it to the event memory entry. ⌋(SRS_Diag_04127)
113 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 114 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
In case, the storage trigger was not able to allocate an event memory entry (due to
event retention) there might meanwhile the possibility (due to aging) to have suitable
memory entries Therefore the ExtendedDataRecord trigger should try again to allocate
an event memory entry.
[SWS_Dem_00810] ⌈If no event memory entry exists, the Dem module shall
ﬁrst try to allocate an event memory entry as described in [SWS_Dem_00783],
[SWS_Dem_00784],
[SWS_Dem_00785] and
[SWS_Dem_00786]. Afterwards re-
quirement [SWS_Dem_00809] applies. ⌋(SRS_Diag_04127)
[SWS_Dem_00811]
⌈
If
the
DemExtendedDataRecordTrigger
is
set
to
DEM_TRIGGER_ON_FDC_THRESHOLD, the ExtendedDataRecord shall be cap-
tured (as allowed by
[SWS_Dem_00810]) each time the conﬁgured FDC threshold
(refer to DemEventMemoryEntryFdcThresholdStorageValue is reached (by a positive
increment), but at most once per operation cycle. ⌋(SRS_Diag_04127)
[SWS_Dem_01069]
⌈
If
the
DemExtendedDataRecordTrigger
is
set
to
DEM_TRIGGER_ON_FDC_THRESHOLD
and
the
event
reports
DEM_EVENT_STATUS_FDC_THRESHOLD_REACHED (monitor-internal debounced
event), the ExtendedDataRecord shall be captured (refer [SWS_Dem_00810]), but at
most once per operation cycle. ⌋(SRS_Diag_04127)
[SWS_Dem_00812]
⌈
If
the
DemExtendedDataRecordTrigger
is
set
to
DEM_TRIGGER_ON_TEST_FAILED, the ExtendedDataRecord shall be captured (as
allowed by [SWS_Dem_00810]) each time the TestFailed UDS DTC status bit 0 is set
(changing from 0 to 1). ⌋(SRS_Diag_04127)
[SWS_Dem_00813]
⌈
If
the
DemExtendedDataRecordTrigger
is
set
to
DEM_TRIGGER_ON_PENDING, the ExtendedDataRecord shall be captured (as
allowed by [SWS_Dem_00810]) each time the Pending UDS DTC status bit 2 is set
(changing from 0 to 1). ⌋(SRS_Diag_04127)
[SWS_Dem_00814]
⌈
If
the
DemExtendedDataRecordTrigger
is
set
to
DEM_TRIGGER_ON_CONFIRMED, the ExtendedDataRecord shall be captured
(as allowed by [SWS_Dem_00810]) each time the Conﬁrmed UDS DTC status bit 3
is set (changing from 0 to 1). ⌋(SRS_Diag_04127)
[SWS_Dem_01070]
⌈
If
the
DemExtendedDataRecordTrigger
is
set
to
DEM_TRIGGER_ON_PASSED, the ExtendedDataRecord shall be captured with
the change of Testfailed UDS status bit 0 is reset (changing from 1 to 0). If no entry
exists, on passed report no new entry shall be created. ⌋(SRS_Diag_04127)
[SWS_Dem_01071]
⌈
If
the
DemExtendedDataRecordTrigger
is
set
to
DEM_TRIGGER_ON_MIRROR, the ExtendedDataRecord shall be captured with
the transfer of the memory entry to the mirror memory. ⌋(SRS_Diag_04127)
[constr_6101] ⌈DemExtendedDataRecordTrigger needs to be conﬁgured. DemEx-
tendedDataRecordTrigger shall always be conﬁgured, except for internal data elements
like occurrence counters. ⌋()
114 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 115 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00815] ⌈If the conﬁguration parameter DemExtendedDataRecordUpdate
is set to DEM_UPDATE_RECORD_NO, the ExtendedDataRecord shall be stored only
if the ExtendedDataRecord is currently not stored in this event memory entry.
⌋(SRS_Diag_04127)
[SWS_Dem_00816] ⌈If the conﬁguration parameter DemExtendedDataRecordUpdate
is set to DEM_UPDATE_RECORD_YES, the ExtendedDataRecord shall be updated
with each trigger (refer to DemExtendedDataRecordTrigger). ⌋(SRS_Diag_04127)
[SWS_Dem_00282] ⌈The Dem module shall use the C-callback ReadDataElement
respectively the operation ReadData of the interface DataServices_<Data> to collect
all conﬁgured data elements which are not typed as internal data elements (refer to
DemInternalDataElementClass) of the respective extended data record. ⌋()
[SWS_Dem_00468] ⌈If an event is stored or updated in the event memory, the Dem
module shall store the collected extended data into the event memory entry. ⌋()
7.6.7.4
Conﬁguration of Event related data
This section describes the conﬁguration of event related data and the access of event
related data from the SW-Cs/BSW modules.
Note: The conﬁguration model follows a ﬂexible conﬁguration process, but does not
imply any explicit implementation.
The event related data of diagnostic events contain none or one set of extended data
records (refer to DemExtendedDataClass), and none or one set of freeze frame records
(refer to DemFreezeFrameClass) with its calculated or conﬁgured record numbers.
Therefore a class-concept is used (refer to Figure 37).
An extended data record, a DID, or a PID can contain one ore more data elements
(refer to DemDataElementClass).
Note: Asynchronous DIDs, as well as DIDs with a variable length are not supported by
the Dem module, and shall therefore not be connected to the Dem.
115 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 116 -->

| DemGeneral :EcucParamConfContainerDef       |                                                 |                                                                                                              |         |                                                          |
| ------------------------------------------- | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | ------- | -------------------------------------------------------- |
| upperMultiplicity = 1 lowerMultiplicity = 1 |                                                 |                                                                                                              |         |                                                          |
|                                             |                                                 |                                                                                                              |         |                                                          |
|                                             | DemDataElementClass : EcucChoiceContainerDef    |                                                                                                              |         |                                                          |
|                                             | lowerMultiplicity = 0 upperMultiplicity = 65535 |                                                                                                              |         |                                                          |
|                                             |                                                 |                                                                                                              |         | DemExternalCSDataElementClass :EcucParamConfContainerDef |
|                                             |                                                 | upperMultiplicity = 1 lowerMultiplicity = 0 DemExternalSRDataElementClass :EcucParamConfContainerDef +choice |         | upperMultiplicity = 1 lowerMultiplicity = 0              |
|                                             |                                                 |                                                                                                              |         | DemExternalSRDataElementClass :EcucParamConfContainerDef |
|                                             |                                                 |                                                                                                              | +choice |                                                          |
|                                             |                                                 | upperMultiplicity = 1 lowerMultiplicity = 0 DemPidDataElementClassRef :EcucReferenceDef +destination         |         | upperMultiplicity = 1 lowerMultiplicity = 0              |
|                                             |                                                 |                                                                                                              |         | DemPidDataElementClassRef :EcucReferenceDef              |
|                                             |                                                 |                                                                                                              |         | lowerMultiplicity = 1 upperMultiplicity = 1              |

|            |                                                                    | +destination |
| ---------- | ------------------------------------------------------------------ | ------------ |
|            | DemDataElementClassRef : EcucReferenceDef                          |              |
| +reference |                                                                    |              |
|            | upperMultiplicity = 255 lowerMultiplicity = 1 requiresIndex = true |              |

|         | DemInternalDataElementClass :EcucParamConfContainerDef |
| ------- | ------------------------------------------------------ |
| +choice |                                                        |
|         | upperMultiplicity = 1 lowerMultiplicity = 0            |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemGeneral :EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemDataElementClass :
EcucChoiceContainerDef
lowerMultiplicity = 0
upperMultiplicity = 65535
DemExtendedDataClass :
EcucParamConfContainerDef
upperMultiplicity = *
lowerMultiplicity = 0
DemFreezeFrameClass :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemDidClass :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemFreezeFrameClassRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemExtendedDataClassRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemExtendedDataRecordClass :
EcucParamConfContainerDef
upperMultiplicity = 253
lowerMultiplicity = 0
DemExtendedDataRecordClassRef :
EcucReferenceDef
upperMultiplicity = 253
lowerMultiplicity = 1
requiresIndex = true
DemDidDataElementClassRef :
EcucReferenceDef
lowerMultiplicity = 1
upperMultiplicity = 255
requiresIndex = true
DemPidDataElementClassRef :EcucReferenceDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemInternalDataElementClass :EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemExternalCSDataElementClass :EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemExternalSRDataElementClass :EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDidClassRef :EcucReferenceDef
lowerMultiplicity = 1
upperMultiplicity = 255
requiresIndex = true
DemDataElementClassRef :
EcucReferenceDef
upperMultiplicity = 255
lowerMultiplicity = 1
requiresIndex = true
+destination
+destination
+choice
+choice
+destination
+destination
+reference
+destination
+choice
+destination
+reference
+reference
+subContainer
+subContainer
+subContainer
+subContainer
+subContainer
+destination
+reference
Figure 7.39: Event related data conﬁguration
A data element is provided from a SW-C or BSW module, or is computed Dem-
internally.
For each external data element a respective require-port (refer to Service Interface
DataServices_<Data>) or C-callback (refer to ReadDataElement) is generated based
on the conﬁguration DemExternalCSDataElementClass and DemExternalSRDataEle-
116 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 117 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
mentClass.
For each internal data element, the respective Dem-internal value is
mapped.
Note: These data elements are typically speciﬁed in a Diagnostic Data Template.
117 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 118 -->

| DemGeneral : EcucParamConfContainerDef        |               |     |         |                                                           |     |               |                                                |
| --------------------------------------------- | ------------- | --- | ------- | --------------------------------------------------------- | --- | ------------- | ---------------------------------------------- |
| upperMultiplicity = 1 lowerMultiplicity = 1   |               |     |         |                                                           |     |               |                                                |
| +subContainer                                 |               |     |         |                                                           |     |               |                                                |
|                                               | +subContainer |     |         |                                                           |     |               |                                                |
| DemDataElementClass : EcucChoiceContainerDef  |               |     |         |                                                           |     |               |                                                |
| lowerMultiplicity = 0 upperMultiplicity = 255 |               |     |         |                                                           |     |               |                                                |
|                                               |               |     |         | DemExternalSRDataElementClass : EcucParamConfContainerDef |     |               |                                                |
|                                               |               |     |         | upperMultiplicity = 1 lowerMultiplicity = 0               |     |               |                                                |
|                                               |               |     | +choice |                                                           |     |               |                                                |
|                                               |               |     |         |                                                           |     |               |                                                |
|                                               |               |     |         |                                                           |     |               | DemSRDataElementClass : EcucChoiceContainerDef |
|                                               |               |     |         |                                                           |     | +subContainer |                                                |
|                                               |               |     |         |                                                           |     |               | lowerMultiplicity = 1 upperMultiplicity = 1    |

|                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | +literal | DEMSIGNIFICANCE :EcucEnumerationLiteralDef |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------------------------------------ |
| _ +literal DEM_M EA cuX c_EF nD uC m_eS rI aN tiC oE n_LL itA erS aT lD_eC fLEAR : +literal DEM_MAX E_cF uD cEC n_uD mU eR rI aN tG io_nC LU iteR rR aE lDN eT f_CYCLE : +literal DEM_EC cY uC cL EE nS u_mS eI rN aC tiE on_LL iA teS rT al_DF eA fILED : +literal DEM_C EY cuC cL EE nS u_mS eIN raC tiE o_nF LI iR teS raT l_DF eA fILED : +literal ED cuE cM E_nF uA mI eL rE aD ti_oC nLY iC teL rE alS e: D f +literal DEMCURRENT FDC :EcucEnumerationLiteralDef |          | _                                          |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | +literal | DEMCURRENT FDC :EcucEnumerationLiteralDef  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |          | _ _                                        |

|            | DemDataElementReadFnc : EcucFunctionNameDef |
| ---------- | ------------------------------------------- |
| +parameter |                                             |
|            | lowerMultiplicity = 0 upperMultiplicity = 1 |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemGeneral :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemDataElementClass :
EcucChoiceContainerDef
lowerMultiplicity = 0
upperMultiplicity = 255
DemInternalDataElementClass :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemExternalCSDataElementClass :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemExternalSRDataElementClass :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDataElementDataSize :
EcucIntegerParamDef
max = 255
min = 1
lowerMultiplicity = 1
upperMultiplicity = 1
DemDataElementDataSize :
EcucIntegerParamDef
max = 255
min = 1
lowerMultiplicity = 1
upperMultiplicity = 1
DemDataElementDataSize :
EcucIntegerParamDef
max = 255
min = 1
lowerMultiplicity = 1
upperMultiplicity = 1
DemInternalDataElement :
EcucEnumerationParamDef
DEM_OCCCTR :EcucEnumerationLiteralDef
DEM_AGINGCTR_UPCNT :
EcucEnumerationLiteralDef
DEM_OVFLIND :EcucEnumerationLiteralDef
DemDataElementUsePort :
EcucBooleanParamDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemDataElementReadFnc :
EcucFunctionNameDef
lowerMultiplicity = 0
upperMultiplicity = 1
DEM_SIGNIFICANCE :EcucEnumerationLiteralDef
DEM_AGINGCTR_DOWNCNT :
EcucEnumerationLiteralDef
DEM_MAX_FDC_SINCE_LAST_CLEAR :
EcucEnumerationLiteralDef
DEM_MAX_FDC_DURING_CURRENT_CYCLE :
EcucEnumerationLiteralDef
DEM_CYCLES_SINCE_LAST_FAILED :
EcucEnumerationLiteralDef
DEM_CYCLES_SINCE_FIRST_FAILED :
EcucEnumerationLiteralDef
DEM_FAILED_CYCLES :
EcucEnumerationLiteralDef
DEM_CURRENT_FDC :EcucEnumerationLiteralDef
DemSRDataElementClass :
EcucChoiceContainerDef
lowerMultiplicity = 1
upperMultiplicity = 1
+parameter
+parameter
+choice
+parameter
+parameter
+choice
+literal
+subContainer
+literal
+literal
+literal
+subContainer
+parameter
+choice
+literal
+literal
+literal
+literal
+literal
+literal
+literal
+parameter
Figure 7.40: Data element conﬁguration
118 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 119 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00469] ⌈The Dem module shall provide the ability to map Dem-internal
data values (e.g. aging counter, occurrence counter) to speciﬁc data element (refer
to DemInternalDataElement in DemDataElementClass)contained in an extended data
records. ⌋(SRS_Diag_04104, SRS_Diag_04134)
Note: If a Dem-internal data element is mapped to e.g. an extended data record (by
conﬁguration), this information can simply be requested by UDS Service ReadDTCIn-
formation - Sub-Service reportDTCExtendedDataRecordByDTCNumber (0x19, 06).
[SWS_Dem_00817] ⌈Internal data elements (refer to DemInternalDataElementClass)
shall not be stored, but the current value shall be used instead. ⌋(SRS_Diag_04127,
SRS_Diag_04134)
Note:
Further
customer-speciﬁc
Dem-internal
data
elements
(according
to
[SWS_Dem_00470]) can have different semantics (e.g. Dem-internal data elements
can freeze a value or provide a current value)
[SWS_Dem_00471] ⌈If the conﬁguration parameter DemInternalDataElement is set
to DEM_OCCCTR, then the Dem-internal value of the occurrence counter (refer to
chapter 7.3.2) shall be mapped to the respective data element. ⌋(SRS_Diag_04127,
SRS_Diag_04134)
[SWS_Dem_00472] ⌈If the conﬁguration parameter DemInternalDataElement is set
to DEM_AGINGCTR_UPCNT or to DEM_AGINGCTR_DOWNCNT, then the Dem-
internal value of the aging counter (refer to chapter 7.6.9) shall be mapped to
the respective data element (based on [SWS_Dem_00643] or [SWS_Dem_00673]).
⌋(SRS_Diag_04134)
[SWS_Dem_00643] ⌈If the data element DEM_AGINGCTR_UPCNT is conﬁgured, the
aging counter mapping shall be based on a count-up mechanism from 0 to DemAg-
ingCycleCounterThreshold (refer to ISO-14229-1[1], Annex D). ⌋(SRS_Diag_04068,
SRS_Diag_04134)
[SWS_Dem_00673] ⌈If the data element DEM_AGINGCTR_DOWNCNT is con-
ﬁgured, the aging counter mapping shall be based on a count-down mecha-
nism from DemAgingCycleCounterThreshold to 0 (refer to ISO-14229-1[1], Annex D).
⌋(SRS_Diag_04076, SRS_Diag_04134)
[SWS_Dem_01043] ⌈If DemAgingAllowed is set to ‘false’ the internal data element
DEM_AGINGCTR_DOWNCNT shall be DemAgingCycleCounterThreshold if conﬁg-
ured or ‘255’. ⌋(SRS_Diag_04134)
[SWS_Dem_01044] ⌈If Dem DemAgingAllowed is set to ‘false’ the internal data ele-
ment DEM_AGINGCTR_UPCNT shall be ‘0’. ⌋(SRS_Diag_04134)
[SWS_Dem_00473] ⌈If the conﬁguration parameter DemInternalDataElement is set to
DEM_OVFLIND, then the Dem-internal value of the overﬂow indication (refer to chap-
ter 7.6.2.3) shall be mapped to the respective data element as boolean (0 = False, 1 =
True). ⌋(SRS_Diag_04134)
119 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 120 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00592] ⌈If the conﬁguration parameter DemInternalDataElement is set
to DEM_SIGNIFICANCE, then the (static) Dem-internal value of the DTC signiﬁcance
(refer to chapter 7.4.6) shall be mapped to the respective data element with 0 = OC-
CURRENCE and 1 = FAULT. ⌋(SRS_Diag_04134)
[SWS_Dem_01084] ⌈If the conﬁguration parameter DemInternalDataElement is set
to DEM_CURRENT_FDC, then the Dem-internal value of the current fault detection
counter (refer to subsubsection 7.6.3.4 and subsubsection 7.6.3.5) shall be mapped
to the respective data element with the following value-translation:
[0..127]->[0x00..0x7F] and [-1..-128]->[0xFF..0x80]. ⌋(SRS_Diag_04134)
[SWS_Dem_00818] ⌈If the conﬁguration parameter DemInternalDataElement is set to
DEM_MAX_FDC_SINCE_LAST_CLEAR, then the Dem-internal value of the maximum
Fault Detection Counter sincle last clear (refer to chapter 7.6.3.7) shall be mapped to
the respective data element. ⌋(SRS_Diag_04068, SRS_Diag_04134)
[SWS_Dem_00819] ⌈If the conﬁguration parameter DemInternalDataElement is set
to DEM_MAX_FDC_DURING_CURRENT_CYCLE, then the Dem-internal value of
the maximum Fault Detection Counter during current operation cycle (refer to chap-
ter 7.6.3.7) shall be mapped to the respective data element.
⌋(SRS_Diag_04127,
SRS_Diag_04134)
[SWS_Dem_00820] ⌈If the conﬁguration parameter DemInternalDataElement is set
to DEM_CYCLES_SINCE_LAST_FAILED, then the Dem-internal value of the opera-
tion cycle counter since last failed (refer to chapter 7.6.9.1) shall be mapped to the
respective data element. ⌋(SRS_Diag_04127, SRS_Diag_04134)
[SWS_Dem_00821] ⌈If the conﬁguration parameter DemInternalDataElement is set
to DEM_CYCLES_SINCE_FIRST_FAILED, then the Dem-internal value of the oper-
ation cycle counter since ﬁrst failed (refer to chapter 7.6.9.2) shall be mapped to the
respective data element. ⌋(SRS_Diag_04104, SRS_Diag_04134)
[SWS_Dem_00822] ⌈If the conﬁguration parameter DemInternalDataElement is set
to DEM_FAILED_CYCLES, then the Dem-internal value of the failed operation cy-
cle counter (refer to chapter 7.6.9.3) shall be mapped to the respective data element.
⌋(SRS_Diag_04079, SRS_Diag_04134)
The Dem module may be extended with further speciﬁc Dem-internal data elements,
if a speciﬁc conﬁguration requires particular data values, which are computed Dem-
internally.
[SWS_Dem_00470] ⌈If the Dem module implements customer-speciﬁc Dem-internal
data elements, the conﬁguration parameter DemInternalDataElement shall be ex-
tended with the respective enumeration values. ⌋(SRS_Diag_04134)
Note: The computation of any Dem-internal data value, which is not conﬁgured as data
element, can be discarded (if it is not necessary for other internal behavior handling).
[SWS_Dem_01045] ⌈If the conﬁguration parameter DemInternalDataElement is set
to DEM_CURRENT_FDC, then the fault detection counter (refer to chapter 7.6.3) shall
be mapped to the respective data element. ⌋(SRS_Diag_04134)
120 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 121 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00918] ⌈The Dem shall treat the non-integer data type uint8[n] either like
an integer data type of the matching size or leave the contents uninterpreted in case
the Dem_DataEndianness is conﬁgured to OPAQUE. ⌋()
[SWS_Dem_00919] ⌈The Dem shall interpret opaque data as uint8[n] and shall always
map it to an n-bytes sized signal. ⌋()
Note: For opaque data endianness, conversion has to be conﬁgured to OPAQUE.
[SWS_Dem_00920] ⌈The Dem shall extend the endianness conversion deﬁned in [17]
Chapter 2.4 to signed data types. ⌋()
Note: In [17] Chapter 2.4 deﬁnes the endianness conversion for unsigned data types.
7.6.7.5
Notiﬁcation of data changes
The Dem module shall notify other SW-Cs / BSW modules about updates of the event
related data in the event memory (refer to chapter 8.4.3.3.2 EventDataChanged).
An update of the event related data occurs every time, a new event memory entry
is done or an existing is updated.
Note: The Dem does not evaluate the return value (e.g. if other than E_OK) of this
callback function.
Note: The conﬁguration container DemCallbackEventDataChanged (in DemEventPa-
rameter) is used to specify the related port or c-callback per event.
[SWS_Dem_00475] ⌈If ’event related data’ of an ’event memory entry’ is added
or updated (triggering the collection of new ’event related data’) AND notiﬁcations
on data changes are conﬁgured via ’DemCallbackEventDataChanged’ AND the Dem-
DataElementClass of the ’event related data’ is of type ’DemExternalCSDataElement-
Class’ or ’DemExternalSRDataElementClass’, the Dem shall trigger these conﬁgured
event-speciﬁc notiﬁcations as well as the general notiﬁcation ’GeneralCallbackEvent-
DataChanged’. ⌋()
Note: Deleted, displaced or aged ’event memory entries’ do not trigger EventDat-
aChanged callbacks.
Note: ’event related data’ of type DemInternalDataElementClass do not trigger Event-
DataChanged callbacks.
[SWS_Dem_01062] ⌈The functions Dem_GetEventExtendedDataRecordEx and
Dem_GetEventFreezeFrameDataEx shall consider only primary and user deﬁned
memory. ⌋()
Note: The origin of the Event can be derived from the EventId (DemMemoryDestina-
tionRef).
[SWS_Dem_00479] ⌈The function Dem_GetEventFreezeFrameDataEx shall re-
port the data of the DID (deﬁned by parameter DataId) in the requested freeze
121 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 122 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
frame record (deﬁned by parameter RecordNumber, except RecordNumber equal
0xFF) of the requested diagnostic event (EventId).
If the RecordNumber is
equal to 0xFF and parameter DemTypeOfFreezeFrameRecordNumeration is set to
DEM_FF_RECNUM_CALCULATED the most recent record shall be used, otherwise
E_NOT_OK shall be returned. ⌋(SRS_Diag_04024)
[SWS_Dem_01194] ⌈The function Dem_GetEventFreezeFrameDataEx shall return
the WWH-OBD freeze frame when called with RecordNumber 0x00. If WWH-OBD is
not supported, the function shall return DEM_E_WRONG_RECORDNUMBER instead
(refer to DemOBDSupport). ⌋(SRS_Diag_04024)
[SWS_Dem_00991] ⌈The format of the data in the destination buffer (DestBuffer) of
the function Dem_GetEventFreezeFrameDataEx is raw hexadecimal values and con-
tains no header-information like RecordNumber or DataId. The size of the buffer equals
to the conﬁguration settings of all respective data elements. ⌋(SRS_Diag_04127)
[SWS_Dem_00477] ⌈The function Dem_GetEventExtendedDataRecordEx shall re-
port the data of the extended data record of the requested diagnostic event.
⌋(SRS_Diag_04102)
[SWS_Dem_00989] ⌈The format of the data in the destination buffer (DestBuffer) of
the function Dem_GetEventExtendedDataRecordEx is raw hexadecimal values and
contains no header-information like RecordNumber. ⌋()
Note: The Dcm uses the function Dem_DcmGetExtendedDataRecordByDTC instead
of the function Dem_GetEventExtendedDataRecordEx.
The Dlt uses the function
Dem_DltGetAllExtendedDataRecords instead.
[SWS_Dem_00995] ⌈If the interfaces Dem_GetEventFreezeFrameDataEx and
Dem_GetEventExtendedDataRecordEx are called in the context of GeneralCallback-
EventDataChanged or CallbackEventDataChanged, the data of the triggering event
shall be retrievable (return value E_NOT_OK is not allowed).
⌋(SRS_Diag_04074,
SRS_Diag_04104)
[SWS_Dem_00996] ⌈Dem_GetEventFreezeFrameDataEx shall return E_NOT_OK in
case the requested FreezeFrame data is currently not accessible (e.g. in case of asyn-
chronous preempted data retrieval from application). ⌋(SRS_Diag_04074)
[SWS_Dem_00997]
⌈
Dem_GetEventExtendedDataRecordEx
shall
return
E_NOT_OK if the requested data is currently not accessible (e.g.in case of asyn-
chronous preempted data retrieval from application). ⌋(SRS_Diag_04074)
7.6.8
Operation cycle management
The Dem module uses different operation cycles (ref. to ISO-14229-1[1]). Those cycles
could either be provided by other BSW modules and SW-C or generated by the Dem
module itself.
122 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 123 -->

| DemGeneral :EcucParamConfContainerDef         |               |
| --------------------------------------------- | ------------- |
| upperMultiplicity = 1 lowerMultiplicity = 1   |               |
| +subContainer                                 |               |
|                                               | +subContainer |
| DemOperationCycle : EcucParamConfContainerDef |               |
| upperMultiplicity = 256 lowerMultiplicity = 1 |               |

| DemOperationCycleType : EcucEnumerationParamDef |     | +literal | DEM_OPCYC_IGNITION : EcucEnumerationLiteralDef |
| ----------------------------------------------- | --- | -------- | ---------------------------------------------- |
| lowerMultiplicity = 1 upperMultiplicity = 1     |     |          |                                                |

|            | DemOperationCycleAutostart : EcucBooleanParamDef                 |
| ---------- | ---------------------------------------------------------------- |
| +parameter |                                                                  |
|            | lowerMultiplicity = 1 upperMultiplicity = 1 defaultValue = false |

|            | DemOperationCycleAutomaticEnd : EcucBooleanParamDef              |
| ---------- | ---------------------------------------------------------------- |
| +parameter |                                                                  |
|            | defaultValue = false lowerMultiplicity = 1 upperMultiplicity = 1 |

|            | DemOperationCycleId : EcucIntegerParamDef                            |
| ---------- | -------------------------------------------------------------------- |
| +parameter |                                                                      |
|            | lowerMultiplicity = 0 upperMultiplicity = 1 symbolicNameValue = true |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Examples of operation cycles are: -ignition on/off cycle - power up/power down cycle -
OBD driving cycle - engine warm up cycle - operation active/passive cycle - accumu-
lated operating time
The Dem operation cycle management processes these different types of operation cy-
cle deﬁnitions to create Dem-speciﬁc operation cycle state information, or accepts cy-
cle state changes via the API Dem_SetOperationCycleState (refer to chapter 8.3.3.8).
The OBD driving cycle (DEM_OPCYC_OBD_DCY) behaves differently than other driv-
ing cycles. Some requirements differ for “OBD” and “non-OBD” cycle.
DemOperationCycle :
EcucParamConfContainerDef
upperMultiplicity = 256
lowerMultiplicity = 1
DemOperationCycleType :
EcucEnumerationParamDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemGeneral :EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 1
DEM_OPCYC_IGNITION :
EcucEnumerationLiteralDef
DEM_OPCYC_OBD_DCY :
EcucEnumerationLiteralDef
DEM_OPCYC_WARMUP :
EcucEnumerationLiteralDef
DEM_OPCYC_POWER :
EcucEnumerationLiteralDef
DEM_OPCYC_OTHER :
EcucEnumerationLiteralDef
DEM_OPCYC_TIME :
EcucEnumerationLiteralDef
DemOperationCycleAutostart :
EcucBooleanParamDef
lowerMultiplicity = 1
upperMultiplicity = 1
defaultValue = false
DemOperationCycleAutomaticEnd :
EcucBooleanParamDef
defaultValue = false
lowerMultiplicity = 1
upperMultiplicity = 1
DemOperationCycleId :
EcucIntegerParamDef
lowerMultiplicity = 0
upperMultiplicity = 1
symbolicNameValue = true
+literal
+literal
+literal
+literal
+literal
+literal
+parameter
+parameter
+parameter
+parameter
+subContainer
Figure 7.41: Operation cycle conﬁguration
[SWS_Dem_00577] ⌈The Dem module shall provide the conﬁguration parame-
ter DemOperationCycleStatusStorage (refer to DemGeneral) to deﬁne if the opera-
tion cycle state shall be available over the power cycle (stored non-volatile) or not.
⌋(SRS_Diag_04076)
123 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 124 -->

| DemDTCAttributes : EcucParamConfContainerDef    | +reference |            | DemAgingCycleRef : EcucReferenceDef         | DemOperationCycle : +destination EcucParamConfContainerDef |              |                                               |
| ----------------------------------------------- | ---------- | ---------- | ------------------------------------------- | ---------------------------------------------------------- | ------------ | --------------------------------------------- |
| upperMultiplicity = 65535 lowerMultiplicity = 0 |            |            | lowerMultiplicity = 0 upperMultiplicity = 1 |                                                            |              |                                               |
|                                                 |            | +reference |                                             |                                                            |              |                                               |
|                                                 |            |            |                                             |                                                            |              | DemOperationCycle : EcucParamConfContainerDef |
|                                                 |            |            |                                             |                                                            | +destination |                                               |
|                                                 |            |            |                                             |                                                            |              | upperMultiplicity = 256 lowerMultiplicity = 1 |
|                                                 |            |            | DemOperationCycleRef : EcucReferenceDef     |                                                            |              |                                               |
| DemEventParameter : EcucParamConfContainerDef   |            |            |                                             |                                                            |              |                                               |
| upperMultiplicity = 65535 lowerMultiplicity = 1 | +reference |            |                                             |                                                            |              |                                               |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemOperationCycle :
EcucParamConfContainerDef
upperMultiplicity = 256
lowerMultiplicity = 1
DemOperationCycleRef :
EcucReferenceDef
DemAgingCycleRef :
EcucReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
DemDTCAttributes :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
+reference
+destination
+destination
+reference
Figure 7.42: Operation and aging cycle assignment
[SWS_Dem_00853] ⌈For all operation cycles with DemOperationCycleAutostart set to
true Dem_Init shall start the operation cycle (identical to Dem_SetOperationCycleState
is called with parameter DEM_CYCLE_STATE_START) with the exception of executing
all callbacks resulting from UDS status byte changes. ⌋()
Note:
Each
call
Dem_SetOperationCycleState
with
parameter
DEM_CYCLE_STATE_START would re-start the operation cycle, wherefore the
start-up sequence should not explicitly start auto-started cycles.
Note: The DemOperationCycleType DEM_OPCYC_POWER should use the DemOp-
erationCycleAutostart feature.
[SWS_Dem_00481] ⌈If an operation cycle has started, all status reports from SW-Cs
(Dem_SetEventStatus) and BSW modules (Dem_ReportErrorStatus) for those events,
being assigned to this cycle, shall be accepted by the Dem from this point in time on.
⌋(SRS_Diag_04076)
[SWS_Dem_00699] ⌈At the moment the OBD driving cycle is started, the Dem shall
execute computations required to reach the conﬁrmed states of Events collected during
the “ended” phase of the cycle. ⌋(SRS_Diag_04123)
[SWS_Dem_00482] ⌈If an non-OBD operation cycle has ended, all status reports from
SW-Cs (Dem_SetEventStatus) and BSW modules (Dem_ReportErrorStatus) for those
events being assigned to this cycle shall be ignored (no change of UDS DTC status
byte) by the Dem. ⌋(SRS_Diag_04076)
The operation cycle status has no impact on Dem_ResetEventDebounceStatus and
Dem_ResetEventStatus.
[SWS_Dem_00700] ⌈If the OBD driving cycle has ended, status reports shall
be processed,
except update of the conﬁrmed status.
⌋(SRS_Diag_04067,
SRS_Diag_04129)
OBD legislation requires speciﬁc implementation of operation cycles. For emission
related ECUs it is mandatory to implement these accordingly.
124 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 125 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_01184] ⌈If the OBD driving cycle has ended and the Warm up conditions
have been fulﬁlled (WUC cycle started) during this cycle the aging shall be processed.
⌋()
[SWS_Dem_00338] ⌈The operation cycle management of the Dem module shall use
the reported state (DEM_CYCLE_STATE_START / DEM_CYCLE_STATE_END) of the
API Dem_SetOperationCycleState (refer to chapter 8.3.3.8) to set the Dem speciﬁc
operation cycle state (started / ended). ⌋(SRS_Diag_04076)
Note: This API is called by the SW-Cs / BSW modules, as soon as those detect the
status change of the monitored operation cycles. The part of this API, which will be
handled asynchronously, is implementation-speciﬁc.
The operation cycle reporting can be Dem-internal for Dem module self-calculated
operation cycles.
[SWS_Dem_00697] ⌈Dem shall provide a conﬁguration parameter DemOperationCy-
cleAutomaticEnd (refer to ECUC_Dem_00837) to automatically END the OBD driv-
ing cycle at initialization time.
The implementation may either END the cycle ei-
ther at the beginning of Dem_Shutdown() or during Dem_Init().
If the cycle is
ENDed at Dem_Init(), any event status change received before (after Dem_PreInit())
shall be processed after the cycle is ENDed, i.e., be considered for the new cycle.
⌋(SRS_Diag_04001)
Note: If the control unit is restarted (e.g., by turning the ignition key from the OFF to
the ON position) before Dem_Shutdown() is processed, the Dem will usually receive a
END from the OBD driving cycle deﬁning SW-C.
[SWS_Dem_00483]
⌈
If
the
API
Dem_SetOperationCycleState
is
called
with
DEM_CYCLE_STATE_START and the respective operation cycle was already started,
the operation cycle shall be restarted (started again). ⌋(SRS_Diag_04076)
Note: This will be the case, if the end- and start-criteria of an operation cycle is fullﬁlled
at exactly the same point in time. Therefore, the caller of Dem_SetOperationCycleState
needs only to report “start”.
[SWS_Dem_00484]
⌈
If
the
API
Dem_SetOperationCycleState
is
called
with
DEM_CYCLE_STATE_END and the respective operation cycle was already ended,
the API shall perform no further action. ⌋(SRS_Diag_04076)
Note: The operation cycle state may not be started during Dem_PreInit via interface
Dem_SetOperationCycleState. Also persistently stored cycle states cannot be ensured
to be restored until end of initialization.
[SWS_Dem_01078] ⌈If DemOperationCycleStatusStorage is set to FALSE, a call of
Dem_Shutdown shall end all operation cycles which are not stored in non-volatile mem-
ory. ⌋(SRS_Diag_04076)
Note: If Power cycle (DEM_OPCYC_POWER) should not be ended/stopped during
“ECU Sleep” then it should be conﬁgured with DemOperationCycleStatusStorage ==
TRUE.
125 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 126 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.6.9
Operation Cycle Counters
7.6.9.1
Cycles since last failed
The counter Cycles since last failed is representing the number of operation cycles
since the DTC fault detection counter last reached its maximum value +127 (since
DTC information was last cleared). All operation cycles, including those during which
the test was not completed shall be included.
[SWS_Dem_00984] ⌈If the counter ‘Cycles since last failed’ is mapped to an extended
data record (DemInternalDataElement set to DEM_CYCLES_SINCE_LAST_FAILED),
it shall be available per ‘event related data’ record. ⌋(SRS_Diag_04134)
[SWS_Dem_00771] ⌈If internal debounce counter reach DemDebounceCounter-
FailedThreshold (latest UDS DTC status bit 0 changes from 0 to 1) and this counter
is not stored in event memory and there are available event memory entry, new
entry shall be allocated and the counter shall be started and initialized to zero. ⌋()
[SWS_Dem_00772] ⌈If internal debounce counter reach DemDebounceCounter-
FailedThreshold (latest UDS DTC status bit 0 changes from 0 to 1) and this counter is
stored in event memory the counter shall initialized to zero. ⌋(SRS_Diag_04068)
[SWS_Dem_00773] ⌈In case the counter is available and started, it shall be incre-
mented at the end of the referenced operation cycle (refer to DemOperationCycleRef).
⌋(SRS_Diag_04076)
[SWS_Dem_00774] ⌈The counter shall be implemented as one byte. If any count
operation occurs which would cause a counter to roll over past 0xFF then the count
value shall instead be maintained at 0xFF. ⌋(SRS_Diag_04068)
7.6.9.2
Cyles since ﬁrst failed
The counter Cyles since ﬁrst failed is representing the number of operation cycles since
the DTC fault detection counter ﬁrst reached its maximum value of +127 (since DTC
information was last cleared). All operation cycles, including those in which the test
has not been completed shall be included.
[SWS_Dem_00775]
⌈
If
the
counter
‘Cyles
since
ﬁrst
failed’
is
mapped
to
an
extended
data
record
(DemInternalDataElement
set
to
DEM_CYCLES_SINCE_FIRST_FAILED), it shall be available per ‘event related
data’ record. ⌋(SRS_Diag_04074, SRS_Diag_04134)
[SWS_Dem_00776] ⌈If internal debounce counter reach DemDebounceCounter-
FailedThreshold (latest UDS DTC status bit 0 changes from 0 to 1) and this counter
is not stored in event memory and there are available event memory entry,
new entry shall be allocated and the counter shall be started and initialized to zero.
⌋(SRS_Diag_04125)
126 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 127 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00777] ⌈In case the counter is available and started, it shall be incre-
mented at the end of the referenced operation cycle (refer to DemOperationCycleRef).
⌋()
[SWS_Dem_00778] ⌈The counter shall be implemented as one byte. If any count
operation occurs which would cause a counter to roll over past 0xFF then the count
value shall instead be maintained at 0xFF. ⌋(SRS_Diag_04068)
7.6.9.3
Failed cycles
The counter Failed cycles is representing the number of operation cycles during which
the DTC fault detection counter reached its maximum value of +127 (since DTC infor-
mation was last cleared)
[SWS_Dem_00779] ⌈If the counter ‘Failed cycles’ is mapped to an extended
data record (DemInternalDataElement set to DEM_FAILED_CYCLES), it shall be
available per ‘event related data’ record.
⌋(SRS_Diag_04068, SRS_Diag_04104,
SRS_Diag_04134)
[SWS_Dem_00780] ⌈If internal debounce counter reach DemDebounceCounter-
FailedThreshold (latest UDS DTC status bit 0 changes from 0 to 1) and this counter
is not stored in event memory and there are available event memory entry, new
entry shall be allocated and the counter shall be started and initialized to zero. ⌋()
[SWS_Dem_00781] ⌈In case the counter is available and started, it shall be incre-
mented at the end of the referenced operation cycle (refer to DemOperationCycleRef)
in case the UDS DTC status bit 1 (TestFailedThisOperationCycle) is set to 1. ⌋()
[SWS_Dem_00782] ⌈The counter shall be implemented as one byte. If any count
operation occurs which would cause a counter to roll over past 0xFF then the count
value shall instead be maintained at 0xFF. ⌋(SRS_Diag_04124)
7.6.10
Aging of diagnostic events
The Dem module provides the ability to remove a speciﬁc event from the event mem-
ory, if its fault conditions are not fulﬁlled for a certain period of time (operation cycles).
This process is called as "aging" or "unlearning".
127 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 128 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Process aging
Process healing 
[SWS_Dem_00533]
WarningIndicatorOff- 
CriteriaFulfilled!
Event memory
entry exists?
WarningIndicatorOn-
CriteriaFulfilled?
Delete event 
memory entry, 
CDTC=0
try to allocate an event 
memory entry
PreCondition: PDTC == 1
[OCY completed && TFTOC==0 && TNCTOC==0]
=> PDTC 1->0
Limitation (based on Dem requirements 
SWS_Dem_00823 & SWS_Dem_00019)
[FALSE]
[TRUE]
[FALSE]
[TFTOC==1]
[OCY completed && TFTOC==0 && TNCTOC==0]
HealingCounter--
[HealingCounter==0]
[TFTOC==1]
[Aging cycle completed && TNCTOC==0]
count further AgingCounter
[TFTOC==1]
[DemAgingCycleCounterThreshold reached]
[TRUE]
Figure 7.43: General diagnostic event deletion processing
[SWS_Dem_00698] ⌈The process of aging (counting of aging counter) starts
when healing is completed (WarningIndicatorRequested bit == 0 , refer to Figure 7.43).
⌋(SRS_Diag_04133, SRS_Diag_04076)
[SWS_Dem_00019]
⌈
The
Dem
module
shall
support
at
least
an
aging
counter for each event memory entry. ⌋(SRS_Diag_04133, SRS_Diag_04068,
SRS_Diag_04076)
128 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 129 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00985] ⌈The aging counter shall be calculated based on the refer-
enced aging/operation cycle (refer to conﬁguration parameter DemAgingCycleRef),
if aging is enabled (refer to DemAgingAllowed) for this event. ⌋(SRS_Diag_04133,
SRS_Diag_04068, SRS_Diag_04076)
[SWS_Dem_00492] ⌈The Dem module shall be able to cover the current value
of the aging counter of each individual event memory entry, to support an
output.⌋(SRS_Diag_04133)
Note: For extended fault analysis, it is possible to map the current value of the aging
counter to a speciﬁc data element of an extended data record (refer to chapter 7.6.7.3
Storage of extended data).
[SWS_Dem_00493] ⌈DemAgingCycleCounterThreshold or DemAgingCycleCoun-
terThresholdForTFSLC (depending on which value is higher) deﬁnes the num-
ber of completed aging cycles, after which the event memory entry shall be
deleted(aged) from the event memory. ⌋(SRS_Diag_04133)
Note: For completed aging cycles deﬁnition see [SWS_Dem_00489]
[SWS_Dem_00823] ⌈If conﬁguration parameter DemResetConﬁrmedBitOnOverﬂow
is set to false and in case an event has UDS status bit 3 (ConﬁrmedDTC) set and gets
qualiﬁed as passed and is not stored in an event memory entry the Dem module
shall try to allocate an event memory entry to get an aging counter. ⌋()
Note: If it is not possible to allocate an event memory entry, the aging delays
until an event memory entry becomes available. (either by [SWS_Dem_00823] or
by [SWS_Dem_00824]).
[SWS_Dem_00824] ⌈If conﬁguration parameter DemResetConﬁrmedBitOnOverﬂow
is set to false and an event memory entry aging occurs the Dem module shall
check for other events having UDS status bit 3 (ConﬁrmedDTC) set to 1 and UDS
status bit 0 (TestFailed) set to 0. If such an event is found, the Dem shall allocate an
event memory location to get an aging counter. ⌋(SRS_Diag_04133)
Note: The priorizitation which event is choosen is implementation speciﬁc.
[SWS_Dem_00498] ⌈Upon event aging counter reach threshold DemAging-
CycleCounterThreshold, the UDS status bit 3 (ConﬁrmedDTC) shall be set to 0.
⌋(SRS_Diag_04133)
Note: All other UDS status bits are not modiﬁed by aging of corresponding event
memory entry.
[SWS_Dem_00161] ⌈The Dem module shall handle the reoccurrence of unlearned
events like new events, since they were previously deleted from the event memory
by aging. ⌋(SRS_Diag_04070)
[SWS_Dem_00489] ⌈The Dem module shall only allow processing (counting further)
the value of the aging counter, if the related event is stored in the event memory
and is qualiﬁed as passed. ⌋(SRS_Diag_04133)
129 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 130 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: Aging is independent of the UDS status bit 3 (ConﬁrmedDTC) and therefore
independent of the fault conﬁrmation (refer to chapter 7.6.4).
[SWS_Dem_01054]
⌈
Upon
event
aging counter
reach
threshold
DemAg-
ingCycleCounterThresholdForTFSLC, the UDS status bit 5 (TestFailedSinceLast-
Clear) shall be set to 0 if DemStatusBitHandlingTestFailedSinceLastClear is set to
DEM_STATUS_BIT_AGING_AND_DISPLACEMENT.
In case parameter DemAgingCycleCounterThresholdForTFSLC is not conﬁgured,
TestFailedSinceLastClear will not be aged. ⌋(SRS_Diag_04133)
[SWS_Dem_01075] ⌈Upon event aging, the Dem shall remove the event related
Snapshot data (Freeze frame) and extended data records from the event
memory. ⌋(SRS_Diag_04065)
[SWS_Dem_01185] ⌈In case there is no memory location available or occupied by an
individual event, the UDS status bit TestFailedSinceLastClear of this event will not be
aged. ⌋(SRS_Diag_04065, SRS_Diag_04133)
[SWS_Dem_00494] ⌈The Dem module shall provide the conﬁguration parameter
DemAgingCycleRef (refer to DemDTCAttributes) deﬁning the event-speciﬁc opera-
tion/aging cycle, whose status change triggers the processing (counting further) of the
aging counter value. ⌋()
Note: Refer to chapter 7.6.8 for the handling of the operation cycle.
[SWS_Dem_00490] ⌈If the conﬁguration parameter DemAgingRequieresTestedCycle
(refer to DemGeneral) set to False, the Dem module shall process (count further) the
aging counter value, if the respective aging cycle ends/restarts. ⌋()
Note: The aging counter in [SWS_Dem_00490] is processed also if no new test
result is available in the respective aging cycle.
[SWS_Dem_00826] ⌈If the conﬁguration parameter DemAgingRequieresTestedCycle
(refer DemGeneral) set to True, the Dem module shall process (count further) the aging
cycle counter value, if the respective aging cycle ends/restarts and the UDS status bit
6 (TestNotCompleteThisOperationCycle) is set to zero. ⌋(SRS_Diag_04076)
7.6.11
Healing of diagnostic events
The Dem module provides the ability to activate and deactivate indicators per event
stored in the event memory. The process of deactivation is deﬁned as healing of a
diagnostic event (refer to Figure 7.43).
[SWS_Dem_01056] ⌈The Dem shall process Healing only on passed events using the
Failure cycle reference DemEventFailureCycleRef. ⌋()
130 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 131 -->

|               | DemIndicator :EcucParamConfContainerDef       |
| ------------- | --------------------------------------------- |
| +subContainer |                                               |
|               | upperMultiplicity = 255 lowerMultiplicity = 0 |

| DemEventParameter : EcucParamConfContainerDef     |               |     |                                                 |     |          |                                                      |
| ------------------------------------------------- | ------------- | --- | ----------------------------------------------- | --- | -------- | ---------------------------------------------------- |
| upperMultiplicity = 65535 lowerMultiplicity = 1   |               |     |                                                 |     |          |                                                      |
| +subContainer                                     |               |     |                                                 |     |          |                                                      |
|                                                   | +subContainer |     |                                                 |     |          |                                                      |
| DemIndicatorAttribute : EcucParamConfContainerDef |               |     |                                                 |     |          |                                                      |
| upperMultiplicity = 255 lowerMultiplicity = 0     |               |     |                                                 |     |          |                                                      |
|                                                   |               |     | DemIndicatorBehaviour : EcucEnumerationParamDef |     |          |                                                      |
|                                                   |               |     |                                                 |     |          |                                                      |
|                                                   |               |     |                                                 |     | +literal | DEM_INDICATOR_FAST_FLASH : EcucEnumerationLiteralDef |
|                                                   |               |     |                                                 |     |          |                                                      |

|            | DemIndicatorFailureCycleCounterThreshold : EcucIntegerParamDef |
| ---------- | -------------------------------------------------------------- |
| +parameter |                                                                |
|            | max = 255 min = 0 lowerMultiplicity = 0 upperMultiplicity = 1  |

|            | DemIndicatorHealingCycleCounterThreshold : EcucIntegerParamDef |
| ---------- | -------------------------------------------------------------- |
| +parameter |                                                                |
|            | max = 255 min = 0 lowerMultiplicity = 1 upperMultiplicity = 1  |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.6.11.1
Warning indicator handling
The detailed conﬁguration of the warning indicator handling within the Dem is shown
in Figure 7.44.
DemGeneral :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemIndicatorBehaviour :
EcucEnumerationParamDef
DEM_INDICATOR_BLINKING :
EcucEnumerationLiteralDef
DemIndicatorAttribute :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DEM_INDICATOR_BLINK_CONT :
EcucEnumerationLiteralDef
DEM_INDICATOR_CONTINUOUS :
EcucEnumerationLiteralDef
DemIndicatorRef :EcucReferenceDef
DemIndicator :EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemMILIndicatorRef :EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemOperationCycle :
EcucParamConfContainerDef
upperMultiplicity = 256
lowerMultiplicity = 1
DemIndicatorFailureCycleCounterThreshold :
EcucIntegerParamDef
max = 255
min = 0
lowerMultiplicity = 0
upperMultiplicity = 1
DemIndicatorHealingCycleCounterThreshold :
EcucIntegerParamDef
max = 255
min = 0
lowerMultiplicity = 1
upperMultiplicity = 1
DEM_INDICATOR_SLOW_FLASH :
EcucEnumerationLiteralDef
DEM_INDICATOR_FAST_FLASH :
EcucEnumerationLiteralDef
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
+subContainer
+literal
+literal
+literal
+literal
+literal
+parameter
+parameter
+parameter
+reference
+destination
+destination
+subContainer
+subContainer
+reference
Figure 7.44: Warning indicator conﬁguration
[SWS_Dem_00499] ⌈The Dem module shall support event speciﬁc counters to ac-
tivate and deactivate indicators, which are calculated based on the conﬁgured failure
131 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 132 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
and healing cycles (e.g. to turn on the MIL upon fault conﬁrmation, and turn off the MIL
after subsequent healing over three OBD-driving cycles). ⌋()
[SWS_Dem_00509] ⌈The Dem module shall provide the conﬁguration parameter De-
mIndicatorId to cover the identiﬁer of a speciﬁc indicator. ⌋()
[SWS_Dem_00510] ⌈The Dem module shall be able to assign no indicator, one
indicator, or several indicators to a speciﬁc event (refer to DemIndicatorAttribute).
⌋(SRS_Diag_04069)
[SWS_Dem_00511] ⌈The Dem module shall provide the conﬁguration parame-
ter DemIndicatorBehaviour (refer to DemIndicatorAttribute) to assign a speciﬁc be-
havior (e.g.
illuminate continuously or blinking) to each indicator and per event.
⌋(SRS_Diag_04069)
Note: During the integration process of the Dem module, different indicators and be-
haviors (e.g. indicator lamps, text messages or icons) can be assigned to an event.
[SWS_Dem_00566] ⌈If more than one indicator is conﬁgured for a speciﬁc event,
the Dem module shall use a logical OR operation of all combined warning indica-
tors assigned to this event to calculate the UDS DTC status bit 7 (WarningIndicator).
⌋(SRS_Diag_04067)
[SWS_Dem_00500] ⌈The Dem module shall provide the conﬁguration parameter De-
mIndicatorFailureCycleCounterThreshold per indicator per event (refer to DemIndica-
torAttribute) to deﬁne the maximum number of tested and failed cycles, before the
respective indicator is activated (i.e. generates a speciﬁc condition WarningIndica-
torOnCriteriaFulﬁlled, refer to Figure 7.22). ⌋(SRS_Diag_04069)
[SWS_Dem_00501] ⌈The Dem module shall generate the condition WarningIndica-
torOnCriteriaFulﬁlled speciﬁc for the assigned warning indicator, if the respective in-
dicator failure counter of the event entry has been processed (counted further)
DemIndicatorFailureCycleCounterThreshold times. ⌋()
Note: For emission related events the fault conﬁrmation given by the DemDTCAt-
tributes also leads to the MIL on i.e.
in that case, the IndicatorOnCriteria bases
on the same failure cycle settings (trigger and threshold) of the event.
Then the
source would be DEM_FAILURE_CYCLE_EVENT and the indicator speciﬁc set-
tings would be ignored (grayed out).
If an additional indicator needs to be acti-
vated e.g. via time for this particular event, then the DemIndicatorSource would be
DEM_FAILURE_CYCLE_INDICATOR. That means the trigger and the threshold are
deﬁned for this indicator.
[SWS_Dem_00502] ⌈The Dem module shall provide the conﬁguration parameter De-
mIndicatorHealingCycleCounterThreshold per indicator per event (refer to DemIndi-
catorAttribute) to deﬁne the maximum number of tested and passed healing cycles,
before the respective indicator is deactivated (i.e.
generates a speciﬁc condition
WarningIndicatorOffCriteriaFulﬁlled, refer to Figure 7.22). ⌋()
[SWS_Dem_00503] ⌈The Dem module shall generate the condition WarningIndicato-
rOffCriteriaFulﬁlled speciﬁc for the assigned warning indicator, if the respective indica-
132 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 133 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
tor healing counter of the event entry has been processed (counted further) DemIndi-
catorHealingCycleCounterThreshold times. ⌋()
[SWS_Dem_00533] ⌈If more than one indicator is conﬁgured for a speciﬁc event and
each assigned indicator healing counter has been processed (counted further) De-
mIndicatorHealingCycleCounterThreshold times, the Dem module shall reset the UDS
DTC status bit 7 (WarningIndicatorRequested). ⌋(SRS_Diag_04069)
[SWS_Dem_00506] ⌈The Dem module shall process all indicator failure or indicator
healing counters, if the cycle is started (refer to chapter 7.6.8) according to the current
status of the stored events. ⌋(SRS_Diag_04069)
Note: This cycle type could be for example equal to DEM_OPCYC_OBD_DCY or to
DEM_OPCYC_POWER.
It is possible to deﬁne a failure cycle or healing cycle, which does not correspond
to an operation cycle in the sense, e.g.
of a period of time with a beginning and
an end. For that reason, the operation cycles can be extended with new types, e.g.
DEM_OPCYC_TIME_200MS interpreted as triggers. In this example, the trigger is
set every 200ms, i.e. is started every 200ms, to initiate the indicator counters to be
processed.
7.6.11.2
User controlled WarningIndicatorRequested-bit
In some cases (e.g. controlling a failsafe reaction in application) the WIR-bit of a cor-
responding event in Dem shall be set/reset by an especial “failsafe SW-C”.
The failsafe SW-C has to ensure a proper status of the WIR-bit (e.g. regarding to ISO-
14229-1[1] or manufacture speciﬁc requirements). Therefore, the failsafe SW-C can
use existing Dem mechanism to get the information about status changes of events in
Dem (e.g. Callback EventStatusChanged).
The
failsafe
SW-C
shall
report
the
required
WIR-status
to
Dem
(via
Dem_SetWIRStatus and has to ensure that the current WIR-status of an event
(in Dem) ﬁts to the current failsafe-status in application:
• failsafe running: WIR-bit shall be set to "1"
• failsafe not running: WIR-bit shall be set to "0"
The failsafe SW-C has to report the status after every change of failsafe state.
Each invocation of Dem_SetWIRStatus updated the WIR-bit for the corresponding
event (see parameter EventId)
Due to not storing the StatusOfDTC-bit 7 (WIR-bit) on ECU shutdown the failsafe SW-C
has to ensure that the WIR-bit of an event ﬁt to the current failsafe status after Dem_Init.
133 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 134 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00831] ⌈Dem shall provide a function to control (set/reset) the
WarningIndicatorRequested-bit of a conﬁgured event (in Dem) regarding to e.g. fail-
safe state. ⌋(SRS_Diag_04128)
[SWS_Dem_00832] ⌈Setting of the WIR-bit of an event can be controlled via
Dem_SetWIRStatus OR by the Dem internal WIR-bit handling.
(OR-Operation).
⌋(SRS_Diag_04128)
Note: The parallel use of Dem_SetWIRStatus and the Dem internal WIR-Bit handling
(at the same time) is needed for example for OBD systems, where the WIR-Bit needs
to be activated according to the legislation (Dem-Internal) and a system reaction is
controlled by the same event. Therefore the WIR-Bit needs to stay active until the
system reaction is deactivated (Dem_SetWIRStatus).
[SWS_Dem_00833] ⌈The WIR-bit of the corresponding event shall be set
to "1" if Dem_SetWIRStatus is called with parameter WIRStatus = TRUE .
⌋(SRS_Diag_04128)
[SWS_Dem_00834] ⌈The WIR-bit of the corresponding event shall be set to "0" if
Dem_SetWIRStatus is called with WIRStatus = FALSE and no referenced Dem Indica-
tor(s) are set. ⌋(SRS_Diag_04128)
[SWS_Dem_00835] ⌈The WIR-bit of the corresponding event shall be set to "0" if
all referenced Dem Indicator(s) are not active and WIRbit is not controlled by the API
Dem_SetWIRStatus. ⌋(SRS_Diag_04128)
[SWS_Dem_00836] ⌈During disabled ControlDTCSettings the WIR-bit of an event
shall not be changed via Dem_SetWIRStatus and the function shall return E_NOT_OK.
⌋(SRS_Diag_04128)
Note:
In
case
the
failsafe
application
is
not
able
to
set
the
WIR
bit
(Dem_SetWIRStatus returned E_NOT_OK), the failsafe application needs to observe
the general status of the event and coordinate the retry of Dem_SetWIRStatus
itself e.g.
by using the callback function InitMonitorForEvent with parameter
DEM_INIT_MONITOR_REENABLED.
7.6.11.3
Handling of the warning indicator lamp (MIL)
[SWS_Dem_00546] ⌈For OBD-relevant ECUs, the Dem module shall provide the con-
ﬁguration parameter DemMILIndicatorRef (refer to DemGeneral) to indicate that the
conﬁgured indicator controls the MIL activation and deactivation. ⌋()
[SWS_Dem_00567] ⌈If an indicator is conﬁgured for controlling the MIL of an OBD-
relevant ECU, the Dem module shall use the conﬁgured event failure cycle counter of
this event (refer to 0 Fault conﬁrmation) to deﬁne the maximum number of tested and
failed cycles, before the stored event activates the respective indicator. ⌋()
Note: For OBD systems, the activation of the Malfunction Indicator Lamp (MIL) is linked
with the entry to conﬁrmed state. Therefore the event speciﬁc fault conﬁrmation counter
134 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 135 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
(refer to the conﬁguration parameter DemEventFailureCycleCounterThreshold and De-
mEventFailureCycleRef) has to be consitant with the indicator failure cycle counter.
Note: Leaving Pending state and the deactivation of the MIL is controlled by the con-
ﬁguration of the indicator healing cycle counter.
[SWS_Dem_00701] ⌈If the MIL is deactivated and the event is conﬁrmed the MIL shall
be reactivated according to [[SWS_Dem_00567]] i.e. again according to the indicator
failure cycle counter is reaching it’s threshold. ⌋(SRS_Diag_04069)
[SWS_Dem_00535] ⌈In case of OBD-relevant events the indicator cycles shall be
based on cycles deﬁned by OBD legislation. ⌋(SRS_Diag_04069)
7.6.11.4
Notiﬁcation and Set of the warning indicator status
[SWS_Dem_00046] ⌈The Dem module shall provide the API Dem_GetIndicatorStatus
(refer to chapter 8.3.3.21) that a software component can get information about the
calculated indicator status. ⌋(SRS_Diag_04069)
7.7
BSW Error Handling
Beside application software components also the basic software (BSW) can detect
errors (e.g. hardware driver faults), especially during startup (ref. to document [12] for
further details). For these errors (only a small number compared to application speciﬁc
events), some additional aspects apply:
• Errors can be detected before Dem is fully initialized
• Errors can be reported during startup, information needs to be buffered until Dem
is fully available
• Errors can be reported between startup and shutdown, information needs to be
buffered and need to be processed by the Dem main function (RTE related call
tree requirement)
• Entries in the event memory can have a different conﬁguration (e.g. no empha-
sis on freeze frame data for the workshop)
Since BSW events are treated as normal SW-C events in the event memory, they
can also be classiﬁed (availability in workshop tester), aged (refer to chapter 7.6.9) and
prioritized (displacement handling).
Dem_ReportErrorStatus is used by BSW modules to report errors from the point in
time when the Dem module is pre-initialized. Within Dem_Init, the queued events are
processed. During normal operation (after full initialization), the queuing mechanism of
the API Dem_ReportErrorStatus is necessary to process the reported fault within the
main function of the Dem module.
135 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 136 -->

|                                                                                                                                               | API |     | Port |     |
| --------------------------------------------------------------------------------------------------------------------------------------------- | --- | --- | ---- | --- |
| available during startup (and normal operation) available during normal operation Buffer Dem Init() / _ Dem MainFunction() _ Event Memory Dem |     |     |      |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
During initialization of the Dem module, the API Dem_ReportErrorStatus supports
debouncing (pre-failed and pre-passed).
The corresponding internal debounce
counters/timers will be initialized by calling Dem_PreInit and can be reset by
Dem_ResetEventDebounceStatus.
[SWS_Dem_00107]
⌈
The
Dem
module
shall
provide
the
interface
Dem_ReportErrorStatus (refer to chapter 8.3.3.1) to the BSW modules, to report
BSW events which are processed like event reports by Dem_SetEventStatus).
⌋(SRS_BSW_00417, SRS_BSW_00339)
[SWS_Dem_00167] ⌈The Dem module shall provide a buffer mechanism (FIFO) to
queue events which are reported before Dem_Init via Dem_ReportErrorStatus as qual-
iﬁed (Failed/Passed) or reaching the qualiﬁcation (the Dem module cannot access the
event memory). ⌋(SRS_BSW_00339)
[SWS_Dem_00852] ⌈The Dem module shall provide a buffer mechanism (FIFO)
to queue events which are reported via Dem_ReportErrorStatus during normal op-
eration (after the Dem module has been already initialized).
⌋(SRS_Diag_04070,
SRS_BSW_00339)
[SWS_Dem_00207] ⌈The size of the queue of the function Dem_ReportErrorStatus
is conﬁgurable by the conﬁguration parameter DemBswErrorBufferSize (refer to Dem-
General). ⌋(SRS_BSW_00339)
[SWS_Dem_01079] ⌈The Dem shall determine the queue size depending on the num-
ber of Events that can be reported before Dem_Init, i.e., those events with DemEvent
Kind = DEM_EVENT_KIND_BSW and undeﬁned DemReportBehavior or DemReport-
Behavior = REPORT_BEFORE_INIT. In case DemBswErrorBufferSize is conﬁgured, it
overwrites the calculated size of the queue. ⌋(SRS_BSW_00339)
Note: During startup phase, not all event-related data might be available. SW-C events
cannot be stored before complete initialization of the Dem.
Dem
BSW (below RTE) uses
Dem_ReportErrorStatus()
SW-Cs (above RTE) use
Dem_SetEventStatus()
available during startup 
(and normal operation)
available during 
normal operation
Dem_Init() /
Dem_MainFunction()
API
Port
Buffer
Event Memory
Figure 7.45: Dem_ReportErrorStatus buffering behavior
136 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 137 -->

| Functionality    | Master ECU                                   | Primary ECU                                  | Dependent / Secondary ECU |
| ---------------- | -------------------------------------------- | -------------------------------------------- | ------------------------- |
| OBD Event Memory | Own and “reported errors” of Dep. / Sec ECUs | Own and “reported errors” of Dep. / Sec ECUs | No                        |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00851] ⌈All events which are reported via Dem_ReportErrorStatus
before Dem_Init shall not consider the state of the operation cycles (refer to
[SWS_Dem_00481]). ⌋(SRS_BSW_00339)
[SWS_Dem_00854] ⌈The operation cycle state shall be evaluated, when process-
ing the events from the queue. If the operation cycle related to that event is started,
the event shall be processed regularly (similar to Dem_SetEventStatus)); otherwise in
case the operation cycle is not started the event shall be dropped and the debounce
counter shall be reset to zero. ⌋()
Note:
All events which are reported via Dem_ReportErrorStatus before Dem_Init
should use a operation cycle which is auto started (DemOperationCycleAutostart set
to true) or persistently stored (DemOperationCycleStatusStorage set to true).
7.8
OBD-speciﬁc functionality
7.8.1
General overview and restrictions
In the following, a speciﬁcation of the OBD handling in AUTOSAR is introduced. Herein,
“OBD“ is used for automotive OBD with respect to different target markets. For SW-
sharing and distributed development reasons as well as aspects of packaging and
responsibility of releases, the OBD-relevant information / data structures need to be
reported via Standardized AUTOSAR interfaces.
In a vehicle there can be 3 different kinds of OBD ECUs:
• Master ECU (one per vehicle), in WWH-OBD [2] referenced as VOBD
• Primary ECU (several per vehicle)
• Dependent / Secondary ECUs (several per vehicle)
From the Basic Software point of view Dependent / Secondary ECUs doesn’t
need any speciﬁc OBD functionality. In Dependent / Secondary ECUs are always
related to a Master or a Primary ECU. In Dependent / Secondary ECUs OBD-
relevant information will not be stored in the Basic Software (e.g. OBD events will be
forwarded to the respective Master or Primary ECU via the Bussystem). In Depen-
dent / Secondary ECUs this "reported errors" and other OBD functionality might
be handeled by a SW component.
The following table will give an overview about which OBD functionality must be sup-
ported in a Master ECU, Primary ECU or Dependent / Secondary ECU:
Functionality
Master ECU
Primary ECU
Dependent /
Secondary ECU
OBD Event Memory
Own and
“reported errors”
of Dep. / Sec
ECUs
Own and
“reported errors”
of Dep. / Sec
ECUs
No
137 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 138 -->

| MIL Master                                                                             | Yes        | No         | No         |
| -------------------------------------------------------------------------------------- | ---------- | ---------- | ---------- |
| Readiness per vehicle (PID $90)                                                        | Yes        | No         | No         |
| Readiness per ECU (PID $91)                                                            | Yes        | Yes        | No         |
| Vehicle OBD counters (PID $93)                                                         | Yes        | No         | No         |
| Calulation and provision of General Information (DYC, General Nominator, PFC cycle,..) | Yes        | No         | No         |
| Reception and execution of General Information (DYC, General Nominator, PFC cycle,..)  | (Yes)      | Yes        | No         |
| Continuous-MI counter                                                                  | Yes        | No         | No         |
| Cumulative Continuous-MI counter                                                       | Yes        | No         | No         |
| Calibration Identification (CAL-ID)                                                    | Not in BSW | Not in BSW | Not in BSW |
| Calibration Verification Number (CVN)                                                  | Not in BSW | Not in BSW | Not in BSW |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
MIL Master
Yes
No
No
Readiness per vehicle (PID $90)
Yes
No
No
Readiness per ECU (PID $91)
Yes
Yes
No
Vehicle OBD counters (PID $93)
Yes
No
No
Calulation and provision of
General Information (DYC, General
Nominator, PFC cycle,..)
Yes
No
No
Reception and execution of
General Information (DYC, General
Nominator, PFC cycle,..)
(Yes)
Yes
No
Continuous-MI counter
Yes
No
No
Cumulative Continuous-MI counter
Yes
No
No
Calibration Identiﬁcation (CAL-ID)
Not in BSW
Not in BSW
Not in BSW
Calibration Veriﬁcation Number
(CVN)
Not in BSW
Not in BSW
Not in BSW
Table 7.3: Overview about OBD functionality in different OBD ECUs
The following OBD requierments are only valid for Master and Primary ECUs. If neces-
sary the OBD requierments differenciate between Master and Primary Requierment.
Master and Primary ECUs should have the same interface to the SWComponents. To
build a sufﬁcant and lean Master ECU there is no compulsion to use this interfaces.
Some details on the interaction between Dem and speciﬁc SW-C might remain open,
since they are dependent on the Dem and SW-C implementation. The following func-
tionality is not deﬁned:
• Malfunction Indicator Lamp (MIL)-activation (interface Dem to MIL handler, MIL-
bulb check, readiness blinking, blinking in case of catalyst damaging misﬁre,
Continuous-MI, Short-MI, On-demand MI,...)
• Misﬁre fault handling (common debouncing, ﬁltering single / multiple misﬁre
faults).
However, this Dem SWS does not prescribe implementation details on how OBD com-
pliance can be achieved within the Dem module, e.g. concerning state handling. Fur-
thermore, the Dem SWS does not prescribe implementation details on the diagnostic
algorithms of the SW-C necessary to achieve OBD compliance (how to detect a fault,
when to trigger incrementation of IUMPR-numerator...).
In the following chapters, OBD relevant functionality and interfaces are described. It is
important to note, that independent of standard Autosar mechanisms (e.g. communica-
tion via RTE), response codes and timing constraints need to fulﬁll OBD requirements
(refer to [13] and [18]).
[SWS_Dem_00584] ⌈While applying standard mechanisms (like Std_ReturnType), the
Dem module shall only return values ensuring OBD compliant behavior with regard to
permitted response codes and timing constraints. ⌋(SRS_Diag_04010)
138 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 139 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Calulation and provision of General Information Data:
The Master ECU shall calculate and provide the following General Information Data via
the Bussystem to the Primary ECUs:
• OBD Driving cycle information (DYC)
• General Nominator / Rate-based monitoring - driving cycle (RBM cycle)
• Warm up cycle (WUC)
• Ignition cycle
• Qualiﬁed OBD Driving cycle
• Permanent fault code - driving cycle (PFC cycle)
The information about the actual state (started / ended) can be accessed via the API
Dem_GetOperationCycleState.
OBD Driving cycle information (DYC)
The Master ECU will provide the driving cycle information (DYC) via the Busystem. The
driving cycle information (DYC) shall not be computed internally in the Primary ECUs.
General Nominator / Rate-based monitoring - driving cycle (RBM cycle)
Included in the IUMPR-Cycle Flag
Warm up cycle (WUC)
The warm up cycle (WUC) is a legally prescribed cycle and is computed by the Mas-
ter ECU. The Master ECU will provide the warm-up cycle information (WUC) via the
Busystem.
Ignition cycle
An ignition cycle describes the cycle between the “Terminal 15 on“ status and “Terminal
15 off“, including the shut down/after-run phase of the electronic control unit if the
engine start condition was met for at least 2 seconds after “Terminal 15 on“.
The
Master ECU will provide the Ignition cycle information via the Busystem.
Qualiﬁed OBD Driving cycle
The Qualiﬁed OBD Driving cycle is a legally prescribed cycle and has the following
deﬁnition: For combustion engines (no hybrid): A driving cycle starts with “ignition on“
and ends with the next time “ignition on“ if the engine has reached the ﬁrst engine start
conditions for at least 2 seconds (+/-a sec.) in between. Engine stops which are not
caused by the driver or ECU don’t end the driving cycle.
For hybrids and engines with shutoff strategies, the driving cycle is deﬁned as the time
between “ignition on“ and the next time “ignition on“ after the driving cycle is qualiﬁed.
If a driving cycle is qualiﬁed every “ignition off > ignition on - EVENT“ results in the
beginning of a new driving cycle. This new driving shall be qualiﬁed. A driving cycle
is qualiﬁed when the engine speed has exceeded the minimum speed for engine start
conditions for at least 2 seconds (+/-a sec.) or condition ready for driving for at least 2
seconds (+/-a sec.)
139 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 140 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Permanent fault code - driving cycle (PFC cycle)
(refer to chapter 7.8.5.8)
Note: Calibration Identiﬁcation (CAL-ID) and Calibration Veriﬁcation Number
(CVN)
The Calulation of the Calibration Identiﬁcation (CAL-ID) and Calibration Veriﬁcation
Number (CVN) is not a BSW Task and will not handled within the Dem.
7.8.2
PIDs provided by Dem
[SWS_Dem_00293] ⌈For the following PIDs the data layout shall be compliant to SAE
J1979DA [19].
• PID $01 monitor status since DTCs cleared (4 byte)
• PID $021 DTC that caused required freeze frame storage (2 byte)
• PID $1C OBD requirements to which vehicle or engine is certiﬁed (1 byte)
• PID $21 distance traveled while MIL is activated (2 byte)
• PID $30 number of warm-ups (WUC) since DTCs cleared (1 byte)
• PID $31 distance traveled since DTCs cleared (2 byte)
• PID $41 monitor status this driving cycle (4 byte)
• PID $4D engine run time while MIL is activated (2 byte)
• PID $4E engine run time since DTCs cleared (2 byte)
• PID $91 ECU OBD System Information (5 byte)
⌋(SRS_Diag_04082)
Note: PID $90 and $93 are calculated in the application of the VOBD. Primary ECUs
only provides interfaces to retrieve the related data.
[SWS_Dem_00351] ⌈The Dem module shall compute and provide the number of con-
ﬁrmed faults (PID $01, Byte A). ⌋(SRS_Diag_04082, SRS_Diag_04141)
[SWS_Dem_01137] ⌈For WWH-OBD PID$01 shall not provide the number of conﬁrmed
faults. ⌋(SRS_Diag_04082, SRS_Diag_04141)
[SWS_Dem_01138] ⌈The Dem module shall compute and provide the ECU MIL status
(PID $01, Byte A). ⌋(SRS_Diag_04082, SRS_Diag_04141)
[SWS_Dem_01139] ⌈For WWH-OBD PID$01 shall not provide the ECU MIL status.
⌋(SRS_Diag_04082, SRS_Diag_04141)
1PID
$02
is
only
required
for
service
$02
and
therefore
no
interface
(like
Dem_DcmReadDataOfPID02) is necessary. Instead the API Dem_DcmGetDTCOfOBDFreezeFrame is
used (refer to[SWS_Dem_00623])
140 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 141 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00748] ⌈The function Dem_DcmReadDataOfPID1C shall return the ap-
propriate value “OBD requirements to which vehicle or engine is certiﬁed.“ accord-
ing to the respective standards [13], e.g.
OBD, OBDII, JOBD etc.
The value
PID1Cvalue to return is in conﬁguration parameter DemOBDCompliancy deﬁned.
⌋(SRS_Diag_04082, SRS_Diag_04141)
7.8.2.1
Centralized PID $21 / $31 / $4D / $4E handling
[SWS_Dem_00703] ⌈The Dem of the Master ECU shall calculate information for PID
$31 / $4D / $4E vehicle wide. ⌋(SRS_Diag_04082)
A Primary ECU is not allowed to calculate information for PID $31 / $4D / $4E.
Note:
Therefore
a
Software
component
of
the
Master ECU
will
use
API
Dem_DcmReadDataOfPID<NN> (where NN is 31 / 4D / 4E) to read out the informa-
tion and will provide information about mileage / time for PID $31 / $4D / $4E to the
Primary ECU via the bussystem.
On receiving the information for PID $31 / $4D / $4E in a software component in the
Primary ECU via the bussystem, the software component will set the PID $31 / $4D
/ $4E in calling the API Dem_SetDataOfPID<NN> (where NN is 31 / 4D / 4E) of the
Dem of the Primary ECU.
[SWS_Dem_00704] ⌈Only the Master ECU is allowed to report information for PID
$31 / $4D / $4E to the scan tool. ⌋(SRS_Diag_04082)
Primary ECUs are not allowed report informations for PID $31 / $4D / $4E to the scan
tool.
On receiving the information for PID $21 in a software component in the Primary ECU
via the bussystem, the software component will set the PID $21 in calling the API
Dem_SetDataOfPID21 of the Dem of the Primary ECU.
[SWS_Dem_00346] ⌈The Dem module shall use PID $0D (refer to chapter 7.10.8) to
calculate PID $21 and PID $31. ⌋(SRS_Diag_04082)
[SWS_Dem_00304] ⌈A Dem delivery shall provide function call interfaces to the Dcm
and the respective ServiceNeeds to declare to the Dcm that these PIDs are supported.
⌋(SRS_Diag_04082)
[SWS_Dem_00347] ⌈If PID $1E (auxiliary input status) is supported the PTO (Power
Take Off) related event status handling shall implemented inside the Dem module (refer
to [20]). ⌋(SRS_Diag_04082)
[SWS_Dem_00377] ⌈The Dem module shall provide the interface Dem_SetPtoStatus
allowing a SWC implementing the PTO functionality to notify the Dem module if PTO
is active or inactive (refer to section 8). ⌋(SRS_Diag_04082)
141 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 142 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00378] ⌈The Dem module shall support the conﬁguration parameter
DemConsiderPtoStatus indicating that a certain event is affected by the Dem PTO
handling. ⌋(SRS_Diag_04082)
The Dem module provides the conﬁguration switch DemPTOSuppor to enable or dis-
able the usage of PID $1E.
A special conﬁguration is applied for the computation of PID $01 and $41:
[SWS_Dem_00349] ⌈The Dem module shall support the conﬁguration parameter De-
mEventOBDReadinessGroup for OBD systems, to assign individual events to one spe-
ciﬁc readiness group. ⌋(SRS_Diag_04082)
According to SAEJ1979 [18], the group AirCondition Component shall not be supported
anymore. However, it is still included in ISO 15031-5 [13]. The groups distinguish
between spark ignition engines (spark) and compression ignition engines (compr.).
However, it is necessary to conﬁgure per event, to which readiness group the monitor
contributes (if at all).
PID $21 handling
PID $21 is either reported only by the OBD Master ECU, or a synchronized valued by
all OBD ECUs (centralized PID handling).
If the conﬁguration switch DemOBDCentralizedPID21Handling is enabled:
A Software component of the OBD Master ECU could retrieve the current PID $21
value via the interface GetDataOfPID21 from Dem module with the goal to distribute
the value to all other Primary ECUs in the vehicle.
A Software component of the OBD Primary ECU receiving the information for PID $21
could forward this information to the Dem module via the interface SetDataOfPID21 to
synchronize the value with the OBD Master ECU.
[SWS_Dem_01095] ⌈On invocation of Dem_SetDataOfPID21 the internal PID $21
value shall be updated. ⌋(SRS_Diag_04082)
Note: AUTOSAR deﬁnes that OBD Primary ECUs do not calculate the PID $21 value
by its own.
[SWS_Dem_01096] ⌈An OBD Master ECU shall calculate the PID $21 value by its
own (considering [SWS_Dem_00346]). ⌋(SRS_Diag_04082)
[SWS_Dem_01097] ⌈On invocation of Dem_GetDataOfPID21 the internal calculated
PID $21 value shall be returned. ⌋(SRS_Diag_04082)
Note: AUTOSAR deﬁnes that OBD Primary ECUs do not calculate the PID $21 value
by its own.
[SWS_Dem_01098] ⌈On invocation of Dem_DcmReadDataOfPID21 the Dem shall re-
turn the current value of PID $21. ⌋(SRS_Diag_04082)
142 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 143 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_01099]
⌈
If
Dem_DcmReadDataOfPID21
is
called
before
Dem_SetDataOfPID21,
the
Dem
shall
return
0xFFFF
as
PID
$21
value.
⌋(SRS_Diag_04082)
7.8.3
Readiness status
[SWS_Dem_00354] ⌈The Dem module shall compute for PID $01 the readiness status
(if all events of a DemEventOBDReadinessGroup are reported as OK tested since last
clear, or the event has caused MIL on). Suppressed Events (refer to chapter 7.4.8)
shall be ignored for this computation. ⌋(SRS_Diag_04082)
Note: DemEventOBDReadinessGroup has a regulation background and special com-
putations based on ModelYear (MY) and Market.
[SWS_Dem_00355] ⌈The Dem module shall compute for PID $41 the readiness group
complete for current driving cycle (if all events of a group are tested in the current
driving cycle). OBD Events Suppression (refer to chapter 7.4.8) shall be ignored for
this computation. ⌋(SRS_Diag_04082)
Note: For calculation of the group readiness, the Dem module considers all events
assigned to the speciﬁc readiness group.
[SWS_Dem_00356] ⌈The Dem module shall compute the readiness group disabled
(if the disabled status is reported by the monitor for any event of a group).
OBD
Events Suppression (refer to chapter 7.4.8) shall be ignored for this computation.
⌋(SRS_Diag_04082)
[SWS_Dem_00348] ⌈The Dem module shall provide the disabling of events (refer to
chapter 8.3.8.1). OBD Events Suppression (refer to chapter 7.4.8) shall be ignored for
this computation. ⌋(SRS_Diag_04082)
[SWS_Dem_00294] ⌈In order to allow a monitor to report that the event cannot be
computed in the driving cycle (aborted e.g. due to physical reasons), the Dem shall
provide the API Dem_SetEventDisabled. ⌋(SRS_Diag_04082)
Note: For the computation of PID $41, the monitor has to report its event as disabled,
if the test cannot be carried out anymore until the end of this driving cycle.
Note: SetEventDisabled does report an Event as “uncompletable“ during the current
driving cycle. It does not turn the Event into a Events Suppression according to chap-
ter 7.4.8
143 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 144 -->

| Dem |                            | Dcm |
| --- | -------------------------- | --- |
|     | Dem DcmReadDataOfPID41() _ |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
 
RTE
SW-C 1
SW-C 2
SW-C 3
Dcm
Dem
[DiagnosticMonitor]
-> SetEventStatus()
Dem_DcmReadDataOfPID41()
Dem_DcmReadDataOfPID01()
[DiagnosticMonitor]
à SetEventDisabled()
Figure 7.46: Dem calculates PID$01 and PID$41 data based on speciﬁc port operations
7.8.4
In-Use-Monitor Performance Ratio (IUMPR) Support
The In-Use-Monitor Performance Ratio (IUMPR) indicates how often the OBD system
monitors particular components, compared to the amount of the vehicle operation. It is
deﬁned as the number of times a fault could have been found (=numerator), divided by
the number of times the vehicle operation conditions have been fulﬁlled (=denominator)
as deﬁned in the respective OBD regulations.
The IUMPR will be calculated within the ECU using the following formula: In-Use-
Monitor Performance Ratio = NUMERATOR / DENOMINATOR
[SWS_Dem_00709] ⌈Ratios which refer to a Suppressed Event shall not be computed.
⌋(SRS_Diag_04082)
[SWS_Dem_00710] ⌈The numerator shall be calculated in the ECU (Master and Pri-
mary). ⌋(SRS_Diag_04082)
[SWS_Dem_00711] ⌈The Dem of the Master ECU shall calulate the IUMPR-Cycle Flag.
⌋(SRS_Diag_04082)
[SWS_Dem_00966] ⌈The Dem shall provide an API Dem_GetIUMPRDenCondition
to give a software component the possibility to get the General Denominator status
information. ⌋(SRS_Diag_04082)
144 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 145 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
The Master ECU (software component) will provide the IUMPR-Cycle Flag (included in
the General Denominator signal) via the bus system.
[SWS_Dem_00712] ⌈The ECU internal denominator incrementation (in a Master / Pri-
mary ECU) shall be done depended on the IUMPR-Cycle Flag (included in the General
Denominator signal). ⌋(SRS_Diag_04082)
[SWS_Dem_00714] ⌈The Dem shall provide an API Dem_SetIUMPRDenCondition to
get informed about the IUMPR-Cycle Flag status by a software component. ⌋()
Note: APIs to lock and unlock the denominator under special conditions are deﬁnded
in [SWS_Dem_00362].
Note: A Timeout of the IUMPR-Cycle Flag / General Denominator signal of the Master
will lead to an event memory entry in the COM Stack (timeout of signal) in the
Primary ECU.
Further details concerning In-Use-Monitor Performance Ratio (IUMPR) can be found
in regulation documention.
Differencation InfoType $08 / InfoType $0B
The IUMPR-data collected need to be provided upon a service $09 request. For gaso-
line engines, the Info Type $08 is used and for diesel engines the Info Type $0B is used
(refer to [13] and [18]).
[SWS_Dem_00298] ⌈In order to support the data requests in service $09 as de-
scribed above, the Dem shall provide the API Dem_DcmGetInfoTypeValue08 or
Dem_DcmGetInfoTypeValue0B to the Dcm. ⌋(SRS_Diag_04082)
[SWS_Dem_00357] ⌈If the DemOBDEngineType is set to DEM_IGNITION_SPARK
the Dem module shall provide the API Dem_DcmGetInfoTypeValue08 for InfoType $08
IUMPR data. ⌋(SRS_Diag_04082)
Note: The service Dem_DcmGetInfoTypeValue08 will be used by the Dcm, to request
the IUMPR-data according to the InfoType $08 data format used for the output to ser-
vice $09.
[SWS_Dem_00358]
⌈
If
the
DemOBDEngineType
is
set
to
DEM_IGNITION_COMPRESSION
the
Dem
module
shall
provide
the
API
Dem_DcmGetInfoTypeValue0B for Info Type $0B IUMPR data. ⌋(SRS_Diag_04082)
Note: The API Dem_DcmGetInfoTypeValue0B will be used by the Dcm, to request the
IUMPRdata according to the InfoType $0B data format used for the output to service
$09.
The type of OBD system is deﬁned by using the conﬁguration switch DemOBDSupport
(refer to DemGeneral).
In-Use-Monitor Performace Ratio (IUMPR) groups or components
The relevant In-Use-Monitor Performace Ratio (IUMPR) data recording is allocated in
145 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 146 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
the Dem based on FIDs and events. The IUMPR data are recorded for different groups
or components respectively.
Typically, one or more events serve for the monitoring of these components, e.g. the
oxygen sensor. Hence, in order to record the in-use performance of the OBD-system,
the test performance of all the relevant events for all the IUMPR-groups needs to be
recorded. For that purpose, certain data structures need to be conﬁgured by the Dem.
However, in order to stop the incrementing of numerator and denominator in the case a
monitor is stopped, due to the occurrence of another event preventing the monitor from
running, it is necessary to list all events that can affect the computation of a particular
IUMPRrelevant event. However, this information is already embodied in a FID (refer to
FiM SWS) representing a function which serves for the computation e.g. of a particular
even. A FID is inhibited in case of certain events and thus, this relation can also be
used to stop the IUMPR record.
This leads to a combination of an event to be recorded and a primary FID (and option-
ally multiple secondary FIDs) representing all the events stopping the computation of
the IUMPR-event. For the purpose of classifying the events into groups, an IUMPR-
group is also part of this combination.
For the conﬁguration of data structure per EventId / FID(s) / IUMPR-group combination,
a new data object is introduced, namely, the RatioId (refer to DemRatio). Thus, the
container DemRatio contains the EventId, primary FID, secondary FIDs, IUMPR-group
and an interface option to conﬁgure “APIuse“ vs. “observer“, whereas the interface
option is explained in more detail in the following.
Also for the purpose of the port conﬁguration, an ObdRatioServiceNeeds is offered to
the SW-C. If a SW-C is IUMPRrelevant, this ServiceNeed is ﬁlled out.
If the monitor is “symmetric“, i.e. upon completion of the test a fault could have been
found, even if there is currently no fault in the system, then the numerator can be
incremented just by observing the TESTED-status of the assigned event.
[SWS_Dem_00359] ⌈Only for monitors being conﬁgured with the option “observer“,
the Dem module shall increment the numerator of the corresponding monitor, if the
assigned event gets tested/qualiﬁed (as passed or failed). ⌋(SRS_Diag_04001)
If the diagnostic is asymmetric and it takes more efforts to detect a malfunction than
to detect an OK status, the monitor needs to call an API in order to report that a
malfunction could have been found, because this may require some simulation within
the monitor and can therefore not be purely derived from the TESTED status.
[SWS_Dem_00360] ⌈For OBD relevant systems the Dem module shall provide the
API Dem_RepIUMPRFaultDetect. ⌋(SRS_Diag_04082)
[SWS_Dem_00296]
⌈
The
Dem
module
shall
provide
the
API
Dem_RepIUMPRFaultDetect for the asymmetric monitor to report that a malfunction
could have been found. ⌋(SRS_Diag_04082)
146 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 147 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: This service shall be used by the monitor to report that a fault could have been
found even if there is currently no fault at all according to the IUMPR regulations that
all conditions are met for the detection of a malfunction.
[SWS_Dem_01188] ⌈The Dem shall increment the ratio-individual IUMPR-numerator
at maximum of one time per OBD driving cycle. ⌋(SRS_Diag_04082)
[SWS_Dem_00361] ⌈The Dem module shall provide the conﬁguration parameter
DemRatioKind, to indicate per RatioId if the numerator is calculated based on the
TESTED-status or the API call. ⌋(SRS_Diag_04082)
Additional denominator conditions:
For some particular monitors (e.g. for secondary air system, comprehensive compo-
nents), there are additional conditions deﬁned on the denominator: Their denominator
will only be incremented if certain temperature or activity conditions are met. Then, the
monitor needs to lock the denominator per API at the beginning of the driving cycle and
will unlock it when the additional conditions on the denominator are met.
In case of a fault being detected that prevents further computations of these additional
denominator conditions, the numerator is required to be frozen as well. For that reason
it is necessary to assign particular denominator conditions if applicable.
Upon the
report of an inhibited computation of a particular denominator condition, the affected
ratio are set to frozen,
For this handling of commonly used denominator conditions within the Dem, further
interfaces and conﬁguration items are introduced.
[SWS_Dem_00715] ⌈The Dem module shall provide conﬁguration parameter DemI-
UMPRDenGroup to offer several conditions to be applied to the denominator per Ra-
tioId. ⌋(SRS_Diag_04082)
[SWS_Dem_00362] ⌈The Dem module shall provide the APIs for locking (re-
fer to chapter 8.3.8.5) and unlocking (refer to chapter 8.3.8.6) of the denom-
inator under special conditions if the DemIUMPRDenGroup is conﬁgured as
DEM_IUMPR_DEN_PHYS_API. ⌋(SRS_Diag_04082)
[SWS_Dem_00297] ⌈The Dem shall provide the API Dem_RepIUMPRDenLock
to IUMPR-relevant SWC, to control the denominator speciﬁc to the respective
RatioId.⌋(SRS_Diag_04082)
Note: This service shall be used by the monitor to report, that a denominator of a
speciﬁc monitor (represented by FID and EventId) is locked for physical reasons.
[SWS_Dem_00308] ⌈The Dem shall provide the API Dem_RepIUMPRDenRelease
to IUMPRrelevant SW-C, to control the denominator speciﬁc to the respective
RatioId.⌋(SRS_Diag_04082)
Note: This service shall be used by the monitor to report, that a denominator of a
speciﬁc monitor (represented by FID and EventId) is released for physical reasons.
In systems with multiple ECUs being OBD relevant and even IUMPR relevant, the
status information on the additional denominator conditions needs to be communicated
147 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 148 -->

| Dem |                            |     |
| --- | -------------------------- | --- |
|     |                            | FiM |
|     | Exchange of inhibit matrix |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
to synchronize the behavior of the counters. For that reason, an additional interface is
introduced to read out and to report the status of the individual denominator conditions.
[SWS_Dem_00716] ⌈The Dem shall provide the API Dem_GetIUMPRDenCondition
to read out the status of a particular condition. ⌋()
[SWS_Dem_00717] ⌈The Dem shall provide the API Dem_SetIUMPRDenCondition
(refer to chapter 8.3.8.3) to set the status of a particular condition (mainly in depending
ECUs). ⌋(SRS_Diag_04082)
Note: To comuincate the received general denominator status, the Primary ECU should
make use existing API as offered for SWCs.
Legislation requires that IUMPR tracking shall be stopped for a speciﬁc monitor, if it is
inhibited by another service $07 visible fault.
[SWS_Dem_00299] ⌈As long as an event has Pending status, the Dem module shall
stop increasing the numerator and denominator. ⌋(SRS_Diag_04001)
Based on the related FID (FiM access) and RatioId, the Dem module can determine
which numerator and denominator has to be stopped.
 
RTE
SW-C 1
SW-C 2
SW-C 3
Dcm
Dem
FiM
Exchange of inhibit matrix
Dem_DcmGetInfoTypeValue08()
[IUMPRNumerator]
à RepIUMPRFaultDetect()
No API !
Observe event status
Figure 7.47: Dem calculates IUMPR data based on speciﬁc interface operations
148 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 149 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.8.5
OBD for light duty (OBD2)
Together with the Dcm, this Dem SWS provides standardized AUTOSAR interfaces to
support the OBD services $01 - $0A deﬁned in SAE J1979 [18]. With these services,
Autosar OBD functionality shall be capable of meeting all light duty OBD regulations
worldwide (California OBDII, EOBD, Japan OBD, and all others.)
7.8.5.1
Service $01 Read Current Powertrain Diagnostic Data
With Service $01, the current value of any PID (except PID $02) can be read. For each
PID calculated by the Dem, a dedicated API function Dem_DcmReadDataOfPID<NN>
as described in chapter TBD is provided.
7.8.5.2
Service $02 Read Powertrain Freeze Frame Data
In order to retrieve relevant data a fault entry, the Dem needs access to current data,
addressed via PIDs. For that purpose, a Client (=Dcm/Dem)/Server (=SW-C) interface
is assigned based on conﬁguration items.
[SWS_Dem_00291] ⌈The Dem module shall support only the legislative freeze frame
(record number 0). This will be a single list of PIDs assigned to this freeze frame (refer
to DemPIDClass). ⌋(SRS_Diag_04082)
This means a request by a generic scan tool for record number one and above will be
ignored.
Upon the entry of a fault in the memory, the values of these PIDs/DIDs are requested
through the RTE via a client server interface.
 
RTE
SW-C 1
SW-C 2
SW-C 3
Dem
Dcm
[CSDataServices_<...>]
à ReadData()
Figure 7.48: Dem and Dcm module requests PID data elements of SW-C via ReadData
operation
149 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 150 -->

| DemPidClass DemPidDataElement/ ShortName DataElement M DataElement P DataElement L DataElement O |      |      | DcmDspPid (PID layout) DcmDspPidData/ DcmDspPidData/ DcmDspPidData/ DcmDspPidDataPos DcmDspPidDataDemRef ShortName (Example) e to DataElement M 8 result DataElement L 24 result DataElement O 16 result DataElement P 32 result | DataElemen (implici 0 2 1 3 |
| ------------------------------------------------------------------------------------------------ | ---- | ---- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------- |
|                                                                                                  | refe | renc | e to                                                                                                                                                                                                                             |                             |
|                                                                                                  |      |      |                                                                                                                                                                                                                                  |                             |
|                                                                                                  |      |      |                                                                                                                                                                                                                                  |                             |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00596] ⌈The Dem module shall provide access on PID data elements
of the most important freeze frame being selected for the output of service $02
(OBD freeze frame of the event which caused MIL on) to the Dcm module (refer to
Dem_DcmReadDataOfOBDFreezeFrame). ⌋(SRS_Diag_04082)
Note: The Dem processes and stores only the raw data for service $02. Any PID
header-information and ﬁll bytes are added by the Dcm. The Dcm conﬁguration deﬁnes
the individual PID layout, which also deﬁnes an order of the contained data elements.
Each data element references to its linked element in the Dem conﬁguration (refer to
Figure 47).
The individual data elements of a PID are selected via an index by the Dcm.
[SWS_Dem_00597] ⌈The index values (refer to API parameter DataElementIndex-
OfPID) of Dem_DcmReadDataOfOBDFreezeFrame shall be assigned zerobased and
consecutive. Their order shall be derived from the position of the data elements (refer
to DcmDspPidDataPos, of the referencing DcmDspPidData containers) in the Dcm’s
PID layout. ⌋(SRS_Diag_04082)
Note: This index is not conﬁgured explicitly (to be able to avoid resource overhead for
e.g. mapping tables in the implementation).
DcmDspPid  (PID layout)
DemPidClass
DataElement M
DataElement L
DataElement O
DataElement P
DataElement M
DataElement L
DataElement O
DataElement P
reference to
DcmDspPidData/
ShortName
DcmDspPidData/
DcmDspPidDataPos
(Example)
DataElementIndexOfPID
(implicit index)
DemPidDataElement/
ShortName
DcmDspPidData/
DcmDspPidDataDemRef
Dem PID configuration
Dcm PID configuration
result
result
result
result
DataElementIndexOfPID
(implicit index)
Figure 7.49: PID layout conﬁguration within Dcm (master) and Dem
[SWS_Dem_00623] ⌈The function Dem_DcmGetDTCOfOBDFreezeFrame shall re-
turn the DTC associated with the most important freeze frame being selected for the
output of service $02 (PID $02). ⌋(SRS_Diag_04082)
150 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 151 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.8.5.3
Service $03 - Read Emission-Related Powertrain Diagnostic Trouble
Codes
The diagnostic service provides the OBD DTCs where the DTC Status bit 3 (Con-
ﬁrmedDTC) is currently set. Therefore the interfaces described in chapter 8.3.4.1 will
be used by Dcm.
7.8.5.4
Service $04 - Clear Reset Emission-Related Diagnostic Information
[SWS_Dem_00718] ⌈In Master, Primary and Dependent / Secondary ECUs ex-
ecuting service $04 shall clear all emission-related diagnostic information in primary
and user deﬁned (event) memory (if conﬁgured) as deﬁned in SAE J1979 [18].
⌋(SRS_Diag_04082)
[SWS_Dem_00719] ⌈Executing service $04 shall include non emissionrelated di-
agnostic information (e.g.
Debouncing counter, Event/DTC related status infor-
mation as TestFailedSinceLastClear) of primary and all user deﬁned event mem-
ories (if conﬁgured) in Master, Primary and Dependent / Secondary ECUs.
⌋(SRS_Diag_04082)
[SWS_Dem_00720] ⌈The Master ECU shall inform the Dependent / Secondary
ECUs about the execution of service $04 via the bussystem. ⌋()
[SWS_Dem_00721] ⌈The Dem (of the Master ECU) shall execute the software com-
ponent API <Module>_SetClearDTC to inform a software component about service
$04 execution. The software component shall send this information via the bussystem.
⌋(SRS_Diag_04082)
[SWS_Dem_00722] ⌈The Dem (of a Dependent / Secondary ECU) shall provide
an API Dem_SetClearDTC to get informed about the reception of service $04 execution
by a software component. ⌋(SRS_Diag_04082)
[SWS_Dem_00723] ⌈In Dependent / Secondary ECU service $04 execution shall
lead to reset / erase to all (non emissionrelated and emission-related) DTCs in primary
and all user deﬁned event memories (if conﬁgured). ⌋(SRS_Diag_04082)
7.8.5.5
Service $06 - Support of central DTR handling
With Service $06, an external test tool can request an emissionrelated ECU to return
the supported OBDMIDs (“OBD Monitor Identiﬁer”) and / or the standardized diagnostic
test results associated with the OBDMID.
The OBD related standards (refer to ISO 15031-5 [13] and SAE J1979 [18]) reserve
certain OBDMIDs for the special purpose of obtaining the list of supported OBDMIDs
within the vehicle. These OBDMIDs are called “availability OBDMIDs” and are num-
bered with $00, $20, $40, $60, $80, $A0, $C0 and $E0.
151 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 152 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
In contrast to earlier Autosar releases, the Dem additionally provides interfaces to re-
port latest test results handled per particular identiﬁer (DTR “Diagnostic Test Result“)
introduced for that purpose.
Within the Service $06, the response (apart from the support information) consists of a
data triple with test result, lower and upper limit representing the latest result of a con-
ducted and qualiﬁed monitoring check. In order to refer to a particular component and
a particular certiﬁed test, the response also contains the OBDMID and the TID (“Test
Identiﬁer“). For the external representation of the data, a socalled UnitandScalingID
(UaSID) is passed along with the response onto the tester. From OBD regulation point
of view it is required to have consistent data in Service$06 and Service$07. And in this
scenario, a test has failed if the test result is either less than the lower limit or higher
than the upper limit. Along with this violation of the thresholds, a corresponding Event
has to be reported and vice versa. Note that this consistency is valid strictly only upon
ﬁrst detection of the malfunction, since a healing from Service$07 takes one entire cy-
cle without a failure detected while the Service$06 contents simply represent the latest
test result.
In order to support this consistency requirement, the Dem provides a speciﬁc interface
to report the results per DTR whereas an Event is associated to a DTR on conﬁguration
level to refer to.
Note that the Event serves as master and within its status additional effects such as
enable / storage conditions are encountered. Given a speciﬁc DTR update type (by
conﬁguration), the Event status (Tested, Failed, debounce status etc.) decides whether
a DTR result being reported is further processed or suppressed/ignored.
The Dem offers a service of conversion for the SWC to support a report of test re-
sults and thresholds within the ECU-internal resolution. The conversion onto the tar-
get format (standardized by [17, 19]: uint16, formula according to UaSID) including
a correction in case of rounding effects is done within the Dem. For that reason the
conﬁguration includes a conversion formula similar to the one used by the RTE to de-
scribe physical data (but simpler) where only a linear mapping is supported. Note that
the conversion does not respect the UaSId. The service Need for the DTR provides a
reference to a physical unit (see SWC Template chapter “Physical Units“) and a linear
conversion (see SWC Template chapter “Computation Methods“) of CompuRational-
Coeffs with a maximum of two numerator coefﬁcients and one denominator coefﬁcient,
as well as the desired UaSId During the conﬁguration process, this information is pro-
cessed into a single linear conversion, which is then stored inside the ECUC of the
Dem.
By this central data handling, the aspect of data consistency for Service$07 / $06 is
supported as well as reset in case of fault clear.
[SWS_Dem_00751] ⌈The Dem shall provide data structures and functionality to re-
ceive, store and report Service$06 test results persistently. ⌋()
[SWS_Dem_00752] ⌈The DTRId is assigned by the Dem during the BSW conﬁguration
step. ⌋(SRS_Diag_04129)
152 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 153 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: The Dem refers to a BSW conﬁguration DemDtr which associates
• a DTRId to an EventId
• an indication whether the Monitor will provide data for the minimum limit, maxi-
mum limit, or both
• OBDMID
• TID
• UaSID
• DemDtrUpdateKind
• Coefﬁcients for linear conversion analogous to the SW-C Description (chapter
5.5.)
[SWS_Dem_00753] ⌈For ensuring data consistency, an EventId can only be refer-
enced by at maximum one DTR. ⌋(SRS_Diag_04001)
[SWS_Dem_00754] ⌈The Dem shall use the DemDtrUpdateKind for the evaluation
and processing of reported DTR-values, i.e. DTRs are only forwarded to the Dcm, if the
related event (if it is conﬁgured) has a certain state.
• DEM_DTR_UPDATE_ALWAYS: State of the Event is not considered (default, and
used if DemDtrEventRef is not conﬁgured)
• DEM_DTR_UPDATE_STEADY: Only when the Events pre-debouncing within
Dem is “stuck“ at the FAIL or PASS limit, and the latest result matches the de-
bouncing direction
⌋(SRS_Diag_04082)
[SWS_Dem_00755] ⌈The Dem shall only support a linear mapping, i.e. only support
values for the coefﬁcients b, c, and f. ⌋(SRS_Diag_04082)
Note: ASAM formula coefﬁcients: (ax2 + bx + c) / (dx22 + ex + f) supporting on b, c and
f.
[SWS_Dem_00756] ⌈The Dem shall provide an API Dem_SetDTR within an interface
DTRCentralReport to provide a report mechanism to the SWC for their test results.
Arguments shall be the DTRId, the test value, the minimum and maximum limit, and
a state indicating whether the monitor provides a valid minium limit, maximum limit, or
both, or whether the reported values shall be reset to zero. ⌋(SRS_Diag_04030)
[SWS_Dem_00757] ⌈Based on DemDtrUpdateKind and the status of the associated
event (taking enable/storage conditions into account), the Dem shall either process or
ignore the reported DTR values. ⌋(SRS_Diag_04082)
Note the example with DEM_DTR_UPDATE_STEADY: If an event has reached that
status TESTED starting from an initialized state but has not detected a FAILED, the
received DTR values within the limits are processed (=converted and stored). If the test
result violates its associated limit (cf. control value) while the eventis indeed TESTED
153 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 154 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
and FAILED, the DTR report is processed as well. But if the test result violates its
associated limit (cf. control value) while the event is TESTED and PASSED, the DTR
report is ignored assuming that the EventId is also not updated for good reasons (cf.
enable / storage conditions).
Applying this validation check within the DTR report, the data consistency in Service$06
and $07 is ensured.
[SWS_Dem_00758] ⌈The Dem shall support a conversion of the ECUinternal resolu-
tion into the standardized external uint16 size and resolution according to the conﬁg-
ured and standardized UaSID. For that reason, the conversion formula is conﬁgured
per DTR. It is assumed that the conveyed parameter of the API call contain the values
in the internal size and resolution. The Dem does offer sint32 as parameter for that
reason to cover uint16 as well as sint16 (or even sint32) internal data types. ⌋()
[SWS_Dem_00759] ⌈The Dem shall ensure the validity of the test results vs. thresh-
old(s). If the parameter TestResult passed in Dem_SetDTR is inside/outside the thresh-
olds given by UpperLimit and LowerLimit, Testvalue of Dem_DcmGetDTRData shall
also be inside/outside Upplimvalue and Lowlimvalue. If rounding effects lead to an
unintended change of the meaning, the thresholds shall be shifted by one increment
accordingly to restore the result. ⌋(SRS_Diag_04030)
[SWS_Dem_00760]
⌈
Upon
request
by
the
Dcm,
the
Dem
shall
compute
“Supported-OBDMID” information, i.e.
the “availability OBDMIDs”.
Since the
Dem_DcmGetAvailableOBDMIDs reports only value per standardized OBDMID ($00,
$20, $40...), the Dcm has to call this API iteratively until no further availability OBDMID
is supported. ⌋()
[SWS_Dem_00761] ⌈Upon request by the Dcm, the Dem shall repond with the number
of TIDs per requested OBDMID using the API Dem_DcmGetNumTIDsOfOBDMID. This
value can be used by the Dcm to iteratively request for the DTR data per OBDMID / TID-
index whereas the TID-index loops from 0 to number-of-TIDs minus one. ⌋()
[SWS_Dem_00762] ⌈Upon request by the Dcm, the Dem shall respond with the data
available for a particular OBDMID / TIDindex per requested OBDMID using the API
Dem_DcmGetDTRData. This value can be used by the Dcm to iteratively request for
the DTR data per OBDMID / TIDindex starting from 0 to numberofTIDs minus one.
⌋(SRS_Diag_04082)
[SWS_Dem_00763] ⌈The Dem shall reset the DTR data using the reference to
the Event per DTR, whenever the Event is affected by a fault clear command.
⌋(SRS_Diag_04001)
[SWS_Dem_00764] ⌈If no Event is assigned per DTR, the Dem shall reset the DTR
data upon a Service$04 clear command by the Dcm, i.e. a Dem_DcmClearDTC with:
DTC = DEM_DTC_GROUP_ALL_DTCS
DTCFormat = DEM_DTC_FORMAT_OBD
154 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 155 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DTCOrigin = DEM_DTC_ORIGIN_PRIMARY_MEMORY
⌋(SRS_Diag_04082)
7.8.5.6
Service $07 - Read emission-related diagnostic trouble codes detected
during during current or last completed driving cycle
The diagnostic service provides the OBD DTCs where the DTC Status bit 2 (Pend-
ingDTC) is currently set. Therefore the interfaces described in chapter 8.3.4.1 will be
used by Dcm.
7.8.5.7
Service $0A - Read Emission-Related Diagnostic Trouble Codes with
Permanent Status
Permanent DTCs are stored in the permanent fault memory.
An OBD related DTC entering the permanent fault memory with illuminating the MIL
and leaving it with deactivating the MIL.
The permanent fault memory is robust against ClearDTC and Power Fail.
After a
ClearDTC an event can only be removed from the permanent fault memory under spe-
cial conditions. This special conditions are deﬁned by the OBD regulation.
[SWS_Dem_00300] ⌈The Dem shall be able to handle Permanent DTCs according to
regulations (refer to [21]) within the speciﬁc event memory type "permanent" (refer to
chapter 7.3.4). ⌋(SRS_Diag_04082)
[SWS_Dem_00590] ⌈Events that have been conﬁrmed and activate the MIL (refer
to OBDrelevant DTCs, chapter 7.4.1), shall be stored robustly against ClearDTC or
powerfail (for details confer [21]). ⌋(SRS_Diag_04082)
[SWS_Dem_00301] ⌈The Dem shall provide the ability to access the non-
volatile stored Permanent DTC by ﬁltering for permanent DTCs to the Dcm
(refer
to
chapter
8.3.4.1.6
Dem_DcmSetDTCFilter
and
chapter
8.3.4.1.8
Dem_DcmGetNextFilteredDTC). ⌋(SRS_Diag_04082)
Note:
For
service
$0A,
the
Dcm
uses
the
DTCOrigin
DEM_DTC_ORIGIN_PERMANENT_MEMORY.
[SWS_Dem_01076] ⌈New permanent faults of the current driving cycle shall be re-
ported to the Dcm service $0A request latest after the next OBD driving cycle starts.
⌋(SRS_Diag_04001)
[SWS_Dem_01077] ⌈New permanent faults shall be stored in non-volatile memory
(Next Driving Cycle after WriteAll or after positive Callback from NvM) latest at ECU
shutdown. ⌋(SRS_Diag_04001)
155 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 156 -->

| WWH-OBD DTC class | Priority     |
| ----------------- | ------------ |
| A                 | > B1 DTC     |
| B1                | > B2 DTC     |
| B2                | > C DTC      |
| C                 | > no OBD DTC |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00725] ⌈The Dem of the MIL Master ECU shall provide the interface
Dem_GetPfcCycleQualiﬁed (returning a boolean) (refer to chapter 8.3.8.15) to read the
current state of the PFC cycle. TRUE indicates that during the current OBD driving
cycle the conditions for the PFC cycle have been met. ⌋(SRS_Diag_04082)
Note: A SWC on the MIL Master Ecu forwards the information "Minimum trip conditions
satisﬁed" (PFC cycle) via Bussystem to the primary ECUs.
Note:
A
software
component
in
the
Master
ECU
optionally
polls
the
API
Dem_GetPfcCycleQualiﬁed and send the information via the bussystem.
[SWS_Dem_00728] ⌈The Dem (of a Primary ECU) shall provide the interface
Dem_GetPfcCycleQualiﬁed to get informed that the current OBD driving cycle has met
the criteria for the PFC cycle by a software component. ⌋(SRS_Diag_04082)
7.8.5.8
MIL Handling
Typically, the “MIL Master functionality“ is located in the OBD Master ECU. Only the
MIL Master functionality is allowed to send the MIL request to the instrument cluster.
Primary ECUs must report their Indicator (MIL) request (when the criterion for trig-
gering the MIL is fulﬁlled) to the “MIL Master functionality“.
Primary ECUs could use the function Dem_GetIndicatorStatus to poll the Dem to get
information about an event with a related Indicator (MIL) to inform the “MIL Master
functionality“.
7.8.6
WWH-OBD
7.8.6.1
DTC WWHOBD class
[SWS_Dem_01140] ⌈The Dem shall provide a class value per DTC (to characterize the
impact of a malfunction OBD system’s monitoring capability) according to ISO 14229-
1 [3], Annex D.3 “DTCSeverityMask and DTC class information bit deﬁnitions” (refer
to chapter 8.3.4.1.4 and chapter 8.3.4.1.10), only if conﬁgured for at least one DTC.
⌋(SRS_Diag_04141)
[constr_6109] ⌈The DTC class is only available for ISO 14229-1 [3]DTCs. It is conﬁg-
urable per DTC optionally (refer to DemWWHOBDDTCClass). ⌋()
[constr_6110] ⌈The WWH-OBD DTC priority shall be according table Table 7.4. ⌋()
WWH-OBD DTC class
Priority
A
> B1 DTC
B1
> B2 DTC
B2
> C DTC
C
> no OBD DTC
156 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 157 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Table 7.4: WWH-OBD DTC priority
Note : ISO 27145-3 [22]deﬁnes the following DTC Classes utilizing the severity levels:
No Class, Class A, Class B1, Class B2 and Class C.
7.8.6.2
Continuous-MI counter
The counter Continuous-MI counter is representing the number of engine hours
during which the MIL was continuously commanded to be on.
[SWS_Dem_01141] ⌈If Activation Mode 4 becomes active the counter shall be reset
to 0. ⌋(SRS_Diag_04141)
[SWS_Dem_01142] ⌈The counter shall increment for each engine operating hour
during which the event is detected and the Continuous-MI is commanded to be on.
⌋(SRS_Diag_04141)
[SWS_Dem_01143] ⌈The counter shall halt its value when the Continuous-MI is no
longer commanded to be on. ⌋(SRS_Diag_04141)
[SWS_Dem_01144] ⌈The counter shall continue its incrementation if the Continuous-
MI is again commanded on within three operation sequences. ⌋(SRS_Diag_04141)
[SWS_Dem_01145] ⌈The counter shall reset to zero and start incrementing its value if
the Continuous-MI is again commanded on after more than three operation sequences.
⌋(SRS_Diag_04141)
[SWS_Dem_01146] ⌈The counter shall reset to zero if the Continuous-MI is not com-
manded on after more than 40 warm-up cycles or after more than 200 engine operating
hours or upon a ClearDTC request. ⌋(SRS_Diag_04141)
[SWS_Dem_01147] ⌈The counter shall be reported as a two byte value. If any count
operation occurs which would cause a counter to roll over past 0x00FF then the count
value shall instead be maintained at 0x00FF. ⌋(SRS_Diag_04141)
[SWS_Dem_01148] ⌈The counter shall be stored non-volatile. ⌋(SRS_Diag_04141)
7.8.6.3
Cumulative Continuous-MI counter (Master ECU)
The counter Cumulative Continuous-MI counter is representing the number of
engine hours during which MIL has been continuously commanded to be on during its
lifetime. The counter shall only be implemented in the VOBD.
[SWS_Dem_01149] ⌈The counter shall increment for each engine operating hour
during which the event is detected and the Continuous-MI is commanded to be on,
⌋(SRS_Diag_04141)
157 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 158 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_01150] ⌈The counter shall halt its value when the Continuous-MI is no
longer commanded to be on, ⌋(SRS_Diag_04141)
[SWS_Dem_01151] ⌈The counter shall never be reset. ⌋(SRS_Diag_04141)
[SWS_Dem_01152] ⌈The counter shall be reported as a two byte value. If any count
operation occurs which would cause a counter to roll over past 0x00FF then the count
value shall instead be maintained at 0x00FF. ⌋(SRS_Diag_04141)
[SWS_Dem_01153] ⌈The counter shall be stored non-volatile. ⌋(SRS_Diag_04141)
7.8.6.4
Class B1 counter
The Class B1 counter is representing the number of engine hours during which a
Class B1 has been Conﬁrmed and TestFailed. The counter can be implemented as
global, i.e. one counter per ECU or local, i.e. one counter per B1 Event. The Dem
module supports only the global B1 counter.
[SWS_Dem_01154] ⌈The B1 counter shall increment for each 1 hour engine operating
hour during which at least one Class B1 event is detected as Conﬁrmed and TestFailed.
⌋(SRS_Diag_04141)
[SWS_Dem_01155] ⌈The B1 counter shall latch its value when no Class B1 event
is no longer detected as Conﬁrmed and TestFailed or after a ClearDTC request.
⌋(SRS_Diag_04141)
The B1 counter continue its incrementation if a Class B1 event is again detected as
Conﬁrmed and TestFailed.
[SWS_Dem_01156] ⌈The B1 counter shall reset to zero after three consecutive oper-
ating sequences where no Class B1 event have been detected. ⌋(SRS_Diag_04141)
[SWS_Dem_01157] ⌈If B1 Counter exceeds 200 engine operating hours and no Class
B1 event have been detected the counter shall be set to 190. ⌋(SRS_Diag_04141)
[SWS_Dem_01158] ⌈The B1 counter shall be reported as a two byte value. If any
count operation occurs which would cause a counter to roll over past 0x00FF then the
count value shall instead be latched at 0x00FF. ⌋(SRS_Diag_04141)
[SWS_Dem_01159]
⌈
The
B1
counter
shall
be
stored
non-volatile.
⌋(SRS_Diag_04141)
7.8.6.5
Activation Mode
Activation Mode Escalation
[SWS_Dem_01160] ⌈If the B1 counter exceeds 200 engine operating hours the Ac-
tivation Mode 4 shall be active. ⌋(SRS_Diag_04141)
158 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 159 -->

| Condition                                  | Activation Mode | Indicator Status              |
| ------------------------------------------ | --------------- | ----------------------------- |
| No WWH-OBD event active                    | 1               | DEM INDICATOR OFF _ _         |
| Class C event active                       | 2               | DEM INDICATOR ON DEMAND _ _ _ |
| Class B event active and B1 counter < 200h | 3               | DEM INDICATOR SHORT _ _       |
| Class A event active or B1 counter >= 200h | 4               | DEM INDICATOR CONTINUOUS _ _  |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_01161] ⌈If at least one Class A event is Conﬁrmed and TestFailed the
Activation Mode 4 shall be active. ⌋(SRS_Diag_04141)
Activation Mode Deescalation/ Healing
[SWS_Dem_01162] ⌈If Activation Mode 4 is active and no Activation Mode
4 relevant condition is present anymore, then the Activation Mode 3 shall be acti-
vated. ⌋(SRS_Diag_04141)
[SWS_Dem_01163] ⌈If Activation Mode 4 has been degraded to Activation
Mode 3 and an Activation Mode 4 relevant event is conﬁrmed the Activa-
tion Mode 4 shall be reactivated if the conﬁgured value of EventFailureCycleCoun-
terThreshold is reached. ⌋(SRS_Diag_04141)
[SWS_Dem_01164] ⌈If Activation Mode 3 is active and no Activation Mode
3 and Activation Mode 4 relevant condition is present, then the Activation
Mode 1 shall be set. ⌋(SRS_Diag_04141)
[SWS_Dem_01165] ⌈If an Class C event is Conﬁrmed and TestFailed and no Acti-
vation Mode 3 or Activation Mode 4 is active, the Activation Mode 2 shall
be set to active. ⌋(SRS_Diag_04141)
[SWS_Dem_01166] ⌈The function Dem_GetIndicatorStatus shall return the cur-
rent "indicator status"(refer to
Table 7.5) of those events referenced by the Dem-
MILIndicatorRef. The conditions for the activation modes are deﬁned in
Table 7.5.
⌋(SRS_Diag_04141)
Condition
Activation Mode
Indicator Status
No WWH-OBD event active
DEM_INDICATOR_OFF
Class C event active
DEM_INDICATOR_ON_DEMAND
Class B event active and B1 counter
< 200h
DEM_INDICATOR_SHORT
Class A event active or B1 counter
>= 200h
DEM_INDICATOR_CONTINUOUS
Table 7.5: Mapping of conditions to the activation mode
7.8.6.6
Freeze Frame 0x00
The Freeze Frame shall provide the operating conditions of the vehicle at the time of
malfunction detection.
[SWS_Dem_01170] ⌈The legislative Freeze Frame 0x00 shall be stored on transition
of DTC status bit 2 (PendingDTC) from 0 to 1 (via DemFreezeFrameRecordTrigger set
to DEM_TRIGGER_ON_PENDING). ⌋(SRS_Diag_04141)
[SWS_Dem_01171] ⌈The update behavior if the Freeze Frame 0x00 is updated on
transition of DTC status bit 3 (ConﬁrmedDTC) from 0 to 1, can be conﬁgured using
DemFreezeFrameRecordUpdate. ⌋(SRS_Diag_04141)
159 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 160 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_01172] ⌈The storage/reporting of freeze frame information associated
with a Class A malfunction shall take precedence over a Class B1 malfunction which
shall take precedence over a Class B2 malfunction and likewise for information associ-
ated with a Class C malfunction. ⌋(SRS_Diag_04141)
[SWS_Dem_01173] ⌈The ﬁrst malfunction detected shall take precedence over the
most recent malfunction unless the most recent malfunction is of a higher class.
⌋(SRS_Diag_04141)
[SWS_Dem_01174] ⌈The Freeze Frame 0x00 shall be erased if the event was re-
moved from fault memory due to aging. ⌋(SRS_Diag_04141)
[SWS_Dem_01175] ⌈The legislative Freeze Frame 0x00 is conﬁgured ana-
logues to the non-emission related freeze frames described in chapter 7.3.7.1.
⌋(SRS_Diag_04141)
7.8.6.7
Extended Data Record 0x90
Extended Data Record 0x90 is not supported due to a single B1 counter only supported
in Dem.
7.8.6.8
Aging
[SWS_Dem_01176] ⌈Additional to event aging described in chapter 7.6.10 the event
shall be aged after 200 hours of engine operation while the aging conditions are met.
⌋(SRS_Diag_04141)
[constr_6111] ⌈An OBD related DTC shall have an aging counter threshold of 40. ⌋()
[constr_6112] ⌈An OBD related DTC shall have the Warm-Up cycle as aging cycle. ⌋()
7.8.6.9
Service $19 42 - Read WWH-OBD DTC By Mask Record
This diagnostic service returns the OBD related DTCs that will match the given DTC
Status mask and DTC Severity mask.
[SWS_Dem_01177] ⌈The interface Dem_DcmGetDTCSeverityAvailabilityMask shall
provide the DtcSeverityAvailabilityMask to the DCM. ⌋(SRS_Diag_04141)
Note: The DTCSeverityAvailabilityMask can be derived from the conﬁgured DTC sever-
ity and the WWH-OBD DTC class.
160 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 161 -->

|                     |                   |                         | DM representation |              |
| ------------------- | ----------------- | ----------------------- | ----------------- | ------------ |
| SetFilter Parameter | DTC Status filter | further filter criteria | AllDTCs           | EmissionDTCs |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.8.6.10
Service $14 FFFF33 - Clear Emission Related DTCs
[SWS_Dem_01178] ⌈In addition to chapter 7.6.2.2 the Dem shall clear/reset the fol-
lowing values:
• Activation Mode
• Readiness (PID $01, PID $41 and PID $90)
• Continuous-MI Counter
• Highest ECU B1 Counter
• B1 Counter
• Legislative Freeze Frame
⌋(SRS_Diag_04141)
[SWS_Dem_01179] ⌈Service $14 FFFF33 shall clear all DTCs (WWH-OBD DTCs and
UDS DTCs) ⌋(SRS_Diag_04141)
7.9
J1939 speciﬁc functionality
The Dem module is capable to support J1939 networks. On these, it uses a J1939
speciﬁc DTC.
[SWS_Dem_00845] ⌈The J1939 support shall be available in case the conﬁguration
container DemGeneralJ1939 (see DemGeneral) is present. ⌋(SRS_Diag_04112)
7.9.1
Read DTC
[SWS_Dem_00855] ⌈The function Dem_J1939DcmSetDTCFilter (refer to chap-
ter 8.3.6.1.1) shall set the ﬁlter mask attributes to be used for the subsequent calls of
Dem_J1939DcmGetNumberOfFilteredDTC and Dem_J1939DcmGetNextFilteredDTC,
and reset an internal counter to the ﬁrst event. ⌋()
[SWS_Dem_00856] ⌈The ﬁlter mask attributes set via Dem_J1939DcmSetDTCFilter
shall be used until the next call of Dem_J1939DcmSetDTCFilter or Dem initialization.
⌋(SRS_Diag_04112)
[SWS_Dem_00857] ⌈The function Dem_J1939DcmSetDTCFilter shall return the cur-
rent composite status of the J1939 lamps. The matching ﬁlter citreria are deﬁned in
Table 7.6. ⌋()
DM representation
SetFilter Parameter
DTC Status ﬁlter
further ﬁlter
criteria
AllDTCs
EmissionDTCs
161 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 162 -->

| DEM J1939DTC ACTIVE _ _              | (ConfirmedDTC == 1 AND TestFailed == 1) OR MIL ON _ | n/a                              | DM01 | DM12 |
| ------------------------------------ | --------------------------------------------------- | -------------------------------- | ---- | ---- |
| DEM J1939DTC _ _ PREVIOUSLY ACTIVE _ | ConfirmedDTC == 1 AND TestFailed == 0 AND MIL OFF _ | n/a                              | DM02 | DM23 |
| DEM J1939DTC PENDING _ _             | PendingDTC == 1                                     | n/a                              | DM27 | DM06 |
| DEM J1939DTC _ _ PERMANENT           | n/a                                                 | permanent memory entry available | n/a  | DM28 |
| DEM J1939DTC _ CURRENTLY ACTIVE _ _  | TestFailed == 1                                     | n/a                              | DM35 | n/a  |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DEM_J1939DTC_ACTIVE
(ConﬁrmedDTC == 1
AND TestFailed == 1) OR
MIL_ON
n/a
DM01
DM12
DEM_J1939DTC_
PREVIOUSLY_ACTIVE
ConﬁrmedDTC == 1 AND
TestFailed == 0 AND
MIL_OFF
n/a
DM02
DM23
DEM_J1939DTC_PENDING
PendingDTC == 1
n/a
DM27
DM06
DEM_J1939DTC_
PERMANENT
n/a
permanent
memory
entry
available
n/a
DM28
DEM_J1939DTC
_CURRENTLY_ACTIVE
TestFailed == 1
n/a
DM35
n/a
Table 7.6: Types of errors which can be detected by the Dem module
Each reading of DTC returns a composite lamp status of the following lamps:
a) Malfunction Indicator Lamp
b) Red Stop Lamp
c) Amber Warning Lamp
d) Protect Lamp
7.9.1.1
Composite Malfunction Indicator Lamp Status
[SWS_Dem_00858] ⌈The composite “Malfunction Indicator Lamp” shall be set
to “Lamp Off” in case the Indicator referenced by DemMILIndicatorRef has
an IndicatorStatus DEM_INDICATOR_OFF. All other IndicatorStatus states than
“DEM_INDICATOR_OFF” shall set the composite Malfunction Indicator Lamp to “Lamp
On”. ⌋(SRS_Diag_04110)
[SWS_Dem_00859] ⌈The composite “Flash Malfunction Indicator Lamp” shall
be set to “Unavailable / Do Not Flash” (0x03) in case the Indicator refer-
enced by DemMILIndicatorRef has an IndicatorStatus DEM_INDICATOR_OFF or
DEM_INDICATOR_CONTINUOUS. ⌋(SRS_Diag_04110)
[SWS_Dem_00860] ⌈The composite “Flash Malfunction Indicator Lamp” shall be set
to “Slow Flash” (0x00) in case the Indicator referenced by DemMILIndicatorRef has an
IndicatorStatus DEM_INDICATOR_SLOW_FLASH. ⌋(SRS_Diag_04110)
[SWS_Dem_00861] ⌈The composite “Flash Malfunction Indicator Lamp” shall be set
to “Fast Flash” (0x01) in case the Indicator referenced by DemMILIndicatorRef has an
IndicatorStatus DEM_INDICATOR_FAST_FLASH. ⌋(SRS_Diag_04110)
162 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 163 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.9.1.2
Composite Red Stop Lamp Status
[SWS_Dem_00862] ⌈The composite “Red Stop Lamp” shall be set to “Lamp
Off”
in
case
the
Indicator
referenced
by
DemRedStopLampIndicatorRef
has
an IndicatorStatus DEM_INDICATOR_OFF. All other IndicatorStatus states than
“DEM_INDICATOR_OFF” shall set the composite Red Stop Lamp to “Lamp On”.
⌋(SRS_Diag_04110)
[SWS_Dem_00863]
⌈
The
composite
“Flash
Red
Stop
Lamp”
shall
be
set
to “Unavailable / Do Not Flash” (0x03) in case the Indicator referenced by
DemRedStopLampIndicatorRef has an IndicatorStatus DEM_INDICATOR_OFF or
DEM_INDICATOR_CONTINUOUS. ⌋(SRS_Diag_04110)
[SWS_Dem_00864] ⌈The composite “Flash Red Stop Lamp” shall be set to “Slow
Flash” (0x00) in case the Indicator referenced by DemRedStopLampIndicatorRef has
an IndicatorStatus DEM_INDICATOR_SLOW_FLASH. ⌋(SRS_Diag_04112)
[SWS_Dem_00865] ⌈The composite “Flash Red Stop Lamp” shall be set to “Fast
Flash” (0x01) in case the Indicator referenced by DemRedStopLampIndicatorRef has
an IndicatorStatus DEM_INDICATOR_FAST_FLASH. ⌋(SRS_Diag_04069)
7.9.1.3
Composite Amber Warning Lamp Status
[SWS_Dem_00866] ⌈The composite “Amber Warning Lamp” shall be set to “Lamp
Off” in case the Indicator referenced by DemAmberWarningLampIndicatorRef has
an IndicatorStatus DEM_INDICATOR_OFF. All other IndicatorStatus states than
DEM_INDICATOR_OFF shall set the composite Amber Warning Lamp to “Lamp On”.
⌋(SRS_Diag_04110)
[SWS_Dem_00867] ⌈The composite “Amber Warning Lamp” shall be set to
“Unavailable / Do Not Flash” (0x03) in case the Indicator referenced by De-
mAmberWarningLampIndicatorRef has an IndicatorStatus DEM_INDICATOR_OFF or
DEM_INDICATOR_CONTINUOUS. ⌋()
[SWS_Dem_00868] ⌈The composite “Flash Amber Warning Lamp” shall be
set to “Slow Flash” (0x00) in case the Indicator referenced by DemAmber-
WarningLampIndicatorRef has an IndicatorStatus DEM_INDICATOR_SLOW_FLASH.
⌋(SRS_Diag_04110)
[SWS_Dem_00869] ⌈The composite “Flash Amber Warning Lamp” shall be set to
“Fast Flash” (0x01) in case the Indicator referenced by DemAmberWarningLampIndi-
catorRef has an IndicatorStatus DEM_INDICATOR_FAST_FLASH. ⌋()
7.9.1.4
Composite Protect Lamp Status
[SWS_Dem_00870] ⌈The composite “Protect Lamp” shall be set to “Lamp Off” in
case the Indicator referenced by DemProtectLampIndicatorRef has an IndicatorStatus
163 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 164 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DEM_INDICATOR_OFF. All other IndicatorStatus states than DEM_INDICATOR_OFF
shall set the composite Protect Lamp to “Lamp On”. ⌋()
[SWS_Dem_00871]
⌈
The
composite
“Flash
Protect
Lamp”
shall
be
set
to
“Unavailable
/
Do
Not
Flash”
(0x03)
in
case
the
Indicator
referenced
by
DemProtectLampIndicatorRef has an IndicatorStatus DEM_INDICATOR_OFF or
DEM_INDICATOR_CONTINUOUS. ⌋()
[SWS_Dem_00872] ⌈The composite “Flash Protect Lamp” shall be set to “Slow Flash”
(0x00) in case the Indicator referenced by DemProtectLampIndicatorRef has an Indi-
catorStatus DEM_INDICATOR_SLOW_FLASH. ⌋(SRS_Diag_04110)
[SWS_Dem_00873] ⌈The composite “Flash Protect Lamp” shall be set to “Fast Flash”
(0x01) in case the Indicator referenced by DemProtectLampIndicatorRef has an Indi-
catorStatus DEM_INDICATOR_FAST_FLASH. ⌋(SRS_Diag_04110)
7.9.1.5
DTC data acqusition
[SWS_Dem_00874] ⌈The function Dem_J1939DcmGetNumberOfFilteredDTC shall
return the number of J1939 DTCs matching the deﬁned ﬁlter criteria of Table 4 for a
speciﬁc node deﬁned by the function call of Dem_J1939DcmSetDTCFilter.
• In case the function has calculated the total number of matching DTCs, the return
value shall be DEM_NUMBER_OK.
• In case the search needs to be interrupted due to internal implementations
or limitations, the return value can be set to DEM_NUMBER_PENDING.
The out parameter needs not to be valid in this case.
The next call of
Dem_J1939DcmGetNumberOfFilteredDTC should continue after the interrupted
element.
⌋(SRS_Diag_04112)
[SWS_Dem_00875] ⌈Each call of the function Dem_J1939DcmGetNextFilteredDTC
shall search for the next event having a J1939DTC assigned and matching
the ﬁlter criteria of Table 4 for the node (see DemJ1939DTC_J1939NodeRef)
provided by the function call of Dem_J1939DcmSetDTCFilter.
In case no
more events are matching the ﬁlter criteria, the function return value shall be
DEM_FILTERED_NO_MATCHING_ELEMENT. The out parameters need not to be
valid in this case. ⌋()
[SWS_Dem_00877] ⌈In case the function Dem_J1939DcmGetNextFilteredDTC has
found an event matching the ﬁlter criteria it shall return the corresponding J1939DTC
(refer to DemDTCAttributes for details) and the corresponding occurrence counter.
The return value shall be DEM_FILTERED_OK. In case the search needs to be in-
terrupted due to internal implementations or limitations, the return value can be set to
DEM_FILTERED_PENDING. The out parameter needs not to be valid in this case. The
next call of Dem_J1939DcmGetNextFilteredDTC should continue after the interrupted
164 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 165 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
element. In case the occurrence counter is above +126 (0x7F), the returned values
shall be set to +126 (0x7F). ⌋(SRS_Diag_04111)
7.9.2
Clear DTCs
For deﬁnition of locking the clearing process, refer to chapter 7.6.2.2.
[SWS_Dem_00878] ⌈The Dem module shall provide the Dem_J1939DcmClearDTC
(refer to chapter 8.3.6.2.1) to the J1939Dcm [7] for deleting all active or previously
active DTCs from the event memory. This shall trigger also initializing of related
SW-Cs / BSW modules according to [SWS_Dem_00003]. ⌋()
When one of the diagnostic messages DM03 and DM11 of SAE J1939-73 [15] are
requested, all active (DM11) or previously active (DM03) DTCs have to be cleared,
along with additional information like freeze frames.
[SWS_Dem_00879] ⌈The function Dem_J1939DcmClearDTC shall clear the status of
all event(s) related to the speciﬁed DTC(s), as well as all associated event memory
entries for these event(s). ⌋(SRS_Diag_04117)
Note: Exceptions may apply due to [SWS_Dem_00514].
7.9.3
DM31
The DM31 provides the applicable lamp(s) and their status for each individual
DTC, wherefore the DTC-speciﬁc lamp status needs to be returned by the function
Dem_J1939DcmGetNextDTCwithLampStatus.
[SWS_Dem_00880] ⌈Each call to Dem_J1939DcmFirstDTCwithLampStatus shall set
the internal counter to the ﬁrst event having a J1939DTC for this particular “node”
assiged. ⌋(SRS_Diag_04113)
[SWS_Dem_00881] ⌈Each call to Dem_J1939DcmGetNextDTCwithLampStatus shall
search for the next event having a J1939DTC assigned for “node” set by the
function Dem_J1939DcmFirstDTCwithLampStatus.
In case no more events are
available that have a J1939DTC assigend, the function return value shall be
DEM_FILTERED_NO_MATCHING_ELEMENT. The out parameter needs not to be
valid in this case. ⌋(SRS_Diag_04113)
[SWS_Dem_00882] ⌈In case Dem_J1939DcmGetNextDTCwithLampStatus has
found an event matching the ﬁlter criteria it shall return the J1939DTC speciﬁc sta-
tus of the lamps (refer to following sections for details), the corresponding J1939DTC
(refer DemDTCAttributes for details) and the corresponding occurrence counter. The
return value shall be DEM_FILTERED_OK. In case the search needs to be inter-
rupted due to internal implementations or limitations, the return value can be set to
DEM_FILTERED_PENDING. The out parameter needs not to be valid in this case. The
next call of Dem_J1939DcmGetNextDTCwithLampStatus should continue after the in-
165 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 166 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
terrupted element. In case the occurrence counter is above +126 (0x7F), the returned
values shall be set to +126 (0x7F). ⌋(SRS_Diag_04113)
7.9.3.1
Malfunction Indicator Lamp
[SWS_Dem_00883] ⌈The DTCspeciﬁc “Malfunction Indicator Lamp” returned in the
function Dem_J1939DcmGetNextDTCwithLampStatus shall be set to “Lamp On” in
case the corresponding event has assigned the Indicator referenced by DemMILIndica-
torRef and the UDS DTC status bit 7 (WarningIndicator) is active (set to 1), otherwise
it shall be set to ’Lamp Off’. ⌋(SRS_Diag_04110)
[SWS_Dem_00884] ⌈The DTC-speciﬁc “Flash Malfunction Indicator Lamp” shall be
set to “Unavailable / Do Not Flash” (0x03) in case the corresponding event has set
“Lamp On” and the DemIndicatorBehaviour of the Indicator referenced by DemMILIndi-
catorRef is set to DEM_INDICATOR_CONTINUOUS. ⌋(SRS_Diag_04110)
[SWS_Dem_00885] ⌈The DTC-speciﬁc “Flash Malfunction Indicator Lamp” shall be
set to “Slow Flash” (0x00) in case the corresponding event has set “Lamp On” and
the DemIndicatorBehaviour of the Indicator referenced by DemMILIndicatorRef is set
to DEM_INDICATOR_SLOW_FLASH. ⌋(SRS_Diag_04110)
[SWS_Dem_00886] ⌈The DTC-speciﬁc “Flash Malfunction Indicator Lamp” shall be
set to “Fast Flash” (0x01) in case the corresponding event has set “Lamp On” and the
DemIndicatorBehaviour of the Indicator referenced by DemMILIndicatorRef is set to
DEM_INDICATOR_FAST_FLASH. ⌋(SRS_Diag_04069)
7.9.3.2
Red Stop Lamp
[SWS_Dem_00887] ⌈The DTC-speciﬁc “Red Stop Lamp” returned in the function
Dem_J1939DcmGetNextDTCwithLampStatus shall be set to “Lamp On” in case the
corresponding event has assigned the Indicator referenced by DemRedStopIndicator-
Ref and the UDS DTC status bit 7 (WarningIndicator) is active (set to 1), otherwise it
shall be set to “Lamp Off”. ⌋(SRS_Diag_04110)
[SWS_Dem_00888] ⌈The DTC-speciﬁc “Flash Red Stop Lamp” shall be set to “Un-
available / Do Not Flash” (0x03) in case the corresponding event has set “Lamp On”
and the DemIndicatorBehaviour of the Indicator referenced by DemRedStopIndicator-
Ref is set to DEM_INDICATOR_CONTINUOUS. ⌋()
[SWS_Dem_00889] ⌈The DTC-speciﬁc “Flash Red Stop Lamp” shall be set to “Slow
Flash” (0x00) in case the corresponding event has set “Lamp On” and the De-
mIndicatorBehaviour of the Indicator referenced by DemRedStopIndicatorRef is set
to DEM_INDICATOR_SLOW_FLASH. ⌋(SRS_Diag_04110)
[SWS_Dem_00890] ⌈The DTC-speciﬁc “Flash Red Stop Lamp” shall be set to “Fast
Flash” (0x01) in case the corresponding event has set “Lamp On” and the De-
166 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 167 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
mIndicatorBehaviour of the Indicator referenced by DemRedStopIndicatorRef is set
to DEM_INDICATOR_FAST_FLASH. ⌋()
7.9.3.3
Amber Warning Lamp
[SWS_Dem_00891] ⌈The DTC-speciﬁc “Amber Warning Lamp” returned in the
function Dem_J1939DcmGetNextDTCwithLampStatus shall be set to “Lamp On” in
case the corresponding event has assigned the Indicator referenced by DemAmber-
WarningIndicatorRef and the UDS DTC status bit 7 (WarningIndicator) is active (set to
1), otherwise it shall be set to “Lamp Off”. ⌋()
[SWS_Dem_00892] ⌈The DTC-speciﬁc “Flash Amber Warning Lamp” shall be set to
“Unavailable / Do Not Flash” (0x03) in case the corresponding event has set “Lamp On”
and the DemIndicatorBehaviour of the Indicator referenced by DemAmberWarningIndi-
catorRef is set to DEM_INDICATOR_CONTINUOUS. ⌋()
[SWS_Dem_00893] ⌈The DTC-speciﬁc “Flash Amber Warning Lamp” shall be set
to “Slow Flash” (0x00) in case the corresponding event has set “Lamp On” and the
DemIndicatorBehaviour of the Indicator referenced by DemAmberWarningIndicatorRef
is set to DEM_INDICATOR_SLOW_FLASH. ⌋(SRS_Diag_04110)
[SWS_Dem_00894] ⌈The DTC-speciﬁc “Flash Amber Warning Lamp” shall be set
to “Fast Flash” (0x01) in case the corresponding event has set “Lamp On” and the
DemIndicatorBehaviour of the Indicator referenced by DemAmberWarningIndicatorRef
is set to DEM_INDICATOR_FAST_FLASH. ⌋(SRS_Diag_04110)
7.9.3.4
Protect Lamp
[SWS_Dem_00895] ⌈The DTC-speciﬁc “Protect Lamp” returned in the function
Dem_J1939DcmGetNextDTCwithLampStatus shall be set to “Lamp On” in case the
corresponding event has assigned the Indicator referenced by DemProtectLampIndi-
catorRef and the UDS DTC status bit 7 (WarningIndicator) is active (set to 1), otherwise
it shall be set to “Lamp Off”. ⌋(SRS_Diag_04110)
[SWS_Dem_00896] ⌈The DTC-specifc “Flash Protect Lamp” shall be set to “Unavail-
able / Do Not Flash” (0x03) in case the corresponding event has set “Lamp On” and the
DemIndicatorBehaviour of the Indicator referenced by DemProtectLampIndicatorRef is
set to DEM_INDICATOR_CONTINUOUS. ⌋(SRS_Diag_04069)
[SWS_Dem_00897] ⌈The DTC-specifc “Flash Protect Lamp” shall be set to “Slow
Flash” (0x00) in case the corresponding event has set “Lamp On” and the DemIndi-
catorBehaviour of the Indicator referenced by DemProtectLampIndicatorRef is set to
DEM_INDICATOR_SLOW_FLASH. ⌋(SRS_Diag_04110)
[SWS_Dem_00898] ⌈The DTC-specifc “Flash Protect Lamp” shall be set to “Fast
Flash” (0x01) in case the corresponding event has set “Lamp On” and the DemIndi-
167 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 168 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
catorBehaviour of the Indicator referenced by DemProtectLampIndicatorRef is set to
DEM_INDICATOR_FAST_FLASH. ⌋()
7.9.4
FreezeFrame
[SWS_Dem_00899]
⌈
The
function
Dem_J1939DcmSetFreezeFrameFilter
shall set the ﬁlter mask attributes to be used for the subsequent calls of
Dem_J1939DcmGetNextFreezeFrame,
and
reset
an
internal
counter
to
the
ﬁrst freeze frame.
The ﬁlter mask attributes shall be used until the next call
of
Dem_J1939DcmSetFreezeFrameFilter
or
Dem
initialization.
The
match-
ing
ﬁlter
citreria
are
DEM_J1939DCM_FREEZEFRAME
(ﬁltering
the
data
in
DemJ1939FreezeFrameClassRef)
or
DEM_J1939DCM_EXPANDED_FREEZE-
FRAME
(ﬁltering
the
data
in
DemJ1939ExpandedFreezeFrameClassRef).
⌋(SRS_Diag_04111)
[SWS_Dem_00900] ⌈Each function call of Dem_J1939DcmGetNextFreezeFrame
shall step to the next (Expanded-)FreezeFrame for a speciﬁc node deﬁned by the ﬁl-
ter criteria (FreezeFrameKind and node) of Dem_J1939DcmSetFreezeFrameFilter. In
case no more (Expanded-)FreezeFrames are matching the ﬁlter criteria, the function
shall return DEM_FILTERED_NO_MATCHING_ELEMENT. The out parameters need
not to be valid in this case. ⌋(SRS_Diag_04111)
[SWS_Dem_00901] ⌈The function Dem_J1939DcmGetNextFreezeFrame shall trig-
ger
the
Det
error
DEM_E_WRONG_CONDITION
in
case
of
not
supported
FreezeFrameKind.
Valid
values
are
DEM_J1939DCM_FREEZEFRAME
and
DEM_J1939DCM_EXPANDED_FREEZE-FRAME. ⌋(SRS_Diag_04111)
[SWS_Dem_00902] ⌈In case the search of [SWS_Dem_00901] needs to be inter-
rupted due to internal implementations or limitations, the return value can be set to
DEM_FILTERED_PENDING. The out parameter needs not to be valid in this case.
The next call of Dem_J1939DcmGetNextFreezeFrame should continue after the inter-
rupted element. ⌋(SRS_Diag_04111)
[SWS_Dem_00903] ⌈In case the function Dem_J1939DcmGetNextFreezeFrame has
found a FreezeFrame, the Dem shall:
• Check if the buffer in the BufSize parameter is big enough to hold the (Expanded-
)FreezeFrame.
If not, DEM_FILTERED_BUFFER_TOO_SMALL shall be re-
turned without any further actions. The out parameters need not to be valid in
this case.
• Copy the (Expanded-)FreezeFrame data into the buffer provided by the parameter
DestBuffer (in case of Expanded FreezeFrames without any SPN informations).
Unused bits shall be ﬁlled with “0”.
168 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 169 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
• Set the parameter J1939DTC to the corresponding J1939DTC value (refer
DemDTCAttributes for details) and the parameter OccurrenceCounter to the cor-
responding occurrence counter value.
• Return with DEM_FILTERED_OK. In case the occurrence counter is above +126
(0x7F), the returned value shall be set to +126 (0x7F).
⌋(SRS_Diag_04111)
7.9.4.1
SPNs in ExpandedFreezeFrame
[SWS_Dem_00904] ⌈Each call to Dem_J1939DcmGetNextSPNInFreezeFrame shall
step to the next SPN of the ExpandedFreezeFrame deﬁnition for a speciﬁc node. In
case no more SPN of the ExpandedFreezeFrame deﬁnition is available, the function
return value shall be DEM_FILTERED_NO_MATCHING_ELEMENT. The out parame-
ter needs not to be valid in this case. ⌋(SRS_Diag_04111)
[SWS_Dem_00905] ⌈In case the search of [SWS_Dem_00904] needs to be inter-
rupted due to internal implementations or limitations, the return value can be set to
DEM_FILTERED_PENDING. The out parameter needs not to be valid in this case.
The next call of Dem_J1939DcmGetNextSPNInFreezeFrame should continue after the
interrupted element. ⌋(SRS_Diag_04111)
[SWS_Dem_00906] ⌈The function Dem_J1939DcmGetNextSPNInFreezeFrame shall
trigger the Det error DEM_E_WRONG_CONDITION in case of not supported Freeze-
FrameKind. Valid value is Dem_SPNsInExpandedFreezeFrame. ⌋(SRS_Diag_04057,
SRS_Diag_04111)
[SWS_Dem_00907] ⌈In case Dem_J1939DcmGetNextSPNInFreezeFrame has found
an SPN of the ExpandedFreezeFrame deﬁnition, the Dem shall:
• Check if the buffer in the BufSize parameter is big enough to hold the (Expanded-
)FreezeFrame.
If not, DEM_FILTERED_BUFFER_TOO_SMALL shall be re-
turned without any further actions. The out parameters need not to be valid in
this case.
• Copy the (Expanded-)FreezeFrame data into the buffer provided by the parameter
DestBuffer (in case of Expanded FreezeFrames without any SPN informations).
Unused bits shall be ﬁlled with “0”.
• Set the parameter J1939DTC to the corresponding J1939DTC value (refer
DemDTCAttributes for details) and the parameter OccurrenceCounter to the cor-
responding occurrence counter value.
• Return with DEM_FILTERED_OK. In case the occurrence counter is above +126
(0x7F), the returned value shall be set to +126 (0x7F).
⌋(SRS_Diag_04111)
169 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 170 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.9.5
Diagnostic Readiness
The Dem module needs to calculate internally the (Non-)Continuously Monitored Sys-
tems support and status for “Diagnostic Readiness 1” (DM05), “Diagnostic Readiness
2” (DM21), and “Diagnostic Readiness 3” (DM26).
[SWS_Dem_00908] ⌈The J1939 events shall use the conﬁguration parameter De-
mEventOBDReadinessGroup (refer to DemObdDTC) to assign individual events to a
Continuously or Non-Continuously Monitored System. ⌋()
Dem_J1939DcmReadDiagnosticReadiness1 reports the diagnostics information that
relates to diagnostic readiness according DM05.
[SWS_Dem_00909] ⌈A call of Dem_J1939DcmReadDiagnosticReadiness1 shall re-
port a response message based on the J1939-73 [15] DM05 deﬁnition:
• “Active Trouble Codes” shall report the number of active DTCs identical to
the number of ﬁltered DTCs by Dem_J1939DcmSetDTCFilter (Dem_Active,
DEM_DTC_KIND_ALL_DTCS).
• “Previously
Active
Trouble
Codes”
shall
report
the
num-
ber
of
previously
active
DTCs
identical
to
the
number
of
ﬁl-
tered
DTCs
by
Dem_J1939DcmSetDTCFilter
(Dem_PreviouslyActive,
DEM_DTC_KIND_ALL_DTCS).
• “OBD Compliance” shall be based on the conﬁguration parameter DemOBDCom-
pliancy (in DemGeneralOBD). For nonOBD ECUs the value ﬁve (5) shall be re-
ported.
• The (Non-)Continuously Monitored Systems support and status shall be reported
according to SAE J1939-73 chapter 5.7.5.4 to 5.7.5.6. The calculation shall be
based on those events referencing the corresponding conﬁguration parameter
DemEventOBDReadinessGroup. In case there is no reference by any event pa-
rameter, the support bit shall be set to zero (0). The “monitoring status” bit shall
be set to “test complete” (0) if all assigned event parameter have the TestNotCom-
pletedSinceLastClear status bit set to zero (0), otherwise the “monitoring status”
bit shall be set to “test not complete” (1).
⌋()
Dem_J1939DcmReadDiagnosticReadiness2 reports the diagnostic information rele-
vant to a second PGN conveying diagnostic readiness according to DM21 (see also
DM05).
[SWS_Dem_00910] ⌈A call of Dem_J1939DcmReadDiagnosticReadiness2 shall re-
port a response message based on the J1939-73 [15] DM21 deﬁnition:
• “Distance Traveled While MIL is Activated” shall be identical to PID 0x21, except
the maximum value is 64255 (all values above 64255 shall be reported as 64255).
170 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 171 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
• “Distance Since Diagnostic Trouble Codes Cleared” shall be identical to PID 0x31,
except the maximum value is 64255 (all values above 64255 shall be reported as
64255).
• “Minutes Run by Engine While MIL is Activated” shall be identical to PID 0x4D,
except the maximum value is 64255 (all values above 64255 shall be reported as
64255).
• “Time Since Diagnostic Trouble Codes Cleared” shall be identical to PID 0x4E,
except the maximum value is 64255 (all values above 64255 shall be reported as
64255).
⌋()
Dem_J1939DcmReadDiagnosticReadiness3 reports the diagnostic information con-
veying the pending status of OBD system monitors for the current drive cycle according
to DM26 (See also DM05 and DM21).
[SWS_Dem_00911] ⌈A call of Dem_J1939DcmReadDiagnosticReadiness3 shall re-
port a response message based on the J1939-73 [15] DM26 deﬁnition:
• “Time Since Engine Start” shall be retrieved by the DemOBDTimeSinceEngineS-
tart (in DemGeneralOBD)
• “Number of Warmups Since DTCs Cleared” shall be identical to PID 0x30, except
the maximum value is 250 (all values above 250 shall be reported as 250).
• The (Non-)Continuously Monitored Systems Enable/Completed status shall be
reported according to SAE J193973 chapter 5.7.26.3 to 5.7.26.5. The calcula-
tion shall be based on those events referencing the corresponding conﬁguration
parameter DemEventOBDReadinessGroup. In case there is no reference by any
event parameter it shall shall indicate disabled and complete. Otherwise the dis-
able state shall be based on the readiness group disabled status according to
[SWS_Dem_00356], and the complete status shall be set to “monitor complete”
(0) if all assigned event parameter have the TestNotCompletedSinceThisOpera-
tionCycle status bit set to zero (0); otherwise the status bit shall be set to “monitor
not complete” (1).
⌋()
7.9.6
Monitor Performance Ratio
For J1939 the In-Use-Monitor Performace Ratio (IUMPR) requires a reporting for each
supported Applicable System Monitor only.
[SWS_Dem_00912] ⌈The function Dem_J1939DcmSetRatioFilter shall reset an inter-
nal counter to the ﬁrst valid SPN with DemRatioId deﬁned to be used for the subsequent
calls of Dem_J1939DcmGetNextFilteredRatio. Furthermore, it shall return the “Ignition
Cycle Counter” according SAEJ193973 chapter 5.7.20.1, as well as “OBD Monitoring
171 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 172 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Conditions Encountered” according SAEJ193973 chapter 5.7.20.2 (CARB deﬁnes this
as the general denominator). ⌋()
[SWS_Dem_00913] ⌈Each call of the function Dem_J1939DcmGetNextFilteredRatio
shall skip to the next valid SPN for a speciﬁc node with DemRatioId deﬁned.
• The events referenced by this SPN via DemRatioId shall be used to calculate the
return values SPN (for “SPN of Applicable System Monitor”), Numerator (for “Ap-
plicable System Monitor Numerator”), and Denominator (for “Applicable System
Monitor Denominator”). The return value shall be DEM_FILTERED_OK.
• In case the calculation needs to be interrupted due to internal implementa-
tions or limitations, the return value can be set to DEM_FILTERED_PENDING.
The out parameter needs not to be valid in this case.
The next call of
Dem_J1939DcmGetNextFilteredRatio should continue after the interrupted ele-
ment.
• In case no more SPNs are available, the function return value shall be
DEM_FILTERED_NO_MATCHING_ELEMENT. The out parameter needs not to
be valid in this case.
⌋(SRS_Diag_04113)
7.10
Interaction with other Software Modules
7.10.1
Interaction with Software Components (SW-C)
In the AUTOSAR ECU architecture, the Diagnostic Event Manager implements an
AUTOSAR Service. This means that the Dem module does not exclusively commu-
nicate with other BSW modules, but also with SWC via the RTE (refer to Figure 1).
From the viewpoint of the BSW “Cmodule” Dem, there are three kinds of dependencies
between the Service and the AUTOSAR Software Components above the RTE:
• The application accesses the API (implemented as Cfunctions) of the Dem (by
accessing the Dem Service Component).
• The application is optionally notiﬁed upon the outcome of requested asyn-
chronous activity (via direct/indirect RTE API by the Dem).
• An initialization function of the SWC is invoked by the Dem.
These dependencies must be described in terms of the AUTOSAR metamodel, which
will contribute to the SWC Description of the application component as well as to the
Service Component Description of the Dem Service.
The service component description of the Dem Service will deﬁne the ports below the
RTE. Each SWC, which uses the Dem Service, must contain respective ports in its own
SWC description, which will be typed by the same (or compatible) interfaces and must
172 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 173 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
be connected to the ports of the Dem, so that the RTE can be generated. Ids used in
these Dem-ports are abstracted with portdeﬁned arguments.
[SWS_Dem_00512] ⌈The name of the Dem Service Component shall be “Dem”. ⌋()
The callbacks to SWCs do not use the mechanism of the portdeﬁned arguments. In-
stead, the Dem conﬁguration mechanism must ensure that the callback is delivered to
the conﬁgured port and invokes the correct operation at this port using an RTE (direct
or indirect) API call. For example, the EventId must not be passed as the ﬁrst argument
of the operation, because the monitors (and other SW-Cs) do not cope with EventIds
explicitly.
In contrast to that, there are some special SWCs, that need to handle event status/data
changes uniformly. These SWCs are notiﬁed by the Dem, which provides then also
the EventId for the application, to be able, to request the respective data from the
Dem. Therefore, general interfaces are provided (refer to chapters chapter 8.6.2.8,
chapter 8.6.2.21, and chapter 8.6.2.3), which shall only be used in the way, that the
EventIds (given by the Dem) shall not be interpreted by SWCs in any way, as well as
the EventId values (used by the SW-Cs to request the event-speciﬁc data) have always
to be provided by the Dem. Here only a handthrough mechanism is allowed to be used
by SWCs for EventIds.
In the current Autosar release, the RTE analyzes the complete calltree of triggered
runnables. Therefore, some limitations in the Dem API are introduced to avoid function
calls from BSW modules, which rely on callbacks to SWCs via RTE.
7.10.2
Interaction with Diagnostic Communication Manager (Dcm)
The Dcm accesses the Dem module in order to delegate those diagnostic services,
which are related to the event memory.
For detailed description of the interface usage between Dcm and Dem consult the Dcm
SWS document [10, SWS Dcm]. There, especially the handling of freeze frame data is
described.
[SWS_Dem_00171] ⌈If the Dcm has requested an unavailable event memory /
DTC origin, the Dem module functions with the respective return value shall return
DEM_<...>_WRONG_DTCORIGIN. ⌋(SRS_Diag_04058)
[SWS_Dem_00172] ⌈If the Dcm has requested a DTC that is not available at all
or that is available but has a different event memory / DTC origin than the re-
quested one, the Dem module functions with the respective return value shall return
DEM_<...>_WRONG_DTC. ⌋(SRS_Diag_04010)
[SWS_Dem_00827]
⌈
The
Dem
shall
provide
the
API
Dem_DcmControlDTCStatusChangedNotiﬁcation. ⌋(SRS_Diag_04010)
[SWS_Dem_00828] ⌈If the API Dem_DcmControlDTCStatusChangedNotiﬁcation
with
state
value
TRUE
and
the
parameter
DemTriggerDcmReports
is
en-
173 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 174 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
abled,
the Dem starts to report changes of the DTC status to the Dcm via
Dcm_DemTriggerOnDTCStatus. ⌋()
[SWS_Dem_00829] ⌈If the API Dem_DcmControlDTCStatusChangedNotiﬁcation with
state value FALSE is enabled, the Dem stops to report changes of the DTC status to the
Dcm via Dcm_DemTriggerOnDTCStatus. ⌋(SRS_Diag_04105)
[SWS_Dem_00830] ⌈If the DTC status changed by clearing the event memory
Dcm_DemTriggerOnDTCStatus shall not be called. ⌋()
Note:
The conﬁguration parameter DemTriggerDcmReports enables this function.
The function Dcm_DemTriggerOnDTCStatus uses the same prototype as <Mod-
ule>_DemTriggerOnDTCStatus. This conﬁguration parameter is for simplicity (so the
generic parameter DemCallbackDTCStatusChangedFnc needs not to be used).
7.10.2.1
Access DTCs and Status Information
The following chapter deﬁnes the APIs, which shall be used to access the number of
DTCs, and DTCs matching speciﬁc ﬁlter criteria and the associated status information.
[SWS_Dem_00231] ⌈The function Dem_DcmGetTranslationType shall provide the ca-
pability to get the conﬁgured translation format of the ECU (refer to DemTypeOfDTC-
Supported in DemGeneral). ⌋()
[SWS_Dem_00060] ⌈The function Dem_DcmGetDTCStatusAvailabilityMask shall
provide the DTC status availability mask (refer to DemDtcStatusAvailabilityMask in
DemGeneral), that means the DTC status information (according to ISO-14229-1[1])
supported by the Dem module with respect to the tester client with UDS service 0x19.
⌋(SRS_Diag_04067, SRS_Diag_04010)
[SWS_Dem_01181] ⌈The Dem module shall be able to return the DTC severity avail-
ability mask (refer to Dem_DcmGetDTCSeverityAvailabilityMask) in accordance to ISO
14229-1 [3]. ⌋(SRS_Diag_04141)
[SWS_Dem_01182] ⌈The function Dem_DcmGetDTCSeverityAvailabilityMask shall
calculate the DTC severity availability mask in accordance to ISO 14229-1 [3] from the
severity conﬁguration of each supported DTC. ⌋(SRS_Diag_04141)
[SWS_Dem_00657] ⌈The Dem module shall mask all DTC status bytes (API param-
eters DTCStatus) provided to the Dcm with the DTC status availability mask (by per-
forming a bit-wise AND operation). ⌋(SRS_Diag_04010)
[SWS_Dem_00059] ⌈The function Dem_DcmGetStatusOfDTC (refer to chap-
ter 8.3.4.1.3) shall copy the status of a DTC to the API parameter DTCStatus according
to ISO-14229-1[1]. ⌋(SRS_Diag_04067)
It is possible, that a DTC with different states exists depending on the location. If the
mirror memory is used as a kind of protocol stack that gives information which services
have been performed on the primary memory, different DTC states might appear (e.g.
174 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 175 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DTC has been deleted from the primary memory and is written to the mirror memory
with its latest status).
[SWS_Dem_00057]
⌈
The
function
Dem_DcmSetDTCFilter
(refer
to
chapter
chapter
8.3.4.1.6)
shall
set
the
ﬁlter
criteria
attributes
to
be
used
for
the
subsequent
calls
of
Dem_DcmGetNumberOfFilteredDTC,
Dem_DcmGetNextFilteredDTC, Dem_DcmGetNextFilteredDTCAndFDC, as well as
Dem_DcmGetNextFilteredDTCAndSeverity. The ﬁlter criteria attributes shall be used
until the next call of Dem_DcmSetDTCFilter or Dem initialization. ⌋(SRS_Diag_04057)
[SWS_Dem_00649] ⌈Each call of Dem_DcmSetDTCFilter shall lead to a reset of the
sequence. ⌋(SRS_Diag_04057)
[SWS_Dem_01058] ⌈The function Dem_DcmSetDTCFilter shall ignore unsupported
bits (refer to conﬁguration parameter DemDtcStatusAvailabilityMask) retrieved in DTC-
StatusMask. ⌋()
[SWS_Dem_01065] ⌈The Det error DEM_E_WRONG_CONFIGURATION shall
be
reported
if
the
function
Dem_DcmSetDTCFilter
is
called
with
a
value
of
the
parameter
DTCKind
that
is
not
supported
per
conﬁguration
(e.g
if
DEM_DTC_KIND_EMISSION_REL_DTCS is passed in DTCKind, but no emission re-
lated DTCs are conﬁgured). ⌋()
[SWS_Dem_01066] ⌈The Det error DEM_E_WRONG_CONFIGURATION shall be
reported if the function Dem_DcmSetDTCFilter is called with a value of the pa-
rameter DTCFormat that is not supported per conﬁguration (e.g.
if DTCFormat
"DEM_DTC_FORMAT_OBD" is passed, but OBD is not supported per conﬁguration).
⌋()
[SWS_Dem_01067] ⌈The Det error DEM_E_WRONG_CONFIGURATION shall be
reported if the function Dem_DcmSetDTCFilter is called with a value of the pa-
rameter DTCOrigin that is not supported per conﬁguration (e.g.
if DTCOrigin
"DEM_DTC_ORIGIN_MIRROR_MEMORY" is passed, but no mirror memory is con-
ﬁgured). ⌋()
[SWS_Dem_00061] ⌈The function Dem_DcmGetNumberOfFilteredDTC (refer to
chapter 8.3.4.1.7) shall get the number of DTCs matching the ﬁlter criteria deﬁned by
the function call of Dem_DcmSetDTCFilter [SWS_Dem_00057]. ⌋(SRS_Diag_04000)
Dem_DcmSetDTCFilter has to be called prior to Dem_DcmGetNumberOfFilteredDTC.
[SWS_Dem_00216] ⌈With each call to the function Dem_DcmGetNextFilteredDTC
the Dem module shall return the next DTC and its associated status matching the ﬁl-
ter criteria deﬁned by the function call of Dem_DcmSetDTCFilter [SWS_Dem_00057].
⌋(SRS_Diag_04010)
The Dcm calls the function Dem_DcmGetNextFilteredDTC continuously until the return
value of the function is DEM_FILTERED_NO_MATCHING_ELEMENT, to receive all
DTCs matching the ﬁlter criteria.
175 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 176 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00653] ⌈The API Dem_DcmGetNextFilteredDTC shall not return the
value DEM_FILTERED_PENDING when being used for emissionrelated services, in-
dicated by any of these parameter combination:
• DTCKind = DEM_DTC_KIND_EMISSION_REL_DTCS and
DTCStatusMask = DEM_UDS_STATUS_CDTC
• DTCKind = DEM_DTC_KIND_EMISSION_REL_DTCS and
DTCStatusMask = DEM_UDS_STATUS_PDTC
• DTCKind = DEM_DTC_KIND_EMISSION_REL_DTCS and
DTCOrigin = DEM_DTC_ORIGIN_PERMANENT_MEMORY
⌋()
Rationale: The API Dem_DcmGetNextFilteredDTC is used for UDS service 0x19 as
well as OBD services $03/$07/$0A (refer to SWS_Dem_00301). UDS service 0x19 is
allowed to respond with NRC 0x78 (response pending) to the tester, while the OBD
services are not.
[SWS_Dem_00228]
⌈
With
each
call
to
the
function
Dem_DcmGetNextFilteredDTCAndFDC the Dem module shall return the next DTC
and its associated fault detection counter (FDC, refer to [SWS_Dem_00264])
matching the ﬁlter criteria deﬁned by the function call Dem_DcmSetDTCFilter (refer to
[SWS_Dem_00057]). ⌋(SRS_Diag_04010)
[SWS_Dem_00513] ⌈If the callback-function GetFaultDetectionCounter returns other
than E_OK or is not conﬁgured (refer to conﬁguration container DemCallbackGetFDC)
for a DTC ﬁltered by the function Dem_DcmGetNextFilteredDTCAndFDC, this DTC shall
not match the ﬁlter criteria (i.e. assume FDC is 0). ⌋()
The Dcm calls the function Dem_DcmGetNextFilteredDTCAndFDC continuously until
the return value of the function is DEM_FILTERED_NO_MATCHING_ELEMENT, to
receive all DTCs matching the ﬁlter criteria.
Note: Non-Dem-internal calculated fault detection counters are typically requested
from SWCs through the RTE. To indicate an equivalent calltree for these runnables,
a workaround is used: The Dcm main function speciﬁes a trigger to the Dem inter-
face GeneralEvtInfo (operation GetFaultDetectionCounter), which triggers the respec-
tive runnable (refer to RunnableEntity GetFaultDetectionCounter, chapter 8.3.3.20).
[SWS_Dem_00287]
⌈
With
each
call
to
the
function
Dem_DcmGetNextFilteredDTCAndSeverity (refer to chapter 8.3.4.1.10) the Dem mod-
ule shall return the next DTC and its associated fault severity matching the ﬁlter criteria
deﬁned by the function call Dem_DcmSetDTCFilter (refer to [SWS_Dem_00057]). ⌋()
The Dcm calls the function Dem_DcmGetNextFilteredDTCAndSeverity continuously
until the return value of the function is DEM_FILTERED_NO_MATCHING_ELEMENT,
to receive all DTCs matching the ﬁlter criteria.
For
information
about
the
functions
Dem_DcmGetSeverityOfDTC
and
Dem_DcmGetFunctionalUnitOfDTC, refer to chapter 7.4.
176 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 177 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00595]
⌈
The
function
Dem_DcmSetFreezeFrameRecordFilter
shall
set
the
static
ﬁlter
criteria
attribute
“all
freeze
frame
records
cur-
rently stored in the event memory” to be used for the subsequent calls of
Dem_DcmGetNextFilteredRecord.
The ﬁlter criteria attributes shall be used until
the next call of Dem_DcmSetFreezeFrameRecordFilter or Dem initialization. ⌋()
[SWS_Dem_00650] ⌈Each call of Dem_DcmSetFreezeFrameRecordFilter shall lead
to a reset of the sequence. ⌋(SRS_Diag_04079)
[SWS_Dem_00210] ⌈The function Dem_DcmSetFreezeFrameRecordFilter shall re-
trieve the number of ﬁltered freeze frame records. This ﬁlter always belongs to primary
memory. ⌋(SRS_Diag_04010)
[SWS_Dem_00225] ⌈With each call to the function Dem_DcmGetNextFilteredRecord
the Dem module shall return the next DTC and its associated relative addressed
freeze frame record numbers matching the ﬁlter criteria deﬁned by the function call
Dem_DcmSetFreezeFrameRecordFilter. ⌋(SRS_Diag_04074)
The Dcm calls the function Dem_DcmGetNextFilteredRecord continuously until the re-
turn value of the function is DEM_FILTERED_NO_MATCHING_ELEMENT, to receive
all records matching the ﬁlter criteria.
[SWS_Dem_00219] ⌈The function Dem_DcmGetDTCByOccurrenceTime shall pro-
vide the capability to get one DTC stored in the primary event memory accord-
ing to the API parameter DTCRequest, which speciﬁes the relevant occurrence time.
⌋(SRS_Diag_04070)
[SWS_Dem_00221] ⌈The function Dem_DcmGetDTCByOccurrenceTime shall return
DEM_OCCURR_NOT_AVAILABLE, if no DTC is matching the requested occurrence
time (DTCRequest). ⌋(SRS_Diag_04070)
7.10.2.2
Access event related data
This section deﬁnes the APIs, to get access to the event related data (refer to chap-
ter 7.6.7.1 and chapter 7.6.7.3) stored with the DTCs in the event memory of the
Dem via diagnostics. Furthermore, access to WWH-OBD relevant PIDs stored in a
freeze frame is made available. Details concerning freeze frame handling can be found
in ISO-14229-1[1] and ISO 27145-3[22].
Example for the mapping of a PID to a DID: PID $04 –> DID 0xF404
Note: The data returned include the DTCSnapshotRecordNumberOfIdentiﬁers (Num
of DIDs) as deﬁned by ISO-14229-1[1] for the response message to service 0x19 0x05.
[SWS_Dem_00071] ⌈The function Dem_DcmGetFreezeFrameDataByDTC (refer to
chapter 8.3.4.2.3) shall copy the speciﬁc data identiﬁers (DIDs) of the requested freeze
frame record to the destination buffer (DestBuffer). The function shall transmit these
data as a complete record with the format shown in Figure 7.50. ⌋(SRS_Diag_04074)
177 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 178 -->

| calculated (e.g. 1), or configured (e.g. first value from list)                                             |             |         |         |     |         |         |
| ----------------------------------------------------------------------------------------------------------- | ----------- | ------- | ------- | --- | ------- | ------- |
| RecordNum                                                                                                   | Num of DIDs | 1st DID | Data #1 | ... | Nth DID | Data #N |
| Byte 0 Byte 1 Byte 2..3 Byte 4..j Byte j..k Byte k..(k+2) Byte (k+2)..n Data element #1 ... Data element #N |             |         |         |     |         |         |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00576]
⌈
If
the
API
parameter
RecordNumber
of
Dem_DcmGetFreezeFrameDataByDTC is set to 0x00,
the Dem module shall
provide
the
event/DTC
speciﬁc
WWH-OBD
equivalent
freeze
frame
record.
⌋(SRS_Diag_04074)
Note: Retrieving record 0x00 with Dem_DcmGetFreezeFrameDataByDTC is only sup-
ported if the Dem module supports WWH-OBD (refer to DemOBDSupport)
Data #N
Data #1
1st DID
Nth DID
...
Byte 2..3
Byte 4..j
Byte j..k
Byte k..(k+2)
Byte (k+2)..n
requested freeze frame record
Data element #N
Data element #1
...
RecordNum
Num of DIDs
Byte 0
Byte 1
calculated (e.g. 1), or configured 
(e.g. first value from list)
Figure 7.50: Buffer format used by Dem_DcmGetFreezeFrameDataByDTC
Note: The data returned include the DTCSnapshotRecordNumber (RecordNum) and
DTCSnapshotRecordNumberOfIdentiﬁers (Num of DIDs) as deﬁned by ISO-14229-
1[1] for the response message to service 0x19 0x04.
In contradiction to the Dcm
PIDstructure handling, the DIDstructure is handled within the Dem module. Therefore,
the Dem returns already full freeze frame records according to the response layout.
This results in an optimized Dem/Dcm interface.
[SWS_Dem_00630] ⌈If Dem_DcmGetFreezeFrameDataByDTC is called with a valid
DTC and a valid freeze frame record number which is not stored, the Dem shall return
DEM_GET_FFDATABYDTC_OK and BufSize 0 (empty buffer). ⌋(SRS_Diag_04074)
[SWS_Dem_00074] ⌈The function Dem_DcmGetSizeOfFreezeFrameByDTC (re-
fer to chapter 8.3.4.2.4) shall return the size of the requested freeze frame
record(s), which represents the number of user data bytes, including any freeze
frame headerinformation (according to the format deﬁned in [SWS_Dem_00071]).
⌋(SRS_Diag_04074, SRS_Diag_04079)
Note: If the record number value 0xFF is requested, the Dem considers the size of all
stored freeze frame records according to [SWS_Dem_00074].
[SWS_Dem_00075] ⌈The function Dem_DcmGetExtendedDataRecordByDTC (refer
to chapter chapter 8.3.4.2.5) shall copy the complete data of the requested extended
data record to the destination buffer (DestBuffer). The function shall transmit these
data as a complete record with the format shown in Figure 7.51. ⌋(SRS_Diag_04074)
178 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 179 -->

| Data Byte 0..n  |     |                 |
| --------------- | --- | --------------- |
| Data element #1 | ... | Data element #N |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Byte 0..n
requested extended data record
Data element #N
Data element #1
...
Data
Figure 7.51: Buffer format used by Dem_DcmGetExtendedDataRecordByDTC
[SWS_Dem_00631] ⌈If Dem_DcmGetExtendedDataRecordByDTC is called with a
valid DTC and a valid extended data record number which is not stored, the Dem
shall return DEM_RECORD_OK and BufSize 0 (empty buffer). ⌋(SRS_Diag_04074)
[SWS_Dem_00076] ⌈The function Dem_DcmGetSizeOfExtendedDataRecordByDTC
(refer to chapter 8.3.4.2.6) shall return the size of the requested extended data
record(s), which represents the number of user data bytes stored in the extended
data record, including any extended data record headerinformation (i.e.
the ex-
tended data record number, different to the format deﬁned in [SWS_Dem_00075]).
⌋(SRS_Diag_04074)
Note: If the record number value 0xFE is requested, the Dem considers the size
of all OBD stored extended data records in the range of 0x90 to 0xEF according to
[SWS_Dem_00076].
Note: If the record number value 0xFF is requested, the Dem considers the size
of all stored extended data records (in the range of 0x01 to 0xEF) according to
[SWS_Dem_00076].
The Dcm uses the function Dem_DcmDisableDTCRecordUpdate, if the freeze frame
or extended data of a speciﬁc DTC is about to be accessed by subsequent APIcalls.
This is done to ensure, that the requested data of this DTC are not changed while the
Dcm accesses those by several APIcalls.
[SWS_Dem_00270] ⌈The function Dem_DcmDisableDTCRecordUpdate (refer to
chapter chapter 8.3.4.2.1) shall protect the event related data of the speciﬁed DTC
within the speciﬁed origin from updating or deleting, to allow a consistent read for the
following subsequent APIcalls:
• Dem_DcmGetSizeOfFreezeFrameByDTC and Dem_DcmGetFreezeFrameDataByDTC
• Dem_DcmGetSizeOfExtendedDataRecordByDTC
and
Dem_DcmGetExtendedDataRecordByDTC.
⌋()
New and other events including their associated freeze frames and extended data
records can still be added to and changed in the event memory as long as space
is available.
179 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 180 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: Event related data might still be updated in background (e.g. Deminternal data
elements).
Note: The function Dem_DcmDisableDTCRecordUpdate does not affect the DTC sta-
tus information update.
[SWS_Dem_00271] ⌈The function Dem_DcmEnableDTCRecordUpdate (refer to
chapter 8.3.4.2.2) shall release the currently disabled DTC which has been protected
by the function Dem_DcmDisableDTCRecordUpdate, so that the data can be updated
again. ⌋(SRS_Diag_04074)
The function Dem_DcmEnableDTCRecordUpdate is the counterpart to the function
Dem_DcmDisableDTCRecordUpdate.
The Dcm calls the function Dem_DcmEnableDTCRecordUpdate after the freeze
frame and extended data of the speciﬁc DTC were protected by the function
Dem_DcmDisableDTCRecordUpdate, after the access by subsequent APIcalls is ﬁn-
ished.
[SWS_Dem_00648] ⌈If development error detection is enabled and the function
Dem_DcmDisableDTCRecordUpdate is called while another DTC is locked, the
Dem module shall set the error code DEM_E_WRONG_CONDITION (refer also to
[SWS_Dem_00370]). ⌋()
7.10.2.3
Clear diagnostic information
For deﬁnition of locking the clearing process, refer to chapter 7.6.2.2.
[SWS_Dem_00009] ⌈The Dem module shall provide the API Dem_DcmClearDTC to
the Dcm for deleting single DTCs, DTC groups, and all DTCs from the event mem-
ory. This shall trigger also initializing of related SWCs / BSW modules according to
[SWS_Dem_00003]. ⌋(SRS_Diag_04065)
The service ClearDiagnosticInformation (0x14) of ISO-14229-1[1] deﬁnes and covers
the required actions and the deletion of related memory areas like freeze frames. One
DTC value is transmitted, which can represent either a single DTC, or a group of DTCs.
The groups are deﬁned in ISO 14229-1, Annex D.1.
Note: Dem_DcmClearDTC typically triggers further callbacks through the RTE. To in-
dicate the respective calltree for these runnables, a workaround is used: The Dcm
triggers the DTC deletion using the Dem interface DcmIf (operation DcmClearDTC,
refer to chapter chapter 8.6.2.14) instead of a direct C call.
[SWS_Dem_00077] ⌈The function Dem_DcmClearDTC shall clear the status of all
event(s) related to the speciﬁed DTC(s), as well as all associated event memory
entries for these event(s). ⌋(SRS_Diag_04065)
Note: Exceptions may apply due to [SWS_Dem_00514].
180 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 181 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note: This ensures that Dem_DcmClearDTC can react to calls from different services
in a safe way (e.g. preemptive protocol changes from ISO-14229-1[1] service 0x14 to
ISO 15031 service $04).
[SWS_Dem_01042] ⌈The Dem module shall release the locked clearing process as
soon as the internal processing is ﬁnished and the Dem is able to process the next
clear request. ⌋(SRS_Diag_04130)
Note: The caller might not receive a ﬁnal E_OK from call of Dem_<...>ClearDTC API
in case it was aborted by another client. In this case E_BUSY is ﬁnally returned and
can be used as end criterion.
7.10.2.4
Control DTC setting
[SWS_Dem_00035] ⌈The Dem module shall be capable of disabling (refer to
Dem_DcmDisableDTCSetting ) and enabling (refer to Dem_DcmEnableDTCSetting)
the DTC setting of a speciﬁc DTC group. ⌋()
Note: Dem_DcmEnableDTCSetting typically triggers further InitMonitorForEvent call-
backs through the RTE. To indicate the respective calltree for these runnables, a
workaround is used: The Dcm triggers the enabling of DTC setting using the Dem
interface DcmIf (operation DcmEnableDTCSetting) instead of a direct C call.
[SWS_Dem_00626] ⌈When DTC setting is disabled, all status reports from SW-Cs
(refer to Dem_SetEventStatus) and BSW modules (refer to Dem_ReportErrorStatus)
for those events being assigned to this speciﬁc DTC group shall be ignored (no change
of UDS DTC status byte) by the Dem. ⌋(SRS_Diag_04115)
Note: This is similar like the enable condition handling (refer to [SWS_Dem_00449]).
It has no impact on Dem_ResetEventDebounceStatus, Dem_ResetEventStatus and
Dem_<...>ClearDTC. In case of Dem-internal debouncing the related fault detection
counter will be frozen or reset (refer to chapter Figure 7.31 and Figure 7.34).
[SWS_Dem_00079] ⌈The function Dem_DcmDisableDTCSetting shall disable the
storage of all events assigned to a speciﬁc DTC group in the event memory including
the respective UDS DTC status byte updates. ⌋(SRS_Diag_04010)
The function Dem_DcmDisableDTCSetting is used in case of an induced failure situa-
tion in a system, e.g. during ﬂashreprogramming of one ECU in a network. In that case
all the ECUs are commanded via diagnostic request (forwarded from Dcm by using
Dem_DcmDisableDTCSetting / Dem_DcmEnableDTCSetting) to ignore DTC reports,
as the ﬂashed ECU is not participating in the normal communication anymore. Note:
If one of the other networked ECUs needs one of the signals, which are now missing,
for this case a failsafereaction of the ECU cannot be assigned to the UDS DTC status
byte updates, as these are also suppressed during disabled DTC setting.
[SWS_Dem_00080] ⌈The function Dem_DcmEnableDTCSetting shall enable the stor-
age of all events assigned to speciﬁc a DTC group in the event memory including the
respective UDS DTC status byte updates. ⌋(SRS_Diag_04000, SRS_Diag_04115)
181 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 182 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note : If a DTC belongs to multiple DTC groups [e.g. EMISSION and NETWORK], the
DTC has to be consider when processing any of the group.
7.10.2.5
Asynchronous Dcm operations
Most of the APIs of the Dem/Dcm interface may depend on NVRAM data. Therefore,
an asynchronous processing of these APIs can be realized by using the additional
“PENDING” value of the respective API return types (refer to chapter 8.2.1.21).
7.10.3
Interaction with J1939 Diagnostic Manager (J1939)
[SWS_Dem_00971] ⌈In case the TestFailed bit in the event status changes
and a J1939 DTC number is assigned to that event parameter, the function
J1939Dcm_DemTriggerOnDTCStatus shall be called. ⌋()
7.10.4
Interaction with Function Inhibition Manager (FIM)
The purpose of the Function Inhibition Manager is to control (enable/disable) function
entities within software components based on inhibit conditions such as detected er-
rors. The Dem contribution to this functionality is to provide event status information to
the FiM.
The FiM uses the information of dependencies provided by the SWCs.
[SWS_Dem_00029] ⌈If DemTriggerFimReports (refer to DemGeneral) is enabled,
the Dem module shall notify the FiM module (refer to [8]) on each event sta-
tus change of all events (refer also to [SWS_Dem_00016]), by calling the function
FiM_DemTriggerOnEventStatus. ⌋(SRS_Diag_04031)
Note:
The
function
FiM_DemTriggerOnEventStatus
is
equal
to
<Mod-
ule>_DemTriggerOnEventStatus (refer to chapter 8.4.3.2).
This conﬁguration
parameter is for simplicity to avoid a reference of the function to each individual
EventId.
The Dem module provides the function Dem_GetEventStatus for possible plausibility
checks of the FiM, rebuilding, startup, etc. of inhibition relations by the FiM.
[SWS_Dem_01189] ⌈In case the Fim is used, the Dem shall call Fim_DemInit during
Dem_Init to trigger the initalization of the permissions inside the Fim (independent of
trigger or polling mode). The Fim_DemInit shall not be called at any other point in time.
⌋(SRS_Diag_04031)
182 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 183 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
7.10.5
Interaction with NVRAM Manager (NvM)
Typically, the Dem module uses nonvolatile memory blocks (conﬁgurable in size by
the NVRAM Manager [5]) to achieve permanent storage of event status information,
event related data and required internal states (e.g. retrieve status at startup). Each
nonvolatile memory block used from the Dem, needs also to be conﬁgured (refer to
DemNvRamBlockId). The number, the type, and the content of the used nonvolatile
memory blocks are not prescribed. These shall be handled implementationspeciﬁc.
The NvM usage can also be deactivated by conﬁguration (refer to multiplicity of Dem-
NvRamBlockId), so that the Dem will work based on RAM only.
[SWS_Dem_00339] ⌈The Dem module shall verify the validity (which relates to block
states), integrity (which relates to CRC results), and for general NvM-reading errors of
its nonvolatile blocks (before using the respective data). ⌋(SRS_Diag_04107)
Usually this veriﬁcation is done in the API Dem_Init (refer to chapter 8.3.2.2) by using
NvM_GetErrorStatus for these blocks, which are read by the ECU State Manager (refer
to API NvM_ReadAll).
Note: For the non-volatile data of the Dem module, it is recommended to conﬁgure a
CRC in the NvM.
[SWS_Dem_00578] ⌈If the NVM module was not able to read some nonvolatile data
of the Dem module, the Dem module shall initialize all non-volatile data with their initial
values. ⌋()
Note: To avoid inconsistencies between readable blocks and erroneous blocks, all
nonvolatile data are initialized. The initialization is done to allow the fault detection
mechanism of the NvM module, to report the respective reading error(s) to the Dem
module (refer to Dem_ReportErrorStatus). These errors denote the defective NVRAM.
[SWS_Dem_00340] ⌈After the API Dem_Init has ﬁnished, the Dem shall be fully op-
erational. ⌋(SRS_BSW_00101)
[SWS_Dem_00550] ⌈The Dem module shall provide the conﬁguration parameter
DemImmediateNvStorage per DTC (refer to DemDTCAttributes) to trigger the storage
of the respective event memory entry including its event related data in nonvolatile
memory (refer to NvM_WriteBlock) immediately. ⌋(SRS_BSW_00101)
[SWS_Dem_00551] ⌈If immediate nonvolatile storage is enabled for a speciﬁc DTC,
the Dem module shall trigger the storage for new event memory entries and after
every change of the event related data (event memory entry was updated). ⌋()
Note: For event memory entries, which are stored immediately, it is necessary to
ensure data consistency (e.g. with the event status byte) during Dem_Init.
Note: If the immediate nonvolatile storage is disabled, the event memory entry
and its event related data are stored persistently during the shutdown phase (refer to
[SWS_Dem_00102], [SWS_Dem_00341] and the note below).
183 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 184 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
[SWS_Dem_00552] ⌈If immediate nonvolatile storage is enabled for a speciﬁc DTC,
the Dem module shall not trigger further immediate write operations to NVRAM for this
DTC, if its occurrence counter has reached the threshold deﬁned by the conﬁguration
parameter DemImmediateNvStorageLimit (refer to DemGeneral). ⌋()
Note: Write operations to NVRAM will perform in any case at ECU shutdown.
[SWS_Dem_00102] ⌈The API Dem_Shutdown shall ﬁnalize all pending operations
in the Dem module to prepare the internal states and data for transfer to the NVRAM.
The event memory shall be locked and not modiﬁed until the API Dem_Init is recalled.
⌋(SRS_BSW_00336)
[SWS_Dem_00341] ⌈For changed nonvolatile data, the Dem module shall trigger the
storage to NVRAM before or during Dem_Shutdown. ⌋(SRS_BSW_00336)
Based on the Dem conﬁguration and implementation, the copying process to NVRAM
of those Demrelated NvMblocks to be stored after Dem_Shutdown, is performed by
the API NvM_WriteAll called by the ECU State Manager.
If the ECU power supply is disconnected before the NvM has ﬁnished copying all data
to NVRAM, these data will be incomplete/inconsistent or not stored. At next startup, the
events of the last operating cycle could not be found anymore. Therefore, the NVRAM
Manager conﬁguration provides mechanisms for data consistency, like redundant data
blocks.
[SWS_Dem_00164] ⌈The Dem module shall use the APIs NvM_WriteBlock and
NvM_ReadBlock of the NVRAM Manager, if there is the necessity to store and restore
data between Dem_Init and Dem_Shutdown. ⌋(SRS_Diag_04077)
Note: The NvM module realizes a retry mechanism for block reading and writing.
Therefore, the Dem module does not implement any retry mechanism for its nonvolatile
blocks.
[SWS_Dem_00579] ⌈If the NVM module was not able to write (some) nonvolatile data
of the Dem module, the Dem module shall ignore the reported negative return values
by the NvM. ⌋(SRS_BSW_00171)
Note: If writing of nonvolatile Dem data fails, the Dem module is not able to perform
any adequate reaction.
7.10.6
Interaction with Default Error Tracer (Det)
The interaction with the Det is described in chapter 7.12.
7.10.7
Interaction with Diagnostic Log & Trace (Dlt)
[SWS_Dem_00517] ⌈If DemTriggerDltReports (refer to DemGeneral is enabled,
the Dem module shall notify the Dlt module (refer to [23]) on each event sta-
184 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 185 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
tus change of all events (refer also to SWS_Dem_00016), by calling the function
Dlt_DemTriggerOnEventStatus. ⌋(SRS_Diag_04099)
Note:
The
function
Dlt_DemTriggerOnEventStatus
is
equal
to
<Mod-
ule>_DemTriggerOnEventStatus.
This conﬁguration parameter is for simplicity to
avoid a reference of the function to each individual EventId.
After the Dlt module has been notiﬁed by Dlt_DemTriggerOnEventStatus, it will make
use of the functions Dem_DltGetMostRecentFreezeFrameRecordData (refer to chap-
ter 8.3.7.1) and Dem_DltGetAllExtendedDataRecords to collect the current event re-
lated data.
[SWS_Dem_00633] ⌈The function Dem_DltGetMostRecentFreezeFrameRecordData
shall return the data of the most recent freeze frame record of the requested diagnostic
event (refer to DemFreezeFrameClassRef). Note: This does not include the OBD-II or
J1939 freeze frame. ⌋(SRS_Diag_04099)
[SWS_Dem_00992] ⌈The format of the data in the destination buffer (DestBuffer)
of the function Dem_DltGetMostRecentFreezeFrameRecordData is raw hexadecimal
values and contains no headerinformation like RecordNumber or DataId. The size
of the buffer equals to the conﬁguration settings of all respective data elements.
⌋(SRS_Diag_04099)
[SWS_Dem_00634]
⌈
If
DemTriggerDltReports
is
enabled,
the
Dem
module
shall
provide
access
on
all
extended
data
records
(refer
to
Dem_DltGetAllExtendedDataRecords) to the Dlt module. ⌋(SRS_Diag_04099)
[SWS_Dem_00635] ⌈The function Dem_DltGetAllExtendedDataRecords shall re-
port the data of all extended data records of the requested diagnostic event.
⌋(SRS_Diag_04099)
[SWS_Dem_00993] ⌈The format of the data in the destination buffer (DestBuffer) of
the function Dem_DltGetAllExtendedDataRecords is raw hexadecimal values and con-
tains no header information like RecordNumber. The size of the buffer equals to the
conﬁguration settings of all respective data elements. ⌋(SRS_Diag_04099)
7.10.8
Required data by the Dem module
The Dem module requires different information for internal computation/processing.
If this information is provided by SWCs (as provide-ports), they are described in the
respective ServiceNeeds (diagnostic capabilities).
One kind of information required by the Dem module are event related data (repre-
sented by freeze frames and extended data records, refer to chapter 7.6.7).
Note: For OBDrelevant ECUs, the Dem module could access (via the data element
interface) on the following data values:
• engine temperature engine speed
185 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 186 -->

| Type or error                                                                            | Relevance   | Related error code              | Value [hex] |
| ---------------------------------------------------------------------------------------- | ----------- | ------------------------------- | ----------- |
| API function called with a parameter value, which is not allowed by active configuration | Development | DEM E WRONG CONFIGURATION _ _ _ | 0x10        |
| API function called with a NULL pointer                                                  | Development | DEM E PARAM POINTER _ _ _       | 0x11        |
| API function called with wrong parameter value                                           | Development | DEM E PARAM DATA _ _ _          | 0x12        |
| API function called with wrong length parameter value                                    | Development | DEM E PARAM LENGTH _ _ _        | 0x13        |
| Dem initialisation failed (refer to SWS BSW 00151) _ _                                   | Development | DEM E INIT FAILED _ _ _         | 0x14        |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
• vehicle speed (refer to [SWS_Dem_00346], PID $0D)
• distance information
• programming event
• ambient temperature
• ambient pressure
• accelerator pedal information
However, the list of data elements and their required size and resolution are
implementationspeciﬁc and will be conﬁgured in OBD and handled during integration
process. For example, the vehicle speed, accelerator pedal information, ambient tem-
perature, etc. are necessary to evaluate the cycle conditions of the IUMPR General
Denominator. Similar inputs are necessary for the PID computation (e.g. the engine
temperature for the computation of the WarmUp cycle or the WarmUp cycle condition
itself). These variables are typically accessed through the RTE.
7.11
Version check
For details refer to the chapter 5.1.8 “Version Check” in SWS_BSWGeneral.
7.12
Error classiﬁcation
7.12.1
Development Errors
[SWS_Dem_00173] ⌈The errors shown in table 7.7 shall be detectable by the
Dem module depending on its conﬁguration (development / production mode).
⌋(SWS_BSW_00050, SWS_BSW_00212)
Type or error
Relevance
Related error code
Value
[hex]
API function called with a
parameter value, which is not
allowed by active conﬁguration
Development
DEM_E_WRONG_CONFIGURATION
0x10
API function called with a NULL
pointer
Development
DEM_E_PARAM_POINTER
0x11
API function called with wrong
parameter value
Development
DEM_E_PARAM_DATA
0x12
API function called with wrong
length parameter value
Development
DEM_E_PARAM_LENGTH
0x13
Dem initialisation failed (refer to
SWS_BSW_00151)
Development
DEM_E_INIT_FAILED
0x14
186 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 187 -->

| API function called before the Dem module has been full initialized (refer to [SWS Dem 00124], _ _ [SWS Dem 00364]) or after the _ _ Dem module has been shut down (refer to [SWS Dem 00368]) _ _ | Development | DEM E UNINIT _ _               | 0x20 |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------- | ------------------------------ | ---- |
| No valid data available by the SW-C                                                                                                                                                               | Development | DEM E NODATAAVAILABLE _ _      | 0x30 |
| The requested record number is not supported by the event.                                                                                                                                        | Development | DEM E WRONG RECORDNUMBER _ _ _ | 0x31 |
| The requested DID is not supported by the freeze frame                                                                                                                                            | Development | DEM E WRONG DIDNUMBER _ _ _    | 0x32 |
| Required conditions for the respective API call are not fulfilled (e.g. an invalid status change was initiated, or a filter was not set correctly, etc. - refer to [SWS Dem 00518]). _ _          | Development | DEM E WRONG CONDITION _ _ _    | 0x40 |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
API function called before the
Dem module has been full
initialized (refer to
[SWS_Dem_00124],
[SWS_Dem_00364]) or after the
Dem module has been shut down
(refer to [SWS_Dem_00368])
Development
DEM_E_UNINIT
0x20
No valid data available by the
SW-C
Development
DEM_E_NODATAAVAILABLE
0x30
The requested record number is
not supported by the event.
Development
DEM_E_WRONG_RECORDNUMBER
0x31
The requested DID is not
supported by the freeze frame
Development
DEM_E_WRONG_DIDNUMBER
0x32
Required conditions for the
respective API call are not fulﬁlled
(e.g. an invalid status change was
initiated, or a ﬁlter was not set
correctly, etc. - refer to
[SWS_Dem_00518]).
Development
DEM_E_WRONG_CONDITION
0x40
Table 7.7: Types of errors which can be detected by the Dem module
[SWS_Dem_00124] ⌈If development error detection is enabled and any instance calls
any Dem API, excluding Dem_ReportErrorStatus, Dem_ResetEventDebounceStatus
and Dem_GetVersionInfo, before the Dem was fully initialized, the Dem module shall
set the error code DEM_E_UNINIT. ⌋(SRS_BSW_00406)
Note: If development error detection is disabled and the Dem is not fully initialized, the
behavior of the APIs is undeﬁned.
[SWS_Dem_00364] ⌈If development error detection is enabled and any instance
calls Dem_ReportErrorStatus or Dem_ResetEventDebounceStatus before the Dem
was preinitialized, the Dem module shall set the error code DEM_E_UNINIT.
⌋(SRS_BSW_00406)
Note: If development error detection is disabled and the Dem is not preinitialized, the
behavior of these APIs is undeﬁned.
[SWS_Dem_00368] ⌈If development error detection is enabled and any instance calls
any Dem API, excluding Dem_ReportErrorStatus, Dem_ResetEventDebounceStatus
and Dem_GetVersionInfo, after Dem_Shutdown (refer to chapter 8.3.2.3) has been
called, the Dem module shall set the error code DEM_E_UNINIT until Dem_Init is
called again. ⌋()
Note: If development error detection is disabled and the Dem is shut down, the behavior
of these APIs is undeﬁned.
[SWS_Dem_00518] ⌈If development error detection is enabled and a Dem function is
called with required preconditions not fulﬁlled, the Dem module shall set the error code
DEM_E_WRONG_CONDITION. ⌋(SRS_Diag_04057)
187 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 188 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Note:
For
example,
Dem_DcmGetNextFilteredDTCAndFDC
is
called,
after
Dem_DcmSetDTCFilter with FilterForFaultDetectionCounter = FALSE was called.
[SWS_Dem_00370] ⌈If development error detection is enabled and a Dem function
detects a development error, excluding DEM_E_NODATAAVAILABLE, then the Dem
function shall return immediately with E_NOT_OK (in case of Std_ReturnType) or an
appropriate negative return value, after the development error was reported. ⌋()
7.12.2
Runtime Errors
There are no runtime errors.
7.12.3
Transient Faults
There are no transient faults.
7.12.4
Production Errors
There are no production errors.
7.12.5
Extended Production Errors
There are no extended production errors.
7.13
Error detection
For details refer to the chapter 7.2.3.2 “Conﬁguration of Development Errors” in
SWS_BSWGeneral.
7.14
Error notiﬁcation
For
details
refer
to
the
chapter
7.2.3.3
“Reporting
Development
Errors”
in
SWS_BSWGeneral.
7.15
Support for Debugging
For details refer to the chapter 7.1.17 “Debugging support” in SWS_BSWGeneral.
188 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager
