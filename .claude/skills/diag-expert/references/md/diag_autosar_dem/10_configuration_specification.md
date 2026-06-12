---
source: AUTOSAR_SWS_DiagnosticEventManager.pdf
doc_short: DEM R4.2.2
category: autosar
chapter: 10
title: 10 Configuration specification
pages: 352-474
generated: 2026-06-12
---

# 10 Configuration specification

[Original PDF pages 352-474]


<!-- page 352 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Conﬁguration speciﬁcation
In general, this chapter deﬁnes conﬁguration parameters and their clustering into con-
tainers. In order to support the speciﬁcation Chapter chapter 10.1 describes funda-
mentals. It also speciﬁes a template (table) you shall use for the parameter speciﬁca-
tion. We intend to leave chapter 10.1 in the speciﬁcation to guarantee comprehension.
• chapter 10.2 speciﬁes the structure (containers) and the parameters of the mod-
ule Dem
• chapter 10.3 speciﬁes published information of the module Dem
10.1
How to read this chapter
For details refer to the chapter 10.1 “Introduction to conﬁguration speciﬁcation” in
SWS_BSWGeneral
10.2
Containers and conﬁguration parameters
The following chapters summarize all conﬁguration parameters. The detailed meaning
of the parameters are described in chapter 7 and chapter 8.
10.2.1
Variants
The following use-cases and concepts for the Dem are the base for the different Dem
conﬁguration variants:
1. Simple ECU conﬁguration, with optimized ROM usage: results in a pre-compile
time variant
2. Multiple ECU conﬁguration support: results in a post-build time selectable variant
(in combination with a superset method). For this use-case, some DTC values
have different values in the different conﬁguration sets. Additionally it is possible,
to omit events/DTCs (for the outside world) completely in some of the conﬁgura-
tion sets.
3. Support of different PID values for Europe/USA results in a post-build time variant
(refer to DemEventFailureCycleCounterThreshold, DemPidIdentiﬁer and Dem-
PidDataElementClassRef)
4. Support of different DTC kind for Europe/USA results in a post-build time variant
The parameter DemEventId and the whole debouncing-conﬁguration (including
vendor-speciﬁc debounce extensions) are always pre-compile time variant, indepen-
352 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 353 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
dent of conﬁguration concepts above, according to the pre-initialization handling (refer
to chapter 7.7).
The following conﬁguration parameters shall be available:
• [SWS_Dem_00267] ⌈VARIANT-PRE-COMPILE: only pre-compile time conﬁgu-
ration parameters. ⌋(SRS_BSW_00334, SRS_BSW_00345, SRS_BSW_00396,
SRS_BSW_00397, SRS_BSW_00398, SRS_BSW_00399, SRS_BSW_00400,
SRS_BSW_00401, SRS_BSW_00404, SRS_BSW_00405)
• [SWS_Dem_00268] ⌈VARIANT-POST-BUILD: mix of pre-compile- and post
build
time-conﬁguration
parameters
(using
post
build
selectable,
refer
to chapter 4.1)⌋(SRS_BSW_00334,
SRS_BSW_00345,
SRS_BSW_00396,
SRS_BSW_00397, SRS_BSW_00398, SRS_BSW_00399, SRS_BSW_00400,
SRS_BSW_00401, SRS_BSW_00404, SRS_BSW_00405)
Link time conﬁgurable parameters (VARIANT-LINK-TIME) are not used in this speciﬁ-
cation.
353 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 354 -->

| DemGeneral : EcucParamConfContainerDef      | +subContainer |               | DemRatio : EcucParamConfContainerDef                   | +reference | DemFunctionIdRef : EcucSymbolicNameReferenceDef |
| ------------------------------------------- | ------------- | ------------- | ------------------------------------------------------ | ---------- | ----------------------------------------------- |
| upperMultiplicity = 1 lowerMultiplicity = 1 |               |               | upperMultiplicity = 65535 lowerMultiplicity = 0        |            | lowerMultiplicity = 1 upperMultiplicity = 1     |
|                                             |               | +subContainer |                                                        |            |                                                 |
|                                             |               |               |                                                        |            |                                                 |
|                                             |               |               | DemExtendedDataRecordClass : EcucParamConfContainerDef |            |                                                 |
|                                             | +subContainer |               | upperMultiplicity = 253 lowerMultiplicity = 0          |            |                                                 |

|               | DemFreezeFrameClass : EcucParamConfContainerDef |             |
| ------------- | ----------------------------------------------- | ----------- |
|               |                                                 | +destinatio |
| +subContainer | upperMultiplicity = 65535 lowerMultiplicity = 0 |             |

|                                                                                                                                                  |                                                 |              |            | DemDidClassRef :EcucReferenceDef                                   |
| ------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------- | ------------ | ---------- | ------------------------------------------------------------------ |
|                                                                                                                                                  | DemDidClass : EcucParamConfContainerDef         |              | +reference |                                                                    |
|                                                                                                                                                  |                                                 | +destination |            |                                                                    |
| +subContainer upperMultiplicity = 65535 lowerMultiplicity = 0 +reference DemDataElementClass : +subContainer EcucChoiceContainerDef +destination | upperMultiplicity = 65535 lowerMultiplicity = 0 | +reference   |            | lowerMultiplicity = 1 upperMultiplicity = 255 requiresIndex = true |
|                                                                                                                                                  |                                                 |              | reference  |                                                                    |
|                                                                                                                                                  |                                                 |              |            | DemDidDataElementClassRef : EcucReferenceDef                       |
|                                                                                                                                                  |                                                 |              |            | lowerMultiplicity = 1 upperMultiplicity = 255 requiresIndex = true |

|               | DemDataElementClass : EcucChoiceContainerDef    |
| ------------- | ----------------------------------------------- |
| +subContainer |                                                 |
|               | lowerMultiplicity = 0 upperMultiplicity = 65535 |

|               | DemExtendedDataClass : EcucParamConfContainerDef |             |           | DemExtendedDataClassRef : EcucReferenceDef                         |
| ------------- | ------------------------------------------------ | ----------- | --------- | ------------------------------------------------------------------ |
| +subContainer |                                                  | +destinatio |           |                                                                    |
|               |                                                  | +reference  |           |                                                                    |
|               | upperMultiplicity = * lowerMultiplicity = 0      |             |           | upperMultiplicity = 1 lowerMultiplicity = 0                        |
|               |                                                  |             | reference |                                                                    |
|               |                                                  |             |           | DemExtendedDataRecordClassRef : EcucReferenceDef                   |
|               |                                                  |             |           | upperMultiplicity = 253 lowerMultiplicity = 1 requiresIndex = true |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemGeneral :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemExtendedDataRecordClass :
EcucParamConfContainerDef
upperMultiplicity = 253
lowerMultiplicity = 0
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
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
DemFreezeFrameClassRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDidClassRef :EcucReferenceDef
lowerMultiplicity = 1
upperMultiplicity = 255
requiresIndex = true
DemExtendedDataRecordClassRef :
EcucReferenceDef
upperMultiplicity = 253
lowerMultiplicity = 1
requiresIndex = true
DemIndicatorAttribute :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemExtendedDataClassRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDataElementClass :
EcucChoiceContainerDef
lowerMultiplicity = 0
upperMultiplicity = 65535
DemDidDataElementClassRef :
EcucReferenceDef
lowerMultiplicity = 1
upperMultiplicity = 255
requiresIndex = true
DemDiagnosticEventRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemRatio :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemFunctionIdRef :
EcucSymbolicNameReferenceDef
lowerMultiplicity = 1
upperMultiplicity = 1
FiMFID :EcucParamConfContainerDef
lowerMultiplicity = 1
upperMultiplicity = *
(from FiM)
DemSecondaryFunctionIdRef :
EcucSymbolicNameReferenceDef
lowerMultiplicity = 0
upperMultiplicity = *
+subContainer
+reference
+destination
+subContainer
+destination
+reference
+destination
+destination
+reference
+destination
+subContainer
+destination
+subContainer
+subContainer
+subContainer
+subContainer
+destination
+destination
+reference
+reference
+reference
Figure 10.1: Conﬁguration overview for DemGeneral (part I)
354 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 355 -->

| DemGeneral : EcucParamConfContainerDef      | +subContainer | DemEnableCondition : EcucParamConfContainerDef  |     | DemEnableConditionRef : EcucReferenceDef      |
| ------------------------------------------- | ------------- | ----------------------------------------------- | --- | --------------------------------------------- |
| upperMultiplicity = 1 lowerMultiplicity = 1 |               | upperMultiplicity = 255 + lowerMultiplicity = 0 |     | lowerMultiplicity = 1 upperMultiplicity = 255 |

| DemAgingCycleRef :EcucReferenceDe           | f   |
| ------------------------------------------- | --- |
|                                             |     |
| lowerMultiplicity = 0 upperMultiplicity = 1 |     |

| DemEnvironmentDataCapture : EcucEnumerationParamDef |     |         |                                       |     |
| --------------------------------------------------- | --- | ------- | ------------------------------------- | --- |
| lowerMultiplicity = 0 upperMultiplicity = 1         |     |         |                                       |     |
|                                                     |     |         | DEM_CAPTURE_ASYNCHRONOUS_TO_REPORTING | :   |
|                                                     |     | literal |                                       |     |
|                                                     |     |         | EcucEnumerationLiteralDef             |     |
|                                                     |     |         |                                       |     |

| literal | DEM CAPTURE SYNCHRONOUS TO REPORTING | :   |
| ------- | ------------------------------------ | --- |
|         | _ _ _ _ EcucEnumerationLiteralDef    |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemGeneral :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemIndicator :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemOperationCycle :
EcucParamConfContainerDef
upperMultiplicity = 256
lowerMultiplicity = 1
DemNvRamBlockId :
EcucParamConfContainerDef
upperMultiplicity = *
lowerMultiplicity = 0
DemEnableCondition :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemIndicatorRef :EcucReferenceDef
DemOperationCycleRef :
EcucReferenceDef
DemAgingCycleRef :EcucReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemEnableConditionRef :
EcucReferenceDef
lowerMultiplicity = 1
upperMultiplicity = 255
DemCallbackDTCStatusChanged :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = *
DemStorageCondition :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemStorageConditionRef :
EcucReferenceDef
lowerMultiplicity = 1
upperMultiplicity = 255
DemGroupOfDTC :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemOccurrenceCounterProcessing :
EcucEnumerationParamDef
DEM_PROCESS_OCCCTR_CDTC :
EcucEnumerationLiteralDef
DEM_PROCESS_OCCCTR_TF :
EcucEnumerationLiteralDef
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
DemIndicatorAttribute :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemEnvironmentDataCapture :
EcucEnumerationParamDef
lowerMultiplicity = 0
upperMultiplicity = 1
DEM_CAPTURE_SYNCHRONOUS_TO_REPORTING :
EcucEnumerationLiteralDef
DEM_CAPTURE_ASYNCHRONOUS_TO_REPORTING :
EcucEnumerationLiteralDef
+parameter
+literal
+destination
+destination
+literal
+literal
+reference
+subContainer
+reference
+literal
+subContainer
+destination
+subContainer
+subContainer
+subContainer
+subContainer
+parameter
+subContainer
+destination
+destination
+subContainer
Figure 10.2: Conﬁguration overview for DemGeneral (part II)
355 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 356 -->

| DemConfigSet : EcucParamConfContainerDef | DemEventParameter : DemCallbackInitMForE : EcucParamConfContainerDef +subContainer EcucParamConfContainerDef upperMultiplicity = 65535 lowerMultiplicity = 0 lowerMultiplicity = 1 upperMultiplicity = 1 DemDebounceAlgorithmClass : +subContainer EcucChoiceContainerDef lowerMultiplicity = 1 upperMultiplicity = 1 DemIndicatorAttribute : +subContainer EcucParamConfContainerDef upperMultiplicity = 255 lowerMultiplicity = 0 +subContainer DemCallbackEventStatusChanged : +subContainer EcucParamConfContainerDef lowerMultiplicity = 0 upperMultiplicity = * A DemCallbackEventDataChanged : +subContainer EcucParamConfContainerDef upperMultiplicity = 1 lowerMultiplicity = 0 DemCallbackClearEventAllowed : +subContainer EcucParamConfContainerDef upperMultiplicity = 1 lowerMultiplicity = 0 DemDTCAttributes : EcucParamConfContainerDef DemDTCAttributesRef : +subContainer +destination EcucReferenceDef upperMultiplicity = 65535 lowerMultiplicity = 0 upperMultiplicity = 1 lowerMultiplicity = 1 DemPidClass : +subContainer EcucParamConfContainerDef upperMultiplicity = 255 lowerMultiplicity = 0 |              |                                               |
| ---------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | --------------------------------------------- |
|                                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |              | DemPidClass : EcucParamConfContainerDef       |
|                                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | subContainer |                                               |
|                                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |              |                                               |
|                                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |              | upperMultiplicity = 255 lowerMultiplicity = 0 |

| DemEventParameter : EcucParamConfContainerDef   |                                                                                                                                                                                                                                           |               | DemCallbackInitMForE : EcucParamConfContainerDef         |
| ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- | -------------------------------------------------------- |
|                                                 |                                                                                                                                                                                                                                           | +subContainer |                                                          |
| upperMultiplicity = 65535 lowerMultiplicity = 1 | lowerMultiplicity = 0 upperMultiplicity = 1 DemDebounceAlgorithmClass : +subContainer EcucChoiceContainerDef                                                                                                                              |               | lowerMultiplicity = 0 upperMultiplicity = 1              |
|                                                 |                                                                                                                                                                                                                                           |               | DemDebounceAlgorithmClass : EcucChoiceContainerDef       |
|                                                 |                                                                                                                                                                                                                                           | +subContainer |                                                          |
|                                                 |                                                                                                                                                                                                                                           |               |                                                          |
|                                                 | lowerMultiplicity = 1 upperMultiplicity = 1 DemIndicatorAttribute : +subContainer EcucParamConfContainerDef                                                                                                                               |               | lowerMultiplicity = 1 upperMultiplicity = 1              |
|                                                 |                                                                                                                                                                                                                                           |               | DemIndicatorAttribute : EcucParamConfContainerDef        |
|                                                 |                                                                                                                                                                                                                                           | +subContainer |                                                          |
|                                                 | upperMultiplicity = 255 lowerMultiplicity = 0 DemCallbackEventStatusChanged : +subContainer EcucParamConfContainerDef lowerMultiplicity = 0 upperMultiplicity = * A DemCallbackEventDataChanged : +subContainer EcucParamConfContainerDef |               | upperMultiplicity = 255 lowerMultiplicity = 0            |
|                                                 |                                                                                                                                                                                                                                           |               | DemCallbackEventDataChanged : EcucParamConfContainerDef  |
|                                                 |                                                                                                                                                                                                                                           | +subContainer |                                                          |
|                                                 |                                                                                                                                                                                                                                           |               |                                                          |
|                                                 | upperMultiplicity = 1 lowerMultiplicity = 0 DemCallbackClearEventAllowed : +subContainer EcucParamConfContainerDef                                                                                                                        |               | upperMultiplicity = 1 lowerMultiplicity = 0              |
|                                                 |                                                                                                                                                                                                                                           |               | DemCallbackClearEventAllowed : EcucParamConfContainerDef |
|                                                 |                                                                                                                                                                                                                                           | +subContainer |                                                          |
|                                                 |                                                                                                                                                                                                                                           |               | upperMultiplicity = 1 lowerMultiplicity = 0              |

|              | DemDTCAttributes : EcucParamConfContainerDef    |              |
| ------------ | ----------------------------------------------- | ------------ |
| subContainer | upperMultiplicity = 65535 lowerMultiplicity = 0 | +destination |

| Module Name                | Dem                                                         |                                                                                                                                   |
| -------------------------- | ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Module Description         | Configuration of the Dem (Diagnostic Event Manager) module. |                                                                                                                                   |
| Post-Build Variant Support | true                                                        |                                                                                                                                   |
| Included Containers        |                                                             |                                                                                                                                   |
| Container Name             | Multiplicity                                                | Scope / Dependency                                                                                                                |
| DemConfigSet               | 1                                                           | This container contains the configuration parameters and sub containers of the Dem module supporting multiple configuration sets. |
| DemGeneral                 | 1                                                           | This container contains the configuration (parameters) of the BSW Dem                                                             |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
DemConfigSet :
EcucParamConfContainerDef
DemDTCAttributes :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemCallbackInitMForE :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemCallbackEventStatusChanged :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = *
A
DemCallbackEventDataChanged :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemCallbackClearEventAllowed :
EcucParamConfContainerDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemIndicatorAttribute :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemDebounceAlgorithmClass :
EcucChoiceContainerDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemDTCAttributesRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemPidClass :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
+subContainer
+subContainer
+subContainer
+subContainer
+subContainer
+subContainer
+destination
+subContainer
+subContainer
+subContainer
Figure 10.3: Conﬁguration overview for DemConﬁgSet
10.2.2
Dem
Module Name
Dem
Module Description
Conﬁguration of the Dem (Diagnostic Event Manager) module.
Post-Build Variant
Support
true
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemConﬁgSet
This container contains the conﬁguration parameters
and sub containers of the Dem module supporting
multiple conﬁguration sets.
DemGeneral
This container contains the conﬁguration (parameters)
of the BSW Dem
356 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 357 -->

| SWS Item                 | [ECUC Dem 00677] _ _                                                  |
| ------------------------ | --------------------------------------------------------------------- |
| Container Name           | DemGeneral                                                            |
| Description              | This container contains the configuration (parameters) of the BSW Dem |
| Configuration Parameters |                                                                       |

| Name                      | DemAgingCycleCounterProcessing [ECUC Dem 00603] (Obsolete) _ _                                                                                                                                                                                                                             |                                              |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------- | ------------ |
| Description               | This configuration switch defines, whether the aging counter is calculated Dem-internally or provided via Dem SetAgingCycleCounterValue. _ Tags: atp.Status=obsolete atp.StatusComment=This reference is set to obsolete and will be removed in release 4.3. atp.StatusRevisionBegin=4.2.2 |                                              |              |
| Multiplicity              | 0..1                                                                                                                                                                                                                                                                                       |                                              |              |
| Type                      | EcucEnumerationParamDef                                                                                                                                                                                                                                                                    |                                              |              |
| Range                     | DEM PROCESS AGING _ _ CTR EXTERN _                                                                                                                                                                                                                                                         | based on API Dem SetAgingCycleCounterValue _ |              |
|                           | DEM PROCESS AGING based on reported cycle states _ _ CTR INTERN _ false                                                                                                                                                                                                                    |                                              |              |
| Post-Build Variant Value  |                                                                                                                                                                                                                                                                                            |                                              |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                           | X                                            | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                                  | –                                            |              |
|                           | Post-build time                                                                                                                                                                                                                                                                            | –                                            |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                                                                                                                 |                                              |              |

| Name                      | DemAgingRequieresTestedCycle [ECUC Dem 00877] _ _                                                                                                                                                                                               |     |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines if the aging cycle counter is processed every aging cycles or if only tested aging cycle are considered. true: only tested aging cycle are considered for aging cycle counter false: aging cycle counter is processed every aging cycle |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                               |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                                                                             |     |              |
| Default Value             |                                                                                                                                                                                                                                                 |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                           |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                       | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                 | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
10.2.3
DemGeneral
DemGeneral
SWS Item
[ECUC_Dem_00677]
Container Name
DemGeneral
Description
This container contains the conﬁguration (parameters) of the BSW
Dem
Conﬁguration Parameters
Name
DemAgingCycleCounterProcessing [ECUC_Dem_00603] (Obsolete)
Description
This conﬁguration switch deﬁnes, whether the aging counter is
calculated Dem-internally or provided via
Dem_SetAgingCycleCounterValue.
Tags:
atp.Status=obsolete
atp.StatusComment=This reference is set to obsolete and will be
removed in release 4.3.
atp.StatusRevisionBegin=4.2.2
Multiplicity
0..1
Type
EcucEnumerationParamDef
Range
DEM_PROCESS_AGING
CTR_EXTERN
based on API
Dem_SetAgingCycleCounterValue
DEM_PROCESS_AGING
CTR_INTERN
based on reported cycle states
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemAgingRequieresTestedCycle [ECUC_Dem_00877]
Description
Deﬁnes if the aging cycle counter is processed every aging cycles or if
only tested aging cycle are considered.
true: only tested aging cycle are considered for aging cycle counter
false: aging cycle counter is processed every aging cycle
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
357 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 358 -->

| Name                      | DemAvailabilitySupport [ECUC Dem 00878] _ _                                            |                               |              |
| ------------------------- | -------------------------------------------------------------------------------------- | ----------------------------- | ------------ |
| Description               | This configuration switch defines, whether support for availability is enabled or not. |                               |              |
| Multiplicity              | 1                                                                                      |                               |              |
| Type                      | EcucEnumerationParamDef                                                                |                               |              |
| Range                     | DEM EVENT AVAILABILI _ _ TY                                                            | Support availability by Event |              |
|                           | DEM NO AVAILABILITY Availability is not supported _ _ false                            |                               |              |
| Post-Build Variant Value  |                                                                                        |                               |              |
| Value Configuration Class | Pre-compile time                                                                       | X                             | All Variants |
|                           | Link time                                                                              | –                             |              |
|                           | Post-build time                                                                        | –                             |              |
| Scope / Dependency        | scope: local                                                                           |                               |              |

| Name                             | DemBswErrorBufferSize [ECUC Dem 00625] _ _                                                   |     |              |
| -------------------------------- | -------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Maximum number of elements in buffer for handling of BSW errors (ref. to SWS Dem 00207). _ _ |     |              |
| Multiplicity                     | 0..1                                                                                         |     |              |
| Type                             | EcucIntegerParamDef                                                                          |     |              |
| Range                            | 0 .. 255                                                                                     |     |              |
| Default Value                    |                                                                                              |     |              |
| Post-Build Variant Multiplicity  | false                                                                                        |     |              |
| Post-Build Variant Value         | false                                                                                        |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                             | X   | All Variants |
|                                  | Link time                                                                                    | –   |              |
|                                  | Post-build time                                                                              | –   |              |
| Value Configuration Class        | Pre-compile time                                                                             | X   | All Variants |
|                                  | Link time                                                                                    | –   |              |
|                                  | Post-build time                                                                              | –   |              |
| Scope / Dependency               | scope: ECU                                                                                   |     |              |

| Name         | DemClearDTCBehavior [ECUC Dem 00766] _ _                                                                                                           |                                                                                    |
| ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Description  | Defines the clearing process of diagnostic information for volatile and non-volatile memory and the positive response handling for the Dcm module. |                                                                                    |
| Multiplicity | 1                                                                                                                                                  |                                                                                    |
| Type         | EcucEnumerationParamDef                                                                                                                            |                                                                                    |
| Range        | DEM CLRRESP NONVO _ _ LATILE FINISH _                                                                                                              | Return DEM CLEAR OK after volatile _ _ and non-volatile event memory data cleared. |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Scope / Dependency
scope: ECU
Name
DemAvailabilitySupport [ECUC_Dem_00878]
Description
This conﬁguration switch deﬁnes, whether support for availability is
enabled or not.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_EVENT_AVAILABILI
TY
Support availability by Event
DEM_NO_AVAILABILITY
Availability is not supported
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemBswErrorBufferSize [ECUC_Dem_00625]
Description
Maximum number of elements in buffer for handling of BSW errors (ref.
to SWS_Dem_00207).
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemClearDTCBehavior [ECUC_Dem_00766]
Description
Deﬁnes the clearing process of diagnostic information for volatile and
non-volatile memory and the positive response handling for the Dcm
module.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_CLRRESP_NONVO
LATILE_FINISH
Return DEM_CLEAR_OK after volatile
and non-volatile event memory data
cleared.
358 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 359 -->

|                           | DEM CLRRESP NONVO _ _ LATILE TRIGGER _                                                           | Return DEM CLEAR OK after volatile _ _ event memory data cleared and non-volatile event memory clearing is triggered |              |
| ------------------------- | ------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------- | ------------ |
|                           | DEM CLRRESP VOLATI Return DEM CLEAR OK after volatile _ _ _ _ LE event memory data cleared false |                                                                                                                      |              |
| Post-Build Variant Value  |                                                                                                  |                                                                                                                      |              |
| Value Configuration Class | Pre-compile time                                                                                 | X                                                                                                                    | All Variants |
|                           | Link time                                                                                        | –                                                                                                                    |              |
|                           | Post-build time                                                                                  | –                                                                                                                    |              |
| Scope / Dependency        | scope: ECU                                                                                       |                                                                                                                      |              |

| Name                      | DemClearDTCLimitation [ECUC Dem 00790] _ _           |                                                                                                                                                          |              |
| ------------------------- | ---------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| Description               | Defines the supported Dem <...>ClearDTC API scope. _ |                                                                                                                                                          |              |
| Multiplicity              | 1                                                    |                                                                                                                                                          |              |
| Type                      | EcucEnumerationParamDef                              |                                                                                                                                                          |              |
| Range                     | DEM ALL SUPPORTED _ _ _ DTCS                         | Dem <...>ClearDTC accepts all _ supported DTC values, as well as all DTC values which are configured in DemGroupDTCs and DEM DTC GROUP ALL DTCS. _ _ _ _ |              |
|                           | DEM ONLY CLEAR ALL _ _ _ DTCS _                      | Dem <...>ClearDTC accepts _ ClearAllDTCs only.                                                                                                           |              |
| Default Value             | DEM ALL SUPPORTED DTCS _ _ _                         |                                                                                                                                                          |              |
| Post-Build Variant Value  | false                                                |                                                                                                                                                          |              |
| Value Configuration Class | Pre-compile time                                     | X                                                                                                                                                        | All Variants |
|                           | Link time                                            | –                                                                                                                                                        |              |
|                           | Post-build time                                      | –                                                                                                                                                        |              |
| Scope / Dependency        | scope: ECU                                           |                                                                                                                                                          |              |

| Name                     | DemDataElementDefaultEndianness [ECUC Dem 00858] _ _                                                                                                          |                                                         |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| Description              | Defines the default endianness of the data belonging to a data element which is applicable if the DemExternalSRDataElementClass does not define a endianness. |                                                         |
| Multiplicity             | 1                                                                                                                                                             |                                                         |
| Type                     | EcucEnumerationParamDef                                                                                                                                       |                                                         |
| Range                    | BIG ENDIAN _                                                                                                                                                  | Most significant byte shall come at the lowest address. |
|                          | LITTLE ENDIAN _                                                                                                                                               | Most significant byte shall come highest address        |
|                          | OPAQUE opaque data endianness false                                                                                                                           |                                                         |
| Post-Build Variant Value |                                                                                                                                                               |                                                         |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DEM_CLRRESP_NONVO
LATILE_TRIGGER
Return DEM_CLEAR_OK after volatile
event memory data cleared and
non-volatile event memory clearing is
triggered
DEM_CLRRESP_VOLATI
LE
Return DEM_CLEAR_OK after volatile
event memory data cleared
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemClearDTCLimitation [ECUC_Dem_00790]
Description
Deﬁnes the supported Dem_<...>ClearDTC API scope.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_ALL_SUPPORTED_
DTCS
Dem_<...>ClearDTC accepts all
supported DTC values, as well as all
DTC values
which are conﬁgured in
DemGroupDTCs and
DEM_DTC_GROUP_ALL_DTCS.
DEM_ONLY_CLEAR_ALL
_DTCS
Dem_<...>ClearDTC accepts
ClearAllDTCs only.
Default Value
DEM_ALL_SUPPORTED_DTCS
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDataElementDefaultEndianness [ECUC_Dem_00858]
Description
Deﬁnes the default endianness of the data belonging to a data element
which is applicable if the DemExternalSRDataElementClass does not
deﬁne a endianness.
Multiplicity
Type
EcucEnumerationParamDef
Range
BIG_ENDIAN
Most signiﬁcant byte shall come at the
lowest address.
LITTLE_ENDIAN
Most signiﬁcant byte shall come
highest address
OPAQUE
opaque data endianness
Post-Build Variant
Value
false
359 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 360 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: local     |     |              |

| Name                      | DemDebounceCounterBasedSupport [ECUC Dem 00724] _ _                                                                                                                                                      |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines, whether support for counter based debouncing is enabled or not. true: counter based debouncing support is enabled false: counter based debouncing support is disabled |     |              |
| Multiplicity              | 1                                                                                                                                                                                                        |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                                      |     |              |
| Default Value             |                                                                                                                                                                                                          |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                    |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                         | X   | All Variants |
|                           | Link time                                                                                                                                                                                                | –   |              |
|                           | Post-build time                                                                                                                                                                                          | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                               |     |              |

| Name                      | DemDebounceTimeBasedSupport [ECUC Dem 00725] _ _                                                                                                                                                |     |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines, whether support for time based debouncing is enabled or not. true: time based debouncing support is enabled false: time based debouncing support is disabled |     |              |
| Multiplicity              | 1                                                                                                                                                                                               |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                             |     |              |
| Default Value             |                                                                                                                                                                                                 |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                           |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                | X   | All Variants |
|                           | Link time                                                                                                                                                                                       | –   |              |
|                           | Post-build time                                                                                                                                                                                 | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                      |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemDebounceCounterBasedSupport [ECUC_Dem_00724]
Description
This conﬁguration switch deﬁnes, whether support for counter based
debouncing is enabled or not.
true: counter based debouncing support is enabled false: counter
based debouncing support is disabled
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDebounceTimeBasedSupport [ECUC_Dem_00725]
Description
This conﬁguration switch deﬁnes, whether support for time based
debouncing is enabled or not.
true: time based debouncing support is enabled false: time based
debouncing support is disabled
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
360 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 361 -->

| Name                      | DemDevErrorDetect [ECUC Dem 00648] _ _                                                                                       |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Switches the Default Error Tracer (Det) detection and notification ON or OFF. • true: enabled (ON). • false: disabled (OFF). |     |              |
| Multiplicity              | 1                                                                                                                            |     |              |
| Type                      | EcucBooleanParamDef                                                                                                          |     |              |
| Default Value             |                                                                                                                              |     |              |
| Post-Build Variant Value  | false                                                                                                                        |     |              |
| Value Configuration Class | Pre-compile time                                                                                                             | X   | All Variants |
|                           | Link time                                                                                                                    | –   |              |
|                           | Post-build time                                                                                                              | –   |              |
| Scope / Dependency        | scope: local                                                                                                                 |     |              |

| Name                      | DemDtcStatusAvailabilityMask [ECUC Dem 00652] _ _                                         |     |              |
| ------------------------- | ----------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Mask for the supported DTC status bits by the Dem. This mask is used by UDS service 0x19. |     |              |
| Multiplicity              | 1                                                                                         |     |              |
| Type                      | EcucIntegerParamDef                                                                       |     |              |
| Range                     | 0 .. 255                                                                                  |     |              |
| Default Value             |                                                                                           |     |              |
| Post-Build Variant Value  | false                                                                                     |     |              |
| Value Configuration Class | Pre-compile time                                                                          | X   | All Variants |
|                           | Link time                                                                                 | –   |              |
|                           | Post-build time                                                                           | –   |              |
| Scope / Dependency        | scope: ECU                                                                                |     |              |

| Name                            | DemEnvironmentDataCapture [ECUC Dem 00895] _ _                                                                                                                                              |                                                                                                                                                                               |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Description                     | DemEnvironmentDataCapture defines the point in time, when the data actually is captured.                                                                                                    |                                                                                                                                                                               |
| Multiplicity                    | 0..1                                                                                                                                                                                        |                                                                                                                                                                               |
| Type                            | EcucEnumerationParamDef                                                                                                                                                                     |                                                                                                                                                                               |
| Range                           | DEM CAPTURE ASYNC _ _ HRONOUS TO REPORT _ _ ING                                                                                                                                             | The data capturing is postponed to the next cycle of the Dem Mainfunction. _ (This means that there is a minimum delay between report of the failure and capturing the data). |
|                                 | DEM CAPTURE SYNCH The data is captured immediately _ _ RONOUS TO REPORTI within the reporting function (i.e. in the _ _ NG context of the setEventStatus/reportErrorStatus function). false |                                                                                                                                                                               |
| Post-Build Variant Multiplicity |                                                                                                                                                                                             |                                                                                                                                                                               |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemDevErrorDetect [ECUC_Dem_00648]
Description
Switches the Default Error Tracer (Det) detection and notiﬁcation ON or
OFF.
• true: enabled (ON).
• false: disabled (OFF).
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemDtcStatusAvailabilityMask [ECUC_Dem_00652]
Description
Mask for the supported DTC status bits by the Dem. This mask is used
by UDS service 0x19.
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemEnvironmentDataCapture [ECUC_Dem_00895]
Description
DemEnvironmentDataCapture deﬁnes the point in time, when the data
actually is captured.
Multiplicity
0..1
Type
EcucEnumerationParamDef
Range
DEM_CAPTURE_ASYNC
HRONOUS_TO_REPORT
ING
The data capturing is postponed to the
next cycle of the Dem_Mainfunction.
(This means that there is a minimum
delay between report of the failure and
capturing the data).
DEM_CAPTURE_SYNCH
RONOUS_TO_REPORTI
NG
The data is captured immediately
within the reporting function (i.e. in the
context of the
setEventStatus/reportErrorStatus
function).
Post-Build Variant
Multiplicity
false
361 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 362 -->

| Post-Build Variant Value         | false            |     |              |
| -------------------------------- | ---------------- | --- | ------------ |
| Multiplicity Configuration Class | Pre-compile time | X   | All Variants |
|                                  | Link time        | –   |              |
|                                  | Post-build time  | –   |              |
| Value Configuration Class        | Pre-compile time | X   | All Variants |
|                                  | Link time        | –   |              |
|                                  | Post-build time  | –   |              |
| Scope / Dependency               | scope: local     |     |              |

| Name                      | DemEventCombinationSupport [ECUC Dem 00740] _ _                            |                                |              |
| ------------------------- | -------------------------------------------------------------------------- | ------------------------------ | ------------ |
| Description               | This parameter defines the type of event combination supported by the Dem. |                                |              |
| Multiplicity              | 1                                                                          |                                |              |
| Type                      | EcucEnumerationParamDef                                                    |                                |              |
| Range                     | DEM EVCOMB DISABLE _ _ D                                                   | No event combination supported |              |
|                           | DEM EVCOMB ONRETR _ _ IEVAL                                                | Event combination on retrieval |              |
|                           | DEM EVCOMB ONSTOR Event combination on storage _ _ AGE false               |                                |              |
| Post-Build Variant Value  |                                                                            |                                |              |
| Value Configuration Class | Pre-compile time                                                           | X                              | All Variants |
|                           | Link time                                                                  | –                              |              |
|                           | Post-build time                                                            | –                              |              |
| Scope / Dependency        | scope: ECU                                                                 |                                |              |

| Name                     | DemEventDisplacementStrategy [ECUC Dem 00742] _ _                                                                                                                   |                                                                                                                 |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Description              | This configuration switch defines, whether support for event displacement is enabled or not, and which displacement strategy is followed.                           |                                                                                                                 |
| Multiplicity             | 1                                                                                                                                                                   |                                                                                                                 |
| Type                     | EcucEnumerationParamDef                                                                                                                                             |                                                                                                                 |
| Range                    | DEM DISPLACEMENT F _ _ ULL                                                                                                                                          | Event memory entry displacement is enabled, by consideration of priority active/passive status, and occurrence. |
|                          | DEM DISPLACEMENT N _ _ ONE                                                                                                                                          | Event memory entry displacement is disabled.                                                                    |
|                          | DEM DISPLACEMENT P Event memory entry displacement is _ _ RIO OCC enabled, by consideration of priority _ and occurrence (but without active/passive status). false |                                                                                                                 |
| Post-Build Variant Value |                                                                                                                                                                     |                                                                                                                 |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemEventCombinationSupport [ECUC_Dem_00740]
Description
This parameter deﬁnes the type of event combination supported by the
Dem.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_EVCOMB_DISABLE
D
No event combination supported
DEM_EVCOMB_ONRETR
IEVAL
Event combination on retrieval
DEM_EVCOMB_ONSTOR
AGE
Event combination on storage
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemEventDisplacementStrategy [ECUC_Dem_00742]
Description
This conﬁguration switch deﬁnes, whether support for event
displacement is enabled or not, and which displacement strategy is
followed.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_DISPLACEMENT_F
ULL
Event memory entry displacement is
enabled, by consideration of priority
active/passive status, and occurrence.
DEM_DISPLACEMENT_N
ONE
Event memory entry displacement is
disabled.
DEM_DISPLACEMENT_P
RIO_OCC
Event memory entry displacement is
enabled, by consideration of priority
and occurrence (but without
active/passive status).
Post-Build Variant
Value
false
362 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 363 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: ECU       |     |              |

| Name                      | DemEventMemoryEntryStorageTrigger [ECUC Dem 00797] _ _                                                                                     |                                                                                                    |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------- | ------------ |
| Description               | Configures the primary trigger to allocate an event memory entry.                                                                          |                                                                                                    |              |
| Multiplicity              | 1                                                                                                                                          |                                                                                                    |              |
| Type                      | EcucEnumerationParamDef                                                                                                                    |                                                                                                    |              |
| Range                     | DEM TRIGGER ON CO _ _ _ NFIRMED                                                                                                            | Event Memory entries are triggered if the UDS DTC status bit 3 (confirmedDTC) changes from 0 to 1. |              |
|                           | DEM TRIGGER ON FD _ _ _ C THRESHOLD _                                                                                                      | Event Memory entries are triggered when the FDC threshold is reached.                              |              |
|                           | DEM TRIGGER ON PE _ _ _ NDING                                                                                                              | Event Memory entries are triggered if the UDS DTC status bit 2 (pendingDTC) changes from 0 to 1.   |              |
|                           | DEM TRIGGER ON TES Event Memory entries are triggered if _ _ _ T FAILED the UDS DTC status bit 0 (testFailed) _ changes from 0 to 1. false |                                                                                                    |              |
| Post-Build Variant Value  |                                                                                                                                            |                                                                                                    |              |
| Value Configuration Class | Pre-compile time                                                                                                                           | X                                                                                                  | All Variants |
|                           | Link time                                                                                                                                  | –                                                                                                  |              |
|                           | Post-build time                                                                                                                            | –                                                                                                  |              |
| Scope / Dependency        | scope: local                                                                                                                               |                                                                                                    |              |

| Name                      | DemGeneralInterfaceSupport [ECUC Dem 00880] _ _                                                                                                                  |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | The interfaces GeneralEvtInfo, GeneralCallbackEventDataChanged and GeneralCallbackEventStatusChange are provided if DemGeneralInterfaceSupport is equal to true. |     |              |
| Multiplicity              | 1                                                                                                                                                                |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                              |     |              |
| Default Value             |                                                                                                                                                                  |     |              |
| Post-Build Variant Value  | false                                                                                                                                                            |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                 | X   | All Variants |
|                           | Link time                                                                                                                                                        | –   |              |
|                           | Post-build time                                                                                                                                                  | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                       |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemEventMemoryEntryStorageTrigger [ECUC_Dem_00797]
Description
Conﬁgures the primary trigger to allocate an event memory entry.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_TRIGGER_ON_CO
NFIRMED
Event Memory entries are triggered if
the UDS DTC status bit 3
(conﬁrmedDTC) changes from 0 to 1.
DEM_TRIGGER_ON_FD
C_THRESHOLD
Event Memory entries are triggered
when the FDC threshold is reached.
DEM_TRIGGER_ON_PE
NDING
Event Memory entries are triggered if
the UDS DTC status bit 2
(pendingDTC) changes from 0 to 1.
DEM_TRIGGER_ON_TES
T_FAILED
Event Memory entries are triggered if
the UDS DTC status bit 0 (testFailed)
changes from 0 to 1.
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemGeneralInterfaceSupport [ECUC_Dem_00880]
Description
The interfaces GeneralEvtInfo, GeneralCallbackEventDataChanged
and GeneralCallbackEventStatusChange are provided if
DemGeneralInterfaceSupport is equal to true.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
363 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 364 -->

| Name                             | DemHeaderFileInclusion [ECUC Dem 00722] _ _                                                              |     |              |
| -------------------------------- | -------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Name of the header file(s) to be included by the Dem module containing the used C-callback declarations. |     |              |
| Multiplicity                     | 0..*                                                                                                     |     |              |
| Type                             | EcucStringParamDef                                                                                       |     |              |
| Default Value                    |                                                                                                          |     |              |
| Regular Expression               | [a-zA-Z0-9 ]([a-zA-Z0-9\. ])* _ _                                                                        |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                    |     |              |
| Post-Build Variant Value         | false                                                                                                    |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                         | X   | All Variants |
|                                  | Link time                                                                                                | –   |              |
|                                  | Post-build time                                                                                          | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                         | X   | All Variants |
|                                  | Link time                                                                                                | –   |              |
|                                  | Post-build time                                                                                          | –   |              |
| Scope / Dependency               | scope: ECU                                                                                               |     |              |

| Name                             | DemImmediateNvStorageLimit [ECUC Dem 00738] _ _                                                                                                                         |     |              |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This parameter defines the maximum number of occurrences, a specific event memory entry is allowed, to be stored in NVRAM immediately (refer to DemImmediateNvStorage). |     |              |
| Multiplicity                     | 0..1                                                                                                                                                                    |     |              |
| Type                             | EcucIntegerParamDef                                                                                                                                                     |     |              |
| Range                            | 1 .. 255                                                                                                                                                                |     |              |
| Default Value                    |                                                                                                                                                                         |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                                   |     |              |
| Post-Build Variant Value         | false                                                                                                                                                                   |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                        | X   | All Variants |
|                                  | Link time                                                                                                                                                               | –   |              |
|                                  | Post-build time                                                                                                                                                         | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                        | X   | All Variants |
|                                  | Link time                                                                                                                                                               | –   |              |
|                                  | Post-build time                                                                                                                                                         | –   |              |
| Scope / Dependency               | scope: ECU                                                                                                                                                              |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemHeaderFileInclusion [ECUC_Dem_00722]
Description
Name of the header ﬁle(s) to be included by the Dem module
containing the used C-callback declarations.
Multiplicity
0..*
Type
EcucStringParamDef
Default Value
Regular Expression
[a-zA-Z0-9_]([a-zA-Z0-9\._])*
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemImmediateNvStorageLimit [ECUC_Dem_00738]
Description
This parameter deﬁnes the maximum number of occurrences, a
speciﬁc event memory entry is allowed, to be stored in NVRAM
immediately (refer to DemImmediateNvStorage).
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
1 .. 255
Default Value
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
364 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 365 -->

| Name                             | DemMILIndicatorRef [ECUC Dem 00723] _ _                                                                                                  |     |              |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This parameter defines the indicator representing the MIL. This parameter is mandatory for ECUs supporting OBD (refer to DemOBDSupport). |     |              |
| Multiplicity                     | 0..1                                                                                                                                     |     |              |
| Type                             | Reference to DemIndicator                                                                                                                |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                    |     |              |
| Post-Build Variant Value         | false                                                                                                                                    |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                         | X   | All Variants |
|                                  | Link time                                                                                                                                | –   |              |
|                                  | Post-build time                                                                                                                          | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                         | X   | All Variants |
|                                  | Link time                                                                                                                                | –   |              |
|                                  | Post-build time                                                                                                                          | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                            |     |              |

| Name                             | DemMaxNumberEventEntryEventBuffer [ECUC Dem 00899] _ _                                                                                                    |     |              |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Specifies the size of the buffer for storing environmental data (freezeframes and extended data) until they are processed and stored to the event memory. |     |              |
| Multiplicity                     | 0..1                                                                                                                                                      |     |              |
| Type                             | EcucIntegerParamDef                                                                                                                                       |     |              |
| Range                            | 1 .. 250                                                                                                                                                  |     |              |
| Default Value                    |                                                                                                                                                           |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                     |     |              |
| Post-Build Variant Value         | false                                                                                                                                                     |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                          | X   | All Variants |
|                                  | Link time                                                                                                                                                 | –   |              |
|                                  | Post-build time                                                                                                                                           | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                          | X   | All Variants |
|                                  | Link time                                                                                                                                                 | –   |              |
|                                  | Post-build time                                                                                                                                           | –   |              |
| Scope / Dependency               | scope: ECU dependency: Required for DemEnvironmentDataCapture == DEM CAPTURE SYNCHRONOUS TO REPORTING _ _ _ _                                             |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemMILIndicatorRef [ECUC_Dem_00723]
Description
This parameter deﬁnes the indicator representing the MIL.
This parameter is mandatory for ECUs supporting OBD (refer to
DemOBDSupport).
Multiplicity
0..1
Type
Reference to DemIndicator
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemMaxNumberEventEntryEventBuffer [ECUC_Dem_00899]
Description
Speciﬁes the size of the buffer for storing environmental data
(freezeframes and extended data) until they are processed and stored
to the event memory.
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
1 .. 250
Default Value
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: Required for DemEnvironmentDataCapture ==
DEM_CAPTURE_SYNCHRONOUS_TO_REPORTING
365 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 366 -->

| Name                      | DemMaxNumberEventEntryPermanent [ECUC Dem 00689] _ _                                                                                                                       |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Maximum number of events which can be stored in the permanent memory. The assignment of an event to this memory type is dynamic and used for emission-related events only. |     |              |
| Multiplicity              | 1                                                                                                                                                                          |     |              |
| Type                      | EcucIntegerParamDef                                                                                                                                                        |     |              |
| Range                     | 0 .. 255                                                                                                                                                                   |     |              |
| Default Value             |                                                                                                                                                                            |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                      |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                           | X   | All Variants |
|                           | Link time                                                                                                                                                                  | –   |              |
|                           | Post-build time                                                                                                                                                            | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                 |     |              |

| Name                      | DemMaxNumberPrestoredFF [ECUC Dem 00692] _ _                                                                                   |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description               | Defines the maximum number for prestored freeze frames. If set to 0, then freeze frame prestorage is not supported by the ECU. |     |              |
| Multiplicity              | 1                                                                                                                              |     |              |
| Type                      | EcucIntegerParamDef                                                                                                            |     |              |
| Range                     | 0 .. 255                                                                                                                       |     |              |
| Default Value             |                                                                                                                                |     |              |
| Post-Build Variant Value  | false                                                                                                                          |     |              |
| Value Configuration Class | Pre-compile time                                                                                                               | X   | All Variants |
|                           | Link time                                                                                                                      | –   |              |
|                           | Post-build time                                                                                                                | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                     |     |              |

| Name                     | DemOBDSupport [ECUC Dem 00698] _ _                                 |                                                |
| ------------------------ | ------------------------------------------------------------------ | ---------------------------------------------- |
| Description              | This configuration switch defines OBD support and kind of OBD ECU. |                                                |
| Multiplicity             | 1                                                                  |                                                |
| Type                     | EcucEnumerationParamDef                                            |                                                |
| Range                    | DEM OBD DEP SEC E _ _ _ _ CU                                       | Kind of OBD ECU: OBD Dependend / Secondary ECU |
|                          | DEM OBD MASTER EC _ _ _ U                                          | Kind of OBD ECU: Master ECU                    |
|                          | DEM OBD NO OBD SU _ _ _ _ PPORT                                    | OBD is not supported within this ECU           |
|                          | DEM OBD PRIMARY E Kind of OBD ECU: Pimary ECU _ _ _ CU false       |                                                |
| Post-Build Variant Value |                                                                    |                                                |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemMaxNumberEventEntryPermanent [ECUC_Dem_00689]
Description
Maximum number of events which can be stored in the permanent
memory.
The assignment of an event to this memory type is dynamic and used
for emission-related events only.
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemMaxNumberPrestoredFF [ECUC_Dem_00692]
Description
Deﬁnes the maximum number for prestored freeze frames. If set to 0,
then freeze frame prestorage is not supported by the ECU.
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemOBDSupport [ECUC_Dem_00698]
Description
This conﬁguration switch deﬁnes OBD support and kind of OBD ECU.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_OBD_DEP_SEC_E
CU
Kind of OBD ECU: OBD Dependend /
Secondary ECU
DEM_OBD_MASTER_EC
U
Kind of OBD ECU: Master ECU
DEM_OBD_NO_OBD_SU
PPORT
OBD is not supported within this ECU
DEM_OBD_PRIMARY_E
CU
Kind of OBD ECU: Pimary ECU
Post-Build Variant
Value
false
366 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 367 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: ECU       |     |              |

| Name                      | DemOccurrenceCounterProcessing [ECUC Dem 00767] _ _                                                                                                                                                                                                     |                                                                                                                              |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ------------ |
| Description               | This configuration switch defines the consideration of the fault confirmation process for the occurrence counter. For OBD and mixed systems (OBD/non OBD, refer to DemOBDSupport) configuration switch shall always set to DEM PROCESS OCCCTR TF. _ _ _ |                                                                                                                              |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                       |                                                                                                                              |              |
| Type                      | EcucEnumerationParamDef                                                                                                                                                                                                                                 |                                                                                                                              |              |
| Range                     | DEM PROCESS OCCCT _ _ R CDTC _                                                                                                                                                                                                                          | the occurrence counter is triggered by the TestFailed bit if the fault confirmation was successful (ConfirmedDTC bit is set) |              |
|                           | DEM PROCESS OCCCT the occurrence counter is only _ _ R TF triggered by the TestFailed bit (and the _ fault confirmation is not considered) This parameter is mandatory in case of J1939. false                                                          |                                                                                                                              |              |
| Post-Build Variant Value  |                                                                                                                                                                                                                                                         |                                                                                                                              |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                        | X                                                                                                                            | All Variants |
|                           | Link time                                                                                                                                                                                                                                               | –                                                                                                                            |              |
|                           | Post-build time                                                                                                                                                                                                                                         | –                                                                                                                            |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport, DemGeneralJ1939                                                                                                                                                                                                   |                                                                                                                              |              |

| Name                      | DemOperationCycleStatusStorage [ECUC Dem 00764] _ _                                                                                                                                                                  |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines if the operation cycle state is available over the power cycle (stored non-volatile) or not. true: the operation cycle state is stored non-volatile false: the operation cycle state is only stored volatile |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                    |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                                                  |     |              |
| Default Value             |                                                                                                                                                                                                                      |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                     | X   | All Variants |
|                           | Link time                                                                                                                                                                                                            | –   |              |
|                           | Post-build time                                                                                                                                                                                                      | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                                                                                        |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemOccurrenceCounterProcessing [ECUC_Dem_00767]
Description
This conﬁguration switch deﬁnes the consideration of the fault
conﬁrmation process for the occurrence counter. For OBD and mixed
systems (OBD/non OBD, refer to DemOBDSupport) conﬁguration
switch shall always set to DEM_PROCESS_OCCCTR_TF.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_PROCESS_OCCCT
R_CDTC
the occurrence counter is triggered by
the TestFailed bit if the fault
conﬁrmation was successful
(ConﬁrmedDTC bit is set)
DEM_PROCESS_OCCCT
R_TF
the occurrence counter is only
triggered by the TestFailed bit (and the
fault conﬁrmation is not considered)
This parameter is mandatory in case of
J1939.
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport, DemGeneralJ1939
Name
DemOperationCycleStatusStorage [ECUC_Dem_00764]
Description
Deﬁnes if the operation cycle state is available over the power cycle
(stored non-volatile) or not. true: the operation cycle state is stored
non-volatile false: the operation cycle state is only stored volatile
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
367 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 368 -->

| Name                      | DemPTOSupport [ECUC Dem 00704] _ _                                                                        |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines, whether PTO support (and therefore PID $1E support) is enabled or not. |     |              |
| Multiplicity              | 1                                                                                                         |     |              |
| Type                      | EcucBooleanParamDef                                                                                       |     |              |
| Default Value             |                                                                                                           |     |              |
| Post-Build Variant Value  | false                                                                                                     |     |              |
| Value Configuration Class | Pre-compile time                                                                                          | X   | All Variants |
|                           | Link time                                                                                                 | –   |              |
|                           | Post-build time                                                                                           | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _             |     |              |

| Name                      | DemResetConfirmedBitOnOverflow [ECUC Dem 00799] _ _                                                                         |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines, whether the confirmed bit is reset or not while an event memory entry will be displaced. |     |              |
| Multiplicity              | 1                                                                                                                           |     |              |
| Type                      | EcucBooleanParamDef                                                                                                         |     |              |
| Default Value             | true                                                                                                                        |     |              |
| Post-Build Variant Value  | false                                                                                                                       |     |              |
| Value Configuration Class | Pre-compile time                                                                                                            | X   | All Variants |
|                           | Link time                                                                                                                   | –   |              |
|                           | Post-build time                                                                                                             | –   |              |
| Scope / Dependency        | scope: local                                                                                                                |     |              |

| Name                      | DemStatusBitHandlingTestFailedSinceLastClear [ECUC Dem 00784] _ _                                                                               |                                                                                                                                            |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------ |
| Description               | This configuration switch defines, whether the aging and displacement mechanism shall be applied to the "TestFailedSinceLastClear" status bits. |                                                                                                                                            |              |
| Multiplicity              | 1                                                                                                                                               |                                                                                                                                            |              |
| Type                      | EcucEnumerationParamDef                                                                                                                         |                                                                                                                                            |              |
| Range                     | DEM STATUS BIT AGIN _ _ _ G AND DISPLACEMENT _ _                                                                                                | the "TestFailedSinceLastClear" status bits are reset to 0, if aging or displacement applies (like done for the "ConfirmedDTC" status bits) |              |
|                           | DEM STATUS BIT NOR _ _ _ MAL                                                                                                                    | aging and displacement has no impact on the "TestFailedSinceLastClear" status bits                                                         |              |
| Default Value             | DEM STATUS BIT NORMAL _ _ _                                                                                                                     |                                                                                                                                            |              |
| Post-Build Variant Value  | false                                                                                                                                           |                                                                                                                                            |              |
| Value Configuration Class | Pre-compile time                                                                                                                                | X                                                                                                                                          | All Variants |
|                           | Link time                                                                                                                                       | –                                                                                                                                          |              |
|                           | Post-build time                                                                                                                                 | –                                                                                                                                          |              |
| Scope / Dependency        | scope: ECU                                                                                                                                      |                                                                                                                                            |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemPTOSupport [ECUC_Dem_00704]
Description
This conﬁguration switch deﬁnes, whether PTO support (and therefore
PID $1E support) is enabled or not.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemResetConﬁrmedBitOnOverﬂow [ECUC_Dem_00799]
Description
This conﬁguration switch deﬁnes, whether the conﬁrmed bit is reset or
not while an event memory entry will be displaced.
Multiplicity
Type
EcucBooleanParamDef
Default Value
true
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemStatusBitHandlingTestFailedSinceLastClear [ECUC_Dem_00784]
Description
This conﬁguration switch deﬁnes, whether the aging and displacement
mechanism shall be applied to the "TestFailedSinceLastClear" status
bits.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_STATUS_BIT_AGIN
G_AND_DISPLACEMENT
the "TestFailedSinceLastClear" status
bits are reset to 0, if aging or
displacement applies (like done for the
"ConﬁrmedDTC" status bits)
DEM_STATUS_BIT_NOR
MAL
aging and displacement has no impact
on the "TestFailedSinceLastClear"
status bits
Default Value
DEM_STATUS_BIT_NORMAL
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
368 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 369 -->

| Name                      | DemStatusBitStorageTestFailed [ECUC Dem 00714] _ _                                                                            |     |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Activate/Deactivate the permanent storage of the "TestFailed" status bits. true: storage activated false: storage deactivated |     |              |
| Multiplicity              | 1                                                                                                                             |     |              |
| Type                      | EcucBooleanParamDef                                                                                                           |     |              |
| Default Value             |                                                                                                                               |     |              |
| Post-Build Variant Value  | false                                                                                                                         |     |              |
| Value Configuration Class | Pre-compile time                                                                                                              | X   | All Variants |
|                           | Link time                                                                                                                     | –   |              |
|                           | Post-build time                                                                                                               | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                    |     |              |

| Name                      | DemSuppressionSupport [ECUC Dem 00793] _ _                                            |                            |              |
| ------------------------- | ------------------------------------------------------------------------------------- | -------------------------- | ------------ |
| Description               | This configuration switch defines, whether support for suppression is enabled or not. |                            |              |
| Multiplicity              | 1                                                                                     |                            |              |
| Type                      | EcucEnumerationParamDef                                                               |                            |              |
| Range                     | DEM DTC SUPPRESSIO _ _ N                                                              | Support suppression by DTC |              |
|                           | DEM NO SUPPRESSIO Suppression is not supported _ _ N false                            |                            |              |
| Post-Build Variant Value  |                                                                                       |                            |              |
| Value Configuration Class | Pre-compile time                                                                      | X                          | All Variants |
|                           | Link time                                                                             | –                          |              |
|                           | Post-build time                                                                       | –                          |              |
| Scope / Dependency        | scope: ECU                                                                            |                            |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemStatusBitStorageTestFailed [ECUC_Dem_00714]
Description
Activate/Deactivate the permanent storage of the "TestFailed" status
bits.
true: storage activated false: storage deactivated
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemSuppressionSupport [ECUC_Dem_00793]
Description
This conﬁguration switch deﬁnes, whether support for suppression is
enabled or not.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_DTC_SUPPRESSIO
N
Support suppression by DTC
DEM_NO_SUPPRESSIO
N
Suppression is not supported
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
369 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 370 -->

| Name                      | DemTaskTime [ECUC Dem 00715] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |     |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Allow to configure the time for the periodic cyclic task. Please note: This configuration value shall be equal to the value in the Basic Software Scheduler configuration of the RTE module. The AUTOSAR configuration standard is to use SI units, so this parameter is defined as float value in seconds. Dem configuration tools must convert this float value to the appropriate value format for the use in the software implementation of Dem. min: A negative value is not allowed. max: After event status was reported, processing shall be completed within 100ms in order to have the fault entry status information updated as soon as possible (e.g. for PID $01). upperMultiplicity: Exactly one TaskTime must be specified per configuration. lowerMultiplicity: Exactly one TaskTime must be specified per configuration. |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |     |              |
| Type                      | EcucFloatParamDef                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |     |              |
| Range                     | 0.001 .. 0.1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |     |              |
| Default Value             |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |     |              |

| Name                      | DemTriggerDcmReports [ECUC Dem 00754] _ _                                                                                                                                     |     |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Activate/Deactivate the notification to the Diagnostic Communication Manager for ROE processing. true: Dcm ROE notification activated false: Dcm ROE notification deactivated |     |              |
| Multiplicity              | 1                                                                                                                                                                             |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                           |     |              |
| Default Value             |                                                                                                                                                                               |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                         |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                              | X   | All Variants |
|                           | Link time                                                                                                                                                                     | –   |              |
|                           | Post-build time                                                                                                                                                               | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                    |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemTaskTime [ECUC_Dem_00715]
Description
Allow to conﬁgure the time for the periodic cyclic task. Please note:
This conﬁguration value shall be equal to the value in the Basic
Software Scheduler conﬁguration of the RTE module.
The AUTOSAR conﬁguration standard is to use SI units, so this
parameter is deﬁned as ﬂoat value in seconds. Dem conﬁguration tools
must convert this ﬂoat value to the appropriate value format for the use
in the software implementation of Dem.
min: A negative value is not allowed.
max: After event status was reported, processing shall be completed
within 100ms in order to have the fault entry status information updated
as soon as possible (e.g. for PID $01).
upperMultiplicity: Exactly one TaskTime must be speciﬁed per
conﬁguration.
lowerMultiplicity: Exactly one TaskTime must be speciﬁed per
conﬁguration.
Multiplicity
Type
EcucFloatParamDef
Range
0.001 .. 0.1
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemTriggerDcmReports [ECUC_Dem_00754]
Description
Activate/Deactivate the notiﬁcation to the Diagnostic Communication
Manager for ROE processing.
true: Dcm ROE notiﬁcation activated false: Dcm ROE notiﬁcation
deactivated
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
370 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 371 -->

| Name                      | DemTriggerDltReports [ECUC Dem 00718] _ _                                                                                                  |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description               | Activate/Deactivate the notification to the Diagnostic Log and Trace. true: Dlt notification activated false: Dlt notification deactivated |     |              |
| Multiplicity              | 1                                                                                                                                          |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                        |     |              |
| Default Value             |                                                                                                                                            |     |              |
| Post-Build Variant Value  | false                                                                                                                                      |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                           | X   | All Variants |
|                           | Link time                                                                                                                                  | –   |              |
|                           | Post-build time                                                                                                                            | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                 |     |              |

| Name                      | DemTriggerFiMReports [ECUC Dem 00719] _ _                                                                                                     |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Activate/Deactivate the notification to the Function Inhibition Manager. true: FiM notification activated false: FiM notification deactivated |     |              |
| Multiplicity              | 1                                                                                                                                             |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                           |     |              |
| Default Value             |                                                                                                                                               |     |              |
| Post-Build Variant Value  | false                                                                                                                                         |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                              | X   | All Variants |
|                           | Link time                                                                                                                                     | –   |              |
|                           | Post-build time                                                                                                                               | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                    |     |              |

| Name                      | DemTriggerMonitorInitBeforeClearOk [ECUC Dem 00765] _ _                                                                                                                                                                               |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines if the monitor re-initialization has to be triggered before or after the Dem module returns DEM CLEAR OK. true: trigger _ _ re-initialization before DEM CLEAR OK false: trigger re-initialization _ _ after DEM CLEAR OK _ _ |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                     |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                                                                   |     |              |
| Default Value             |                                                                                                                                                                                                                                       |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                 |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                      | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                             | –   |              |
|                           | Post-build time                                                                                                                                                                                                                       | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemClearDTCBehavior                                                                                                                                                                                            |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemTriggerDltReports [ECUC_Dem_00718]
Description
Activate/Deactivate the notiﬁcation to the Diagnostic Log and Trace.
true: Dlt notiﬁcation activated false: Dlt notiﬁcation deactivated
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemTriggerFiMReports [ECUC_Dem_00719]
Description
Activate/Deactivate the notiﬁcation to the Function Inhibition Manager.
true: FiM notiﬁcation activated false: FiM notiﬁcation deactivated
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemTriggerMonitorInitBeforeClearOk [ECUC_Dem_00765]
Description
Deﬁnes if the monitor re-initialization has to be triggered before or after
the Dem module returns DEM_CLEAR_OK. true: trigger
re-initialization before DEM_CLEAR_OK false: trigger re-initialization
after DEM_CLEAR_OK
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemClearDTCBehavior
371 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 372 -->

| Name                      | DemTypeOfDTCSupported [ECUC Dem 00720] _ _                                                                                                  |                                                                         |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- | ------------ |
| Description               | This parameter defines the format returned by Dem DcmGetTranslationType and does not relate to/influence the _ supported Dem functionality. |                                                                         |              |
| Multiplicity              | 1                                                                                                                                           |                                                                         |              |
| Type                      | EcucEnumerationParamDef                                                                                                                     |                                                                         |              |
| Range                     | DEM DTC TRANSLATIO _ _ N ISO11992 4 _ _                                                                                                     | ISO11992-4 DTC format                                                   |              |
|                           | DEM DTC TRANSLATIO _ _ N ISO14229 1 _ _                                                                                                     | ISO14229-1 DTC format (3 byte format)                                   |              |
|                           | DEM DTC TRANSLATIO _ _ N ISO15031 6 _ _                                                                                                     | ISO15031-6 DTC format = SAE J2012-DA DTCFormat 00 (2 _ _ _ byte format) |              |
|                           | DEM DTC TRANSLATIO _ _ N SAEJ1939 73 _ _                                                                                                    | SAEJ1939-73 DTC format                                                  |              |
|                           | DEM DTC TRANSLATIO SAE J2012-DA DTCFormat 00 (3 _ _ _ _ _ N SAE J2012 DA DTCF byte format) _ _ _ _ ORMAT 04 _ false                         |                                                                         |              |
| Post-Build Variant Value  |                                                                                                                                             |                                                                         |              |
| Value Configuration Class | Pre-compile time                                                                                                                            | X                                                                       | All Variants |
|                           | Link time                                                                                                                                   | –                                                                       |              |
|                           | Post-build time                                                                                                                             | –                                                                       |              |
| Scope / Dependency        | scope: ECU                                                                                                                                  |                                                                         |              |

| Name                      | DemTypeOfFreezeFrameRecordNumeration [ECUC Dem 00778] _ _                                                                                 |                                                                                              |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | ------------ |
| Description               | This parameter defines the type of assigning freeze frame record numbers for event-specific freeze frame records.                         |                                                                                              |              |
| Multiplicity              | 1                                                                                                                                         |                                                                                              |              |
| Type                      | EcucEnumerationParamDef                                                                                                                   |                                                                                              |              |
| Range                     | DEM FF RECNUM CAL _ _ _ CULATED                                                                                                           | freeze frame records will be numbered consecutive starting by 1 in their chronological order |              |
|                           | DEM FF RECNUM CON freeze frame records will be numbered _ _ _ FIGURED based on the given configuration in their chronological order false |                                                                                              |              |
| Post-Build Variant Value  |                                                                                                                                           |                                                                                              |              |
| Value Configuration Class | Pre-compile time                                                                                                                          | X                                                                                            | All Variants |
|                           | Link time                                                                                                                                 | –                                                                                            |              |
|                           | Post-build time                                                                                                                           | –                                                                                            |              |
| Scope / Dependency        | scope: ECU                                                                                                                                |                                                                                              |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemTypeOfDTCSupported [ECUC_Dem_00720]
Description
This parameter deﬁnes the format returned by
Dem_DcmGetTranslationType and does not relate to/inﬂuence the
supported Dem functionality.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_DTC_TRANSLATIO
N_ISO11992_4
ISO11992-4 DTC format
DEM_DTC_TRANSLATIO
N_ISO14229_1
ISO14229-1 DTC format (3 byte
format)
DEM_DTC_TRANSLATIO
N_ISO15031_6
ISO15031-6 DTC format =
SAE_J2012-DA_DTCFormat_00 (2
byte format)
DEM_DTC_TRANSLATIO
N_SAEJ1939_73
SAEJ1939-73 DTC format
DEM_DTC_TRANSLATIO
N_SAE_J2012_DA_DTCF
ORMAT_04
SAE_J2012-DA_DTCFormat_00 (3
byte format)
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemTypeOfFreezeFrameRecordNumeration [ECUC_Dem_00778]
Description
This parameter deﬁnes the type of assigning freeze frame record
numbers for event-speciﬁc freeze frame records.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_FF_RECNUM_CAL
CULATED
freeze frame records will be numbered
consecutive starting by 1 in their
chronological order
DEM_FF_RECNUM_CON
FIGURED
freeze frame records will be numbered
based on the given conﬁguration in
their chronological order
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
372 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 373 -->

| Name                      | DemVersionInfoApi [ECUC Dem 00721] _ _                                                                                      |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Activate/Deactivate the version information API. true: version information activated false: version information deactivated |     |              |
| Multiplicity              | 1                                                                                                                           |     |              |
| Type                      | EcucBooleanParamDef                                                                                                         |     |              |
| Default Value             |                                                                                                                             |     |              |
| Post-Build Variant Value  | false                                                                                                                       |     |              |
| Value Configuration Class | Pre-compile time                                                                                                            | X   | All Variants |
|                           | Link time                                                                                                                   | –   |              |
|                           | Post-build time                                                                                                             | –   |              |
| Scope / Dependency        | scope: local                                                                                                                |     |              |

| Included Containers          |              |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ---------------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name               | Multiplicity | Scope / Dependency                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| DemCallbackDTCStatus Changed | 0..*         | The presence of this container indicates, that the Dem has access to a "DTCStatusChanged" callback, which the Dem will call to notify other components about the change in the status of a DTC. In case there is a DemCallbackDTCStatusChangedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackDTCStatusChangedFnc, the Dem will have an R-Port requiring the interface CallbackDTCStatusChanged whose name is generated by using the unique callback-prefix followed by the event name. Status change notifications are supported for DTCs in primary memory only. |
| DemDataElementClass          | 0..65535     | This container contains the configuration (parameters) for an internal/external data element class.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| DemDidClass                  | 0..65535     | This container contains the configuration (parameters) for a data Id class. It is assembled out of one or several data elements.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| DemEnableCondition           | 0..255       | This container contains the configuration (parameters) for enable conditions.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| DemEnableCondition Group     | 0..255       | This container contains the configuration (parameters) for enable condition groups.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| DemExtendedDataClass         | 0..*         | This class contains the combinations of extended data records for an extended data class.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| DemExtendedData RecordClass  | 0..253       | This container contains the configuration (parameters) for an extended data record class. It is assembled out of one or several data elements.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| DemFreezeFrameClass          | 0..65535     | This container contains the combinations of DIDs for a non OBD2 and WWH-OBD relevant freeze frame class.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemVersionInfoApi [ECUC_Dem_00721]
Description
Activate/Deactivate the version information API.
true: version information activated false: version information
deactivated
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemCallbackDTCStatus
Changed
0..*
The presence of this container indicates, that the Dem
has access to a "DTCStatusChanged" callback, which
the Dem will call to notify other components about the
change in the status of a DTC.
In case there is a DemCallbackDTCStatusChangedFnc,
this parameter deﬁnes the name of the function that the
Dem will call.
In case there is no
DemCallbackDTCStatusChangedFnc, the Dem will have
an R-Port requiring the interface
CallbackDTCStatusChanged whose name is generated
by using the unique callback-preﬁx followed by the event
name.
Status change notiﬁcations are supported for DTCs in
primary memory only.
DemDataElementClass
0..65535
This container contains the conﬁguration (parameters)
for an internal/external data element class.
DemDidClass
0..65535
This container contains the conﬁguration (parameters)
for a data Id class. It is assembled out of one or several
data elements.
DemEnableCondition
0..255
This container contains the conﬁguration (parameters)
for enable conditions.
DemEnableCondition
Group
0..255
This container contains the conﬁguration (parameters)
for enable condition groups.
DemExtendedDataClass
0..*
This class contains the combinations of extended data
records for an extended data class.
DemExtendedData
RecordClass
0..253
This container contains the conﬁguration (parameters)
for an extended data record class.
It is assembled out of one or several data elements.
DemFreezeFrameClass
0..65535
This container contains the combinations of DIDs for a
non OBD2 and WWH-OBD relevant freeze frame class.
373 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 374 -->

| DemFreezeFrameRec NumClass | 0..255   | This container contains a list of dedicated, different freeze frame record numbers assigned to an event. The order of record numbers in this list is assigned to the chronological order of the according freeze frame records. dependency: DemTypeOfFreezeFrameRecordNumeration = DEM FF RECNUM CONFIGURED _ _ _                                                  |
| -------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| DemFreezeFrameRecord Class | 0..255   | This container contains a list of dedicated, different freeze frame record numbers.                                                                                                                                                                                                                                                                                |
| DemGeneralJ1939            | 0..1     | This container contains the general J1939-specific configuration (parameters) of the Dem module. If the container exists the J1939 support is enabled.                                                                                                                                                                                                             |
| DemGeneralOBD              | 0..1     | This container contains the general OBD-specific configuration (parameters) of the Dem module.                                                                                                                                                                                                                                                                     |
| DemGroupOfDTC              | 0..255   | This container contains the configuration (parameters) for DTC groups.                                                                                                                                                                                                                                                                                             |
| DemIndicator               | 0..255   | This container contains the configuration (parameters) for Indicators.                                                                                                                                                                                                                                                                                             |
| DemMirrorMemory            | 0..1     | This container contains the mirror event memory specific parameters of the Dem module.                                                                                                                                                                                                                                                                             |
| DemNvRamBlockId            | 0..*     | This container contains the configuration (parameters) for a non-volatile memory block, which is used from the Dem. If no permanent storage of event memory entries is required, no block needs to be configured. The number of blocks which are necessary depends on the implementation and configuration (e.g. number of used event memories) of the Dem module. |
| DemOperationCycle          | 1..256   | This container holds all parameters that are relevant to configure an operation cycle.                                                                                                                                                                                                                                                                             |
| DemPrimaryMemory           | 1        | This container contains the primary event memory specific parameters of the Dem module.                                                                                                                                                                                                                                                                            |
| DemRatio                   | 0..65535 | This container contains the OBD-specific in-use-monitor performance ratio configuration. It is related to a specific event, a FID, and an IUMPR group.                                                                                                                                                                                                             |
| DemStorageCondition        | 0..255   | This container contains the configuration (parameters) for storage conditions.                                                                                                                                                                                                                                                                                     |
| DemStorageCondition Group  | 0..255   | This container contains the configuration (parameters) for storage condition groups.                                                                                                                                                                                                                                                                               |
| DemUserDefinedMemory       | 0..30    | This container contains the user defined event memory specific parameters of the Dem module.                                                                                                                                                                                                                                                                       |

| SWS Item       | [ECUC Dem 00756] _ _ |
| -------------- | -------------------- |
| Container Name | DemGeneralOBD        |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemFreezeFrameRec
NumClass
0..255
This container contains a list of dedicated, different
freeze frame record numbers assigned to an event. The
order of record numbers in this list is assigned to the
chronological order of the according freeze frame
records.
dependency:
DemTypeOfFreezeFrameRecordNumeration =
DEM_FF_RECNUM_CONFIGURED
DemFreezeFrameRecord
Class
0..255
This container contains a list of dedicated, different
freeze frame record numbers.
DemGeneralJ1939
0..1
This container contains the general J1939-speciﬁc
conﬁguration (parameters) of the Dem module. If the
container exists the J1939 support is enabled.
DemGeneralOBD
0..1
This container contains the general OBD-speciﬁc
conﬁguration (parameters) of the Dem module.
DemGroupOfDTC
0..255
This container contains the conﬁguration (parameters)
for DTC groups.
DemIndicator
0..255
This container contains the conﬁguration (parameters)
for Indicators.
DemMirrorMemory
0..1
This container contains the mirror event memory
speciﬁc parameters of the Dem module.
DemNvRamBlockId
0..*
This container contains the conﬁguration (parameters)
for a non-volatile memory block, which is used from the
Dem. If no permanent storage of event memory entries
is required, no block needs to be conﬁgured.
The number of blocks which are necessary depends on
the implementation and conﬁguration (e.g. number of
used event memories) of the Dem module.
DemOperationCycle
1..256
This container holds all parameters that are relevant to
conﬁgure an operation cycle.
DemPrimaryMemory
This container contains the primary event memory
speciﬁc parameters of the Dem module.
DemRatio
0..65535
This container contains the OBD-speciﬁc in-use-monitor
performance ratio conﬁguration. It is related to a speciﬁc
event, a FID, and an IUMPR group.
DemStorageCondition
0..255
This container contains the conﬁguration (parameters)
for storage conditions.
DemStorageCondition
Group
0..255
This container contains the conﬁguration (parameters)
for storage condition groups.
DemUserDeﬁnedMemory
0..30
This container contains the user deﬁned event memory
speciﬁc parameters of the Dem module.
10.2.4
DemGeneralOBD
DemGeneralOBD
SWS Item
[ECUC_Dem_00756]
Container Name
DemGeneralOBD
374 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 375 -->

| Description              | This container contains the general OBD-specific configuration (parameters) of the Dem module. |
| ------------------------ | ---------------------------------------------------------------------------------------------- |
| Configuration Parameters |                                                                                                |

| Name                      | DemOBDCentralizedPID21Handling [ECUC Dem 00794] _ _                                                                                                 |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Switch to enable the centralized handling of PID $21. true: centralized handling of PID $21 enabled false: centralized handling of PID $21 disabled |     |              |
| Multiplicity              | 1                                                                                                                                                   |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                 |     |              |
| Default Value             |                                                                                                                                                     |     |              |
| Post-Build Variant Value  | false                                                                                                                                               |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                    | X   | All Variants |
|                           | Link time                                                                                                                                           | –   |              |
|                           | Post-build time                                                                                                                                     | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                       |     |              |

| Name                      | DemOBDCentralizedPID31Handling [ECUC Dem 00879] _ _                                                                                                 |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Switch to enable the centralized handling of PID $31. true: centralized handling of PID $31 enabled false: centralized handling of PID $31 disabled |     |              |
| Multiplicity              | 1                                                                                                                                                   |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                 |     |              |
| Default Value             |                                                                                                                                                     |     |              |
| Post-Build Variant Value  | false                                                                                                                                               |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                    | X   | All Variants |
|                           | Link time                                                                                                                                           | –   |              |
|                           | Post-build time                                                                                                                                     | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                       |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Description
This container contains the general OBD-speciﬁc conﬁguration
(parameters) of the Dem module.
Conﬁguration Parameters
Name
DemOBDCentralizedPID21Handling [ECUC_Dem_00794]
Description
Switch to enable the centralized handling of PID $21.
true: centralized handling of PID $21 enabled
false: centralized handling of PID $21 disabled
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOBDCentralizedPID31Handling [ECUC_Dem_00879]
Description
Switch to enable the centralized handling of PID $31.
true: centralized handling of PID $31 enabled
false: centralized handling of PID $31 disabled
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
375 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 376 -->

| Name                      | DemOBDCompliancy [ECUC Dem 00795] _ _                                                                                                                                                                                                                                    |     |                     |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------------- |
| Description               | Configuration value to define the appropriate value to PID$1C "OBD requirements to which vehicle or engine is certified." according to the respective standards, e.g. OBD, OBDII, JOBD etc. Notice as well J1979 or the "DiagnosticReadiness 1" DM05 message of J1939-73 |     |                     |
| Multiplicity              | 1                                                                                                                                                                                                                                                                        |     |                     |
| Type                      | EcucIntegerParamDef                                                                                                                                                                                                                                                      |     |                     |
| Range                     | 0 .. 255                                                                                                                                                                                                                                                                 |     |                     |
| Default Value             |                                                                                                                                                                                                                                                                          |     |                     |
| Post-Build Variant Value  | true                                                                                                                                                                                                                                                                     |     |                     |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                         | X   | VARIANT-PRE-COMPILE |
|                           | Link time                                                                                                                                                                                                                                                                | –   |                     |
|                           | Post-build time                                                                                                                                                                                                                                                          | X   | VARIANT-POST-BUILD  |
| Scope / Dependency        | scope: ECU dependency: (DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU) or (DemJ1939Readiness1Support == _ _ _ true)                                                                                                                                   |     |                     |

| Name                      | DemOBDDestinationOfEventsRef [ECUC Dem 00836] (Obsolete) _ _                                                                                                                                                            |     |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | The destination of events assigns where the OBD events shall be stored. Tags: atp.Status=obsolete atp.StatusComment=This reference is set to obsolete and will be removed in release 4.3. atp.StatusRevisionBegin=4.2.2 |     |              |
| Multiplicity              | 0..1                                                                                                                                                                                                                    |     |              |
| Type                      | Choice Reference to [DemPrimaryMemory,DemUserDefinedMemory]                                                                                                                                                             |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                   |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                        | X   | All Variants |
|                           | Link time                                                                                                                                                                                                               | –   |              |
|                           | Post-build time                                                                                                                                                                                                         | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                                                                                           |     |              |

| Name                            | DemOBDEngineType [ECUC Dem 00900] _ _                   |                    |
| ------------------------------- | ------------------------------------------------------- | ------------------ |
| Description                     | Switch to provide either Gasoline or Diesel parameters. |                    |
| Multiplicity                    | 0..1                                                    |                    |
| Type                            | EcucEnumerationParamDef                                 |                    |
| Range                           | DEM IGNITION COMPR _ _ ESSION                           | Diesel engine type |
|                                 | DEM IGNITION SPARK Gasoline engine type _ _ false       |                    |
| Post-Build Variant Multiplicity |                                                         |                    |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemOBDCompliancy [ECUC_Dem_00795]
Description
Conﬁguration value to deﬁne the appropriate value to PID$1C "OBD
requirements to which vehicle or engine is certiﬁed." according to the
respective standards, e.g. OBD, OBDII, JOBD etc. Notice as well
J1979 or the "DiagnosticReadiness 1" DM05 message of J1939-73
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Value
true
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
scope: ECU
dependency: (DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU) or (DemJ1939Readiness1Support ==
true)
Name
DemOBDDestinationOfEventsRef [ECUC_Dem_00836] (Obsolete)
Description
The destination of events assigns where the OBD events shall be
stored.
Tags:
atp.Status=obsolete
atp.StatusComment=This reference is set to obsolete and will be
removed in release 4.3.
atp.StatusRevisionBegin=4.2.2
Multiplicity
0..1
Type
Choice Reference to [DemPrimaryMemory,DemUserDeﬁnedMemory]
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOBDEngineType [ECUC_Dem_00900]
Description
Switch to provide either Gasoline or Diesel parameters.
Multiplicity
0..1
Type
EcucEnumerationParamDef
Range
DEM_IGNITION_COMPR
ESSION
Diesel engine type
DEM_IGNITION_SPARK
Gasoline engine type
Post-Build Variant
Multiplicity
false
376 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 377 -->

| Post-Build Variant Value         | false                                                                                         |     |              |
| -------------------------------- | --------------------------------------------------------------------------------------------- | --- | ------------ |
| Multiplicity Configuration Class | Pre-compile time                                                                              | X   | All Variants |
|                                  | Link time                                                                                     | –   |              |
|                                  | Post-build time                                                                               | –   |              |
| Value Configuration Class        | Pre-compile time                                                                              | X   | All Variants |
|                                  | Link time                                                                                     | –   |              |
|                                  | Post-build time                                                                               | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _ |     |              |

| Name                      | DemOBDEventDisplacement [ECUC Dem 00796] _ _                                                                                                                 |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description               | Activate/Deactivate a different displacement behavior for OBD events. OBD events with special Conditions (e.g. Pending, MIL On...) shall not _ be displaced. |     |              |
| Multiplicity              | 1                                                                                                                                                            |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                          |     |              |
| Default Value             |                                                                                                                                                              |     |              |
| Post-Build Variant Value  | false                                                                                                                                                        |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                             | X   | All Variants |
|                           | Link time                                                                                                                                                    | –   |              |
|                           | Post-build time                                                                                                                                              | –   |              |
| Scope / Dependency        | scope: local dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                              |     |              |

| Name                             | DemOBDInputAcceleratorPedalInformation [ECUC Dem 00763] _ _                                                                                                 |     |              |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Input variable for the accelerator padal information, which is assigned to a specific data element used as interface for the Dem-internal PID calculations. |     |              |
| Multiplicity                     | 0..1                                                                                                                                                        |     |              |
| Type                             | Choice Reference to [DemExternalCSDataElement- Class,DemExternalSRDataElementClass]                                                                         |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                       |     |              |
| Post-Build Variant Value         | false                                                                                                                                                       |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                            | X   | All Variants |
|                                  | Link time                                                                                                                                                   | –   |              |
|                                  | Post-build time                                                                                                                                             | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOBDEventDisplacement [ECUC_Dem_00796]
Description
Activate/Deactivate a different displacement behavior for OBD events.
OBD events with special Conditions (e.g. Pending, MIL_On...) shall not
be displaced.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOBDInputAcceleratorPedalInformation [ECUC_Dem_00763]
Description
Input variable for the accelerator padal information, which is assigned
to a speciﬁc data element used as interface for the Dem-internal PID
calculations.
Multiplicity
0..1
Type
Choice Reference to [DemExternalCSDataElement-
Class,DemExternalSRDataElementClass]
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
377 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 378 -->

| Value Configuration Class | Pre-compile time                                                                              | X   | All Variants |
| ------------------------- | --------------------------------------------------------------------------------------------- | --- | ------------ |
|                           | Link time                                                                                     | –   |              |
|                           | Post-build time                                                                               | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _ |     |              |

| Name                             | DemOBDInputAmbientPressure [ECUC Dem 00762] _ _                                                                                                |     |              |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Input variable for the ambient pressure, which is assigned to a specific data element used as interface for the Dem-internal PID calculations. |     |              |
| Multiplicity                     | 0..1                                                                                                                                           |     |              |
| Type                             | Choice Reference to [DemExternalCSDataElement- Class,DemExternalSRDataElementClass]                                                            |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                          |     |              |
| Post-Build Variant Value         | false                                                                                                                                          |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                               | X   | All Variants |
|                                  | Link time                                                                                                                                      | –   |              |
|                                  | Post-build time                                                                                                                                | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                               | X   | All Variants |
|                                  | Link time                                                                                                                                      | –   |              |
|                                  | Post-build time                                                                                                                                | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                  |     |              |

| Name                             | DemOBDInputAmbientTemperature [ECUC Dem 00761] _ _                                                                                                |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Input variable for the ambient temperature, which is assigned to a specific data element used as interface for the Dem-internal PID calculations. |     |              |
| Multiplicity                     | 0..1                                                                                                                                              |     |              |
| Type                             | Choice Reference to [DemExternalCSDataElement- Class,DemExternalSRDataElementClass]                                                               |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                             |     |              |
| Post-Build Variant Value         | false                                                                                                                                             |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                  | X   | All Variants |
|                                  | Link time                                                                                                                                         | –   |              |
|                                  | Post-build time                                                                                                                                   | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                  | X   | All Variants |
|                                  | Link time                                                                                                                                         | –   |              |
|                                  | Post-build time                                                                                                                                   | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOBDInputAmbientPressure [ECUC_Dem_00762]
Description
Input variable for the ambient pressure, which is assigned to a speciﬁc
data element used as interface for the Dem-internal PID calculations.
Multiplicity
0..1
Type
Choice Reference to [DemExternalCSDataElement-
Class,DemExternalSRDataElementClass]
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOBDInputAmbientTemperature [ECUC_Dem_00761]
Description
Input variable for the ambient temperature, which is assigned to a
speciﬁc data element used as interface for the Dem-internal PID
calculations.
Multiplicity
0..1
Type
Choice Reference to [DemExternalCSDataElement-
Class,DemExternalSRDataElementClass]
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
378 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 379 -->

| Name                             | DemOBDInputDistanceInformation [ECUC Dem 00759] _ _                                                                                                |     |              |
| -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Input variable for the distance information, which is assigned to a specific data element used as interface for the Dem-internal PID calculations. |     |              |
| Multiplicity                     | 0..1                                                                                                                                               |     |              |
| Type                             | Choice Reference to [DemExternalCSDataElement- Class,DemExternalSRDataElementClass]                                                                |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                              |     |              |
| Post-Build Variant Value         | false                                                                                                                                              |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                   | X   | All Variants |
|                                  | Link time                                                                                                                                          | –   |              |
|                                  | Post-build time                                                                                                                                    | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                   | X   | All Variants |
|                                  | Link time                                                                                                                                          | –   |              |
|                                  | Post-build time                                                                                                                                    | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                      |     |              |

| Name                             | DemOBDInputEngineSpeed [ECUC Dem 00757] _ _                                                                                                |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description                      | Input variable for the engine speed, which is assigned to a specific data element used as interface for the Dem-internal PID calculations. |     |              |
| Multiplicity                     | 0..1                                                                                                                                       |     |              |
| Type                             | Choice Reference to [DemExternalCSDataElement- Class,DemExternalSRDataElementClass]                                                        |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                      |     |              |
| Post-Build Variant Value         | false                                                                                                                                      |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                           | X   | All Variants |
|                                  | Link time                                                                                                                                  | –   |              |
|                                  | Post-build time                                                                                                                            | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                           | X   | All Variants |
|                                  | Link time                                                                                                                                  | –   |              |
|                                  | Post-build time                                                                                                                            | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                              |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOBDInputDistanceInformation [ECUC_Dem_00759]
Description
Input variable for the distance information, which is assigned to a
speciﬁc data element used as interface for the Dem-internal PID
calculations.
Multiplicity
0..1
Type
Choice Reference to [DemExternalCSDataElement-
Class,DemExternalSRDataElementClass]
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOBDInputEngineSpeed [ECUC_Dem_00757]
Description
Input variable for the engine speed, which is assigned to a speciﬁc data
element used as interface for the Dem-internal PID calculations.
Multiplicity
0..1
Type
Choice Reference to [DemExternalCSDataElement-
Class,DemExternalSRDataElementClass]
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
379 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 380 -->

| Name                             | DemOBDInputEngineTemperature [ECUC Dem 00772] _ _                                                                                                |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description                      | Input variable for the engine temperature, which is assigned to a specific data element used as interface for the Dem-internal PID calculations. |     |              |
| Multiplicity                     | 0..1                                                                                                                                             |     |              |
| Type                             | Choice Reference to [DemExternalCSDataElement- Class,DemExternalSRDataElementClass]                                                              |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                            |     |              |
| Post-Build Variant Value         | false                                                                                                                                            |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                 | X   | All Variants |
|                                  | Link time                                                                                                                                        | –   |              |
|                                  | Post-build time                                                                                                                                  | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                 | X   | All Variants |
|                                  | Link time                                                                                                                                        | –   |              |
|                                  | Post-build time                                                                                                                                  | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                    |     |              |

| Name                             | DemOBDInputProgrammingEvent [ECUC Dem 00760] _ _                                                                                                |     |              |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Input variable for the programming event, which is assigned to a specific data element used as interface for the Dem-internal PID calculations. |     |              |
| Multiplicity                     | 0..1                                                                                                                                            |     |              |
| Type                             | Choice Reference to [DemExternalCSDataElement- Class,DemExternalSRDataElementClass]                                                             |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                           |     |              |
| Post-Build Variant Value         | false                                                                                                                                           |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                | X   | All Variants |
|                                  | Link time                                                                                                                                       | –   |              |
|                                  | Post-build time                                                                                                                                 | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                | X   | All Variants |
|                                  | Link time                                                                                                                                       | –   |              |
|                                  | Post-build time                                                                                                                                 | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                   |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemOBDInputEngineTemperature [ECUC_Dem_00772]
Description
Input variable for the engine temperature, which is assigned to a
speciﬁc data element used as interface for the Dem-internal PID
calculations.
Multiplicity
0..1
Type
Choice Reference to [DemExternalCSDataElement-
Class,DemExternalSRDataElementClass]
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOBDInputProgrammingEvent [ECUC_Dem_00760]
Description
Input variable for the programming event, which is assigned to a
speciﬁc data element used as interface for the Dem-internal PID
calculations.
Multiplicity
0..1
Type
Choice Reference to [DemExternalCSDataElement-
Class,DemExternalSRDataElementClass]
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
380 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 381 -->

| Name                             | DemOBDInputVehicleSpeed [ECUC Dem 00758] _ _                                                                                                |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Input variable for the vehicle speed, which is assigned to a specific data element used as interface for the Dem-internal PID calculations. |     |              |
| Multiplicity                     | 0..1                                                                                                                                        |     |              |
| Type                             | Choice Reference to [DemExternalCSDataElement- Class,DemExternalSRDataElementClass]                                                         |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                       |     |              |
| Post-Build Variant Value         | false                                                                                                                                       |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                            | X   | All Variants |
|                                  | Link time                                                                                                                                   | –   |              |
|                                  | Post-build time                                                                                                                             | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                            | X   | All Variants |
|                                  | Link time                                                                                                                                   | –   |              |
|                                  | Post-build time                                                                                                                             | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                               |     |              |

| Name                             | DemOBDTimeSinceEngineStart [ECUC Dem 00827] _ _                                                                |     |              |
| -------------------------------- | -------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Input variable for the Time Since Engine Start information, which is assigned to a specific data element.      |     |              |
| Multiplicity                     | 0..1                                                                                                           |     |              |
| Type                             | Choice Reference to [DemExternalCSDataElement- Class,DemExternalSRDataElementClass,DemInternalDataElementClass |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                          |     |              |
| Post-Build Variant Value         | false                                                                                                          |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                               | X   | All Variants |
|                                  | Link time                                                                                                      | –   |              |
|                                  | Post-build time                                                                                                | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                               | X   | All Variants |
|                                  | Link time                                                                                                      | –   |              |
|                                  | Post-build time                                                                                                | –   |              |
| Scope / Dependency               | scope: local                                                                                                   |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemOBDInputVehicleSpeed [ECUC_Dem_00758]
Description
Input variable for the vehicle speed, which is assigned to a speciﬁc
data element used as interface for the Dem-internal PID calculations.
Multiplicity
0..1
Type
Choice Reference to [DemExternalCSDataElement-
Class,DemExternalSRDataElementClass]
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOBDTimeSinceEngineStart [ECUC_Dem_00827]
Description
Input variable for the Time Since Engine Start information, which is
assigned to a speciﬁc data element.
Multiplicity
0..1
Type
Choice Reference to [DemExternalCSDataElement-
Class,DemExternalSRDataElementClass,DemInternalDataElementClass]
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
381 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 382 -->

| Included Containers             |              |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ------------------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name                  | Multiplicity | Scope / Dependency                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| DemCallbackOBDDTC StatusChanged | 0..*         | The presence of this container indicates, that the Dem has access to a "DTCStatusChanged" callback, which the Dem will call to notify other components about the change in the status of a DTC. In case there is a DemCallbackDTCStatusChangedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackDTCStatusChangedFnc, the Dem will have an R-Port requiring the interface CallbackDTCStatusChanged whose name is generated by using the unique callback-prefix followed by the event name. Status change notifications are supported for DTCs in primary memory only. |

| SWS Item                 | [ECUC Dem 00864] _ _                                                                                                                                   |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name           | DemGeneralJ1939                                                                                                                                        |
| Description              | This container contains the general J1939-specific configuration (parameters) of the Dem module. If the container exists the J1939 support is enabled. |
| Configuration Parameters |                                                                                                                                                        |

| Name                             | DemAmberWarningLampIndicatorRef [ECUC Dem 00821] _ _                                                                           |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description                      | This parameter defines the indicator representing the AmberWarningLamp . This parameter may be used for ECUs supporting J1939. |     |              |
| Multiplicity                     | 0..1                                                                                                                           |     |              |
| Type                             | Reference to DemIndicator                                                                                                      |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                          |     |              |
| Post-Build Variant Value         | false                                                                                                                          |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                               | X   | All Variants |
|                                  | Link time                                                                                                                      | –   |              |
|                                  | Post-build time                                                                                                                | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                               | X   | All Variants |
|                                  | Link time                                                                                                                      | –   |              |
|                                  | Post-build time                                                                                                                | –   |              |
| Scope / Dependency               | scope: local                                                                                                                   |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemCallbackOBDDTC
StatusChanged
0..*
The presence of this container indicates, that the Dem
has access to a "DTCStatusChanged" callback, which
the Dem will call to notify other components about the
change in the status of a DTC.
In case there is a DemCallbackDTCStatusChangedFnc,
this parameter deﬁnes the name of the function that the
Dem will call.
In case there is no
DemCallbackDTCStatusChangedFnc, the Dem will have
an R-Port requiring the interface
CallbackDTCStatusChanged whose name is generated
by using the unique callback-preﬁx followed by the event
name.
Status change notiﬁcations are supported for DTCs in
primary memory only.
10.2.5
DemGeneralJ19139
DemGeneralJ1939
SWS Item
[ECUC_Dem_00864]
Container Name
DemGeneralJ1939
Description
This container contains the general J1939-speciﬁc conﬁguration
(parameters) of the Dem module. If the container exists the J1939
support is enabled.
Conﬁguration Parameters
Name
DemAmberWarningLampIndicatorRef [ECUC_Dem_00821]
Description
This parameter deﬁnes the indicator representing the
AmberWarningLamp . This parameter may be used for ECUs
supporting J1939.
Multiplicity
0..1
Type
Reference to DemIndicator
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
382 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 383 -->

| Name                      | DemJ1939ClearDtcSupport [ECUC Dem 00872] _ _                                                                                                                |     |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines whether clearing J1939 DTCs (DM03 und DM11) is supported or not. This switches on and off the API Dem J1939DcmClearDTC. _ |     |              |
| Multiplicity              | 1                                                                                                                                                           |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                         |     |              |
| Default Value             |                                                                                                                                                             |     |              |
| Post-Build Variant Value  | false                                                                                                                                                       |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                            | X   | All Variants |
|                           | Link time                                                                                                                                                   | –   |              |
|                           | Post-build time                                                                                                                                             | –   |              |
| Scope / Dependency        | scope: local                                                                                                                                                |     |              |

| Name                      | DemJ1939Dm31Support [ECUC Dem 00868] _ _                                                                                                                                                       |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines whether J1939 DM31 is supported or not. This switches on and off the APIs Dem J1939DcmFirstDTCwithLampStatus and _ Dem J1939DcmGetNextDTCwithLampStatus. . _ |     |              |
| Multiplicity              | 1                                                                                                                                                                                              |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                            |     |              |
| Default Value             |                                                                                                                                                                                                |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                          |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                               | X   | All Variants |
|                           | Link time                                                                                                                                                                                      | –   |              |
|                           | Post-build time                                                                                                                                                                                | –   |              |
| Scope / Dependency        | scope: local                                                                                                                                                                                   |     |              |

| Name                      | DemJ1939ExpandedFreezeFrameSupport [ECUC Dem 00873] _ _                                                                                                                                                                                        |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines whether J1939 expanded freeze frames are supported or not. This switches on and off the APIs Dem J1939DcmSetFreezeFrameFilter, _ Dem J1939DcmGetNextFreezeFrame and _ Dem J1939DcmGetNextSPNInFreezeFrame. _ |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                              |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                                                                            |     |              |
| Default Value             |                                                                                                                                                                                                                                                |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                          |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                               | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                      | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemJ1939ClearDtcSupport [ECUC_Dem_00872]
Description
This conﬁguration switch deﬁnes whether clearing J1939 DTCs (DM03
und DM11) is supported or not.
This switches on and off the API Dem_J1939DcmClearDTC.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemJ1939Dm31Support [ECUC_Dem_00868]
Description
This conﬁguration switch deﬁnes whether J1939 DM31 is supported or
not.
This switches on and off the APIs
Dem_J1939DcmFirstDTCwithLampStatus and
Dem_J1939DcmGetNextDTCwithLampStatus. .
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemJ1939ExpandedFreezeFrameSupport [ECUC_Dem_00873]
Description
This conﬁguration switch deﬁnes whether J1939 expanded freeze
frames are supported or not.
This switches on and off the APIs
Dem_J1939DcmSetFreezeFrameFilter,
Dem_J1939DcmGetNextFreezeFrame and
Dem_J1939DcmGetNextSPNInFreezeFrame.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
383 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 384 -->

| Name                      | DemJ1939FreezeFrameSupport [ECUC Dem 00866] _ _                                                                                                                                                |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines whether J1939 freeze frames are supported or not. This switches on and off the APIs Dem J1939DcmSetFreezeFrameFilter and _ Dem J1939DcmGetNextFreezeFrame. _ |     |              |
| Multiplicity              | 1                                                                                                                                                                                              |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                            |     |              |
| Default Value             |                                                                                                                                                                                                |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                          |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                               | X   | All Variants |
|                           | Link time                                                                                                                                                                                      | –   |              |
|                           | Post-build time                                                                                                                                                                                | –   |              |
| Scope / Dependency        | scope: local                                                                                                                                                                                   |     |              |

| Name                      | DemJ1939RatioSupport [ECUC Dem 00867] _ _                                                                                                                                                       |     |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines whether J1939 performance ratios are supported or not. This switches on and off the APIs Dem J1939DcmSetRatioFilter and _ Dem J1939DcmGetNextFilteredRatio. _ |     |              |
| Multiplicity              | 1                                                                                                                                                                                               |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                             |     |              |
| Default Value             |                                                                                                                                                                                                 |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                           |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                | X   | All Variants |
|                           | Link time                                                                                                                                                                                       | –   |              |
|                           | Post-build time                                                                                                                                                                                 | –   |              |
| Scope / Dependency        | scope: local                                                                                                                                                                                    |     |              |

| Name                     | DemJ1939Readiness1Support [ECUC Dem 00869] _ _                                                                                                                       |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Description              | This configuration switch defines whether J1939 diagnostic readiness 1 is supported or not. This switches on and off the API Dem J1939DcmReadDiagnosticReadiness1. _ |
| Multiplicity             | 1                                                                                                                                                                    |
| Type                     | EcucBooleanParamDef                                                                                                                                                  |
| Default Value            |                                                                                                                                                                      |
| Post-Build Variant Value | false                                                                                                                                                                |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Scope / Dependency
scope: local
Name
DemJ1939FreezeFrameSupport [ECUC_Dem_00866]
Description
This conﬁguration switch deﬁnes whether J1939 freeze frames are
supported or not.
This switches on and off the APIs
Dem_J1939DcmSetFreezeFrameFilter and
Dem_J1939DcmGetNextFreezeFrame.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemJ1939RatioSupport [ECUC_Dem_00867]
Description
This conﬁguration switch deﬁnes whether J1939 performance ratios
are supported or not.
This switches on and off the APIs Dem_J1939DcmSetRatioFilter and
Dem_J1939DcmGetNextFilteredRatio.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemJ1939Readiness1Support [ECUC_Dem_00869]
Description
This conﬁguration switch deﬁnes whether J1939 diagnostic readiness 1
is supported or not.
This switches on and off the API
Dem_J1939DcmReadDiagnosticReadiness1.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
384 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 385 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: local     |     |              |

| Name                      | DemJ1939Readiness2Support [ECUC Dem 00870] _ _                                                                                                                       |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines whether J1939 diagnostic readiness 2 is supported or not. This switches on and off the API Dem J1939DcmReadDiagnosticReadiness2. _ |     |              |
| Multiplicity              | 1                                                                                                                                                                    |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                  |     |              |
| Default Value             |                                                                                                                                                                      |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                     | X   | All Variants |
|                           | Link time                                                                                                                                                            | –   |              |
|                           | Post-build time                                                                                                                                                      | –   |              |
| Scope / Dependency        | scope: local                                                                                                                                                         |     |              |

| Name                      | DemJ1939Readiness3Support [ECUC Dem 00871] _ _                                                                                                                       |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines whether J1939 diagnostic readiness 3 is supported or not. This switches on and off the API Dem J1939DcmReadDiagnosticReadiness3. _ |     |              |
| Multiplicity              | 1                                                                                                                                                                    |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                  |     |              |
| Default Value             |                                                                                                                                                                      |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                     | X   | All Variants |
|                           | Link time                                                                                                                                                            | –   |              |
|                           | Post-build time                                                                                                                                                      | –   |              |
| Scope / Dependency        | scope: local                                                                                                                                                         |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemJ1939Readiness2Support [ECUC_Dem_00870]
Description
This conﬁguration switch deﬁnes whether J1939 diagnostic readiness 2
is supported or not.
This switches on and off the API
Dem_J1939DcmReadDiagnosticReadiness2.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemJ1939Readiness3Support [ECUC_Dem_00871]
Description
This conﬁguration switch deﬁnes whether J1939 diagnostic readiness 3
is supported or not.
This switches on and off the API
Dem_J1939DcmReadDiagnosticReadiness3.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
385 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 386 -->

| Name                      | DemJ1939ReadingDtcSupport [ECUC Dem 00865] _ _                                                                                                                                                                            |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration switch defines whether J1939 DTC readout is supported or not. This switches on and off the APIs Dem J1939DcmSetDTCFilter, _ Dem J1939DcmGetNumberOfFilteredDTC and _ Dem J1939DcmGetNextFilteredDTC. _ |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                         |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                                                       |     |              |
| Default Value             |                                                                                                                                                                                                                           |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                     |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                          | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                 | –   |              |
|                           | Post-build time                                                                                                                                                                                                           | –   |              |
| Scope / Dependency        | scope: local                                                                                                                                                                                                              |     |              |

| Name                             | DemProtectLampIndicatorRef [ECUC Dem 00822] _ _                                                                          |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description                      | This parameter defines the indicator representing the ProtectLamp. This parameter may be used for ECUs supporting J1939. |     |              |
| Multiplicity                     | 0..1                                                                                                                     |     |              |
| Type                             | Reference to DemIndicator                                                                                                |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                    |     |              |
| Post-Build Variant Value         | false                                                                                                                    |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                         | X   | All Variants |
|                                  | Link time                                                                                                                | –   |              |
|                                  | Post-build time                                                                                                          | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                         | X   | All Variants |
|                                  | Link time                                                                                                                | –   |              |
|                                  | Post-build time                                                                                                          | –   |              |
| Scope / Dependency               | scope: local                                                                                                             |     |              |

| Name                             | DemRedStopLampIndicatorRef [ECUC Dem 00820] _ _                                                                          |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description                      | This parameter defines the indicator representing the RedStopLamp. This parameter may be used for ECUs supporting J1939. |     |              |
| Multiplicity                     | 0..1                                                                                                                     |     |              |
| Type                             | Reference to DemIndicator                                                                                                |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                    |     |              |
| Post-Build Variant Value         | false                                                                                                                    |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                         | X   | All Variants |
|                                  | Link time                                                                                                                | –   |              |
|                                  | Post-build time                                                                                                          | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemJ1939ReadingDtcSupport [ECUC_Dem_00865]
Description
This conﬁguration switch deﬁnes whether J1939 DTC readout is
supported or not.
This switches on and off the APIs Dem_J1939DcmSetDTCFilter,
Dem_J1939DcmGetNumberOfFilteredDTC and
Dem_J1939DcmGetNextFilteredDTC.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemProtectLampIndicatorRef [ECUC_Dem_00822]
Description
This parameter deﬁnes the indicator representing the ProtectLamp.
This parameter may be used for ECUs supporting J1939.
Multiplicity
0..1
Type
Reference to DemIndicator
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemRedStopLampIndicatorRef [ECUC_Dem_00820]
Description
This parameter deﬁnes the indicator representing the RedStopLamp.
This parameter may be used for ECUs supporting J1939.
Multiplicity
0..1
Type
Reference to DemIndicator
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
386 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 387 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: local     |     |              |

| Included Containers               |              |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| --------------------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name                    | Multiplicity | Scope / Dependency                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| DemCallbackJ1939DTC StatusChanged | 0..*         | The presence of this container indicates, that the Dem has access to a "DTCStatusChanged" callback, which the Dem will call to notify other components about the change in the status of a DTC. In case there is a DemCallbackDTCStatusChangedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackDTCStatusChangedFnc, the Dem will have an R-Port requiring the interface CallbackDTCStatusChanged whose name is generated by using the unique callback-prefix followed by the event name. Status change notifications are supported for DTCs in primary memory only. |
| DemJ1939FreezeFrame Class         | 0..255       | This container contains the combinations of SPNs s for a J1939 relevant freeze frame.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| DemSPNClass                       | 0..*         | This container contains the configuration (parameters) for a SPN.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

| SWS Item                 | [ECUC Dem 00701] _ _                                                                   |
| ------------------------ | -------------------------------------------------------------------------------------- |
| Container Name           | DemOperationCycle                                                                      |
| Description              | This container holds all parameters that are relevant to configure an operation cycle. |
| Configuration Parameters |                                                                                        |

| Name                     | DemOperationCycleAutomaticEnd [ECUC Dem 00837] _ _                                                                                                |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Description              | If DemOperationCycleAutomaticEnd is configured to TRUE, Dem shall automatically end the driving cycle at either Dem Shutdown() or _ Dem Init(). _ |
| Multiplicity             | 1                                                                                                                                                 |
| Type                     | EcucBooleanParamDef                                                                                                                               |
| Default Value            | false                                                                                                                                             |
| Post-Build Variant Value | false                                                                                                                                             |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemCallbackJ1939DTC
StatusChanged
0..*
The presence of this container indicates, that the Dem
has access to a "DTCStatusChanged" callback, which
the Dem will call to notify other components about the
change in the status of a DTC.
In case there is a DemCallbackDTCStatusChangedFnc,
this parameter deﬁnes the name of the function that the
Dem will call.
In case there is no
DemCallbackDTCStatusChangedFnc, the Dem will have
an R-Port requiring the interface
CallbackDTCStatusChanged whose name is generated
by using the unique callback-preﬁx followed by the event
name.
Status change notiﬁcations are supported for DTCs in
primary memory only.
DemJ1939FreezeFrame
Class
0..255
This container contains the combinations of SPNs s for
a J1939 relevant freeze frame.
DemSPNClass
0..*
This container contains the conﬁguration (parameters)
for a SPN.
10.2.6
DemOperationCycle
DemOperationCycle
SWS Item
[ECUC_Dem_00701]
Container Name
DemOperationCycle
Description
This container holds all parameters that are relevant to conﬁgure an
operation cycle.
Conﬁguration Parameters
Name
DemOperationCycleAutomaticEnd [ECUC_Dem_00837]
Description
If DemOperationCycleAutomaticEnd is conﬁgured to TRUE, Dem shall
automatically end the driving cycle at either Dem_Shutdown() or
Dem_Init().
Multiplicity
Type
EcucBooleanParamDef
Default Value
false
Post-Build Variant
Value
false
387 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 388 -->

| Value Configuration Class | Pre-compile time                                                                                 | X   | All Variants |
| ------------------------- | ------------------------------------------------------------------------------------------------ | --- | ------------ |
|                           | Link time                                                                                        | –   |              |
|                           | Post-build time                                                                                  | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECUECU || _ _ _ DEM OBD PRIMARY ECU _ _ _ |     |              |

| Name                      | DemOperationCycleAutostart [ECUC Dem 00805] _ _                                                            |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | The autostart property defines if the operation cycles is automatically (re-)started during Dem PreInit. _ |     |              |
| Multiplicity              | 1                                                                                                          |     |              |
| Type                      | EcucBooleanParamDef                                                                                        |     |              |
| Default Value             | false                                                                                                      |     |              |
| Post-Build Variant Value  | false                                                                                                      |     |              |
| Value Configuration Class | Pre-compile time                                                                                           | X   | All Variants |
|                           | Link time                                                                                                  | –   |              |
|                           | Post-build time                                                                                            | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                 |     |              |

| Name                             | DemOperationCycleId [ECUC Dem 00898] _ _                                                                                   |     |              |
| -------------------------------- | -------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This parameter’s value is used, together with the aggregating container, to define a symbolic name of the operation cycle. |     |              |
| Multiplicity                     | 0..1                                                                                                                       |     |              |
| Type                             | EcucIntegerParamDef (Symbolic Name generated for this parameter)                                                           |     |              |
| Range                            | 0 .. 18446744073709551615                                                                                                  |     |              |
| Default Value                    |                                                                                                                            |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                      |     |              |
| Post-Build Variant Value         | false                                                                                                                      |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                           | X   | All Variants |
|                                  | Link time                                                                                                                  | –   |              |
|                                  | Post-build time                                                                                                            | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                           | X   | All Variants |
|                                  | Link time                                                                                                                  | –   |              |
|                                  | Post-build time                                                                                                            | –   |              |
| Scope / Dependency               | scope: local                                                                                                               |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECUECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOperationCycleAutostart [ECUC_Dem_00805]
Description
The autostart property deﬁnes if the operation cycles is automatically
(re-)started during Dem_PreInit.
Multiplicity
Type
EcucBooleanParamDef
Default Value
false
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemOperationCycleId [ECUC_Dem_00898]
Description
This parameter’s value is used, together with the aggregating
container, to deﬁne a symbolic name of the operation cycle.
Multiplicity
0..1
Type
EcucIntegerParamDef (Symbolic Name generated for this parameter)
Range
0 ..
18446744073709551615
Default Value
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
388 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 389 -->

| Name                      | DemOperationCycleType [ECUC Dem 00703] _ _                                                                                                |                            |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- | ------------ |
| Description               | Operation cycles types for the Dem to be supported by cycle-state APIs. Further cycle types can be specified as part of the Dem delivery. |                            |              |
| Multiplicity              | 1                                                                                                                                         |                            |              |
| Type                      | EcucEnumerationParamDef                                                                                                                   |                            |              |
| Range                     | DEM OPCYC IGNITION _ _                                                                                                                    | Ignition ON / OFF cycle    |              |
|                           | DEM OPCYC OBD DCY _ _ _                                                                                                                   | OBD Driving cycle          |              |
|                           | DEM OPCYC OTHER _ _                                                                                                                       | further operation cycle    |              |
|                           | DEM OPCYC POWER _ _                                                                                                                       | Power ON / OFF cycle       |              |
|                           | DEM OPCYC TIME _ _                                                                                                                        | Time based operation cycle |              |
|                           | DEM OPCYC WARMUP OBD OBD Warm up cycle _ _ false                                                                                          |                            |              |
| Post-Build Variant Value  |                                                                                                                                           |                            |              |
| Value Configuration Class | Pre-compile time                                                                                                                          | X                          | All Variants |
|                           | Link time                                                                                                                                 | –                          |              |
|                           | Post-build time                                                                                                                           | –                          |              |
| Scope / Dependency        | scope: ECU                                                                                                                                |                            |              |

| SWS Item                 | [ECUC Dem 00653] _ _                                                          |
| ------------------------ | ----------------------------------------------------------------------------- |
| Container Name           | DemEnableCondition                                                            |
| Description              | This container contains the configuration (parameters) for enable conditions. |
| Configuration Parameters |                                                                               |

| Name                     | DemEnableConditionId [ECUC Dem 00654] _ _                                                                                                                                                                                                                                        |     |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- |
| Description              | Defines a unique enable condition Id. This parameter should not be changeable by user, because the Id should be generated by Dem itself to prevent gaps and multiple use of an Id. The enable conditions should be sequentially ordered beginning with 0 and no gaps in between. |     |
| Multiplicity             | 1                                                                                                                                                                                                                                                                                |     |
| Type                     | EcucIntegerParamDef (Symbolic Name generated for this parameter)                                                                                                                                                                                                                 |     |
| Range                    | 0 .. 255                                                                                                                                                                                                                                                                         |     |
| Default Value            |                                                                                                                                                                                                                                                                                  |     |
| Post-Build Variant Value | false                                                                                                                                                                                                                                                                            |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemOperationCycleType [ECUC_Dem_00703]
Description
Operation cycles types for the Dem to be supported by cycle-state
APIs.
Further cycle types can be speciﬁed as part of the Dem delivery.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_OPCYC_IGNITION
Ignition ON / OFF cycle
DEM_OPCYC_OBD_DCY
OBD Driving cycle
DEM_OPCYC_OTHER
further operation cycle
DEM_OPCYC_POWER
Power ON / OFF cycle
DEM_OPCYC_TIME
Time based operation cycle
DEM_OPCYC_WARMUP
OBD OBD Warm up cycle
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.7
DemEnableCondition
DemEnableCondition
SWS Item
[ECUC_Dem_00653]
Container Name
DemEnableCondition
Description
This container contains the conﬁguration (parameters) for enable
conditions.
Conﬁguration Parameters
Name
DemEnableConditionId [ECUC_Dem_00654]
Description
Deﬁnes a unique enable condition Id.
This parameter should not be changeable by user, because the Id
should be generated by Dem itself to prevent gaps and multiple use of
an Id. The enable conditions should be sequentially ordered beginning
with 0 and no gaps in between.
Multiplicity
Type
EcucIntegerParamDef (Symbolic Name generated for this parameter)
Range
0 .. 255
Default Value
Post-Build Variant
Value
false
389 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 390 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: ECU       |     |              |

| Name                      | DemEnableConditionStatus [ECUC Dem 00656] _ _                                                                                                                                                                                                                                                             |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines the initial status for enable or disable of acceptance of event reports of a diagnostic event. The value is the initialization after power up (before this condition is reported the first time). true: acceptance of a diagnostic event enabled false: acceptance of a diagnostic event disabled |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                                         |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                                                                                                                                       |     |              |
| Default Value             |                                                                                                                                                                                                                                                                                                           |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                                                     |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                          | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                                                 | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                                           | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                                                                                                                                |     |              |

| SWS Item                 | [ECUC Dem 00745] _ _                                                                |
| ------------------------ | ----------------------------------------------------------------------------------- |
| Container Name           | DemEnableConditionGroup                                                             |
| Description              | This container contains the configuration (parameters) for enable condition groups. |
| Configuration Parameters |                                                                                     |

| Name                            | DemEnableConditionRef [ECUC Dem 00655] _ _ |
| ------------------------------- | ------------------------------------------ |
| Description                     | References an enable condition.            |
| Multiplicity                    | 1..255                                     |
| Type                            | Reference to DemEnableCondition            |
| Post-Build Variant Multiplicity | false                                      |
| Post-Build Variant Value        | false                                      |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemEnableConditionStatus [ECUC_Dem_00656]
Description
Deﬁnes the initial status for enable or disable of acceptance of event
reports of a diagnostic event.
The value is the initialization after power up (before this condition is
reported the ﬁrst time). true: acceptance of a diagnostic event enabled
false: acceptance of a diagnostic event disabled
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.8
DemEnableConditionGroup
DemEnableConditionGroup
SWS Item
[ECUC_Dem_00745]
Container Name
DemEnableConditionGroup
Description
This container contains the conﬁguration (parameters) for enable
condition groups.
Conﬁguration Parameters
Name
DemEnableConditionRef [ECUC_Dem_00655]
Description
References an enable condition.
Multiplicity
1..255
Type
Reference to DemEnableCondition
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
390 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 391 -->

| Multiplicity Configuration Class | Pre-compile time | X   | All Variants |
| -------------------------------- | ---------------- | --- | ------------ |
|                                  | Link time        | –   |              |
|                                  | Post-build time  | –   |              |
| Value Configuration Class        | Pre-compile time | X   | All Variants |
|                                  | Link time        | –   |              |
|                                  | Post-build time  | –   |              |
| Scope / Dependency               | scope: ECU       |     |              |

| SWS Item                 | [ECUC Dem 00728] _ _                                                           |
| ------------------------ | ------------------------------------------------------------------------------ |
| Container Name           | DemStorageCondition                                                            |
| Description              | This container contains the configuration (parameters) for storage conditions. |
| Configuration Parameters |                                                                                |

| Name                      | DemStorageConditionId [ECUC Dem 00730] _ _                                                                                                                                                                                                                                         |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines a unique storage condition Id. This parameter should not be changeable by user, because the Id should be generated by Dem itself to prevent gaps and multiple use of an Id. The storage conditions should be sequentially ordered beginning with 0 and no gaps in between. |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                  |     |              |
| Type                      | EcucIntegerParamDef (Symbolic Name generated for this parameter)                                                                                                                                                                                                                   |     |              |
| Range                     | 0 .. 255                                                                                                                                                                                                                                                                           |     |              |
| Default Value             |                                                                                                                                                                                                                                                                                    |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                              |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                   | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                          | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                    | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                                                                                                         |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.9
DemStorageCondition
DemStorageCondition
SWS Item
[ECUC_Dem_00728]
Container Name
DemStorageCondition
Description
This container contains the conﬁguration (parameters) for storage
conditions.
Conﬁguration Parameters
Name
DemStorageConditionId [ECUC_Dem_00730]
Description
Deﬁnes a unique storage condition Id. This parameter should not be
changeable by user, because the Id should be generated by Dem itself
to prevent gaps and multiple use of an Id. The storage conditions
should be sequentially ordered beginning with 0 and no gaps in
between.
Multiplicity
Type
EcucIntegerParamDef (Symbolic Name generated for this parameter)
Range
0 .. 255
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
391 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 392 -->

| Name                             | DemStorageConditionReplacementEventRef [ECUC Dem 00893] _ _                                        |     |              |
| -------------------------------- | -------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Specifies the reference to an event which is stored to event memory and supports failure analysis. |     |              |
| Multiplicity                     | 0..1                                                                                               |     |              |
| Type                             | Reference to DemEventParameter                                                                     |     |              |
| Post-Build Variant Multiplicity  | false                                                                                              |     |              |
| Post-Build Variant Value         | false                                                                                              |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                   | X   | All Variants |
|                                  | Link time                                                                                          | –   |              |
|                                  | Post-build time                                                                                    | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                   | X   | All Variants |
|                                  | Link time                                                                                          | –   |              |
|                                  | Post-build time                                                                                    | –   |              |
| Scope / Dependency               | scope: ECU                                                                                         |     |              |

| Name                      | DemStorageConditionStatus [ECUC Dem 00731] _ _                                                                                                                                                                                                                                  |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines the initial status for enable or disable of storage of a diagnostic event. The value is the initialization after power up (before this condition is reported the first time). true: storage of a diagnostic event enabled false: storage of a diagnostic event disabled |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                               |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                                                                                                             |     |              |
| Default Value             |                                                                                                                                                                                                                                                                                 |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                           |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                       | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                 | –   |              |
| Scope / Dependency        | scope: local                                                                                                                                                                                                                                                                    |     |              |

| SWS Item                 | [ECUC Dem 00773] _ _                                                                 |
| ------------------------ | ------------------------------------------------------------------------------------ |
| Container Name           | DemStorageConditionGroup                                                             |
| Description              | This container contains the configuration (parameters) for storage condition groups. |
| Configuration Parameters |                                                                                      |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemStorageConditionReplacementEventRef [ECUC_Dem_00893]
Description
Speciﬁes the reference to an event which is stored to event memory
and supports failure analysis.
Multiplicity
0..1
Type
Reference to DemEventParameter
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemStorageConditionStatus [ECUC_Dem_00731]
Description
Deﬁnes the initial status for enable or disable of storage of a diagnostic
event.
The value is the initialization after power up (before this condition is
reported the ﬁrst time). true: storage of a diagnostic event enabled
false: storage of a diagnostic event disabled
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
No Included Containers
10.2.10
DemStorageConditionGroup
DemStorageConditionGroup
SWS Item
[ECUC_Dem_00773]
Container Name
DemStorageConditionGroup
Description
This container contains the conﬁguration (parameters) for storage
condition groups.
Conﬁguration Parameters
392 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 393 -->

| Name                             | DemStorageConditionRef [ECUC Dem 00768] _ _ |     |              |
| -------------------------------- | ------------------------------------------- | --- | ------------ |
| Description                      | References an enable condition.             |     |              |
| Multiplicity                     | 1..255                                      |     |              |
| Type                             | Reference to DemStorageCondition            |     |              |
| Post-Build Variant Multiplicity  | false                                       |     |              |
| Post-Build Variant Value         | false                                       |     |              |
| Multiplicity Configuration Class | Pre-compile time                            | X   | All Variants |
|                                  | Link time                                   | –   |              |
|                                  | Post-build time                             | –   |              |
| Value Configuration Class        | Pre-compile time                            | X   | All Variants |
|                                  | Link time                                   | –   |              |
|                                  | Post-build time                             | –   |              |
| Scope / Dependency               | scope: ECU                                  |     |              |

| SWS Item                 | [ECUC Dem 00680] _ _                                                   |
| ------------------------ | ---------------------------------------------------------------------- |
| Container Name           | DemIndicator                                                           |
| Description              | This container contains the configuration (parameters) for Indicators. |
| Configuration Parameters |                                                                        |

| Name                      | DemIndicatorID [ECUC Dem 00683] _ _                              |     |              |
| ------------------------- | ---------------------------------------------------------------- | --- | ------------ |
| Description               | Unique identifier of an indicator.                               |     |              |
| Multiplicity              | 1                                                                |     |              |
| Type                      | EcucIntegerParamDef (Symbolic Name generated for this parameter) |     |              |
| Range                     | 0 .. 255                                                         |     |              |
| Default Value             |                                                                  |     |              |
| Post-Build Variant Value  | false                                                            |     |              |
| Value Configuration Class | Pre-compile time                                                 | X   | All Variants |
|                           | Link time                                                        | –   |              |
|                           | Post-build time                                                  | –   |              |
| Scope / Dependency        | scope: ECU                                                       |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemStorageConditionRef [ECUC_Dem_00768]
Description
References an enable condition.
Multiplicity
1..255
Type
Reference to DemStorageCondition
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.11
DemIndicator
DemIndicator
SWS Item
[ECUC_Dem_00680]
Container Name
DemIndicator
Description
This container contains the conﬁguration (parameters) for Indicators.
Conﬁguration Parameters
Name
DemIndicatorID [ECUC_Dem_00683]
Description
Unique identiﬁer of an indicator.
Multiplicity
Type
EcucIntegerParamDef (Symbolic Name generated for this parameter)
Range
0 .. 255
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
393 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 394 -->

| SWS Item                 | [ECUC Dem 00696] _ _                                                                                                                                                                                                                                                                                                                                               |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name           | DemNvRamBlockId                                                                                                                                                                                                                                                                                                                                                    |
| Description              | This container contains the configuration (parameters) for a non-volatile memory block, which is used from the Dem. If no permanent storage of event memory entries is required, no block needs to be configured. The number of blocks which are necessary depends on the implementation and configuration (e.g. number of used event memories) of the Dem module. |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                                                                    |

| Name                      | DemNvRamBlockIdRef [ECUC Dem 00697] _ _                                                                                                |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This reference contains the link to a non-volatile memory block. For post build time configurations worst case scenario shall be used. |     |              |
| Multiplicity              | 1                                                                                                                                      |     |              |
| Type                      | Symbolic name reference to NvMBlockDescriptor                                                                                          |     |              |
| Post-Build Variant Value  | false                                                                                                                                  |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                       | X   | All Variants |
|                           | Link time                                                                                                                              | –   |              |
|                           | Post-build time                                                                                                                        | –   |              |
| Scope / Dependency        |                                                                                                                                        |     |              |

| SWS Item                 | [ECUC Dem 00679] _ _                                                   |
| ------------------------ | ---------------------------------------------------------------------- |
| Container Name           | DemGroupOfDTC                                                          |
| Description              | This container contains the configuration (parameters) for DTC groups. |
| Configuration Parameters |                                                                        |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
10.2.12
DemNvRamBlockId
DemNvRamBlockId
SWS Item
[ECUC_Dem_00696]
Container Name
DemNvRamBlockId
Description
This container contains the conﬁguration (parameters) for a non-volatile
memory block, which is used from the Dem. If no permanent storage of
event memory entries is required, no block needs to be conﬁgured.
The number of blocks which are necessary depends on the
implementation and conﬁguration (e.g. number of used event
memories) of the Dem module.
Conﬁguration Parameters
Name
DemNvRamBlockIdRef [ECUC_Dem_00697]
Description
This reference contains the link to a non-volatile memory block. For
post build time conﬁgurations worst case scenario shall be used.
Multiplicity
Type
Symbolic name reference to NvMBlockDescriptor
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
No Included Containers
10.2.13
DemGroupOfDTC
DemGroupOfDTC
SWS Item
[ECUC_Dem_00679]
Container Name
DemGroupOfDTC
Description
This container contains the conﬁguration (parameters) for DTC groups.
Conﬁguration Parameters
394 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 395 -->

| Name                      | DemGroupDTCs [ECUC Dem 00678] _ _                                                                                                                                                                                                                                                                          |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | DTC values of the selected group of DTC (Range: 3 byte, 0xFFFFFF is reserved for ’all DTCs’, according to ISO14229-1 Annex D.1) The DTC group ’all DTCs’ is always available and will not be configured. The following ranges are reserved by ISO 14229-1 : 0x000000 to 0x0000ff and 0xffff00 to 0xffffff. |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                                          |     |              |
| Type                      | EcucIntegerParamDef (Symbolic Name generated for this parameter)                                                                                                                                                                                                                                           |     |              |
| Range                     | 256 .. 16776959                                                                                                                                                                                                                                                                                            |     |              |
| Default Value             |                                                                                                                                                                                                                                                                                                            |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                                                      |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                           | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                                                  | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                                            | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                                                                                                                                 |     |              |

| SWS Item                 | [ECUC Dem 00734] _ _                                                                                                                                   |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name           | DemRatio                                                                                                                                               |
| Description              | This container contains the OBD-specific in-use-monitor performance ratio configuration. It is related to a specific event, a FID, and an IUMPR group. |
| Configuration Parameters |                                                                                                                                                        |

| Name                      | DemDiagnosticEventRef [ECUC Dem 00735] _ _                       |     |              |
| ------------------------- | ---------------------------------------------------------------- | --- | ------------ |
| Description               | This reference contains the link to a diagnostic event.          |     |              |
| Multiplicity              | 1                                                                |     |              |
| Type                      | Reference to DemEventParameter                                   |     |              |
| Post-Build Variant Value  | false                                                            |     |              |
| Value Configuration Class | Pre-compile time                                                 | X   | All Variants |
|                           | Link time                                                        | –   |              |
|                           | Post-build time                                                  | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU _ _ _ |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemGroupDTCs [ECUC_Dem_00678]
Description
DTC values of the selected group of DTC
(Range: 3 byte, 0xFFFFFF is reserved for ’all DTCs’, according to
ISO14229-1 Annex D.1) The DTC group ’all DTCs’ is always available
and will not be conﬁgured. The following ranges are reserved by ISO
14229-1 : 0x000000 to 0x0000ff and 0xffff00 to 0xffffff.
Multiplicity
Type
EcucIntegerParamDef (Symbolic Name generated for this parameter)
Range
256 .. 16776959
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.14
DemRatio
DemRatio
SWS Item
[ECUC_Dem_00734]
Container Name
DemRatio
Description
This container contains the OBD-speciﬁc in-use-monitor performance
ratio conﬁguration. It is related to a speciﬁc event, a FID, and an
IUMPR group.
Conﬁguration Parameters
Name
DemDiagnosticEventRef [ECUC_Dem_00735]
Description
This reference contains the link to a diagnostic event.
Multiplicity
Type
Reference to DemEventParameter
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU
395 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 396 -->

| Name                      | DemFunctionIdRef [ECUC Dem 00736] _ _                                                                    |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This reference contains the link to a function identifier within the FiM which is used as a primary FID. |     |              |
| Multiplicity              | 1                                                                                                        |     |              |
| Type                      | Symbolic name reference to FiMFID                                                                        |     |              |
| Post-Build Variant Value  | false                                                                                                    |     |              |
| Value Configuration Class | Pre-compile time                                                                                         | X   | All Variants |
|                           | Link time                                                                                                | –   |              |
|                           | Post-build time                                                                                          | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU _ _ _                                         |     |              |

| Name                      | DemIUMPRDenGroup [ECUC Dem 00838] _ _                                                                                                                                               |                                                                                      |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ------------ |
| Description               | This parameter specifies the assigned denominator type which is applied in addition to the General Denominator conditions.                                                          |                                                                                      |              |
| Multiplicity              | 1                                                                                                                                                                                   |                                                                                      |              |
| Type                      | EcucEnumerationParamDef                                                                                                                                                             |                                                                                      |              |
| Range                     | DEM IUMPR DEN 500M _ _ _ ILL                                                                                                                                                        | Additional condition based on definition of 500miles conditions as defined for OBD2. |              |
|                           | DEM IUMPR DEN COL _ _ _ DSTART                                                                                                                                                      | Additional condition based on definition of "cold start" as defined for EU5+         |              |
|                           | DEM IUMPR DEN EVAP _ _ _                                                                                                                                                            | Additional condition based on definition of "EVAP" conditions as defined for OBD2.   |              |
|                           | DEM IUMPR DEN NON _ _ _ E                                                                                                                                                           | No further condition. Denominator increments based on General Denominator only.      |              |
|                           | DEM IUMPR DEN PHYS Additional physical condition _ _ _ API (component activity) computed wihtin _ the SW-C and reported via Dem RepIUMPRDenLock / _ Dem RepIUMPRDenRelease. _ false |                                                                                      |              |
| Post-Build Variant Value  |                                                                                                                                                                                     |                                                                                      |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                    | X                                                                                    | All Variants |
|                           | Link time                                                                                                                                                                           | –                                                                                    |              |
|                           | Post-build time                                                                                                                                                                     | –                                                                                    |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                                                       |                                                                                      |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemFunctionIdRef [ECUC_Dem_00736]
Description
This reference contains the link to a function identiﬁer within the FiM
which is used as a primary FID.
Multiplicity
Type
Symbolic name reference to FiMFID
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU
Name
DemIUMPRDenGroup [ECUC_Dem_00838]
Description
This parameter speciﬁes the assigned denominator type which is
applied in addition to the General Denominator conditions.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_IUMPR_DEN_500M
ILL
Additional condition based on deﬁnition
of 500miles conditions as deﬁned for
OBD2.
DEM_IUMPR_DEN_COL
DSTART
Additional condition based on deﬁnition
of "cold start" as deﬁned for EU5+
DEM_IUMPR_DEN_EVAP
Additional condition based on deﬁnition
of "EVAP" conditions as deﬁned for
OBD2.
DEM_IUMPR_DEN_NON
E
No further condition. Denominator
increments based on General
Denominator only.
DEM_IUMPR_DEN_PHYS
_API
Additional physical condition
(component activity) computed wihtin
the SW-C and reported via
Dem_RepIUMPRDenLock /
Dem_RepIUMPRDenRelease.
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
396 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 397 -->

| Name                      | DemIUMPRGroup [ECUC Dem 00737] _ _                                 |     |              |
| ------------------------- | ------------------------------------------------------------------ | --- | ------------ |
| Description               | This parameter specifies the assigned IUMPR group of the ratio Id. |     |              |
| Multiplicity              | 1                                                                  |     |              |
| Type                      | EcucEnumerationParamDef                                            |     |              |
| Range                     | DEM IUMPR BOOSTPR _ _ S                                            |     |              |
|                           | DEM IUMPR CAT1 _ _                                                 |     |              |
|                           | DEM IUMPR CAT2 _ _                                                 |     |              |
|                           | DEM IUMPR EGR _ _                                                  |     |              |
|                           | DEM IUMPR EGSENSO _ _ R                                            |     |              |
|                           | DEM IUMPR EVAP _ _                                                 |     |              |
|                           | DEM IUMPR FLSYS _ _                                                |     |              |
|                           | DEM IUMPR NMHCCAT _ _                                              |     |              |
|                           | DEM IUMPR NOXADSO _ _ RB                                           |     |              |
|                           | DEM IUMPR NOXCAT _ _                                               |     |              |
|                           | DEM IUMPR OXS1 _ _                                                 |     |              |
|                           | DEM IUMPR OXS2 _ _                                                 |     |              |
|                           | DEM IUMPR PMFILTER _ _                                             |     |              |
|                           | DEM IUMPR PRIVATE _ _                                              |     |              |
|                           | DEM IUMPR SAIR _ _                                                 |     |              |
|                           | DEM IUMPR SECOXS1 _ _                                              |     |              |
|                           | DEM IUMPR SECOXS2 _ _ false                                        |     |              |
| Post-Build Variant Value  |                                                                    |     |              |
| Value Configuration Class | Pre-compile time                                                   | X   | All Variants |
|                           | Link time                                                          | –   |              |
|                           | Post-build time                                                    | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU _ _ _   |     |              |

| Name                      | DemRatioId [ECUC Dem 00787] _ _                                                                                                                                                                                                                               |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines a unique ratio Id. This parameter should not be changeable by user, because the Id should be generated by Dem itself to prevent gaps and multiple use of an Id. The ratio Ids should be sequentially ordered beginning with 0 and no gaps in between. |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                             |     |              |
| Type                      | EcucIntegerParamDef (Symbolic Name generated for this parameter)                                                                                                                                                                                              |     |              |
| Range                     | 0 .. 65535                                                                                                                                                                                                                                                    |     |              |
| Default Value             |                                                                                                                                                                                                                                                               |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                         |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                              | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                     | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                               | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemIUMPRGroup [ECUC_Dem_00737]
Description
This parameter speciﬁes the assigned IUMPR group of the ratio Id.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_IUMPR_BOOSTPR
S
DEM_IUMPR_CAT1
DEM_IUMPR_CAT2
DEM_IUMPR_EGR
DEM_IUMPR_EGSENSO
R
DEM_IUMPR_EVAP
DEM_IUMPR_FLSYS
DEM_IUMPR_NMHCCAT
DEM_IUMPR_NOXADSO
RB
DEM_IUMPR_NOXCAT
DEM_IUMPR_OXS1
DEM_IUMPR_OXS2
DEM_IUMPR_PMFILTER
DEM_IUMPR_PRIVATE
DEM_IUMPR_SAIR
DEM_IUMPR_SECOXS1
DEM_IUMPR_SECOXS2
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU
Name
DemRatioId [ECUC_Dem_00787]
Description
Deﬁnes a unique ratio Id.
This parameter should not be changeable by user, because the Id
should be generated by Dem itself to prevent gaps and multiple use of
an Id. The ratio Ids should be sequentially ordered beginning with 0
and no gaps in between.
Multiplicity
Type
EcucIntegerParamDef (Symbolic Name generated for this parameter)
Range
0 .. 65535
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
397 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 398 -->

| Name                      | DemRatioKind [ECUC Dem 00741] _ _                                                  |                    |              |
| ------------------------- | ---------------------------------------------------------------------------------- | ------------------ | ------------ |
| Description               | This parameter defines whether the ratio will be calculated API or observer based. |                    |              |
| Multiplicity              | 1                                                                                  |                    |              |
| Type                      | EcucEnumerationParamDef                                                            |                    |              |
| Range                     | DEM RATIO API _ _                                                                  | API based ratio Id |              |
|                           | DEM RATIO OBSERVER Observer based ratio Id _ _ false                               |                    |              |
| Post-Build Variant Value  |                                                                                    |                    |              |
| Value Configuration Class | Pre-compile time                                                                   | X                  | All Variants |
|                           | Link time                                                                          | –                  |              |
|                           | Post-build time                                                                    | –                  |              |
| Scope / Dependency        | scope: ECU                                                                         |                    |              |

| Name                             | DemSecondaryFunctionIdRef [ECUC Dem 00782] _ _                                                                                                                                     |     |              |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This reference contains the link to a function identifier within the FiM which is used as a secondary FID. The "primary" and all "secondary" FID inhibitions are combined by "OR". |     |              |
| Multiplicity                     | 0..*                                                                                                                                                                               |     |              |
| Type                             | Symbolic name reference to FiMFID                                                                                                                                                  |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                                              |     |              |
| Post-Build Variant Value         | false                                                                                                                                                                              |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                   | X   | All Variants |
|                                  | Link time                                                                                                                                                                          | –   |              |
|                                  | Post-build time                                                                                                                                                                    | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                                   | X   | All Variants |
|                                  | Link time                                                                                                                                                                          | –   |              |
|                                  | Post-build time                                                                                                                                                                    | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU _ _ _                                                                                                                   |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU
Name
DemRatioKind [ECUC_Dem_00741]
Description
This parameter deﬁnes whether the ratio will be calculated API or
observer based.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_RATIO_API
API based ratio Id
DEM_RATIO_OBSERVER
Observer based ratio Id
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemSecondaryFunctionIdRef [ECUC_Dem_00782]
Description
This reference contains the link to a function identiﬁer within the FiM
which is used as a secondary FID.
The "primary" and all "secondary" FID inhibitions are combined by
"OR".
Multiplicity
0..*
Type
Symbolic name reference to FiMFID
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU
No Included Containers
10.2.15
DemPrimaryMemory
DemPrimaryMemory
398 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 399 -->

| SWS Item                 | [ECUC Dem 00901] _ _                                                                    |
| ------------------------ | --------------------------------------------------------------------------------------- |
| Container Name           | DemPrimaryMemory                                                                        |
| Description              | This container contains the primary event memory specific parameters of the Dem module. |
| Configuration Parameters |                                                                                         |

| Name                      | DemMaxNumberEventEntryPrimary [ECUC Dem 00690] _ _                 |     |              |
| ------------------------- | ------------------------------------------------------------------ | --- | ------------ |
| Description               | Maximum number of events which can be stored in the primary memory |     |              |
| Multiplicity              | 1                                                                  |     |              |
| Type                      | EcucIntegerParamDef                                                |     |              |
| Range                     | 1 .. 255                                                           |     |              |
| Default Value             |                                                                    |     |              |
| Post-Build Variant Value  | false                                                              |     |              |
| Value Configuration Class | Pre-compile time                                                   | X   | All Variants |
|                           | Link time                                                          | –   |              |
|                           | Post-build time                                                    | –   |              |
| Scope / Dependency        | scope: ECU                                                         |     |              |

| SWS Item                 | [ECUC Dem 00902] _ _                                                                   |
| ------------------------ | -------------------------------------------------------------------------------------- |
| Container Name           | DemMirrorMemory                                                                        |
| Description              | This container contains the mirror event memory specific parameters of the Dem module. |
| Configuration Parameters |                                                                                        |

| Name                      | DemMaxNumberEventEntryMirror [ECUC Dem 00688] _ _                 |     |              |
| ------------------------- | ----------------------------------------------------------------- | --- | ------------ |
| Description               | Maximum number of events which can be stored in the mirror memory |     |              |
| Multiplicity              | 1                                                                 |     |              |
| Type                      | EcucIntegerParamDef                                               |     |              |
| Range                     | 0 .. 255                                                          |     |              |
| Default Value             |                                                                   |     |              |
| Post-Build Variant Value  | false                                                             |     |              |
| Value Configuration Class | Pre-compile time                                                  | X   | All Variants |
|                           | Link time                                                         | –   |              |
|                           | Post-build time                                                   | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
SWS Item
[ECUC_Dem_00901]
Container Name
DemPrimaryMemory
Description
This container contains the primary event memory speciﬁc parameters
of the Dem module.
Conﬁguration Parameters
Name
DemMaxNumberEventEntryPrimary [ECUC_Dem_00690]
Description
Maximum number of events which can be stored in the primary
memory
Multiplicity
Type
EcucIntegerParamDef
Range
1 .. 255
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.16
DemMirrorMemory
DemMirrorMemory
SWS Item
[ECUC_Dem_00902]
Container Name
DemMirrorMemory
Description
This container contains the mirror event memory speciﬁc parameters of
the Dem module.
Conﬁguration Parameters
Name
DemMaxNumberEventEntryMirror [ECUC_Dem_00688]
Description
Maximum number of events which can be stored in the mirror memory
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
399 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 400 -->

| SWS Item                 | [ECUC Dem 00910] _ _                                                                         |
| ------------------------ | -------------------------------------------------------------------------------------------- |
| Container Name           | DemUserDefinedMemory                                                                         |
| Description              | This container contains the user defined event memory specific parameters of the Dem module. |
| Configuration Parameters |                                                                                              |

| Name                      | DemMaxNumberEventEntryUserDefined [ECUC Dem 00691] _ _                   |     |              |
| ------------------------- | ------------------------------------------------------------------------ | --- | ------------ |
| Description               | Maximum number of events which can be stored in the user defined memory. |     |              |
| Multiplicity              | 1                                                                        |     |              |
| Type                      | EcucIntegerParamDef                                                      |     |              |
| Range                     | 0 .. 255                                                                 |     |              |
| Default Value             |                                                                          |     |              |
| Post-Build Variant Value  | false                                                                    |     |              |
| Value Configuration Class | Pre-compile time                                                         | X   | All Variants |
|                           | Link time                                                                | –   |              |
|                           | Post-build time                                                          | –   |              |
| Scope / Dependency        | scope: ECU                                                               |     |              |

| Name                      | DemUserDefinedMemoryIdentifier [ECUC Dem 00903] _ _                           |     |              |
| ------------------------- | ----------------------------------------------------------------------------- | --- | ------------ |
| Description               | Identifier used by external tester to identify the User defined event memory. |     |              |
| Multiplicity              | 1                                                                             |     |              |
| Type                      | EcucIntegerParamDef                                                           |     |              |
| Range                     | 16 .. 255                                                                     |     |              |
| Default Value             |                                                                               |     |              |
| Post-Build Variant Value  | false                                                                         |     |              |
| Value Configuration Class | Pre-compile time                                                              | X   | All Variants |
|                           | Link time                                                                     | –   |              |
|                           | Post-build time                                                               | –   |              |
| Scope / Dependency        | scope: ECU                                                                    |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Scope / Dependency
scope: ECU
No Included Containers
10.2.17
DemUserDeﬁnedMemory
DemUserDeﬁnedMemory
SWS Item
[ECUC_Dem_00910]
Container Name
DemUserDeﬁnedMemory
Description
This container contains the user deﬁned event memory speciﬁc
parameters of the Dem module.
Conﬁguration Parameters
Name
DemMaxNumberEventEntryUserDeﬁned [ECUC_Dem_00691]
Description
Maximum number of events which can be stored in the user deﬁned
memory.
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemUserDeﬁnedMemoryIdentiﬁer [ECUC_Dem_00903]
Description
Identiﬁer used by external tester to identify the User deﬁned event
memory.
Multiplicity
Type
EcucIntegerParamDef
Range
16 .. 255
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
400 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 401 -->

| SWS Item                 | [ECUC Dem 00626] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name           | DemCallbackDTCStatusChanged                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Description              | The presence of this container indicates, that the Dem has access to a "DTCStatusChanged" callback, which the Dem will call to notify other components about the change in the status of a DTC. In case there is a DemCallbackDTCStatusChangedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackDTCStatusChangedFnc, the Dem will have an R-Port requiring the interface CallbackDTCStatusChanged whose name is generated by using the unique callback-prefix followed by the event name. Status change notifications are supported for DTCs in primary memory only. |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

| Name                             | DemCallbackDTCStatusChangedFnc [ECUC Dem 00627] _ _                                                                                                               |     |              |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Function name of prototype "DTCStatusChanged". Note: If the parameter DemTriggerDcmReports is enabled, this parameter shall not be "Dcm DemTriggerOnDTCStatus". _ |     |              |
| Multiplicity                     | 0..1                                                                                                                                                              |     |              |
| Type                             | EcucFunctionNameDef                                                                                                                                               |     |              |
| Default Value                    |                                                                                                                                                                   |     |              |
| Regular Expression               |                                                                                                                                                                   |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                             |     |              |
| Post-Build Variant Value         | false                                                                                                                                                             |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                  | X   | All Variants |
|                                  | Link time                                                                                                                                                         | –   |              |
|                                  | Post-build time                                                                                                                                                   | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                  | X   | All Variants |
|                                  | Link time                                                                                                                                                         | –   |              |
|                                  | Post-build time                                                                                                                                                   | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemTriggerDcmReport                                                                                                                        |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
No Included Containers
10.2.18
DemCallbackDTCStatusChanged
DemCallbackDTCStatusChanged
SWS Item
[ECUC_Dem_00626]
Container Name
DemCallbackDTCStatusChanged
Description
The presence of this container indicates, that the Dem has access to a
"DTCStatusChanged" callback, which the Dem will call to notify other
components about the change in the status of a DTC.
In case there is a DemCallbackDTCStatusChangedFnc, this parameter
deﬁnes the name of the function that the Dem will call.
In case there is no DemCallbackDTCStatusChangedFnc, the Dem will
have an R-Port requiring the interface CallbackDTCStatusChanged
whose name is generated by using the unique callback-preﬁx followed
by the event name.
Status change notiﬁcations are supported for DTCs in primary memory
only.
Conﬁguration Parameters
Name
DemCallbackDTCStatusChangedFnc [ECUC_Dem_00627]
Description
Function name of prototype "DTCStatusChanged".
Note: If the parameter DemTriggerDcmReports is enabled, this
parameter shall not be "Dcm_DemTriggerOnDTCStatus".
Multiplicity
0..1
Type
EcucFunctionNameDef
Default Value
Regular Expression
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemTriggerDcmReport
401 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 402 -->

| SWS Item                 | [ECUC Dem 00825] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name           | DemCallbackOBDDTCStatusChanged                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Description              | The presence of this container indicates, that the Dem has access to a "DTCStatusChanged" callback, which the Dem will call to notify other components about the change in the status of a DTC. In case there is a DemCallbackDTCStatusChangedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackDTCStatusChangedFnc, the Dem will have an R-Port requiring the interface CallbackDTCStatusChanged whose name is generated by using the unique callback-prefix followed by the event name. Status change notifications are supported for DTCs in primary memory only. |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

| Name                             | DemCallbackDTCStatusChangedFnc [ECUC Dem 00826] _ _                                                                                                               |     |              |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Function name of prototype "DTCStatusChanged". Note: If the parameter DemTriggerDcmReports is enabled, this parameter shall not be "Dcm DemTriggerOnDTCStatus". _ |     |              |
| Multiplicity                     | 0..1                                                                                                                                                              |     |              |
| Type                             | EcucFunctionNameDef                                                                                                                                               |     |              |
| Default Value                    |                                                                                                                                                                   |     |              |
| Regular Expression               |                                                                                                                                                                   |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                             |     |              |
| Post-Build Variant Value         | false                                                                                                                                                             |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                  | X   | All Variants |
|                                  | Link time                                                                                                                                                         | –   |              |
|                                  | Post-build time                                                                                                                                                   | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                  | X   | All Variants |
|                                  | Link time                                                                                                                                                         | –   |              |
|                                  | Post-build time                                                                                                                                                   | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemTriggerDcmReport                                                                                                                        |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
No Included Containers
10.2.19
DemCallbackOBDDTCStatusChanged
DemCallbackOBDDTCStatusChanged
SWS Item
[ECUC_Dem_00825]
Container Name
DemCallbackOBDDTCStatusChanged
Description
The presence of this container indicates, that the Dem has access to a
"DTCStatusChanged" callback, which the Dem will call to notify other
components about the change in the status of a DTC.
In case there is a DemCallbackDTCStatusChangedFnc, this parameter
deﬁnes the name of the function that the Dem will call.
In case there is no DemCallbackDTCStatusChangedFnc, the Dem will
have an R-Port requiring the interface CallbackDTCStatusChanged
whose name is generated by using the unique callback-preﬁx followed
by the event name.
Status change notiﬁcations are supported for DTCs in primary memory
only.
Conﬁguration Parameters
Name
DemCallbackDTCStatusChangedFnc [ECUC_Dem_00826]
Description
Function name of prototype "DTCStatusChanged".
Note: If the parameter DemTriggerDcmReports is enabled, this
parameter shall not be "Dcm_DemTriggerOnDTCStatus".
Multiplicity
0..1
Type
EcucFunctionNameDef
Default Value
Regular Expression
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemTriggerDcmReport
402 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 403 -->

| SWS Item                 | [ECUC Dem 00823] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name           | DemCallbackJ1939DTCStatusChanged                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Description              | The presence of this container indicates, that the Dem has access to a "DTCStatusChanged" callback, which the Dem will call to notify other components about the change in the status of a DTC. In case there is a DemCallbackDTCStatusChangedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackDTCStatusChangedFnc, the Dem will have an R-Port requiring the interface CallbackDTCStatusChanged whose name is generated by using the unique callback-prefix followed by the event name. Status change notifications are supported for DTCs in primary memory only. |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

| Name                             | DemCallbackDTCStatusChangedFnc [ECUC Dem 00824] _ _                                                                                                               |     |              |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Function name of prototype "DTCStatusChanged". Note: If the parameter DemTriggerDcmReports is enabled, this parameter shall not be "Dcm DemTriggerOnDTCStatus". _ |     |              |
| Multiplicity                     | 0..1                                                                                                                                                              |     |              |
| Type                             | EcucFunctionNameDef                                                                                                                                               |     |              |
| Default Value                    |                                                                                                                                                                   |     |              |
| Regular Expression               |                                                                                                                                                                   |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                             |     |              |
| Post-Build Variant Value         | false                                                                                                                                                             |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                  | X   | All Variants |
|                                  | Link time                                                                                                                                                         | –   |              |
|                                  | Post-build time                                                                                                                                                   | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                  | X   | All Variants |
|                                  | Link time                                                                                                                                                         | –   |              |
|                                  | Post-build time                                                                                                                                                   | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemTriggerDcmReport                                                                                                                        |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
No Included Containers
10.2.20
DemCallbackJ1939DTCStatusChanged
DemCallbackJ1939DTCStatusChanged
SWS Item
[ECUC_Dem_00823]
Container Name
DemCallbackJ1939DTCStatusChanged
Description
The presence of this container indicates, that the Dem has access to a
"DTCStatusChanged" callback, which the Dem will call to notify other
components about the change in the status of a DTC.
In case there is a DemCallbackDTCStatusChangedFnc, this parameter
deﬁnes the name of the function that the Dem will call.
In case there is no DemCallbackDTCStatusChangedFnc, the Dem will
have an R-Port requiring the interface CallbackDTCStatusChanged
whose name is generated by using the unique callback-preﬁx followed
by the event name.
Status change notiﬁcations are supported for DTCs in primary memory
only.
Conﬁguration Parameters
Name
DemCallbackDTCStatusChangedFnc [ECUC_Dem_00824]
Description
Function name of prototype "DTCStatusChanged".
Note: If the parameter DemTriggerDcmReports is enabled, this
parameter shall not be "Dcm_DemTriggerOnDTCStatus".
Multiplicity
0..1
Type
EcucFunctionNameDef
Default Value
Regular Expression
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemTriggerDcmReport
403 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 404 -->

| SWS Item                 | [ECUC Dem 00634] _ _                                                                                                              |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemConfigSet                                                                                                                      |
| Description              | This container contains the configuration parameters and sub containers of the Dem module supporting multiple configuration sets. |
| Configuration Parameters |                                                                                                                                   |

| Included Containers           |              |                                                                                                                                                        |
| ----------------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name                | Multiplicity | Scope / Dependency                                                                                                                                     |
| DemComponent                  | 0..*         | This container configures the monitored components and system dependencies.                                                                            |
| DemDTC                        | 0..65535     | This container contains the configuration (parameters) for DemUdsDTC.                                                                                  |
| DemDTCAttributes              | 0..65535     | This container contains the configuration (parameters) for DemDTCAttributes.                                                                           |
| DemDebounceCounter BasedClass | 0..65535     | This container contains the configuration of Debounce Counter Based Class                                                                              |
| DemDebounceTimeBase Class     | 0..65535     | This container contains the configuration of Debounce Counter Based Class                                                                              |
| DemDtrs                       | 0..1         | This container holds the configuration of DTRs collection.                                                                                             |
| DemEventParameter             | 1..65535     | This container contains the configuration (parameters) for events.                                                                                     |
| DemJ1939Node                  | 0..255       | Contains the parameters for the support of a logical J1939 node.                                                                                       |
| DemObdDTC                     | 0..65535     | This container contains the configuration (parameters) for DemObdDTC.                                                                                  |
| DemPidClass                   | 0..255       | This container contains the different PIDs for the single global OBD relevant freeze frame class. It is assembled out of one or several data elements. |

| SWS Item                 | [ECUC Dem 00904] _ _                                                        |
| ------------------------ | --------------------------------------------------------------------------- |
| Container Name           | DemComponent                                                                |
| Description              | This container configures the monitored components and system dependencies. |
| Configuration Parameters |                                                                             |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
No Included Containers
10.2.21
DemConﬁgSet
DemConﬁgSet
SWS Item
[ECUC_Dem_00634]
Container Name
DemConﬁgSet
Description
This container contains the conﬁguration parameters and sub
containers of the Dem module supporting multiple conﬁguration sets.
Conﬁguration Parameters
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemComponent
0..*
This container conﬁgures the monitored components
and system dependencies.
DemDTC
0..65535
This container contains the conﬁguration (parameters)
for DemUdsDTC.
DemDTCAttributes
0..65535
This container contains the conﬁguration (parameters)
for DemDTCAttributes.
DemDebounceCounter
BasedClass
0..65535
This container contains the conﬁguration of Debounce
Counter Based Class
DemDebounceTimeBase
Class
0..65535
This container contains the conﬁguration of Debounce
Counter Based Class
DemDtrs
0..1
This container holds the conﬁguration of DTRs
collection.
DemEventParameter
1..65535
This container contains the conﬁguration (parameters)
for events.
DemJ1939Node
0..255
Contains the parameters for the support of a logical
J1939 node.
DemObdDTC
0..65535
This container contains the conﬁguration (parameters)
for DemObdDTC.
DemPidClass
0..255
This container contains the different PIDs for the single
global OBD relevant freeze frame class. It is assembled
out of one or several data elements.
10.2.22
DemComponent
DemComponent
SWS Item
[ECUC_Dem_00904]
Container Name
DemComponent
Description
This container conﬁgures the monitored components and system
dependencies.
Conﬁguration Parameters
404 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 405 -->

| Name                             | DemComponentFailedCallbackFnc [ECUC Dem 00906] _ _                      |     |              |
| -------------------------------- | ----------------------------------------------------------------------- | --- | ------------ |
| Description                      | Specifies the function to be called on component failed status changes. |     |              |
| Multiplicity                     | 0..1                                                                    |     |              |
| Type                             | EcucFunctionNameDef                                                     |     |              |
| Default Value                    |                                                                         |     |              |
| Regular Expression               |                                                                         |     |              |
| Post-Build Variant Multiplicity  | false                                                                   |     |              |
| Post-Build Variant Value         | false                                                                   |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                        | X   | All Variants |
|                                  | Link time                                                               | –   |              |
|                                  | Post-build time                                                         | –   |              |
| Value Configuration Class        | Pre-compile time                                                        | X   | All Variants |
|                                  | Link time                                                               | –   |              |
|                                  | Post-build time                                                         | –   |              |
| Scope / Dependency               | scope: local                                                            |     |              |

| Name                             | DemComponentIgnoresPriority [ECUC Dem 00905] _ _                                                      |     |              |
| -------------------------------- | ----------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This configuration switch defines, whether the priority of events at this component shall be ignored. |     |              |
| Multiplicity                     | 0..1                                                                                                  |     |              |
| Type                             | EcucBooleanParamDef                                                                                   |     |              |
| Default Value                    | false                                                                                                 |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                 |     |              |
| Post-Build Variant Value         | false                                                                                                 |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                      | X   | All Variants |
|                                  | Link time                                                                                             | –   |              |
|                                  | Post-build time                                                                                       | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                      | X   | All Variants |
|                                  | Link time                                                                                             | –   |              |
|                                  | Post-build time                                                                                       | –   |              |
| Scope / Dependency               | scope: local                                                                                          |     |              |

| Name                            | DemImmediateChildComponentRef [ECUC Dem 00907] _ _            |
| ------------------------------- | ------------------------------------------------------------- |
| Description                     | Reference to all immediate children of the current component. |
| Multiplicity                    | 0..*                                                          |
| Type                            | Reference to DemComponent                                     |
| Post-Build Variant Multiplicity | false                                                         |
| Post-Build Variant Value        | false                                                         |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemComponentFailedCallbackFnc [ECUC_Dem_00906]
Description
Speciﬁes the function to be called on component failed status changes.
Multiplicity
0..1
Type
EcucFunctionNameDef
Default Value
Regular Expression
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemComponentIgnoresPriority [ECUC_Dem_00905]
Description
This conﬁguration switch deﬁnes, whether the priority of events at this
component shall be ignored.
Multiplicity
0..1
Type
EcucBooleanParamDef
Default Value
false
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemImmediateChildComponentRef [ECUC_Dem_00907]
Description
Reference to all immediate children of the current component.
Multiplicity
0..*
Type
Reference to DemComponent
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
405 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 406 -->

| Multiplicity Configuration Class | Pre-compile time | X   | All Variants |
| -------------------------------- | ---------------- | --- | ------------ |
|                                  | Link time        | –   |              |
|                                  | Post-build time  | –   |              |
| Value Configuration Class        | Pre-compile time | X   | All Variants |
|                                  | Link time        | –   |              |
|                                  | Post-build time  | –   |              |
| Scope / Dependency               | scope: local     |     |              |

| SWS Item                 | [ECUC Dem 00884] _ _                                                  |
| ------------------------ | --------------------------------------------------------------------- |
| Container Name           | DemObdDTC                                                             |
| Description              | This container contains the configuration (parameters) for DemObdDTC. |
| Configuration Parameters |                                                                       |

| Name                      | DemConsiderPtoStatus [ECUC Dem 00602] _ _                                                     |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This parameter is TRUE, when the event is affected by the Dem PTO handling.                   |     |              |
| Multiplicity              | 1                                                                                             |     |              |
| Type                      | EcucBooleanParamDef                                                                           |     |              |
| Default Value             |                                                                                               |     |              |
| Post-Build Variant Value  | false                                                                                         |     |              |
| Value Configuration Class | Pre-compile time                                                                              | X   | All Variants |
|                           | Link time                                                                                     | –   |              |
|                           | Post-build time                                                                               | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _ |     |              |

| Name                            | DemDtcValue [ECUC Dem 00885] _ _             |     |
| ------------------------------- | -------------------------------------------- | --- |
| Description                     | Unique Diagnostic Trouble Code value for OBD |     |
| Multiplicity                    | 0..1                                         |     |
| Type                            | EcucIntegerParamDef                          |     |
| Range                           | 1 .. 65535                                   |     |
| Default Value                   |                                              |     |
| Post-Build Variant Multiplicity | true                                         |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
No Included Containers
10.2.23
DemObdDTC
DemObdDTC
SWS Item
[ECUC_Dem_00884]
Container Name
DemObdDTC
Description
This container contains the conﬁguration (parameters) for
DemObdDTC.
Conﬁguration Parameters
Name
DemConsiderPtoStatus [ECUC_Dem_00602]
Description
This parameter is TRUE, when the event is affected by the Dem PTO
handling.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemDtcValue [ECUC_Dem_00885]
Description
Unique Diagnostic Trouble Code value for OBD
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
1 .. 65535
Default Value
Post-Build Variant
Multiplicity
true
406 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 407 -->

| Post-Build Variant Value         | true                                                                                          |     |                     |
| -------------------------------- | --------------------------------------------------------------------------------------------- | --- | ------------------- |
| Multiplicity Configuration Class | Pre-compile time                                                                              | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                                                                     | –   |                     |
|                                  | Post-build time                                                                               | X   | VARIANT-POST-BUILD  |
| Value Configuration Class        | Pre-compile time                                                                              | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                                                                     | –   |                     |
|                                  | Post-build time                                                                               | X   | VARIANT-POST-BUILD  |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _ |     |                     |

| Name                            | DemEventOBDReadinessGroup [ECUC Dem 00755] _ _                                                                                                           |                                         |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| Description                     | This parameter specifies the Event OBD Readiness group for PID $01 and PID $41 computation. This parameter is only applicable for emission-related ECUs. |                                         |
| Multiplicity                    | 0..1                                                                                                                                                     |                                         |
| Type                            | EcucEnumerationParamDef                                                                                                                                  |                                         |
| Range                           | DEM OBD RDY AC _ _ _                                                                                                                                     | A/C system component - spark            |
|                                 | DEM OBD RDY BOOST _ _ _ PR                                                                                                                               | Boost Pressure System - compr.          |
|                                 | DEM OBD RDY CAT _ _ _                                                                                                                                    | Catalyst - spark                        |
|                                 | DEM OBD RDY CMPRC _ _ _ MPT                                                                                                                              | Comprehensive component - spark, compr. |
|                                 | DEM OBD RDY EGSEN _ _ _ S                                                                                                                                | Exhaust Gas Sensor - compr.             |
|                                 | DEM OBD RDY ERG _ _ _                                                                                                                                    | EGR system - spark, compr.              |
|                                 | DEM OBD RDY EVAP _ _ _                                                                                                                                   | Evaporative system - spark              |
|                                 | DEM OBD RDY FLSYS _ _ _                                                                                                                                  | Fuel system - spark, compr.             |
|                                 | DEM OBD RDY FLSYS _ _ _ _ NONCONT                                                                                                                        | Non Contious Fuel system - spark, compr |
|                                 | DEM OBD RDY HCCAT _ _ _                                                                                                                                  | Non-Methan HC Catalyst - compr.         |
|                                 | DEM OBD RDY HTCAT _ _ _                                                                                                                                  | Heated catalyst - spark                 |
|                                 | DEM OBD RDY MISF _ _ _                                                                                                                                   | Misfire - spark, compr.                 |
|                                 | DEM OBD RDY NONE _ _ _                                                                                                                                   | None - spark, compr.                    |
|                                 | DEM OBD RDY NOXCA _ _ _ T                                                                                                                                | NOx Catalyst - compr.                   |
|                                 | DEM OBD RDY O2SEN _ _ _ S                                                                                                                                | Oxygen sensor - spark                   |
|                                 | DEM OBD RDY O2SEN _ _ _ SHT                                                                                                                              | Oxygen sensor heater - spark            |
|                                 | DEM OBD RDY PMFLT _ _ _                                                                                                                                  | Particle Matters Filter - compr.        |
|                                 | DEM OBD RDY SECAIR Secondary air system - spark _ _ _ false                                                                                              |                                         |
| Post-Build Variant Multiplicity |                                                                                                                                                          |                                         |
| Post-Build Variant Value        | false                                                                                                                                                    |                                         |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Post-Build Variant
Value
true
Multiplicity
Conﬁguration Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemEventOBDReadinessGroup [ECUC_Dem_00755]
Description
This parameter speciﬁes the Event OBD Readiness group for PID $01
and PID $41 computation. This parameter is only applicable for
emission-related ECUs.
Multiplicity
0..1
Type
EcucEnumerationParamDef
Range
DEM_OBD_RDY_AC
A/C system component - spark
DEM_OBD_RDY_BOOST
PR
Boost Pressure System - compr.
DEM_OBD_RDY_CAT
Catalyst - spark
DEM_OBD_RDY_CMPRC
MPT
Comprehensive component - spark,
compr.
DEM_OBD_RDY_EGSEN
S
Exhaust Gas Sensor - compr.
DEM_OBD_RDY_ERG
EGR system - spark, compr.
DEM_OBD_RDY_EVAP
Evaporative system - spark
DEM_OBD_RDY_FLSYS
Fuel system - spark, compr.
DEM_OBD_RDY_FLSYS_
NONCONT
Non Contious Fuel system - spark,
compr
DEM_OBD_RDY_HCCAT
Non-Methan HC Catalyst - compr.
DEM_OBD_RDY_HTCAT
Heated catalyst - spark
DEM_OBD_RDY_MISF
Misﬁre - spark, compr.
DEM_OBD_RDY_NONE
None - spark, compr.
DEM_OBD_RDY_NOXCA
T
NOx Catalyst - compr.
DEM_OBD_RDY_O2SEN
S
Oxygen sensor - spark
DEM_OBD_RDY_O2SEN
SHT
Oxygen sensor heater - spark
DEM_OBD_RDY_PMFLT
Particle Matters Filter - compr.
DEM_OBD_RDY_SECAIR
Secondary air system - spark
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
407 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 408 -->

| Multiplicity Configuration Class | Pre-compile time                                                 | X   | All Variants |
| -------------------------------- | ---------------------------------------------------------------- | --- | ------------ |
|                                  | Link time                                                        | –   |              |
|                                  | Post-build time                                                  | –   |              |
| Value Configuration Class        | Pre-compile time                                                 | X   | All Variants |
|                                  | Link time                                                        | –   |              |
|                                  | Post-build time                                                  | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU _ _ _ |     |              |

| Name                             | DemJ1939DTCValue [ECUC Dem 00892] _ _                                     |     |                     |
| -------------------------------- | ------------------------------------------------------------------------- | --- | ------------------- |
| Description                      | Unique Diagnostic Trouble Code value for J1939 (consiting of SPN and FMI) |     |                     |
| Multiplicity                     | 0..1                                                                      |     |                     |
| Type                             | EcucIntegerParamDef                                                       |     |                     |
| Range                            | 1 .. 16777214                                                             |     |                     |
| Default Value                    |                                                                           |     |                     |
| Post-Build Variant Multiplicity  | true                                                                      |     |                     |
| Post-Build Variant Value         | true                                                                      |     |                     |
| Multiplicity Configuration Class | Pre-compile time                                                          | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                                                 | –   |                     |
|                                  | Post-build time                                                           | X   | VARIANT-POST-BUILD  |
| Value Configuration Class        | Pre-compile time                                                          | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                                                 | –   |                     |
|                                  | Post-build time                                                           | X   | VARIANT-POST-BUILD  |
| Scope / Dependency               | scope: ECU                                                                |     |                     |

| SWS Item                 | [ECUC Dem 00886] _ _                                                  |
| ------------------------ | --------------------------------------------------------------------- |
| Container Name           | DemDTC                                                                |
| Description              | This container contains the configuration (parameters) for DemUdsDTC. |
| Configuration Parameters |                                                                       |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU
Name
DemJ1939DTCValue [ECUC_Dem_00892]
Description
Unique Diagnostic Trouble Code value for J1939 (consiting of SPN and
FMI)
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
1 .. 16777214
Default Value
Post-Build Variant
Multiplicity
true
Post-Build Variant
Value
true
Multiplicity
Conﬁguration Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
scope: ECU
No Included Containers
10.2.24
DemDTC
DemDTC
SWS Item
[ECUC_Dem_00886]
Container Name
DemDTC
Description
This container contains the conﬁguration (parameters) for
DemUdsDTC.
Conﬁguration Parameters
408 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 409 -->

| Name                      | DemDTCAttributesRef [ECUC Dem 00642] _ _                              |     |              |
| ------------------------- | --------------------------------------------------------------------- | --- | ------------ |
| Description               | This parameter defines the DTC Attributes associated with the DemDTC. |     |              |
| Multiplicity              | 1                                                                     |     |              |
| Type                      | Reference to DemDTCAttributes                                         |     |              |
| Post-Build Variant Value  | false                                                                 |     |              |
| Value Configuration Class | Pre-compile time                                                      | X   | All Variants |
|                           | Link time                                                             | –   |              |
|                           | Post-build time                                                       | –   |              |
| Scope / Dependency        |                                                                       |     |              |

| Name                             | DemDTCFunctionalUnit [ECUC Dem 00643] _ _                                                                                                                                                                                                                                                          |     |              |
| -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | DTCFuncitonalUnit is a 1-byte value which identifies the corresponding basic vehicle / system function which reports the DTC. This parameter is necessary for the report of severity information. If this parameter is configured for no DTC, the Dem provides no DTC functional unit information. |     |              |
| Multiplicity                     | 0..1                                                                                                                                                                                                                                                                                               |     |              |
| Type                             | EcucIntegerParamDef                                                                                                                                                                                                                                                                                |     |              |
| Range                            | 0 .. 255                                                                                                                                                                                                                                                                                           |     |              |
| Default Value                    |                                                                                                                                                                                                                                                                                                    |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                                                                                                                                                              |     |              |
| Post-Build Variant Value         | false                                                                                                                                                                                                                                                                                              |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                   | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                                                                                          | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                                                                                    | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                                                                                                                                                   | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                                                                                          | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                                                                                    | –   |              |
| Scope / Dependency               | scope: ECU                                                                                                                                                                                                                                                                                         |     |              |

| Name         | DemDTCSeverity [ECUC Dem 00645] _ _                                                                                                                                                                                                                     |                    |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ |
| Description  | DTC severity according to ISO 14229-1. This parameter depends on the automotive manufacturer. If it is not configured, the value is counted as ’no severity’. If this parameter is configured for no DTC, the Dem provides no DTC severity information. |                    |
| Multiplicity | 0..1                                                                                                                                                                                                                                                    |                    |
| Type         | EcucEnumerationParamDef                                                                                                                                                                                                                                 |                    |
| Range        | DEM SEVERITY CHECK _ _ AT NEXT HALT _ _ _                                                                                                                                                                                                               | Check at next halt |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemDTCAttributesRef [ECUC_Dem_00642]
Description
This parameter deﬁnes the DTC Attributes associated with the
DemDTC.
Multiplicity
Type
Reference to DemDTCAttributes
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
Name
DemDTCFunctionalUnit [ECUC_Dem_00643]
Description
DTCFuncitonalUnit is a 1-byte value which identiﬁes the corresponding
basic vehicle / system function which reports the DTC. This parameter
is necessary for the report of severity information.
If this parameter is conﬁgured for no DTC, the Dem provides no DTC
functional unit information.
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDTCSeverity [ECUC_Dem_00645]
Description
DTC severity according to ISO 14229-1. This parameter depends on
the automotive manufacturer.
If it is not conﬁgured, the value is counted as ’no severity’. If this
parameter is conﬁgured for no DTC, the Dem provides no DTC severity
information.
Multiplicity
0..1
Type
EcucEnumerationParamDef
Range
DEM_SEVERITY_CHECK
_AT_NEXT_HALT
Check at next halt
409 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 410 -->

|                                  | DEM SEVERITY CHECK _ _ IMMEDIATELY _                                    | Check immediately    |              |
| -------------------------------- | ----------------------------------------------------------------------- | -------------------- | ------------ |
|                                  | DEM SEVERITY MAINT _ _ ENANCE ONLY _                                    | Maintenance required |              |
|                                  | DEM SEVERITY NO SE No severity information available _ _ _ VERITY false |                      |              |
| Post-Build Variant Multiplicity  |                                                                         |                      |              |
| Post-Build Variant Value         | false                                                                   |                      |              |
| Multiplicity Configuration Class | Pre-compile time                                                        | X                    | All Variants |
|                                  | Link time                                                               | –                    |              |
|                                  | Post-build time                                                         | –                    |              |
| Value Configuration Class        | Pre-compile time                                                        | X                    | All Variants |
|                                  | Link time                                                               | –                    |              |
|                                  | Post-build time                                                         | –                    |              |
| Scope / Dependency               | scope: ECU                                                              |                      |              |

| Name                             | DemDtcValue [ECUC Dem 00887] _ _                                                                                       |     |                     |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | --- | ------------------- |
| Description                      | Unique Diagnostic Trouble Code value for UDS (Range: 0x000000 and 0xFFFFFF are reserved for DTC groups by ISO 14229-1) |     |                     |
| Multiplicity                     | 0..1                                                                                                                   |     |                     |
| Type                             | EcucIntegerParamDef                                                                                                    |     |                     |
| Range                            | 1 .. 16777214                                                                                                          |     |                     |
| Default Value                    |                                                                                                                        |     |                     |
| Post-Build Variant Multiplicity  | true                                                                                                                   |     |                     |
| Post-Build Variant Value         | true                                                                                                                   |     |                     |
| Multiplicity Configuration Class | Pre-compile time                                                                                                       | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                                                                                              | –   |                     |
|                                  | Post-build time                                                                                                        | X   | VARIANT-POST-BUILD  |
| Value Configuration Class        | Pre-compile time                                                                                                       | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                                                                                              | –   |                     |
|                                  | Post-build time                                                                                                        | X   | VARIANT-POST-BUILD  |
| Scope / Dependency               | scope: ECU                                                                                                             |     |                     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DEM_SEVERITY_CHECK
_IMMEDIATELY
Check immediately
DEM_SEVERITY_MAINT
ENANCE_ONLY
Maintenance required
DEM_SEVERITY_NO_SE
VERITY
No severity information available
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDtcValue [ECUC_Dem_00887]
Description
Unique Diagnostic Trouble Code value for UDS
(Range: 0x000000 and 0xFFFFFF are reserved for DTC groups by
ISO 14229-1)
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
1 .. 16777214
Default Value
Post-Build Variant
Multiplicity
true
Post-Build Variant
Value
true
Multiplicity
Conﬁguration Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
scope: ECU
410 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 411 -->

| Name                             | DemObdDTCRef [ECUC Dem 00889] _ _                                                                                            |     |              |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This parameter defines the OBD DTC configuration associated with the DemDTC. It is allowed to have events without a OBD DTC. |     |              |
| Multiplicity                     | 0..1                                                                                                                         |     |              |
| Type                             | Reference to DemObdDTC                                                                                                       |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                        |     |              |
| Post-Build Variant Value         | false                                                                                                                        |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                             | X   | All Variants |
|                                  | Link time                                                                                                                    | –   |              |
|                                  | Post-build time                                                                                                              | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                             | X   | All Variants |
|                                  | Link time                                                                                                                    | –   |              |
|                                  | Post-build time                                                                                                              | –   |              |
| Scope / Dependency               |                                                                                                                              |     |              |

| Name                             | DemWWHOBDDTCClass [ECUC Dem 00912] _ _                                                                                                                                                                                                                                  |          |              |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------ |
| Description                      | DTC Class according to ISO 14229-1 [2013 version]. This parameter depends on the automotive manufacturer. If it is not configured, the value is marked as ’unclassified’. If this parameter is configured for no DTC, the Dem provides no DTC WWHOBD class information. |          |              |
| Multiplicity                     | 0..1                                                                                                                                                                                                                                                                    |          |              |
| Type                             | EcucEnumerationParamDef                                                                                                                                                                                                                                                 |          |              |
| Range                            | DEM DTC WWHOBD C _ _ _ LASS A _                                                                                                                                                                                                                                         | Class A  |              |
|                                  | DEM DTC WWHOBD C _ _ _ LASS B1 _                                                                                                                                                                                                                                        | Class B1 |              |
|                                  | DEM DTC WWHOBD C _ _ _ LASS B2 _                                                                                                                                                                                                                                        | Class B2 |              |
|                                  | DEM DTC WWHOBD C _ _ _ LASS C _                                                                                                                                                                                                                                         | Class C  |              |
|                                  | DEM DTC WWHOBD C No Class information _ _ _ LASS NOCLASS _ false                                                                                                                                                                                                        |          |              |
| Post-Build Variant Multiplicity  |                                                                                                                                                                                                                                                                         |          |              |
| Post-Build Variant Value         | false                                                                                                                                                                                                                                                                   |          |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                                                                                                        | X        | All Variants |
|                                  | Link time                                                                                                                                                                                                                                                               | –        |              |
|                                  | Post-build time                                                                                                                                                                                                                                                         | –        |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                                                                                                                        | X        | All Variants |
|                                  | Link time                                                                                                                                                                                                                                                               | –        |              |
|                                  | Post-build time                                                                                                                                                                                                                                                         | –        |              |
| Scope / Dependency               | scope: ECU                                                                                                                                                                                                                                                              |          |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemObdDTCRef [ECUC_Dem_00889]
Description
This parameter deﬁnes the OBD DTC conﬁguration associated with the
DemDTC.
It is allowed to have events without a OBD DTC.
Multiplicity
0..1
Type
Reference to DemObdDTC
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
Name
DemWWHOBDDTCClass [ECUC_Dem_00912]
Description
DTC Class according to ISO 14229-1 [2013 version]. This parameter
depends on the automotive manufacturer. If it is not conﬁgured, the
value is marked as ’unclassiﬁed’. If this parameter is conﬁgured for no
DTC, the Dem provides no DTC WWHOBD class information.
Multiplicity
0..1
Type
EcucEnumerationParamDef
Range
DEM_DTC_WWHOBD_C
LASS_A
Class A
DEM_DTC_WWHOBD_C
LASS_B1
Class B1
DEM_DTC_WWHOBD_C
LASS_B2
Class B2
DEM_DTC_WWHOBD_C
LASS_C
Class C
DEM_DTC_WWHOBD_C
LASS_NOCLASS
No Class information
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
411 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 412 -->

| SWS Item                         | [ECUC Dem 00817] _ _                                             |     |                     |
| -------------------------------- | ---------------------------------------------------------------- | --- | ------------------- |
| Container Name                   | DemJ1939Node                                                     |     |                     |
| Description                      | Contains the parameters for the support of a logical J1939 node. |     |                     |
| Post-Build Variant Multiplicity  | true                                                             |     |                     |
| Multiplicity Configuration Class | Pre-compile time                                                 | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                                        | –   |                     |
|                                  | Post-build time                                                  | X   | VARIANT-POST-BUILD  |
| Configuration Parameters         |                                                                  |     |                     |

| Name                             | DemJ1939NmNodeRef [ECUC Dem 00818] _ _       |     |                     |
| -------------------------------- | -------------------------------------------- | --- | ------------------- |
| Description                      | Reference to the corresponding J1939Nm node. |     |                     |
| Multiplicity                     | 1..255                                       |     |                     |
| Type                             | Symbolic name reference to J1939NmNode       |     |                     |
| Post-Build Variant Multiplicity  | true                                         |     |                     |
| Post-Build Variant Value         | true                                         |     |                     |
| Multiplicity Configuration Class | Pre-compile time                             | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                    | –   |                     |
|                                  | Post-build time                              | X   | VARIANT-POST-BUILD  |
| Value Configuration Class        | Pre-compile time                             | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                    | –   |                     |
|                                  | Post-build time                              | X   | VARIANT-POST-BUILD  |
| Scope / Dependency               | scope: ECU                                   |     |                     |

| SWS Item       | [ECUC Dem 00729] _ _ |
| -------------- | -------------------- |
| Container Name | DemPidClass          |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
No Included Containers
10.2.25
DemJ1939Node
DemJ1939Node
SWS Item
[ECUC_Dem_00817]
Container Name
DemJ1939Node
Description
Contains the parameters for the support of a logical J1939 node.
Post-Build Variant
Multiplicity
true
Multiplicity
Conﬁguration Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Conﬁguration Parameters
Name
DemJ1939NmNodeRef [ECUC_Dem_00818]
Description
Reference to the corresponding J1939Nm node.
Multiplicity
1..255
Type
Symbolic name reference to J1939NmNode
Post-Build Variant
Multiplicity
true
Post-Build Variant
Value
true
Multiplicity
Conﬁguration Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
scope: ECU
No Included Containers
10.2.26
DemPidClass
DemPidClass
SWS Item
[ECUC_Dem_00729]
Container Name
DemPidClass
412 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 413 -->

| Description              | This container contains the different PIDs for the single global OBD relevant freeze frame class. It is assembled out of one or several data elements. |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Configuration Parameters |                                                                                                                                                        |

| Name                      | DemPidIdentifier [ECUC Dem 00705] _ _                                                         |     |                     |
| ------------------------- | --------------------------------------------------------------------------------------------- | --- | ------------------- |
| Description               | identifier of the PID                                                                         |     |                     |
| Multiplicity              | 1                                                                                             |     |                     |
| Type                      | EcucIntegerParamDef                                                                           |     |                     |
| Range                     | 0 .. 255                                                                                      |     |                     |
| Default Value             |                                                                                               |     |                     |
| Post-Build Variant Value  | true                                                                                          |     |                     |
| Value Configuration Class | Pre-compile time                                                                              | X   | VARIANT-PRE-COMPILE |
|                           | Link time                                                                                     | –   |                     |
|                           | Post-build time                                                                               | X   | VARIANT-POST-BUILD  |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _ |     |                     |

| Included Containers |              |                                                                                    |
| ------------------- | ------------ | ---------------------------------------------------------------------------------- |
| Container Name      | Multiplicity | Scope / Dependency                                                                 |
| DemPidDataElement   | 1..255       | This container contains the different data elements contained in the specific PID. |

| SWS Item                 | [ECUC Dem 00896] _ _                                                               |
| ------------------------ | ---------------------------------------------------------------------------------- |
| Container Name           | DemPidDataElement                                                                  |
| Description              | This container contains the different data elements contained in the specific PID. |
| Configuration Parameters |                                                                                    |

| Name                      | DemPidDataElementClassRef [ECUC Dem 00733] _ _            |     |                     |
| ------------------------- | --------------------------------------------------------- | --- | ------------------- |
| Description               | This reference contains the link to a data element class. |     |                     |
| Multiplicity              | 1                                                         |     |                     |
| Type                      | Reference to DemDataElementClass                          |     |                     |
| Post-Build Variant Value  | true                                                      |     |                     |
| Value Configuration Class | Pre-compile time                                          | X   | VARIANT-PRE-COMPILE |
|                           | Link time                                                 | –   |                     |
|                           | Post-build time                                           | X   | VARIANT-POST-BUILD  |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Description
This container contains the different PIDs for the single global OBD
relevant freeze frame class. It is assembled out of one or several data
elements.
Conﬁguration Parameters
Name
DemPidIdentiﬁer [ECUC_Dem_00705]
Description
identiﬁer of the PID
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Value
true
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemPidDataElement
1..255
This container contains the different data elements
contained in the speciﬁc PID.
10.2.27
DemPidDataElement
DemPidDataElement
SWS Item
[ECUC_Dem_00896]
Container Name
DemPidDataElement
Description
This container contains the different data elements contained in the
speciﬁc PID.
Conﬁguration Parameters
Name
DemPidDataElementClassRef [ECUC_Dem_00733]
Description
This reference contains the link to a data element class.
Multiplicity
Type
Reference to DemDataElementClass
Post-Build Variant
Value
true
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
413 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 414 -->

| SWS Item                 | [ECUC Dem 00641] _ _                                                         |
| ------------------------ | ---------------------------------------------------------------------------- |
| Container Name           | DemDTCAttributes                                                             |
| Description              | This container contains the configuration (parameters) for DemDTCAttributes. |
| Configuration Parameters |                                                                              |

| Name                      | DemAgingAllowed [ECUC Dem 00622] _ _                                                               |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Switch to allow aging/unlearning of the event or not. true: aging allowed false: aging not allowed |     |              |
| Multiplicity              | 1                                                                                                  |     |              |
| Type                      | EcucBooleanParamDef                                                                                |     |              |
| Default Value             |                                                                                                    |     |              |
| Post-Build Variant Value  | false                                                                                              |     |              |
| Value Configuration Class | Pre-compile time                                                                                   | X   | All Variants |
|                           | Link time                                                                                          | –   |              |
|                           | Post-build time                                                                                    | –   |              |
| Scope / Dependency        | scope: ECU                                                                                         |     |              |

| Name                             | DemAgingCycleCounterThreshold [ECUC Dem 00623] _ _         |     |              |
| -------------------------------- | ---------------------------------------------------------- | --- | ------------ |
| Description                      | Number of aging cycles needed to unlearn/delete the event. |     |              |
| Multiplicity                     | 0..1                                                       |     |              |
| Type                             | EcucIntegerParamDef                                        |     |              |
| Range                            | 1 .. 256                                                   |     |              |
| Default Value                    |                                                            |     |              |
| Post-Build Variant Multiplicity  | false                                                      |     |              |
| Post-Build Variant Value         | false                                                      |     |              |
| Multiplicity Configuration Class | Pre-compile time                                           | X   | All Variants |
|                                  | Link time                                                  | –   |              |
|                                  | Post-build time                                            | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
No Included Containers
10.2.28
DemDTCAttributes
DemDTCAttributes
SWS Item
[ECUC_Dem_00641]
Container Name
DemDTCAttributes
Description
This container contains the conﬁguration (parameters) for
DemDTCAttributes.
Conﬁguration Parameters
Name
DemAgingAllowed [ECUC_Dem_00622]
Description
Switch to allow aging/unlearning of the event or not.
true: aging allowed false: aging not allowed
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemAgingCycleCounterThreshold [ECUC_Dem_00623]
Description
Number of aging cycles needed to unlearn/delete the event.
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
1 .. 256
Default Value
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
414 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 415 -->

| Value Configuration Class | Pre-compile time                       | X   | All Variants |
| ------------------------- | -------------------------------------- | --- | ------------ |
|                           | Link time                              | –   |              |
|                           | Post-build time                        | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemAgingAllowed |     |              |

| Name                             | DemAgingCycleCounterThresholdForTFSLC [ECUC Dem 00897] _ _                                                             |     |              |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Number of aging cycles needed to reset the testFailedSinceLastClear Bit.                                               |     |              |
| Multiplicity                     | 0..1                                                                                                                   |     |              |
| Type                             | EcucIntegerParamDef                                                                                                    |     |              |
| Range                            | 1 .. 256                                                                                                               |     |              |
| Default Value                    |                                                                                                                        |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                  |     |              |
| Post-Build Variant Value         | false                                                                                                                  |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                       | X   | All Variants |
|                                  | Link time                                                                                                              | –   |              |
|                                  | Post-build time                                                                                                        | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                       | X   | All Variants |
|                                  | Link time                                                                                                              | –   |              |
|                                  | Post-build time                                                                                                        | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemStatusBitHandlingTestFailedSinceLastClear == DEM STATUS BIT AGING AND DISPLACEMENT _ _ _ _ _ |     |              |

| Name                             | DemAgingCycleRef [ECUC Dem 00624] _ _                                                        |     |              |
| -------------------------------- | -------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Reference to the cycle which is triggering the aging of the event.                           |     |              |
| Multiplicity                     | 0..1                                                                                         |     |              |
| Type                             | Reference to DemOperationCycle                                                               |     |              |
| Post-Build Variant Multiplicity  | false                                                                                        |     |              |
| Post-Build Variant Value         | false                                                                                        |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                             | X   | All Variants |
|                                  | Link time                                                                                    | –   |              |
|                                  | Post-build time                                                                              | –   |              |
| Value Configuration Class        | Pre-compile time                                                                             | X   | All Variants |
|                                  | Link time                                                                                    | –   |              |
|                                  | Post-build time                                                                              | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemAgingAllowed, DemOperationCycleRef, DemAgingCycleCounterProcessing |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemAgingAllowed
Name
DemAgingCycleCounterThresholdForTFSLC [ECUC_Dem_00897]
Description
Number of aging cycles needed to reset the testFailedSinceLastClear
Bit.
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
1 .. 256
Default Value
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemStatusBitHandlingTestFailedSinceLastClear ==
DEM_STATUS_BIT_AGING_AND_DISPLACEMENT
Name
DemAgingCycleRef [ECUC_Dem_00624]
Description
Reference to the cycle which is triggering the aging of the event.
Multiplicity
0..1
Type
Reference to DemOperationCycle
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemAgingAllowed, DemOperationCycleRef,
DemAgingCycleCounterProcessing
415 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 416 -->

| Name                      | DemDTCPriority [ECUC Dem 00662] _ _                                                           |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Priority of the event/dtc, in view of full event buffer. A lower value means higher priority. |     |              |
| Multiplicity              | 1                                                                                             |     |              |
| Type                      | EcucIntegerParamDef                                                                           |     |              |
| Range                     | 1 .. 256                                                                                      |     |              |
| Default Value             |                                                                                               |     |              |
| Post-Build Variant Value  | false                                                                                         |     |              |
| Value Configuration Class | Pre-compile time                                                                              | X   | All Variants |
|                           | Link time                                                                                     | –   |              |
|                           | Post-build time                                                                               | –   |              |
| Scope / Dependency        | scope: ECU                                                                                    |     |              |

| Name                             | DemDTCSignificance [ECUC Dem 00779] _ _                                                                                                                                                                                         |                                                 |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- | ------------ |
| Description                      | Significance of the event, which indicates additional information concerning fault classification and resolution. It can be mapped as Dem-internal data element. It shall be configured, if it is a part of event related data. |                                                 |              |
| Multiplicity                     | 0..1                                                                                                                                                                                                                            |                                                 |              |
| Type                             | EcucEnumerationParamDef                                                                                                                                                                                                         |                                                 |              |
| Range                            | DEM EVENT SIGNIFICA _ _ NCE FAULT _                                                                                                                                                                                             | failure, which affects the component/ECU itself |              |
|                                  | DEM EVENT SIGNIFICA issue, which indicates additional _ _ NCE OCCURRENCE information concerning insufficient _ system behavior false                                                                                            |                                                 |              |
| Post-Build Variant Multiplicity  |                                                                                                                                                                                                                                 |                                                 |              |
| Post-Build Variant Value         | false                                                                                                                                                                                                                           |                                                 |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                                                                | X                                               | All Variants |
|                                  | Link time                                                                                                                                                                                                                       | –                                               |              |
|                                  | Post-build time                                                                                                                                                                                                                 | –                                               |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                                                                                | X                                               | All Variants |
|                                  | Link time                                                                                                                                                                                                                       | –                                               |              |
|                                  | Post-build time                                                                                                                                                                                                                 | –                                               |              |
| Scope / Dependency               | scope: ECU                                                                                                                                                                                                                      |                                                 |              |

| Name          | DemEventMemoryEntryFdcThresholdStorageValue [ECUC Dem 00798] _ _             |     |
| ------------- | ---------------------------------------------------------------------------- | --- |
| Description   | Threshold to allocate an event memory entry and to capture the Freeze Frame. |     |
| Multiplicity  | 0..1                                                                         |     |
| Type          | EcucIntegerParamDef                                                          |     |
| Range         | 1 .. 126                                                                     |     |
| Default Value |                                                                              |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemDTCPriority [ECUC_Dem_00662]
Description
Priority of the event/dtc, in view of full event buffer. A lower value
means higher priority.
Multiplicity
Type
EcucIntegerParamDef
Range
1 .. 256
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDTCSigniﬁcance [ECUC_Dem_00779]
Description
Signiﬁcance of the event, which indicates additional information
concerning fault classiﬁcation and resolution.
It can be mapped as Dem-internal data element. It shall be conﬁgured,
if it is a part of event related data.
Multiplicity
0..1
Type
EcucEnumerationParamDef
Range
DEM_EVENT_SIGNIFICA
NCE_FAULT
failure, which affects the
component/ECU itself
DEM_EVENT_SIGNIFICA
NCE_OCCURRENCE
issue, which indicates additional
information concerning insufﬁcient
system behavior
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemEventMemoryEntryFdcThresholdStorageValue
[ECUC_Dem_00798]
Description
Threshold to allocate an event memory entry and to capture the Freeze
Frame.
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
1 .. 126
Default Value
416 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 417 -->

| Post-Build Variant Multiplicity  | false                                                                                                                                                        |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Post-Build Variant Value         | false                                                                                                                                                        |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                             | X   | All Variants |
|                                  | Link time                                                                                                                                                    | –   |              |
|                                  | Post-build time                                                                                                                                              | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                             | X   | All Variants |
|                                  | Link time                                                                                                                                                    | –   |              |
|                                  | Post-build time                                                                                                                                              | –   |              |
| Scope / Dependency               | scope: local dependency: DemFreezeFrameRecordTrigger, DemExtendedDataRecordTrigger, DemEventMemoryEntryStorageTrigger = DEM STORAGE ON FDC THRESHOLD _ _ _ _ |     |              |

| Name                             | DemExtendedDataClassRef [ECUC Dem 00667] _ _                       |     |              |
| -------------------------------- | ------------------------------------------------------------------ | --- | ------------ |
| Description                      | This reference defines the link to an extended data class sampler. |     |              |
| Multiplicity                     | 0..1                                                               |     |              |
| Type                             | Reference to DemExtendedDataClass                                  |     |              |
| Post-Build Variant Multiplicity  | false                                                              |     |              |
| Post-Build Variant Value         | false                                                              |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                   | X   | All Variants |
|                                  | Link time                                                          | –   |              |
|                                  | Post-build time                                                    | –   |              |
| Value Configuration Class        | Pre-compile time                                                   | X   | All Variants |
|                                  | Link time                                                          | –   |              |
|                                  | Post-build time                                                    | –   |              |
| Scope / Dependency               |                                                                    |     |              |

| Name                             | DemFreezeFrameClassRef [ECUC Dem 00674] _ _                        |     |              |
| -------------------------------- | ------------------------------------------------------------------ | --- | ------------ |
| Description                      | These references define the links to a freeze frame class sampler. |     |              |
| Multiplicity                     | 0..1                                                               |     |              |
| Type                             | Reference to DemFreezeFrameClass                                   |     |              |
| Post-Build Variant Multiplicity  | false                                                              |     |              |
| Post-Build Variant Value         | false                                                              |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                   | X   | All Variants |
|                                  | Link time                                                          | –   |              |
|                                  | Post-build time                                                    | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
dependency: DemFreezeFrameRecordTrigger,
DemExtendedDataRecordTrigger,
DemEventMemoryEntryStorageTrigger =
DEM_STORAGE_ON_FDC_THRESHOLD
Name
DemExtendedDataClassRef [ECUC_Dem_00667]
Description
This reference deﬁnes the link to an extended data class sampler.
Multiplicity
0..1
Type
Reference to DemExtendedDataClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
Name
DemFreezeFrameClassRef [ECUC_Dem_00674]
Description
These references deﬁne the links to a freeze frame class sampler.
Multiplicity
0..1
Type
Reference to DemFreezeFrameClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
417 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 418 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        |                  |     |              |

| Name                             | DemFreezeFrameRecNumClassRef [ECUC Dem 00776] _ _                                                                                                                                                                                                                                                                                      |     |              |
| -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This parameter defines the list of dedicated freeze frame record numbers associated with the diagnostic event. These record numbers are assigned to the freeze frame records (instead of calculated record numbers). This parameter is only required for configured record numeration (refer to DemTypeOfFreezeFrameRecordNumeration). |     |              |
| Multiplicity                     | 0..1                                                                                                                                                                                                                                                                                                                                   |     |              |
| Type                             | Reference to DemFreezeFrameRecNumClass                                                                                                                                                                                                                                                                                                 |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                                                                                                                                                                                                  |     |              |
| Post-Build Variant Value         | false                                                                                                                                                                                                                                                                                                                                  |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                                                       | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                                                                                                                              | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                                                                                                                        | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                                                                                                                                                                                       | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                                                                                                                              | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                                                                                                                        | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemTypeOfFreezeFrameRecordNumeration = DEM FF RECNUM CONFIGURED _ _ _                                                                                                                                                                                                                                           |     |              |

| Name                      | DemImmediateNvStorage [ECUC Dem 00739] _ _                                                                                                                                                                                 |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Switch to enable immediate storage triggering of an according event memory entriy persistently to NVRAM. true: immediate non-volatile storage triggering enabled false: immediate non-volatile storage triggering disabled |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                          |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                                                        |     |              |
| Default Value             |                                                                                                                                                                                                                            |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                      |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                           | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                  | –   |              |
|                           | Post-build time                                                                                                                                                                                                            | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                                                 |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
Name
DemFreezeFrameRecNumClassRef [ECUC_Dem_00776]
Description
This parameter deﬁnes the list of dedicated freeze frame record
numbers associated with the diagnostic event. These record numbers
are assigned to the freeze frame records (instead of calculated record
numbers).
This parameter is only required for conﬁgured record numeration (refer
to DemTypeOfFreezeFrameRecordNumeration).
Multiplicity
0..1
Type
Reference to DemFreezeFrameRecNumClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemTypeOfFreezeFrameRecordNumeration =
DEM_FF_RECNUM_CONFIGURED
Name
DemImmediateNvStorage [ECUC_Dem_00739]
Description
Switch to enable immediate storage triggering of an according event
memory entriy persistently to NVRAM.
true: immediate non-volatile storage triggering enabled false:
immediate non-volatile storage triggering disabled
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
418 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 419 -->

| Name                             | DemJ1939DTC J1939NodeRef [ECUC Dem 00819] _ _ _ |     |                     |
| -------------------------------- | ----------------------------------------------- | --- | ------------------- |
| Description                      | Reference to a J1939 Node                       |     |                     |
| Multiplicity                     | 0..1                                            |     |                     |
| Type                             | Reference to DemJ1939Node                       |     |                     |
| Post-Build Variant Multiplicity  | true                                            |     |                     |
| Post-Build Variant Value         | true                                            |     |                     |
| Multiplicity Configuration Class | Pre-compile time                                | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                       | –   |                     |
|                                  | Post-build time                                 | X   | VARIANT-POST-BUILD  |
| Value Configuration Class        | Pre-compile time                                | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                       | –   |                     |
|                                  | Post-build time                                 | X   | VARIANT-POST-BUILD  |
| Scope / Dependency               |                                                 |     |                     |

| Name                             | DemJ1939ExpandedFreezeFrameClassRef [ECUC Dem 00834] _ _                 |     |              |
| -------------------------------- | ------------------------------------------------------------------------ | --- | ------------ |
| Description                      | These references define the links to a J1939 freeze frame class sampler. |     |              |
| Multiplicity                     | 0..1                                                                     |     |              |
| Type                             | Reference to DemJ1939FreezeFrameClass                                    |     |              |
| Post-Build Variant Multiplicity  | false                                                                    |     |              |
| Post-Build Variant Value         | false                                                                    |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                         | X   | All Variants |
|                                  | Link time                                                                | –   |              |
|                                  | Post-build time                                                          | –   |              |
| Value Configuration Class        | Pre-compile time                                                         | X   | All Variants |
|                                  | Link time                                                                | –   |              |
|                                  | Post-build time                                                          | –   |              |
| Scope / Dependency               |                                                                          |     |              |

| Name                             | DemJ1939FreezeFrameClassRef [ECUC Dem 00835] _ _                         |     |              |
| -------------------------------- | ------------------------------------------------------------------------ | --- | ------------ |
| Description                      | These references define the links to a J1939 freeze frame class sampler. |     |              |
| Multiplicity                     | 0..1                                                                     |     |              |
| Type                             | Reference to DemJ1939FreezeFrameClass                                    |     |              |
| Post-Build Variant Multiplicity  | false                                                                    |     |              |
| Post-Build Variant Value         | false                                                                    |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                         | X   | All Variants |
|                                  | Link time                                                                | –   |              |
|                                  | Post-build time                                                          | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemJ1939DTC_J1939NodeRef [ECUC_Dem_00819]
Description
Reference to a J1939 Node
Multiplicity
0..1
Type
Reference to DemJ1939Node
Post-Build Variant
Multiplicity
true
Post-Build Variant
Value
true
Multiplicity
Conﬁguration Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
Name
DemJ1939ExpandedFreezeFrameClassRef [ECUC_Dem_00834]
Description
These references deﬁne the links to a J1939 freeze frame class
sampler.
Multiplicity
0..1
Type
Reference to DemJ1939FreezeFrameClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
Name
DemJ1939FreezeFrameClassRef [ECUC_Dem_00835]
Description
These references deﬁne the links to a J1939 freeze frame class
sampler.
Multiplicity
0..1
Type
Reference to DemJ1939FreezeFrameClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
419 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 420 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        |                  |     |              |

| Name                             | DemMaxNumberFreezeFrameRecords [ECUC Dem 00605] _ _                                                                                                                                                                                                                                                           |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This parameter defines the number of according freeze frame records, which can maximal be stored for this event. Therefore all these freeze frame records have the same freeze frame class. This parameter is only required for calculated record numeration (refer to DemTypeOfFreezeFrameRecordNumeration). |     |              |
| Multiplicity                     | 0..1                                                                                                                                                                                                                                                                                                          |     |              |
| Type                             | EcucIntegerParamDef                                                                                                                                                                                                                                                                                           |     |              |
| Range                            | 0 .. 255                                                                                                                                                                                                                                                                                                      |     |              |
| Default Value                    |                                                                                                                                                                                                                                                                                                               |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                                                                                                                                                                         |     |              |
| Post-Build Variant Value         | false                                                                                                                                                                                                                                                                                                         |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                              | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                                                                                                     | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                                                                                               | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                                                                                                                                                              | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                                                                                                     | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                                                                                               | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemTypeOfFreezeFrameRecordNumeration = DEM FF RECNUM CALCULATED _ _ _                                                                                                                                                                                                                  |     |              |

| Name                             | DemMemoryDestinationRef [ECUC Dem 00890] _ _                                                                                                                                                                                                                                                                                    |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | The event destination assigns events to none, one or two origins. If no event destination is assigned to a specific event, the event is handled internally and is not visible externally to the Dcm. If more than one event destination is assigned to a specific event, the event can be present in the corresponding origins. |     |              |
| Multiplicity                     | 0..2                                                                                                                                                                                                                                                                                                                            |     |              |
| Type                             | Choice Reference to [DemMirrorMemory,DemPrimaryMemory,DemUserDefinedMemory]                                                                                                                                                                                                                                                     |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                                                                                                                                                                                           |     |              |
| Post-Build Variant Value         | false                                                                                                                                                                                                                                                                                                                           |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                                                | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                                                                                                                       | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                                                                                                                 | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
Name
DemMaxNumberFreezeFrameRecords [ECUC_Dem_00605]
Description
This parameter deﬁnes the number of according freeze frame records,
which can maximal be stored for this event. Therefore all these freeze
frame records have the same freeze frame class.
This parameter is only required for calculated record numeration (refer
to DemTypeOfFreezeFrameRecordNumeration).
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemTypeOfFreezeFrameRecordNumeration =
DEM_FF_RECNUM_CALCULATED
Name
DemMemoryDestinationRef [ECUC_Dem_00890]
Description
The event destination assigns events to none, one or two origins. If no
event destination is assigned to a speciﬁc event, the event is handled
internally and is not visible externally to the Dcm. If more than one
event destination is assigned to a speciﬁc event, the event can be
present in the corresponding origins.
Multiplicity
0..2
Type
Choice Reference to
[DemMirrorMemory,DemPrimaryMemory,DemUserDeﬁnedMemory]
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
420 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 421 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: ECU       |     |              |

| Name                             | DemWWHOBDFreezeFrameClassRef [ECUC Dem 00911] _ _                        |     |              |
| -------------------------------- | ------------------------------------------------------------------------ | --- | ------------ |
| Description                      | This reference defines the link to a WWH-OBD freeze frame class sampler. |     |              |
| Multiplicity                     | 0..1                                                                     |     |              |
| Type                             | Reference to DemFreezeFrameClass                                         |     |              |
| Post-Build Variant Multiplicity  | false                                                                    |     |              |
| Post-Build Variant Value         | false                                                                    |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                         | X   | All Variants |
|                                  | Link time                                                                | –   |              |
|                                  | Post-build time                                                          | –   |              |
| Value Configuration Class        | Pre-compile time                                                         | X   | All Variants |
|                                  | Link time                                                                | –   |              |
|                                  | Post-build time                                                          | –   |              |
| Scope / Dependency               | scope: local                                                             |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemWWHOBDFreezeFrameClassRef [ECUC_Dem_00911]
Description
This reference deﬁnes the link to a WWH-OBD freeze frame class
sampler.
Multiplicity
0..1
Type
Reference to DemFreezeFrameClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
421 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 422 -->

| DemConfigSet : EcucParamConfContainerDef | +subContainer | DemEventParameter : EcucParamConfContainerDef   |
| ---------------------------------------- | ------------- | ----------------------------------------------- |
|                                          |               | upperMultiplicity = 65535 lowerMultiplicity = 1 |

|               | DemDTC : EcucParamConfContainerDef              |
| ------------- | ----------------------------------------------- |
| +subContainer |                                                 |
|               |                                                 |
|               | upperMultiplicity = 65535 lowerMultiplicity = 0 |

|            | DemJ1939DTC_J1939NodeRef :EcucReferenceDef  |
| ---------- | ------------------------------------------- |
| +reference |                                             |
|            | upperMultiplicity = 1 lowerMultiplicity = 0 |

|            |            | DemExtendedDataClassRef :EcucReferenceDef                     |
| ---------- | ---------- | ------------------------------------------------------------- |
|            | +reference |                                                               |
| +parameter |            | upperMultiplicity = 1 lowerMultiplicity = 0                   |
|            |            | DemMaxNumberFreezeFrameRecords : EcucIntegerParamDef          |
|            | +parameter |                                                               |
|            |            | min = 0 max = 255 lowerMultiplicity = 0 upperMultiplicity = 1 |
| +reference |            |                                                               |
|            |            | DemFreezeFrameRecNumClassRef :EcucReferenceDef                |
|            | +reference |                                                               |
|            |            | lowerMultiplicity = 0 upperMultiplicity = 1                   |

|            | DemFreezeFrameClassRef :EcucReferenceDef    |
| ---------- | ------------------------------------------- |
| +reference |                                             |
|            | upperMultiplicity = 1 lowerMultiplicity = 0 |

|            | DemAgingCycleCounterThreshold :EcucIntegerParamDef            |
| ---------- | ------------------------------------------------------------- |
| +parameter | max = 256 min = 1 lowerMultiplicity = 0 upperMultiplicity = 1 |

|            | DemAgingCycleCounterThresholdForTFSLC : EcucIntegerParamDef   |
| ---------- | ------------------------------------------------------------- |
| +parameter | min = 1 max = 256 lowerMultiplicity = 0 upperMultiplicity = 1 |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
No Included Containers
DemEventParameter :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 1
DemDTCAttributes :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemConfigSet :
EcucParamConfContainerDef
DemDTCAttributesRef :EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 1
DemJ1939Node :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
DemJ1939DTC_J1939NodeRef :EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemDTC :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemExtendedDataClassRef :EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemMaxNumberFreezeFrameRecords :
EcucIntegerParamDef
min = 0
max = 255
lowerMultiplicity = 0
upperMultiplicity = 1
DemFreezeFrameRecNumClassRef :EcucReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemFreezeFrameClassRef :EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemAgingCycleCounterThreshold :EcucIntegerParamDef
max = 256
min = 1
lowerMultiplicity = 0
upperMultiplicity = 1
DemDTCRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemAgingCycleCounterThresholdForTFSLC :
EcucIntegerParamDef
min = 1
max = 256
lowerMultiplicity = 0
upperMultiplicity = 1
DemObdDTC :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemObdDTCRef :EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
+reference
+subContainer
+subContainer
+subContainer
+subContainer
+reference
+parameter
+destination
+subContainer
+reference
+destination
+reference
+parameter
+reference
+destination
+reference
+destination
+reference
+parameter
Figure 10.4: DTC attribute conﬁguration (part I)
422 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 423 -->

| DemDTCAttributes : EcucParamConfContainerDef    | +parameter |            | DemAgingAllowed :EcucBooleanParamDef |
| ----------------------------------------------- | ---------- | ---------- | ------------------------------------ |
|                                                 |            | +parameter |                                      |
| upperMultiplicity = 65535 lowerMultiplicity = 0 |            |            |                                      |

|            | DemDTCPriority :EcucIntegerParamDef |
| ---------- | ----------------------------------- |
| +parameter |                                     |
|            | max = 256 min = 1                   |

|            | DemAgingCycleRef :EcucReferenceDef          |
| ---------- | ------------------------------------------- |
| +reference |                                             |
|            | lowerMultiplicity = 0 upperMultiplicity = 1 |

|          | DEM_EVENT_SIGNIFICANCE_OCCURRENCE : |
| -------- | ----------------------------------- |
| +literal |                                     |
|          | EcucEnumerationLiteralDef           |

|           | r DemImmediateNvStorage :EcucBooleanParamDef |
| --------- | -------------------------------------------- |
| +paramete |                                              |
|           | lowerMultiplicity = 1 upperMultiplicity = 1  |

|            | DemEventMemoryEntryFdcThresholdStorageValue : EcucIntegerParamDef |
| ---------- | ----------------------------------------------------------------- |
| +parameter |                                                                   |
|            | max = 126 min = 1 lowerMultiplicity = 0 upperMultiplicity = 1     |

|             | DemUserDefinedMemory : EcucParamConfContainerDef |
| ----------- | ------------------------------------------------ |
| destination | lowerMultiplicity = 0 upperMultiplicity = 30     |

| +destination | DemMirrorMemory : EcucParamConfContainerDef |
| ------------ | ------------------------------------------- |
|              | lowerMultiplicity = 0 upperMultiplicity = 1 |

|            | DemJ1939ExpandedFreezeFrameClassRef : EcucReferenceDef |
| ---------- | ------------------------------------------------------ |
| +reference |                                                        |
|            | upperMultiplicity = 1 lowerMultiplicity = 0            |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemDTCAttributes :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemImmediateNvStorage :EcucBooleanParamDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemAgingAllowed :EcucBooleanParamDef
DemDTCPriority :EcucIntegerParamDef
max = 256
min = 1
DemAgingCycleRef :EcucReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemDTCSignificance :EcucEnumerationParamDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemEventMemoryEntryFdcThresholdStorageValue :
EcucIntegerParamDef
max = 126
min = 1
lowerMultiplicity = 0
upperMultiplicity = 1
DemMemoryDestinationRef :EcucChoiceReferenceDef
lowerMultiplicity = 0
upperMultiplicity = 2
DemJ1939FreezeFrameClassRef :EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemJ1939ExpandedFreezeFrameClassRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DEM_EVENT_SIGNIFICANCE_FAULT :
EcucEnumerationLiteralDef
DEM_EVENT_SIGNIFICANCE_OCCURRENCE :
EcucEnumerationLiteralDef
DemUserDefinedMemory :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = 30
DemPrimaryMemory :
EcucParamConfContainerDef
lowerMultiplicity = 1
upperMultiplicity = 1
DemMirrorMemory :
EcucParamConfContainerDef
lowerMultiplicity = 0
upperMultiplicity = 1
DemWWHOBDFreezeFrameClassRef :
EcucReferenceDef
upperMultiplicity = 1
lowerMultiplicity = 0
DemFreezeFrameClass :
EcucParamConfContainerDef
upperMultiplicity = 65535
lowerMultiplicity = 0
DemJ1939FreezeFrameClass :
EcucParamConfContainerDef
upperMultiplicity = 255
lowerMultiplicity = 0
+reference
+destination
+destination
+parameter
+reference
+reference
+parameter
+destination
+parameter
+destination
+parameter
+parameter
+reference
+literal
+literal
+destination
+destination
+parameter
Figure 10.5: DTC attribute conﬁguration (part II)
423 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 424 -->

| SWS Item                 | [ECUC Dem 00661] _ _                                               |
| ------------------------ | ------------------------------------------------------------------ |
| Container Name           | DemEventParameter                                                  |
| Description              | This container contains the configuration (parameters) for events. |
| Configuration Parameters |                                                                    |

| Name                             | DemComponentClassRef [ECUC Dem 00908] _ _ |     |              |
| -------------------------------- | ----------------------------------------- | --- | ------------ |
| Description                      | Reference to the monitored component.     |     |              |
| Multiplicity                     | 0..1                                      |     |              |
| Type                             | Reference to DemComponent                 |     |              |
| Post-Build Variant Multiplicity  | false                                     |     |              |
| Post-Build Variant Value         | false                                     |     |              |
| Multiplicity Configuration Class | Pre-compile time                          | X   | All Variants |
|                                  | Link time                                 | –   |              |
|                                  | Post-build time                           | –   |              |
| Value Configuration Class        | Pre-compile time                          | X   | All Variants |
|                                  | Link time                                 | –   |              |
|                                  | Post-build time                           | –   |              |
| Scope / Dependency               | scope: local                              |     |              |

| Name                             | DemComponentPriority [ECUC Dem 00909] _ _                                         |     |              |
| -------------------------------- | --------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Specifies the priority within the component. A lower value means higher priority. |     |              |
| Multiplicity                     | 0..1                                                                              |     |              |
| Type                             | EcucIntegerParamDef                                                               |     |              |
| Range                            | 0 .. 255                                                                          |     |              |
| Default Value                    |                                                                                   |     |              |
| Post-Build Variant Multiplicity  | false                                                                             |     |              |
| Post-Build Variant Value         | false                                                                             |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                  | X   | All Variants |
|                                  | Link time                                                                         | –   |              |
|                                  | Post-build time                                                                   | –   |              |
| Value Configuration Class        | Pre-compile time                                                                  | X   | All Variants |
|                                  | Link time                                                                         | –   |              |
|                                  | Post-build time                                                                   | –   |              |
| Scope / Dependency               | scope: local                                                                      |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
10.2.29
DemEventParameter
DemEventParameter
SWS Item
[ECUC_Dem_00661]
Container Name
DemEventParameter
Description
This container contains the conﬁguration (parameters) for events.
Conﬁguration Parameters
Name
DemComponentClassRef [ECUC_Dem_00908]
Description
Reference to the monitored component.
Multiplicity
0..1
Type
Reference to DemComponent
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemComponentPriority [ECUC_Dem_00909]
Description
Speciﬁes the priority within the component. A lower value means
higher priority.
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
424 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 425 -->

| Name                             | DemDTCRef [ECUC Dem 00888] _ _                                                                                                                                                                                                                                                                                                                                                                  |     |              |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This parameter defines the DTC configuration (typically Uds) associated with the diagnostic event. It is allowed to have events without a DTC (e.g. for ECU-internal events triggering safety reactions without being reported via diagnostic communication). The same DemDTCAttributes can be used from several events, to combine these (refer to chapter "Combination of diagnostic event"). |     |              |
| Multiplicity                     | 0..1                                                                                                                                                                                                                                                                                                                                                                                            |     |              |
| Type                             | Reference to DemDTC                                                                                                                                                                                                                                                                                                                                                                             |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                                                                                                                                                                                                                                                           |     |              |
| Post-Build Variant Value         | false                                                                                                                                                                                                                                                                                                                                                                                           |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                                                                                                                | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                                                                                                                                                                                       | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                                                                                                                                                                                 | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                                                                                                                                                                                                                                                | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                                                                                                                                                                                       | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                                                                                                                                                                                 | –   |              |
| Scope / Dependency               |                                                                                                                                                                                                                                                                                                                                                                                                 |     |              |

| Name                             | DemEnableConditionGroupRef [ECUC Dem 00746] _ _ |     |              |
| -------------------------------- | ----------------------------------------------- | --- | ------------ |
| Description                      | References an enable condition group.           |     |              |
| Multiplicity                     | 0..1                                            |     |              |
| Type                             | Reference to DemEnableConditionGroup            |     |              |
| Post-Build Variant Multiplicity  | false                                           |     |              |
| Post-Build Variant Value         | false                                           |     |              |
| Multiplicity Configuration Class | Pre-compile time                                | X   | All Variants |
|                                  | Link time                                       | –   |              |
|                                  | Post-build time                                 | –   |              |
| Value Configuration Class        | Pre-compile time                                | X   | All Variants |
|                                  | Link time                                       | –   |              |
|                                  | Post-build time                                 | –   |              |
| Scope / Dependency               | scope: ECU                                      |     |              |

| Name          | DemEventAvailable [ECUC Dem 00792] _ _                                                                                                                    |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Description   | This parameter configures an Event as unavailable. It is treated by Dem as if it does not exist. true = Event is available false = Event is not available |
| Multiplicity  | 1                                                                                                                                                         |
| Type          | EcucBooleanParamDef                                                                                                                                       |
| Default Value |                                                                                                                                                           |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemDTCRef [ECUC_Dem_00888]
Description
This parameter deﬁnes the DTC conﬁguration (typically Uds)
associated with the diagnostic event.
It is allowed to have events without a DTC (e.g. for ECU-internal events
triggering safety reactions without being reported via diagnostic
communication). The same DemDTCAttributes can be used from
several events, to combine these (refer to chapter "Combination of
diagnostic event").
Multiplicity
0..1
Type
Reference to DemDTC
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
Name
DemEnableConditionGroupRef [ECUC_Dem_00746]
Description
References an enable condition group.
Multiplicity
0..1
Type
Reference to DemEnableConditionGroup
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemEventAvailable [ECUC_Dem_00792]
Description
This parameter conﬁgures an Event as unavailable. It is treated by
Dem as if it does not exist. true = Event is available false = Event is not
available
Multiplicity
Type
EcucBooleanParamDef
Default Value
425 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 426 -->

| Post-Build Variant Value  | true             |     |                     |
| ------------------------- | ---------------- | --- | ------------------- |
| Value Configuration Class | Pre-compile time | X   | VARIANT-PRE-COMPILE |
|                           | Link time        | –   |                     |
|                           | Post-build time  | X   | VARIANT-POST-BUILD  |
| Scope / Dependency        | scope: ECU       |     |                     |

| Name                             | DemEventFailureCycleCounterThreshold [ECUC Dem 00753] _ _                                                                                                          |     |                     |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------------- |
| Description                      | Defines the number of failure cycles for the event based fault confirmation. If this parameter is enabled, fault confirmation of the event is enabled accordingly. |     |                     |
| Multiplicity                     | 1                                                                                                                                                                  |     |                     |
| Type                             | EcucIntegerParamDef                                                                                                                                                |     |                     |
| Range                            | 0 .. 255                                                                                                                                                           |     |                     |
| Default Value                    | 0                                                                                                                                                                  |     |                     |
| Post-Build Variant Multiplicity  | true                                                                                                                                                               |     |                     |
| Post-Build Variant Value         | true                                                                                                                                                               |     |                     |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                   | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                                                                                                                                          | –   |                     |
|                                  | Post-build time                                                                                                                                                    | X   | VARIANT-POST-BUILD  |
| Value Configuration Class        | Pre-compile time                                                                                                                                                   | X   | VARIANT-PRE-COMPILE |
|                                  | Link time                                                                                                                                                          | –   |                     |
|                                  | Post-build time                                                                                                                                                    | X   | VARIANT-POST-BUILD  |
| Scope / Dependency               | scope: ECU                                                                                                                                                         |     |                     |

| Name                      | DemEventId [ECUC Dem 00659] _ _                                                                                                                                                                                                                                          |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description               | Unique identifier of a diagnostic event. This parameter should not be changeable by user, because the Id should be generated by Dem itself to prevent gaps and multiple use of an Id. The events should be sequentially ordered beginning with 1 and no gaps in between. |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                        |     |              |
| Type                      | EcucIntegerParamDef (Symbolic Name generated for this parameter)                                                                                                                                                                                                         |     |              |
| Range                     | 1 .. 65535                                                                                                                                                                                                                                                               |     |              |
| Default Value             |                                                                                                                                                                                                                                                                          |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                    |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                         | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                          | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                                                                                               |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Post-Build Variant
Value
true
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
scope: ECU
Name
DemEventFailureCycleCounterThreshold [ECUC_Dem_00753]
Description
Deﬁnes the number of failure cycles for the event based fault
conﬁrmation. If this parameter is enabled, fault conﬁrmation of the
event is enabled accordingly.
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Multiplicity
true
Post-Build Variant
Value
true
Multiplicity
Conﬁguration Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
scope: ECU
Name
DemEventId [ECUC_Dem_00659]
Description
Unique identiﬁer of a diagnostic event.
This parameter should not be changeable by user, because the Id
should be generated by Dem itself to prevent gaps and multiple use of
an Id. The events should be sequentially ordered beginning with 1 and
no gaps in between.
Multiplicity
Type
EcucIntegerParamDef (Symbolic Name generated for this parameter)
Range
1 .. 65535
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
426 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 427 -->

| Name                      | DemEventKind [ECUC Dem 00660] _ _                                                                                                                                                   |                                         |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ------------ |
| Description               | This parameter is used to distinguish between SW-C and BSW events. SW-C events are reported by Dem SetEventStatus API and BSW _ events are reported by Dem ReportErrorStatus API. _ |                                         |              |
| Multiplicity              | 1                                                                                                                                                                                   |                                         |              |
| Type                      | EcucEnumerationParamDef                                                                                                                                                             |                                         |              |
| Range                     | DEM EVENT KIND BSW _ _ _                                                                                                                                                            | The event is a assigned to a BSW module |              |
|                           | DEM EVENT KIND SWC The event is a assigned to a SW-C _ _ _ false                                                                                                                    |                                         |              |
| Post-Build Variant Value  |                                                                                                                                                                                     |                                         |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                    | X                                       | All Variants |
|                           | Link time                                                                                                                                                                           | –                                       |              |
|                           | Post-build time                                                                                                                                                                     | –                                       |              |
| Scope / Dependency        |                                                                                                                                                                                     |                                         |              |

| Name                      | DemFFPrestorageSupported [ECUC Dem 00671] _ _                                                                                                                    |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | If this parameter is set to true, then the Prestorage of FreezeFrames is supported by the assigned event. This parameter is useful to calculate the buffer size. |     |              |
| Multiplicity              | 1                                                                                                                                                                |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                              |     |              |
| Default Value             |                                                                                                                                                                  |     |              |
| Post-Build Variant Value  | false                                                                                                                                                            |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                 | X   | All Variants |
|                           | Link time                                                                                                                                                        | –   |              |
|                           | Post-build time                                                                                                                                                  | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                       |     |              |

| Name                             | DemOBDGroupingAssociativeEventsRef [ECUC Dem 00839] _ _                                                                                                                                                                                          |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description                      | This parameter defines a reference which points to a representative event of one group of associate events. The "reverence event" must refer to it self. Note: One event is only allowed to be reverenced to only one group of associate events. |     |              |
| Multiplicity                     | 0..1                                                                                                                                                                                                                                             |     |              |
| Type                             | Reference to DemEventParameter                                                                                                                                                                                                                   |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                                                                                                            |     |              |
| Post-Build Variant Value         | false                                                                                                                                                                                                                                            |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                                                                                 | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                                        | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                                  | –   |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemEventKind [ECUC_Dem_00660]
Description
This parameter is used to distinguish between SW-C and BSW events.
SW-C events are reported by Dem_SetEventStatus API and BSW
events are reported by Dem_ReportErrorStatus API.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_EVENT_KIND_BSW
The event is a assigned to a BSW
module
DEM_EVENT_KIND_SWC
The event is a assigned to a SW-C
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
Name
DemFFPrestorageSupported [ECUC_Dem_00671]
Description
If this parameter is set to true, then the Prestorage of FreezeFrames is
supported by the assigned event. This parameter is useful to calculate
the buffer size.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemOBDGroupingAssociativeEventsRef [ECUC_Dem_00839]
Description
This parameter deﬁnes a reference which points to a representative
event of one group of associate events. The "reverence event" must
refer to it self. Note: One event is only allowed to be reverenced to only
one group of associate events.
Multiplicity
0..1
Type
Reference to DemEventParameter
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
427 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 428 -->

| Value Configuration Class | Pre-compile time                                                                              | X   | All Variants |
| ------------------------- | --------------------------------------------------------------------------------------------- | --- | ------------ |
|                           | Link time                                                                                     | –   |              |
|                           | Post-build time                                                                               | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _ |     |              |

| Name                      | DemOperationCycleRef [ECUC Dem 00702] _ _                                    |     |              |
| ------------------------- | ---------------------------------------------------------------------------- | --- | ------------ |
| Description               | Kind of operation cycle for the event (e.g. power cycle, driving cycle, ...) |     |              |
| Multiplicity              | 1                                                                            |     |              |
| Type                      | Reference to DemOperationCycle                                               |     |              |
| Post-Build Variant Value  | false                                                                        |     |              |
| Value Configuration Class | Pre-compile time                                                             | X   | All Variants |
|                           | Link time                                                                    | –   |              |
|                           | Post-build time                                                              | –   |              |
| Scope / Dependency        | scope: ECU                                                                   |     |              |

| Name                             | DemReportBehavior [ECUC Dem 00894] _ _                                                                                                                                                                                |                                                                    |              |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ | ------------ |
| Description                      | Indicates the reporting behavior of the BSW Module (DemEventKind == DEM EVENT KIND BSW) in order to determine the size of the _ _ _ reporting queue. If the parameter is not defined it means REPORT BEFORE INIT. _ _ |                                                                    |              |
| Multiplicity                     | 0..1                                                                                                                                                                                                                  |                                                                    |              |
| Type                             | EcucEnumerationParamDef                                                                                                                                                                                               |                                                                    |              |
| Range                            | REPORT AFTER INIT _ _                                                                                                                                                                                                 | Indicates that the Event will not be reported before Dem Init(). _ |              |
|                                  | REPORT BEFORE INIT _ _                                                                                                                                                                                                | Indicates that the Event may be reported before Dem Init(). _      |              |
| Default Value                    | REPORT BEFORE INIT _ _                                                                                                                                                                                                |                                                                    |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                                                                                 |                                                                    |              |
| Post-Build Variant Value         | false                                                                                                                                                                                                                 |                                                                    |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                                                      | X                                                                  | All Variants |
|                                  | Link time                                                                                                                                                                                                             | –                                                                  |              |
|                                  | Post-build time                                                                                                                                                                                                       | –                                                                  |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                                                                      | X                                                                  | All Variants |
|                                  | Link time                                                                                                                                                                                                             | –                                                                  |              |
|                                  | Post-build time                                                                                                                                                                                                       | –                                                                  |              |
| Scope / Dependency               | scope: local dependency: DemEventKind == DEM EVENT KIND BSW _ _ _                                                                                                                                                     |                                                                    |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemOperationCycleRef [ECUC_Dem_00702]
Description
Kind of operation cycle for the event (e.g. power cycle, driving cycle, ...)
Multiplicity
Type
Reference to DemOperationCycle
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemReportBehavior [ECUC_Dem_00894]
Description
Indicates the reporting behavior of the BSW Module (DemEventKind
== DEM_EVENT_KIND_BSW) in order to determine the size of the
reporting queue.
If the parameter is not deﬁned it means REPORT_BEFORE_INIT.
Multiplicity
0..1
Type
EcucEnumerationParamDef
Range
REPORT_AFTER_INIT
Indicates that the Event will not be
reported before Dem_Init().
REPORT_BEFORE_INIT
Indicates that the Event may be
reported before Dem_Init().
Default Value
REPORT_BEFORE_INIT
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
dependency: DemEventKind == DEM_EVENT_KIND_BSW
428 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 429 -->

| Name                             | DemStorageConditionGroupRef [ECUC Dem 00769] _ _ |     |              |
| -------------------------------- | ------------------------------------------------ | --- | ------------ |
| Description                      | References a storage condition group.            |     |              |
| Multiplicity                     | 0..1                                             |     |              |
| Type                             | Reference to DemStorageConditionGroup            |     |              |
| Post-Build Variant Multiplicity  | false                                            |     |              |
| Post-Build Variant Value         | false                                            |     |              |
| Multiplicity Configuration Class | Pre-compile time                                 | X   | All Variants |
|                                  | Link time                                        | –   |              |
|                                  | Post-build time                                  | –   |              |
| Value Configuration Class        | Pre-compile time                                 | X   | All Variants |
|                                  | Link time                                        | –   |              |
|                                  | Post-build time                                  | –   |              |
| Scope / Dependency               | scope: ECU                                       |     |              |

| Included Containers           |              |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ----------------------------- | ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name                | Multiplicity | Scope / Dependency                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| DemCallbackClearEvent Allowed | 0..1         | The presence of this container indicates that the Dem has access to a "ClearEventAllowed" callback. In case there is a DemCallbackClearEventAllowedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackClearEventAllowedFnc, the Dem will have an R-Port requiring the interface CallbackClearEventAllowed whose name is generated by using the unique callback-prefix followed by the event name. |
| DemCallbackEventData Changed  | 0..1         | The presence of this container indicates that the Dem has access to an "EventDataChanged" callback. In case there is a DemCallbackEventDataChangedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackEventDataChangedFnc, the Dem will have an R-Port requiring the interface CallbackEventDataChanged whose name is generated by using the unique callback-prefix followed by the event name.    |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemStorageConditionGroupRef [ECUC_Dem_00769]
Description
References a storage condition group.
Multiplicity
0..1
Type
Reference to DemStorageConditionGroup
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemCallbackClearEvent
Allowed
0..1
The presence of this container indicates that the Dem
has access to a "ClearEventAllowed" callback.
In case there is a DemCallbackClearEventAllowedFnc,
this parameter deﬁnes the name of the function that the
Dem will call.
In case there is no DemCallbackClearEventAllowedFnc,
the Dem will have an R-Port requiring the interface
CallbackClearEventAllowed whose name is generated
by using the unique callback-preﬁx followed by the event
name.
DemCallbackEventData
Changed
0..1
The presence of this container indicates that the Dem
has access to an "EventDataChanged" callback.
In case there is a DemCallbackEventDataChangedFnc,
this parameter deﬁnes the name of the function that the
Dem will call.
In case there is no DemCallbackEventDataChangedFnc,
the Dem will have an R-Port requiring the interface
CallbackEventDataChanged whose name is generated
by using the unique callback-preﬁx followed by the event
name.
429 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 430 -->

| DemCallbackEventStatus Changed | 0..*   | The presence of this container indicates, that the Dem has access to an "EventStatusChanged" callback, which the Dem will call to notify other components about the change in the status of an event. In case there is a DemCallbackEvenStatusChangedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackEvenStatusChangedFnc, the Dem will have an R-Port requiring the interface CallbackEventStatusChanged, whose name is generated by using the unique callback-prefix followed by the event name. |
| ------------------------------ | ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| DemCallbackInitMForE           | 0..1   | The presence of this container indicates, that the Dem has access to an "InitMonitorForEvent" callback, which the Dem will call to initialize a monitor. In case the container has a DemCallbackInitMForEFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackInitMForEFnc, the Dem will have an R-Port requiring the interface CallbackInitMonitorForEvent, whose name is generated by using the unique callback-prefix followed by the event name.                                                    |
| DemDebounceAlgorithm Class     | 1      | Debounce algorithm class: counter based, time based, or monitor internal.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| DemIndicatorAttribute          | 0..255 | This container contains the event specific configuration of Indicators.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

| SWS Item                 | [ECUC Dem 00681] _ _                                                    |
| ------------------------ | ----------------------------------------------------------------------- |
| Container Name           | DemIndicatorAttribute                                                   |
| Description              | This container contains the event specific configuration of Indicators. |
| Configuration Parameters |                                                                         |

| Name         | DemIndicatorBehaviour [ECUC Dem 00682] _ _ |                                                                                |
| ------------ | ------------------------------------------ | ------------------------------------------------------------------------------ |
| Description  | Behaviour of the linked indicator          |                                                                                |
| Multiplicity | 1                                          |                                                                                |
| Type         | EcucEnumerationParamDef                    |                                                                                |
| Range        | DEM INDICATOR BLINK _ _ ING                | The indicator blinks when the event has status FAILED Not relevant with J1939. |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemCallbackEventStatus
Changed
0..*
The presence of this container indicates, that the Dem
has access to an "EventStatusChanged" callback, which
the Dem will call to notify other components about the
change in the status of an event.
In case there is a DemCallbackEvenStatusChangedFnc,
this parameter deﬁnes the name of the function that the
Dem will call.
In case there is no
DemCallbackEvenStatusChangedFnc, the Dem will
have an R-Port requiring the interface
CallbackEventStatusChanged, whose name is
generated by using the unique callback-preﬁx followed
by the event name.
DemCallbackInitMForE
0..1
The presence of this container indicates, that the Dem
has access to an "InitMonitorForEvent" callback, which
the Dem will call to initialize a monitor.
In case the container has a DemCallbackInitMForEFnc,
this parameter deﬁnes the name of the function that the
Dem will call.
In case there is no DemCallbackInitMForEFnc, the Dem
will have an R-Port requiring the interface
CallbackInitMonitorForEvent, whose name is generated
by using the unique callback-preﬁx followed by the event
name.
DemDebounceAlgorithm
Class
Debounce algorithm class: counter based, time based,
or monitor internal.
DemIndicatorAttribute
0..255
This container contains the event speciﬁc conﬁguration
of Indicators.
10.2.30
DemIndicatorAttribute
DemIndicatorAttribute
SWS Item
[ECUC_Dem_00681]
Container Name
DemIndicatorAttribute
Description
This container contains the event speciﬁc conﬁguration of Indicators.
Conﬁguration Parameters
Name
DemIndicatorBehaviour [ECUC_Dem_00682]
Description
Behaviour of the linked indicator
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_INDICATOR_BLINK
ING
The indicator blinks when the event
has status FAILED
Not relevant with J1939.
430 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 431 -->

|                           | DEM INDICATOR BLINK _ _ CONT _                                                         | The indicator is active and blinks when the event has status FAILED Not relevant with J1939. |                     |
| ------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | ------------------- |
|                           | DEM INDICATOR CONTI _ _ NUOUS                                                          | The indicator is active when the even has status FAILED                                      |                     |
|                           | DEM INDICATOR FAST _ _ _ FLASH                                                         | Flash Indicator Lamp should be set to ’Fast Flash’                                           |                     |
|                           | DEM INDICATOR SLOW Flash Indicator Lamp should be set to _ _ FLASH ’Slow Flash’ _ true |                                                                                              |                     |
| Post-Build Variant Value  |                                                                                        |                                                                                              |                     |
| Value Configuration Class | Pre-compile time                                                                       | X                                                                                            | VARIANT-PRE-COMPILE |
|                           | Link time                                                                              | –                                                                                            |                     |
|                           | Post-build time                                                                        | X                                                                                            | VARIANT-POST-BUILD  |
| Scope / Dependency        | scope: ECU                                                                             |                                                                                              |                     |

| Name                             | DemIndicatorFailureCycleCounterThreshold [ECUC Dem 00750] _ _            |     |              |
| -------------------------------- | ------------------------------------------------------------------------ | --- | ------------ |
| Description                      | Defines the number of failure cycles for the WarningIndicatorOnCriteria. |     |              |
| Multiplicity                     | 0..1                                                                     |     |              |
| Type                             | EcucIntegerParamDef                                                      |     |              |
| Range                            | 0 .. 255                                                                 |     |              |
| Default Value                    |                                                                          |     |              |
| Post-Build Variant Multiplicity  | false                                                                    |     |              |
| Post-Build Variant Value         | false                                                                    |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                         | X   | All Variants |
|                                  | Link time                                                                | –   |              |
|                                  | Post-build time                                                          | –   |              |
| Value Configuration Class        | Pre-compile time                                                         | X   | All Variants |
|                                  | Link time                                                                | –   |              |
|                                  | Post-build time                                                          | –   |              |
| Scope / Dependency               | scope: ECU                                                               |     |              |

| Name                     | DemIndicatorHealingCycleCounterThreshold [ECUC Dem 00748] _ _             |     |
| ------------------------ | ------------------------------------------------------------------------- | --- |
| Description              | Defines the number of healing cycles for the WarningIndicatorOffCriteria. |     |
| Multiplicity             | 1                                                                         |     |
| Type                     | EcucIntegerParamDef                                                       |     |
| Range                    | 0 .. 255                                                                  |     |
| Default Value            |                                                                           |     |
| Post-Build Variant Value | false                                                                     |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DEM_INDICATOR_BLINK
_CONT
The indicator is active and blinks when
the event has status FAILED
Not relevant with J1939.
DEM_INDICATOR_CONTI
NUOUS
The indicator is active when the even
has status FAILED
DEM_INDICATOR_FAST_
FLASH
Flash Indicator Lamp should be set to
’Fast Flash’
DEM_INDICATOR_SLOW
_FLASH
Flash Indicator Lamp should be set to
’Slow Flash’
Post-Build Variant
Value
true
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
scope: ECU
Name
DemIndicatorFailureCycleCounterThreshold [ECUC_Dem_00750]
Description
Deﬁnes the number of failure cycles for the
WarningIndicatorOnCriteria.
Multiplicity
0..1
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemIndicatorHealingCycleCounterThreshold [ECUC_Dem_00748]
Description
Deﬁnes the number of healing cycles for the
WarningIndicatorOffCriteria.
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Value
false
431 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 432 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: ECU       |     |              |

| Name                      | DemIndicatorRef [ECUC Dem 00687] _ _ |     |              |
| ------------------------- | ------------------------------------ | --- | ------------ |
| Description               | Reference to the used indicator.     |     |              |
| Multiplicity              | 1                                    |     |              |
| Type                      | Reference to DemIndicator            |     |              |
| Post-Build Variant Value  | false                                |     |              |
| Value Configuration Class | Pre-compile time                     | X   | All Variants |
|                           | Link time                            | –   |              |
|                           | Post-build time                      | –   |              |
| Scope / Dependency        | scope: ECU                           |     |              |

| SWS Item                 | [ECUC Dem 00604] _ _                                                      |
| ------------------------ | ------------------------------------------------------------------------- |
| Container Name           | DemDebounceAlgorithmClass                                                 |
| Description              | Debounce algorithm class: counter based, time based, or monitor internal. |
| Configuration Parameters |                                                                           |

| Container Choices           |              |                                                                                         |
| --------------------------- | ------------ | --------------------------------------------------------------------------------------- |
| Container Name              | Multiplicity | Scope / Dependency                                                                      |
| DemDebounceCounter Based    | 0..1         | This container contains the configuration (parameters) for counter based debouncing.    |
| DemDebounceMonitor Internal | 0..1         | This container contains the configuration (parameters) for monitor internal debouncing. |
| DemDebounceTimeBase         | 0..1         | This container contains the configuration (parameters) for time based debouncing.       |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemIndicatorRef [ECUC_Dem_00687]
Description
Reference to the used indicator.
Multiplicity
Type
Reference to DemIndicator
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.31
DemDebounceAlgorithmClass
DemDebounceAlgorithmClass
SWS Item
[ECUC_Dem_00604]
Container Name
DemDebounceAlgorithmClass
Description
Debounce algorithm class: counter based, time based, or monitor
internal.
Conﬁguration Parameters
Container Choices
Container Name
Multiplicity
Scope / Dependency
DemDebounceCounter
Based
0..1
This container contains the conﬁguration (parameters)
for counter based debouncing.
DemDebounceMonitor
Internal
0..1
This container contains the conﬁguration (parameters)
for monitor internal debouncing.
DemDebounceTimeBase
0..1
This container contains the conﬁguration (parameters)
for time based debouncing.
10.2.32
DemDebounceCounterBased
DemDebounceCounterBased
SWS Item
[ECUC_Dem_00711]
432 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 433 -->

| Container Name           | DemDebounceCounterBased                                                              |
| ------------------------ | ------------------------------------------------------------------------------------ |
| Description              | This container contains the configuration (parameters) for counter based debouncing. |
| Configuration Parameters |                                                                                      |

| Name                      | DemDebounceCounterBasedClassRef [ECUC Dem 00883] _ _                                                         |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description               | This reference selects the DemDebounceCounterBasedClass applied for the debouncing of the DemEventParameter. |     |              |
| Multiplicity              | 1                                                                                                            |     |              |
| Type                      | Reference to DemDebounceCounterBasedClass                                                                    |     |              |
| Post-Build Variant Value  | false                                                                                                        |     |              |
| Value Configuration Class | Pre-compile time                                                                                             | X   | All Variants |
|                           | Link time                                                                                                    | –   |              |
|                           | Post-build time                                                                                              | –   |              |
| Scope / Dependency        |                                                                                                              |     |              |

| SWS Item                 | [ECUC Dem 00881] _ _                                                      |
| ------------------------ | ------------------------------------------------------------------------- |
| Container Name           | DemDebounceCounterBasedClass                                              |
| Description              | This container contains the configuration of Debounce Counter Based Class |
| Configuration Parameters |                                                                           |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Container Name
DemDebounceCounterBased
Description
This container contains the conﬁguration (parameters) for counter
based debouncing.
Conﬁguration Parameters
Name
DemDebounceCounterBasedClassRef [ECUC_Dem_00883]
Description
This reference selects the DemDebounceCounterBasedClass applied
for the debouncing of the DemEventParameter.
Multiplicity
Type
Reference to DemDebounceCounterBasedClass
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
No Included Containers
10.2.33
DemDebounceCounterBasedClass
DemDebounceCounterBasedClass
SWS Item
[ECUC_Dem_00881]
Container Name
DemDebounceCounterBasedClass
Description
This container contains the conﬁguration of Debounce Counter Based
Class
Conﬁguration Parameters
433 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 434 -->

| Name                      | DemDebounceBehavior [ECUC Dem 00786] _ _                                                                                                                                                                                                                                         |                                                                                                                                                                                                                                                                                                                                                                                                             |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| Description               | This parameter defines how the event debounce algorithm will behave, if a related enable condition is not fulfilled or ControlDTCSetting of the related event is disabled.                                                                                                       |                                                                                                                                                                                                                                                                                                                                                                                                             |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                             |              |
| Type                      | EcucEnumerationParamDef                                                                                                                                                                                                                                                          |                                                                                                                                                                                                                                                                                                                                                                                                             |              |
| Range                     | DEM DEBOUNCE FREE _ _ ZE                                                                                                                                                                                                                                                         | The event debounce counter will be frozen with the current value and will not change while a related enable condition is not fulfilled or ControlDTCSetting of the related event is disabled. After all related enable conditions are fulfilled and ControlDTCSetting of the related event is enabled again, the event qualification will continue with the next report of the event (i.e. SetEventStatus). |              |
|                           | DEM DEBOUNCE RESE The event debounce counter will be _ _ T reset to initial value if a related enable condition is not fulfilled or ControlDTCSetting of the related event is disabled. The qualification of the event will be restarted with the next valid event report. false |                                                                                                                                                                                                                                                                                                                                                                                                             |              |
| Post-Build Variant Value  |                                                                                                                                                                                                                                                                                  |                                                                                                                                                                                                                                                                                                                                                                                                             |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                 | X                                                                                                                                                                                                                                                                                                                                                                                                           | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                        | –                                                                                                                                                                                                                                                                                                                                                                                                           |              |
|                           | Post-build time                                                                                                                                                                                                                                                                  | –                                                                                                                                                                                                                                                                                                                                                                                                           |              |
| Scope / Dependency        | scope: local                                                                                                                                                                                                                                                                     |                                                                                                                                                                                                                                                                                                                                                                                                             |              |

| Name                      | DemDebounceCounterDecrementStepSize [ECUC Dem 00635] _ _                               |     |              |
| ------------------------- | -------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines the step size for decrementation of the internal debounce counter (PREPASSED). |     |              |
| Multiplicity              | 1                                                                                      |     |              |
| Type                      | EcucIntegerParamDef                                                                    |     |              |
| Range                     | 1 .. 32768                                                                             |     |              |
| Default Value             |                                                                                        |     |              |
| Post-Build Variant Value  | false                                                                                  |     |              |
| Value Configuration Class | Pre-compile time                                                                       | X   | All Variants |
|                           | Link time                                                                              | –   |              |
|                           | Post-build time                                                                        | –   |              |
| Scope / Dependency        | scope: ECU                                                                             |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemDebounceBehavior [ECUC_Dem_00786]
Description
This parameter deﬁnes how the event debounce algorithm will behave,
if a related enable condition is not fulﬁlled or ControlDTCSetting of the
related event is disabled.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_DEBOUNCE_FREE
ZE
The event debounce counter will be
frozen with the current value and will
not change while a related enable
condition is not fulﬁlled or
ControlDTCSetting of the related event
is disabled. After all related enable
conditions are fulﬁlled and
ControlDTCSetting of the related event
is enabled again, the event qualiﬁcation
will continue with the next report of the
event (i.e. SetEventStatus).
DEM_DEBOUNCE_RESE
T
The event debounce counter will be
reset to initial value if a related enable
condition is not fulﬁlled or
ControlDTCSetting of the related event
is disabled. The qualiﬁcation of the
event will be restarted with the next
valid event report.
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemDebounceCounterDecrementStepSize [ECUC_Dem_00635]
Description
Deﬁnes the step size for decrementation of the internal debounce
counter (PREPASSED).
Multiplicity
Type
EcucIntegerParamDef
Range
1 .. 32768
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
434 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 435 -->

| Name                      | DemDebounceCounterFailedThreshold [ECUC Dem 00618] _ _                                 |     |              |
| ------------------------- | -------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines the value of the internal debounce counter, which indicates the failed status. |     |              |
| Multiplicity              | 1                                                                                      |     |              |
| Type                      | EcucIntegerParamDef                                                                    |     |              |
| Range                     | 1 .. 32767                                                                             |     |              |
| Default Value             |                                                                                        |     |              |
| Post-Build Variant Value  | false                                                                                  |     |              |
| Value Configuration Class | Pre-compile time                                                                       | X   | All Variants |
|                           | Link time                                                                              | –   |              |
|                           | Post-build time                                                                        | –   |              |
| Scope / Dependency        | scope: ECU                                                                             |     |              |

| Name                      | DemDebounceCounterIncrementStepSize [ECUC Dem 00637] _ _                               |     |              |
| ------------------------- | -------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines the step size for incrementation of the internal debounce counter (PREFAILED). |     |              |
| Multiplicity              | 1                                                                                      |     |              |
| Type                      | EcucIntegerParamDef                                                                    |     |              |
| Range                     | 1 .. 32767                                                                             |     |              |
| Default Value             |                                                                                        |     |              |
| Post-Build Variant Value  | false                                                                                  |     |              |
| Value Configuration Class | Pre-compile time                                                                       | X   | All Variants |
|                           | Link time                                                                              | –   |              |
|                           | Post-build time                                                                        | –   |              |
| Scope / Dependency        | scope: ECU                                                                             |     |              |

| Name                      | DemDebounceCounterJumpDown [ECUC Dem 00685] _ _                                                |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Switch for the activation of Jump-Down. true: Jump-Down activated false: Jump-Down deactivated |     |              |
| Multiplicity              | 1                                                                                              |     |              |
| Type                      | EcucBooleanParamDef                                                                            |     |              |
| Default Value             |                                                                                                |     |              |
| Post-Build Variant Value  | false                                                                                          |     |              |
| Value Configuration Class | Pre-compile time                                                                               | X   | All Variants |
|                           | Link time                                                                                      | –   |              |
|                           | Post-build time                                                                                | –   |              |
| Scope / Dependency        | scope: ECU                                                                                     |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemDebounceCounterFailedThreshold [ECUC_Dem_00618]
Description
Deﬁnes the value of the internal debounce counter, which indicates the
failed status.
Multiplicity
Type
EcucIntegerParamDef
Range
1 .. 32767
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDebounceCounterIncrementStepSize [ECUC_Dem_00637]
Description
Deﬁnes the step size for incrementation of the internal debounce
counter (PREFAILED).
Multiplicity
Type
EcucIntegerParamDef
Range
1 .. 32767
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDebounceCounterJumpDown [ECUC_Dem_00685]
Description
Switch for the activation of Jump-Down.
true: Jump-Down activated false: Jump-Down deactivated
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
435 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 436 -->

| Name                      | DemDebounceCounterJumpDownValue [ECUC Dem 00638] _ _                                                                                          |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Jump-Down value of the internal debounce counter which is taken as initialization value for the counter when the respective step-down occurs. |     |              |
| Multiplicity              | 1                                                                                                                                             |     |              |
| Type                      | EcucIntegerParamDef                                                                                                                           |     |              |
| Range                     | -32768 .. 32767                                                                                                                               |     |              |
| Default Value             | 0                                                                                                                                             |     |              |
| Post-Build Variant Value  | false                                                                                                                                         |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                              | X   | All Variants |
|                           | Link time                                                                                                                                     | –   |              |
|                           | Post-build time                                                                                                                               | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemDebounceCounterJumpDown                                                                                             |     |              |

| Name                      | DemDebounceCounterJumpUp [ECUC Dem 00686] _ _                                            |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Switch for the activation of Jump-Up. true: Jump-Up activated false: Jump-Up deactivated |     |              |
| Multiplicity              | 1                                                                                        |     |              |
| Type                      | EcucBooleanParamDef                                                                      |     |              |
| Default Value             |                                                                                          |     |              |
| Post-Build Variant Value  | false                                                                                    |     |              |
| Value Configuration Class | Pre-compile time                                                                         | X   | All Variants |
|                           | Link time                                                                                | –   |              |
|                           | Post-build time                                                                          | –   |              |
| Scope / Dependency        | scope: ECU                                                                               |     |              |

| Name                      | DemDebounceCounterJumpUpValue [ECUC Dem 00639] _ _                                                                                        |     |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Jump-Up value of the internal debounce counter which is taken as initialization value for the counter when the respective step-up occurs. |     |              |
| Multiplicity              | 1                                                                                                                                         |     |              |
| Type                      | EcucIntegerParamDef                                                                                                                       |     |              |
| Range                     | -32768 .. 32767                                                                                                                           |     |              |
| Default Value             | 0                                                                                                                                         |     |              |
| Post-Build Variant Value  | false                                                                                                                                     |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                          | X   | All Variants |
|                           | Link time                                                                                                                                 | –   |              |
|                           | Post-build time                                                                                                                           | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemDebounceCounterJumpUp                                                                                           |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemDebounceCounterJumpDownValue [ECUC_Dem_00638]
Description
Jump-Down value of the internal debounce counter which is taken as
initialization value for the counter when the respective step-down
occurs.
Multiplicity
Type
EcucIntegerParamDef
Range
-32768 .. 32767
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemDebounceCounterJumpDown
Name
DemDebounceCounterJumpUp [ECUC_Dem_00686]
Description
Switch for the activation of Jump-Up.
true: Jump-Up activated false: Jump-Up deactivated
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDebounceCounterJumpUpValue [ECUC_Dem_00639]
Description
Jump-Up value of the internal debounce counter which is taken as
initialization value for the counter when the respective step-up occurs.
Multiplicity
Type
EcucIntegerParamDef
Range
-32768 .. 32767
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemDebounceCounterJumpUp
436 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 437 -->

| Name                      | DemDebounceCounterPassedThreshold [ECUC Dem 00636] _ _                                 |     |              |
| ------------------------- | -------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines the value of the internal debounce counter, which indicates the passed status. |     |              |
| Multiplicity              | 1                                                                                      |     |              |
| Type                      | EcucIntegerParamDef                                                                    |     |              |
| Range                     | -32768 .. -1                                                                           |     |              |
| Default Value             |                                                                                        |     |              |
| Post-Build Variant Value  | false                                                                                  |     |              |
| Value Configuration Class | Pre-compile time                                                                       | X   | All Variants |
|                           | Link time                                                                              | –   |              |
|                           | Post-build time                                                                        | –   |              |
| Scope / Dependency        | scope: ECU                                                                             |     |              |

| Name                      | DemDebounceCounterStorage [ECUC Dem 00791] _ _                                                                                                                      |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Switch to store the debounce counter value non-volatile or not. true: debounce counter value shall be stored non-volatile false: debounce counter value is volatile |     |              |
| Multiplicity              | 1                                                                                                                                                                   |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                 |     |              |
| Default Value             | false                                                                                                                                                               |     |              |
| Post-Build Variant Value  | false                                                                                                                                                               |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                    | X   | All Variants |
|                           | Link time                                                                                                                                                           | –   |              |
|                           | Post-build time                                                                                                                                                     | –   |              |
| Scope / Dependency        | scope: local dependency: DemOperationCycleStatusStorage = True                                                                                                      |     |              |

| SWS Item                 | [ECUC Dem 00713] _ _                                                              |
| ------------------------ | --------------------------------------------------------------------------------- |
| Container Name           | DemDebounceTimeBase                                                               |
| Description              | This container contains the configuration (parameters) for time based debouncing. |
| Configuration Parameters |                                                                                   |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemDebounceCounterPassedThreshold [ECUC_Dem_00636]
Description
Deﬁnes the value of the internal debounce counter, which indicates the
passed status.
Multiplicity
Type
EcucIntegerParamDef
Range
-32768 .. -1
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDebounceCounterStorage [ECUC_Dem_00791]
Description
Switch to store the debounce counter value non-volatile or not.
true: debounce counter value shall be stored non-volatile false:
debounce counter value is volatile
Multiplicity
Type
EcucBooleanParamDef
Default Value
false
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
dependency: DemOperationCycleStatusStorage = True
No Included Containers
10.2.34
DemDebounceTimeBase
DemDebounceTimeBase
SWS Item
[ECUC_Dem_00713]
Container Name
DemDebounceTimeBase
Description
This container contains the conﬁguration (parameters) for time based
debouncing.
Conﬁguration Parameters
437 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 438 -->

| Name                      | DemDebounceTimeBaseRef [ECUC Dem 00891] _ _                                                              |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This reference selects the DemDebounceTimeBaseClass applied for the debouncing of the DemEventParameter. |     |              |
| Multiplicity              | 1                                                                                                        |     |              |
| Type                      | Reference to DemDebounceTimeBaseClass                                                                    |     |              |
| Post-Build Variant Value  | false                                                                                                    |     |              |
| Value Configuration Class | Pre-compile time                                                                                         | X   | All Variants |
|                           | Link time                                                                                                | –   |              |
|                           | Post-build time                                                                                          | –   |              |
| Scope / Dependency        |                                                                                                          |     |              |

| SWS Item                 | [ECUC Dem 00882] _ _                                                      |
| ------------------------ | ------------------------------------------------------------------------- |
| Container Name           | DemDebounceTimeBaseClass                                                  |
| Description              | This container contains the configuration of Debounce Counter Based Class |
| Configuration Parameters |                                                                           |

| Name         | DemDebounceBehavior [ECUC Dem 00789] _ _                                                                                                                                   |                                                                                                                                                                                                                                                                                                                                                                                                           |
| ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Description  | This parameter defines how the event debounce algorithm will behave, if a related enable condition is not fulfilled or ControlDTCSetting of the related event is disabled. |                                                                                                                                                                                                                                                                                                                                                                                                           |
| Multiplicity | 1                                                                                                                                                                          |                                                                                                                                                                                                                                                                                                                                                                                                           |
| Type         | EcucEnumerationParamDef                                                                                                                                                    |                                                                                                                                                                                                                                                                                                                                                                                                           |
| Range        | DEM DEBOUNCE FREE _ _ ZE                                                                                                                                                   | The event debounce timer will be frozen with the current value and will not change while a related enable condition is not fulfilled or ControlDTCSetting of the related event is disabled. After all related enable conditions are fulfilled and ControlDTCSetting of the related event is enabled again, the event qualification will continue with the next report of the event (i.e. SetEventStatus). |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemDebounceTimeBaseRef [ECUC_Dem_00891]
Description
This reference selects the DemDebounceTimeBaseClass applied for
the debouncing of the DemEventParameter.
Multiplicity
Type
Reference to DemDebounceTimeBaseClass
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
No Included Containers
10.2.35
DemDebounceTimeBaseClass
DemDebounceTimeBaseClass
SWS Item
[ECUC_Dem_00882]
Container Name
DemDebounceTimeBaseClass
Description
This container contains the conﬁguration of Debounce Counter Based
Class
Conﬁguration Parameters
Name
DemDebounceBehavior [ECUC_Dem_00789]
Description
This parameter deﬁnes how the event debounce algorithm will behave,
if a related enable condition is not fulﬁlled or ControlDTCSetting of the
related event is disabled.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_DEBOUNCE_FREE
ZE
The event debounce timer will be
frozen with the current value and will
not change while a related enable
condition is not fulﬁlled or
ControlDTCSetting of the related event
is disabled. After all related enable
conditions are fulﬁlled and
ControlDTCSetting of the related event
is enabled again, the event qualiﬁcation
will continue with the next report of the
event (i.e. SetEventStatus).
438 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 439 -->

|                           | DEM DEBOUNCE RESE The event debounce timer will be reset _ _ T to initial value if a related enable condition is not fulfilled or ControlDTCSetting of the related event is disabled. The qualification of the event will be restarted with the next valid event report. false |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Post-Build Variant Value  |                                                                                                                                                                                                                                                                                |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                               | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                      | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                | –   |              |
| Scope / Dependency        | scope: local                                                                                                                                                                                                                                                                   |     |              |

| Name                      | DemDebounceTimeFailedThreshold [ECUC Dem 00716] _ _                                                                                                                                                                                                                                                                     |     |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Defines the time out duration for "Event Failed" qualification. The AUTOSAR configuration standard is to use SI units, so this parameter is defined as float value in seconds. Dem configuration tools must convert this float value to the appropriate value format for the use in the software implementation of Dem. |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                                                       |     |              |
| Type                      | EcucFloatParamDef                                                                                                                                                                                                                                                                                                       |     |              |
| Range                     | 0.001 .. 3600                                                                                                                                                                                                                                                                                                           |     |              |
| Default Value             |                                                                                                                                                                                                                                                                                                                         |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                                                                   |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                                        | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                                                               | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                                                         | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                                                                                                                                              |     |              |

| Name                     | DemDebounceTimePassedThreshold [ECUC Dem 00717] _ _                                                                                                                                                                                                                                                                     |     |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- |
| Description              | Defines the time out duration for "Event Passed" qualification. The AUTOSAR configuration standard is to use SI units, so this parameter is defined as float value in seconds. Dem configuration tools must convert this float value to the appropriate value format for the use in the software implementation of Dem. |     |
| Multiplicity             | 1                                                                                                                                                                                                                                                                                                                       |     |
| Type                     | EcucFloatParamDef                                                                                                                                                                                                                                                                                                       |     |
| Range                    | 0.001 .. 3600                                                                                                                                                                                                                                                                                                           |     |
| Default Value            |                                                                                                                                                                                                                                                                                                                         |     |
| Post-Build Variant Value | false                                                                                                                                                                                                                                                                                                                   |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DEM_DEBOUNCE_RESE
T
The event debounce timer will be reset
to initial value if a related enable
condition is not fulﬁlled or
ControlDTCSetting of the related event
is disabled.
The qualiﬁcation of the event will be
restarted with the next valid event
report.
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemDebounceTimeFailedThreshold [ECUC_Dem_00716]
Description
Deﬁnes the time out duration for "Event Failed" qualiﬁcation.
The AUTOSAR conﬁguration standard is to use SI units, so this
parameter is deﬁned as ﬂoat value in seconds. Dem conﬁguration tools
must convert this ﬂoat value to the appropriate value format for the use
in the software implementation of Dem.
Multiplicity
Type
EcucFloatParamDef
Range
0.001 .. 3600
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDebounceTimePassedThreshold [ECUC_Dem_00717]
Description
Deﬁnes the time out duration for "Event Passed" qualiﬁcation.
The AUTOSAR conﬁguration standard is to use SI units, so this
parameter is deﬁned as ﬂoat value in seconds. Dem conﬁguration tools
must convert this ﬂoat value to the appropriate value format for the use
in the software implementation of Dem.
Multiplicity
Type
EcucFloatParamDef
Range
0.001 .. 3600
Default Value
Post-Build Variant
Value
false
439 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 440 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: ECU       |     |              |

| SWS Item                 | [ECUC Dem 00712] _ _                                                                    |
| ------------------------ | --------------------------------------------------------------------------------------- |
| Container Name           | DemDebounceMonitorInternal                                                              |
| Description              | This container contains the configuration (parameters) for monitor internal debouncing. |
| Configuration Parameters |                                                                                         |

| Included Containers |              |                                                                                                                                                                                                                                                                                |
| ------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name      | Multiplicity | Scope / Dependency                                                                                                                                                                                                                                                             |
| DemCallbackGetFDC   | 0..1         | DemCallbackGetFDC specifies the callback (parameter DemCallbackGetFDCFnc is present) or R-Port (no parameter DemCallbackGetFDCFnc is present) to retrieve the fault detection counter value. In case no container is configured, no fault detection counter will be available. |

| SWS Item                 | [ECUC Dem 00630] _ _                                                                                                                                                                                                                                                           |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Container Name           | DemCallbackGetFDC                                                                                                                                                                                                                                                              |
| Description              | DemCallbackGetFDC specifies the callback (parameter DemCallbackGetFDCFnc is present) or R-Port (no parameter DemCallbackGetFDCFnc is present) to retrieve the fault detection counter value. In case no container is configured, no fault detection counter will be available. |
| Configuration Parameters |                                                                                                                                                                                                                                                                                |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.36
DemDebounceMonitorInternal
DemDebounceMonitorInternal
SWS Item
[ECUC_Dem_00712]
Container Name
DemDebounceMonitorInternal
Description
This container contains the conﬁguration (parameters) for monitor
internal debouncing.
Conﬁguration Parameters
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemCallbackGetFDC
0..1
DemCallbackGetFDC speciﬁes the callback (parameter
DemCallbackGetFDCFnc is present) or R-Port (no
parameter DemCallbackGetFDCFnc is present) to
retrieve the fault detection counter value. In case no
container is conﬁgured, no fault detection counter will be
available.
10.2.37
DemCallbackGetFDC
DemCallbackGetFDC
SWS Item
[ECUC_Dem_00630]
Container Name
DemCallbackGetFDC
Description
DemCallbackGetFDC speciﬁes the callback (parameter
DemCallbackGetFDCFnc is present) or R-Port (no parameter
DemCallbackGetFDCFnc is present) to retrieve the fault detection
counter value. In case no container is conﬁgured, no fault detection
counter will be available.
Conﬁguration Parameters
440 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 441 -->

| Name                             | DemCallbackGetFDCFnc [ECUC Dem 00631] _ _                                                                                                   |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This parameter defines the name of the function that the Dem will call to retrieve the fault-detection counter value from a complex driver. |     |              |
| Multiplicity                     | 0..1                                                                                                                                        |     |              |
| Type                             | EcucFunctionNameDef                                                                                                                         |     |              |
| Default Value                    |                                                                                                                                             |     |              |
| Regular Expression               |                                                                                                                                             |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                       |     |              |
| Post-Build Variant Value         | false                                                                                                                                       |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                            | X   | All Variants |
|                                  | Link time                                                                                                                                   | –   |              |
|                                  | Post-build time                                                                                                                             | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                            | X   | All Variants |
|                                  | Link time                                                                                                                                   | –   |              |
|                                  | Post-build time                                                                                                                             | –   |              |
| Scope / Dependency               | scope: ECU                                                                                                                                  |     |              |

| SWS Item                 | [ECUC Dem 00607] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemCallbackClearEventAllowed                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Description              | The presence of this container indicates that the Dem has access to a "ClearEventAllowed" callback. In case there is a DemCallbackClearEventAllowedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackClearEventAllowedFnc, the Dem will have an R-Port requiring the interface CallbackClearEventAllowed whose name is generated by using the unique callback-prefix followed by the event name. |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

| Name               | DemCallbackClearEventAllowedFnc [ECUC Dem 00609] _ _ |
| ------------------ | ---------------------------------------------------- |
| Description        | Function name of prototype "ClearEventAllowed".      |
| Multiplicity       | 0..1                                                 |
| Type               | EcucFunctionNameDef                                  |
| Default Value      |                                                      |
| Regular Expression |                                                      |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemCallbackGetFDCFnc [ECUC_Dem_00631]
Description
This parameter deﬁnes the name of the function that the Dem will call
to retrieve the fault-detection counter value from a complex driver.
Multiplicity
0..1
Type
EcucFunctionNameDef
Default Value
Regular Expression
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.38
DemCallbackClearEventAllowed
DemCallbackClearEventAllowed
SWS Item
[ECUC_Dem_00607]
Container Name
DemCallbackClearEventAllowed
Description
The presence of this container indicates that the Dem has access to a
"ClearEventAllowed" callback.
In case there is a DemCallbackClearEventAllowedFnc, this parameter
deﬁnes the name of the function that the Dem will call.
In case there is no DemCallbackClearEventAllowedFnc, the Dem will
have an R-Port requiring the interface CallbackClearEventAllowed
whose name is generated by using the unique callback-preﬁx followed
by the event name.
Conﬁguration Parameters
Name
DemCallbackClearEventAllowedFnc [ECUC_Dem_00609]
Description
Function name of prototype "ClearEventAllowed".
Multiplicity
0..1
Type
EcucFunctionNameDef
Default Value
Regular Expression
441 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 442 -->

| Post-Build Variant Multiplicity  | false            |     |              |
| -------------------------------- | ---------------- | --- | ------------ |
| Post-Build Variant Value         | false            |     |              |
| Multiplicity Configuration Class | Pre-compile time | X   | All Variants |
|                                  | Link time        | –   |              |
|                                  | Post-build time  | –   |              |
| Value Configuration Class        | Pre-compile time | X   | All Variants |
|                                  | Link time        | –   |              |
|                                  | Post-build time  | –   |              |
| Scope / Dependency               | scope: ECU       |     |              |

| Name                      | DemClearEventAllowedBehavior [ECUC Dem 00788] _ _                                                                                   |                                                                                    |              |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ------------ |
| Description               | Defines the resulting UDS status byte for the related event, which must not be cleared according to the ClearEventAllowed callback. |                                                                                    |              |
| Multiplicity              | 1                                                                                                                                   |                                                                                    |              |
| Type                      | EcucEnumerationParamDef                                                                                                             |                                                                                    |              |
| Range                     | DEM NO STATUS BYTE _ _ _ CHANGE _                                                                                                   | The event status byte keeps unchanged.                                             |              |
|                           | DEM ONLY THIS CYCL _ _ _ E AND READINESS _ _                                                                                        | The <...>ThisOperationCycle and readiness bits of the event status byte are reset. |              |
| Default Value             | DEM NO STATUS BYTE CHANGE _ _ _ _                                                                                                   |                                                                                    |              |
| Post-Build Variant Value  | false                                                                                                                               |                                                                                    |              |
| Value Configuration Class | Pre-compile time                                                                                                                    | X                                                                                  | All Variants |
|                           | Link time                                                                                                                           | –                                                                                  |              |
|                           | Post-build time                                                                                                                     | –                                                                                  |              |
| Scope / Dependency        | scope: local                                                                                                                        |                                                                                    |              |

| SWS Item       | [ECUC Dem 00606] _ _        |
| -------------- | --------------------------- |
| Container Name | DemCallbackEventDataChanged |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemClearEventAllowedBehavior [ECUC_Dem_00788]
Description
Deﬁnes the resulting UDS status byte for the related event, which must
not be cleared according to the ClearEventAllowed callback.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_NO_STATUS_BYTE
_CHANGE
The event status byte keeps
unchanged.
DEM_ONLY_THIS_CYCL
E_AND_READINESS
The <...>ThisOperationCycle and
readiness bits of the event status byte
are reset.
Default Value
DEM_NO_STATUS_BYTE_CHANGE
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
No Included Containers
10.2.39
DemCallbackEventDataChanged
DemCallbackEventDataChanged
SWS Item
[ECUC_Dem_00606]
Container Name
DemCallbackEventDataChanged
442 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 443 -->

| Description              | The presence of this container indicates that the Dem has access to an "EventDataChanged" callback. In case there is a DemCallbackEventDataChangedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackEventDataChangedFnc, the Dem will have an R-Port requiring the interface CallbackEventDataChanged whose name is generated by using the unique callback-prefix followed by the event name. |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

| Name                             | DemCallbackEventDataChangedFnc [ECUC Dem 00608] _ _ |     |              |
| -------------------------------- | --------------------------------------------------- | --- | ------------ |
| Description                      | Function name of prototype "EventDataChanged"       |     |              |
| Multiplicity                     | 0..1                                                |     |              |
| Type                             | EcucFunctionNameDef                                 |     |              |
| Default Value                    |                                                     |     |              |
| Regular Expression               |                                                     |     |              |
| Post-Build Variant Multiplicity  | false                                               |     |              |
| Post-Build Variant Value         | false                                               |     |              |
| Multiplicity Configuration Class | Pre-compile time                                    | X   | All Variants |
|                                  | Link time                                           | –   |              |
|                                  | Post-build time                                     | –   |              |
| Value Configuration Class        | Pre-compile time                                    | X   | All Variants |
|                                  | Link time                                           | –   |              |
|                                  | Post-build time                                     | –   |              |
| Scope / Dependency               | scope: ECU                                          |     |              |

| SWS Item       | [ECUC Dem 00628] _ _          |
| -------------- | ----------------------------- |
| Container Name | DemCallbackEventStatusChanged |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Description
The presence of this container indicates that the Dem has access to an
"EventDataChanged" callback.
In case there is a DemCallbackEventDataChangedFnc, this parameter
deﬁnes the name of the function that the Dem will call.
In case there is no DemCallbackEventDataChangedFnc, the Dem will
have an R-Port requiring the interface CallbackEventDataChanged
whose name is generated by using the unique callback-preﬁx followed
by the event name.
Conﬁguration Parameters
Name
DemCallbackEventDataChangedFnc [ECUC_Dem_00608]
Description
Function name of prototype "EventDataChanged"
Multiplicity
0..1
Type
EcucFunctionNameDef
Default Value
Regular Expression
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.40
DemCallbackEventStatusChanged
DemCallbackEventStatusChanged
SWS Item
[ECUC_Dem_00628]
Container Name
DemCallbackEventStatusChanged
443 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 444 -->

| Description              | The presence of this container indicates, that the Dem has access to an "EventStatusChanged" callback, which the Dem will call to notify other components about the change in the status of an event. In case there is a DemCallbackEvenStatusChangedFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackEvenStatusChangedFnc, the Dem will have an R-Port requiring the interface CallbackEventStatusChanged, whose name is generated by using the unique callback-prefix followed by the event name. |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

| Name                             | DemCallbackEventStatusChangedFnc [ECUC Dem 00629] _ _ |     |              |
| -------------------------------- | ----------------------------------------------------- | --- | ------------ |
| Description                      | Function name of prototype "EventStatusChanged"       |     |              |
| Multiplicity                     | 0..1                                                  |     |              |
| Type                             | EcucFunctionNameDef                                   |     |              |
| Default Value                    |                                                       |     |              |
| Regular Expression               |                                                       |     |              |
| Post-Build Variant Multiplicity  | false                                                 |     |              |
| Post-Build Variant Value         | false                                                 |     |              |
| Multiplicity Configuration Class | Pre-compile time                                      | X   | All Variants |
|                                  | Link time                                             | –   |              |
|                                  | Post-build time                                       | –   |              |
| Value Configuration Class        | Pre-compile time                                      | X   | All Variants |
|                                  | Link time                                             | –   |              |
|                                  | Post-build time                                       | –   |              |
| Scope / Dependency               | scope: ECU                                            |     |              |

| SWS Item       | [ECUC Dem 00632] _ _ |
| -------------- | -------------------- |
| Container Name | DemCallbackInitMForE |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Description
The presence of this container indicates, that the Dem has access to
an "EventStatusChanged" callback, which the Dem will call to notify
other components about the change in the status of an event.
In case there is a DemCallbackEvenStatusChangedFnc, this
parameter deﬁnes the name of the function that the Dem will call.
In case there is no DemCallbackEvenStatusChangedFnc, the Dem will
have an R-Port requiring the interface CallbackEventStatusChanged,
whose name is generated by using the unique callback-preﬁx followed
by the event name.
Conﬁguration Parameters
Name
DemCallbackEventStatusChangedFnc [ECUC_Dem_00629]
Description
Function name of prototype "EventStatusChanged"
Multiplicity
0..1
Type
EcucFunctionNameDef
Default Value
Regular Expression
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.41
DemCallbackInitMForE
DemCallbackInitMForE
SWS Item
[ECUC_Dem_00632]
Container Name
DemCallbackInitMForE
444 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 445 -->

| Description              | The presence of this container indicates, that the Dem has access to an "InitMonitorForEvent" callback, which the Dem will call to initialize a monitor. In case the container has a DemCallbackInitMForEFnc, this parameter defines the name of the function that the Dem will call. In case there is no DemCallbackInitMForEFnc, the Dem will have an R-Port requiring the interface CallbackInitMonitorForEvent, whose name is generated by using the unique callback-prefix followed by the event name. |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

| Name                             | DemCallbackInitMForEFnc [ECUC Dem 00601] _ _      |     |              |
| -------------------------------- | ------------------------------------------------- | --- | ------------ |
| Description                      | Function name of prototype "InitMonitorForEvent". |     |              |
| Multiplicity                     | 0..1                                              |     |              |
| Type                             | EcucFunctionNameDef                               |     |              |
| Default Value                    |                                                   |     |              |
| Regular Expression               |                                                   |     |              |
| Post-Build Variant Multiplicity  | false                                             |     |              |
| Post-Build Variant Value         | false                                             |     |              |
| Multiplicity Configuration Class | Pre-compile time                                  | X   | All Variants |
|                                  | Link time                                         | –   |              |
|                                  | Post-build time                                   | –   |              |
| Value Configuration Class        | Pre-compile time                                  | X   | All Variants |
|                                  | Link time                                         | –   |              |
|                                  | Post-build time                                   | –   |              |
| Scope / Dependency               |                                                   |     |              |

| SWS Item                 | [ECUC Dem 00913] _ _                                       |
| ------------------------ | ---------------------------------------------------------- |
| Container Name           | DemDtrs                                                    |
| Description              | This container holds the configuration of DTRs collection. |
| Configuration Parameters |                                                            |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Description
The presence of this container indicates, that the Dem has access to
an "InitMonitorForEvent" callback, which the Dem will call to initialize a
monitor.
In case the container has a DemCallbackInitMForEFnc, this parameter
deﬁnes the name of the function that the Dem will call.
In case there is no DemCallbackInitMForEFnc, the Dem will have an
R-Port requiring the interface CallbackInitMonitorForEvent, whose
name is generated by using the unique callback-preﬁx followed by the
event name.
Conﬁguration Parameters
Name
DemCallbackInitMForEFnc [ECUC_Dem_00601]
Description
Function name of prototype "InitMonitorForEvent".
Multiplicity
0..1
Type
EcucFunctionNameDef
Default Value
Regular Expression
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
No Included Containers
10.2.42
DemDtrs
DemDtrs
SWS Item
[ECUC_Dem_00913]
Container Name
DemDtrs
Description
This container holds the conﬁguration of DTRs collection.
Conﬁguration Parameters
445 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 446 -->

| Included Containers |              |                                                               |
| ------------------- | ------------ | ------------------------------------------------------------- |
| Container Name      | Multiplicity | Scope / Dependency                                            |
| DemDtr              | 0..65535     | This container holds the configuration of one individual DTR. |

| SWS Item                 | [ECUC Dem 00806] _ _                                          |
| ------------------------ | ------------------------------------------------------------- |
| Container Name           | DemDtr                                                        |
| Description              | This container holds the configuration of one individual DTR. |
| Configuration Parameters |                                                               |

| Name                      | DemDtrCompuDenominator0 [ECUC Dem 00815] _ _                                                                                                                                                                                                                                                                                                        |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Part of the conversion between the binary representation and the physical meaning analogous to the SW-C Template conversion CompuRationalCoeffs with 2 numerator coefficients and 1 denominator coefficient in the direction compuInternalToPhys. This is the only one supported denominator value, a constant divisor. The value 0 is not allowed. |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                                                                                   |     |              |
| Type                      | EcucFloatParamDef                                                                                                                                                                                                                                                                                                                                   |     |              |
| Range                     | -INF .. INF                                                                                                                                                                                                                                                                                                                                         |     |              |
| Default Value             |                                                                                                                                                                                                                                                                                                                                                     |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                                                                                               |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                                                                    | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                                                                                           | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                                                                                     | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                                                                                                                                                                                                                       |     |              |

| Name                     | DemDtrCompuNumerator0 [ECUC Dem 00813] _ _                                                                                                                                                                                                                                                                                            |     |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- |
| Description              | Part of the conversion between the binary representation and the physical meaning analogous to the SW-C Template conversion CompuRationalCoeffs with 2 numerator coefficients and 1 denominator coefficient in the direction compuInternalToPhys. This is the first numerator value, which is multiplied with xˆ 0, i.e., the offset. |     |
| Multiplicity             | 1                                                                                                                                                                                                                                                                                                                                     |     |
| Type                     | EcucFloatParamDef                                                                                                                                                                                                                                                                                                                     |     |
| Range                    | -INF .. INF                                                                                                                                                                                                                                                                                                                           |     |
| Default Value            |                                                                                                                                                                                                                                                                                                                                       |     |
| Post-Build Variant Value | false                                                                                                                                                                                                                                                                                                                                 |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemDtr
0..65535
This container holds the conﬁguration of one individual
DTR.
10.2.43
DemDtr
DemDtr
SWS Item
[ECUC_Dem_00806]
Container Name
DemDtr
Description
This container holds the conﬁguration of one individual DTR.
Conﬁguration Parameters
Name
DemDtrCompuDenominator0 [ECUC_Dem_00815]
Description
Part of the conversion between the binary representation and the
physical meaning analogous to the SW-C Template conversion
CompuRationalCoeffs with 2 numerator coefﬁcients and 1 denominator
coefﬁcient in the direction compuInternalToPhys. This is the only one
supported denominator value, a constant divisor.
The value 0 is not allowed.
Multiplicity
Type
EcucFloatParamDef
Range
-INF .. INF
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemDtrCompuNumerator0 [ECUC_Dem_00813]
Description
Part of the conversion between the binary representation and the
physical meaning analogous to the SW-C Template conversion
CompuRationalCoeffs with 2 numerator coefﬁcients and 1 denominator
coefﬁcient in the direction compuInternalToPhys. This is the ﬁrst
numerator value, which is multiplied with xˆ 0, i.e., the offset.
Multiplicity
Type
EcucFloatParamDef
Range
-INF .. INF
Default Value
Post-Build Variant
Value
false
446 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 447 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: ECU       |     |              |

| Name                      | DemDtrCompuNumerator1 [ECUC Dem 00814] _ _                                                                                                                                                                                                                                                                                             |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Part of the conversion between the binary representation and the physical meaning analogous to the SW-C Template conversion CompuRationalCoeffs with 2 numerator coefficients and 1 denominator coefficient in the direction compuInternalToPhys. This is the second numerator value, which is multiplied with xˆ 1, i.e., the factor. |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                                                                      |     |              |
| Type                      | EcucFloatParamDef                                                                                                                                                                                                                                                                                                                      |     |              |
| Range                     | -INF .. INF                                                                                                                                                                                                                                                                                                                            |     |              |
| Default Value             |                                                                                                                                                                                                                                                                                                                                        |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                                                                                  |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                                                       | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                                                                              | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                                                                        | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                                                                                                                                                                                                          |     |              |

| Name                             | DemDtrEventRef [ECUC Dem 00808] _ _                                                                                                                                 |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Reference to the DemEventParameter this DTR is related to. If the related event is not configured, the Dem cannot ensure consistency between the DTR and the event. |     |              |
| Multiplicity                     | 0..1                                                                                                                                                                |     |              |
| Type                             | Reference to DemEventParameter                                                                                                                                      |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                               |     |              |
| Post-Build Variant Value         | false                                                                                                                                                               |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                    | X   | All Variants |
|                                  | Link time                                                                                                                                                           | –   |              |
|                                  | Post-build time                                                                                                                                                     | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                    | X   | All Variants |
|                                  | Link time                                                                                                                                                           | –   |              |
|                                  | Post-build time                                                                                                                                                     | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                                                                       |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDtrCompuNumerator1 [ECUC_Dem_00814]
Description
Part of the conversion between the binary representation and the
physical meaning analogous to the SW-C Template conversion
CompuRationalCoeffs with 2 numerator coefﬁcients and 1 denominator
coefﬁcient in the direction compuInternalToPhys. This is the second
numerator value, which is multiplied with xˆ 1, i.e., the factor.
Multiplicity
Type
EcucFloatParamDef
Range
-INF .. INF
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemDtrEventRef [ECUC_Dem_00808]
Description
Reference to the DemEventParameter this DTR is related to. If the
related event is not conﬁgured, the Dem cannot ensure consistency
between the DTR and the event.
Multiplicity
0..1
Type
Reference to DemEventParameter
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
447 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 448 -->

| Name                      | DemDtrId [ECUC Dem 00807] _ _                                                                                 |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | The index identifier value assigned to this DTR. The value is generated during the Dem configuration process. |     |              |
| Multiplicity              | 1                                                                                                             |     |              |
| Type                      | EcucIntegerParamDef (Symbolic Name generated for this parameter)                                              |     |              |
| Range                     | 0 .. 65535                                                                                                    |     |              |
| Default Value             |                                                                                                               |     |              |
| Post-Build Variant Value  | false                                                                                                         |     |              |
| Value Configuration Class | Pre-compile time                                                                                              | X   | All Variants |
|                           | Link time                                                                                                     | –   |              |
|                           | Post-build time                                                                                               | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _                 |     |              |

| Name                      | DemDtrMid [ECUC Dem 00809] _ _                                                                 |     |                     |
| ------------------------- | ---------------------------------------------------------------------------------------------- | --- | ------------------- |
| Description               | The OBDMID of the DTR. The values 0x00, 0x20, 0x40, 0x60, 0x80, 0xA0, 0xC0, 0xE0 are reserved. |     |                     |
| Multiplicity              | 1                                                                                              |     |                     |
| Type                      | EcucIntegerParamDef                                                                            |     |                     |
| Range                     | 0 .. 255                                                                                       |     |                     |
| Default Value             |                                                                                                |     |                     |
| Post-Build Variant Value  | true                                                                                           |     |                     |
| Value Configuration Class | Pre-compile time                                                                               | X   | VARIANT-PRE-COMPILE |
|                           | Link time                                                                                      | –   |                     |
|                           | Post-build time                                                                                | X   | VARIANT-POST-BUILD  |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _  |     |                     |

| Name                      | DemDtrTid [ECUC Dem 00810] _ _ |     |                     |
| ------------------------- | ------------------------------ | --- | ------------------- |
| Description               | The OBDTID of the DTR.         |     |                     |
| Multiplicity              | 1                              |     |                     |
| Type                      | EcucIntegerParamDef            |     |                     |
| Range                     | 0 .. 255                       |     |                     |
| Default Value             |                                |     |                     |
| Post-Build Variant Value  | true                           |     |                     |
| Value Configuration Class | Pre-compile time               | X   | VARIANT-PRE-COMPILE |
|                           | Link time                      | –   |                     |
|                           | Post-build time                | X   | VARIANT-POST-BUILD  |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemDtrId [ECUC_Dem_00807]
Description
The index identiﬁer value assigned to this DTR. The value is generated
during the Dem conﬁguration process.
Multiplicity
Type
EcucIntegerParamDef (Symbolic Name generated for this parameter)
Range
0 .. 65535
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemDtrMid [ECUC_Dem_00809]
Description
The OBDMID of the DTR.
The values 0x00, 0x20, 0x40, 0x60, 0x80, 0xA0, 0xC0, 0xE0 are
reserved.
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Value
true
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemDtrTid [ECUC_Dem_00810]
Description
The OBDTID of the DTR.
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Value
true
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
448 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 449 -->

| Name                      | DemDtrUasid [ECUC Dem 00811] _ _                                                              |     |                     |
| ------------------------- | --------------------------------------------------------------------------------------------- | --- | ------------------- |
| Description               | The UaSId the DTR data shall be scaled to, and reported together with the rescaled DTR data.  |     |                     |
| Multiplicity              | 1                                                                                             |     |                     |
| Type                      | EcucIntegerParamDef                                                                           |     |                     |
| Range                     | 0 .. 255                                                                                      |     |                     |
| Default Value             |                                                                                               |     |                     |
| Post-Build Variant Value  | true                                                                                          |     |                     |
| Value Configuration Class | Pre-compile time                                                                              | X   | VARIANT-PRE-COMPILE |
|                           | Link time                                                                                     | –   |                     |
|                           | Post-build time                                                                               | X   | VARIANT-POST-BUILD  |
| Scope / Dependency        | scope: ECU dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU _ _ _ |     |                     |

| Name                             | DemDtrUpdateKind [ECUC Dem 00812] _ _                                                                                                                                                                                                     |                                                            |              |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- | ------------ |
| Description                      | Update conditions applied by the Dem to reports of DTR values. Only supported if a related Event is configured. If no related Event is configured, the Dem behaves as if DemDtrUpdateKind is configured to "DEM DTR UPDATE ALWAYS". _ _ _ |                                                            |              |
| Multiplicity                     | 0..1                                                                                                                                                                                                                                      |                                                            |              |
| Type                             | EcucEnumerationParamDef                                                                                                                                                                                                                   |                                                            |              |
| Range                            | DEM DTR UPDATE AL _ _ _ WAYS                                                                                                                                                                                                              | Any DTR result reported by the monitor is used by the Dem. |              |
|                                  | DEM DTR UPDATE STE The Dem accepts reported DTRs only _ _ _ ADY when the configured debouncing mechanism is stable at the FAIL or PASS limit. false                                                                                       |                                                            |              |
| Post-Build Variant Multiplicity  |                                                                                                                                                                                                                                           |                                                            |              |
| Post-Build Variant Value         | false                                                                                                                                                                                                                                     |                                                            |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                                                                          | X                                                          | All Variants |
|                                  | Link time                                                                                                                                                                                                                                 | –                                                          |              |
|                                  | Post-build time                                                                                                                                                                                                                           | –                                                          |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                                                                                          | X                                                          | All Variants |
|                                  | Link time                                                                                                                                                                                                                                 | –                                                          |              |
|                                  | Post-build time                                                                                                                                                                                                                           | –                                                          |              |
| Scope / Dependency               | scope: local dependency: DemOBDSupport == DEM OBD MASTER ECU || _ _ _ DEM OBD PRIMARY ECU, DemDtrEventRef _ _ _                                                                                                                           |                                                            |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemDtrUasid [ECUC_Dem_00811]
Description
The UaSId the DTR data shall be scaled to, and reported together with
the rescaled DTR data.
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 255
Default Value
Post-Build Variant
Value
true
Value Conﬁguration
Class
Pre-compile time
X
VARIANT-PRE-COMPILE
Link time
–
Post-build time
X
VARIANT-POST-BUILD
Scope / Dependency
scope: ECU
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU
Name
DemDtrUpdateKind [ECUC_Dem_00812]
Description
Update conditions applied by the Dem to reports of DTR values. Only
supported if a related Event is conﬁgured. If no related Event is
conﬁgured, the Dem behaves as if DemDtrUpdateKind is conﬁgured to
"DEM_DTR_UPDATE_ALWAYS".
Multiplicity
0..1
Type
EcucEnumerationParamDef
Range
DEM_DTR_UPDATE_AL
WAYS
Any DTR result reported by the monitor
is used by the Dem.
DEM_DTR_UPDATE_STE
ADY
The Dem accepts reported DTRs only
when the conﬁgured debouncing
mechanism is stable at the FAIL or
PASS limit.
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
dependency: DemOBDSupport == DEM_OBD_MASTER_ECU ||
DEM_OBD_PRIMARY_ECU, DemDtrEventRef
449 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 450 -->

| SWS Item                 | [ECUC Dem 00673] _ _                                                                                     |
| ------------------------ | -------------------------------------------------------------------------------------------------------- |
| Container Name           | DemFreezeFrameClass                                                                                      |
| Description              | This container contains the combinations of DIDs for a non OBD2 and WWH-OBD relevant freeze frame class. |
| Configuration Parameters |                                                                                                          |

| Name                             | DemDidClassRef [ECUC Dem 00707] _ _                                                                        |     |              |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Reference to the DID elements which shall be contained in the freeze frame. Attributes: requiresIndex=true |     |              |
| Multiplicity                     | 1..255                                                                                                     |     |              |
| Type                             | Reference to DemDidClass                                                                                   |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                      |     |              |
| Post-Build Variant Value         | false                                                                                                      |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                           | X   | All Variants |
|                                  | Link time                                                                                                  | –   |              |
|                                  | Post-build time                                                                                            | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                           | X   | All Variants |
|                                  | Link time                                                                                                  | –   |              |
|                                  | Post-build time                                                                                            | –   |              |
| Scope / Dependency               | scope: ECU                                                                                                 |     |              |

| SWS Item       | [ECUC Dem 00706] _ _                                                                                                             |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| Container Name | DemDidClass                                                                                                                      |
| Description    | This container contains the configuration (parameters) for a data Id class. It is assembled out of one or several data elements. |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
No Included Containers
10.2.44
DemFreezeFrameClass
DemFreezeFrameClass
SWS Item
[ECUC_Dem_00673]
Container Name
DemFreezeFrameClass
Description
This container contains the combinations of DIDs for a non OBD2 and
WWH-OBD relevant freeze frame class.
Conﬁguration Parameters
Name
DemDidClassRef [ECUC_Dem_00707]
Description
Reference to the DID elements which shall be contained in the freeze
frame.
Attributes:
requiresIndex=true
Multiplicity
1..255
Type
Reference to DemDidClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.45
DemDidClass
DemDidClass
SWS Item
[ECUC_Dem_00706]
Container Name
DemDidClass
Description
This container contains the conﬁguration (parameters) for a data Id
class. It is assembled out of one or several data elements.
450 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 451 -->

| Name                             | DemDidDataElementClassRef [ECUC Dem 00617] _ _                                           |     |              |
| -------------------------------- | ---------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This reference contains the link to a data element class. Attributes: requiresIndex=true |     |              |
| Multiplicity                     | 1..255                                                                                   |     |              |
| Type                             | Reference to DemDataElementClass                                                         |     |              |
| Post-Build Variant Multiplicity  | false                                                                                    |     |              |
| Post-Build Variant Value         | false                                                                                    |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                         | X   | All Variants |
|                                  | Link time                                                                                | –   |              |
|                                  | Post-build time                                                                          | –   |              |
| Value Configuration Class        | Pre-compile time                                                                         | X   | All Variants |
|                                  | Link time                                                                                | –   |              |
|                                  | Post-build time                                                                          | –   |              |
| Scope / Dependency               | scope: ECU                                                                               |     |              |

| Name                      | DemDidIdentifier [ECUC Dem 00650] _ _ |     |              |
| ------------------------- | ------------------------------------- | --- | ------------ |
| Description               | Identifier of the Data ID.            |     |              |
| Multiplicity              | 1                                     |     |              |
| Type                      | EcucIntegerParamDef                   |     |              |
| Range                     | 0 .. 65535                            |     |              |
| Default Value             |                                       |     |              |
| Post-Build Variant Value  | false                                 |     |              |
| Value Configuration Class | Pre-compile time                      | X   | All Variants |
|                           | Link time                             | –   |              |
|                           | Post-build time                       | –   |              |
| Scope / Dependency        |                                       |     |              |

| SWS Item       | [ECUC Dem 00828] _ _     |
| -------------- | ------------------------ |
| Container Name | DemJ1939FreezeFrameClass |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Conﬁguration Parameters
Name
DemDidDataElementClassRef [ECUC_Dem_00617]
Description
This reference contains the link to a data element class.
Attributes:
requiresIndex=true
Multiplicity
1..255
Type
Reference to DemDataElementClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDidIdentiﬁer [ECUC_Dem_00650]
Description
Identiﬁer of the Data ID.
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 65535
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
No Included Containers
10.2.46
DemJ1939FreezeFrameClass
DemJ1939FreezeFrameClass
SWS Item
[ECUC_Dem_00828]
Container Name
DemJ1939FreezeFrameClass
451 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 452 -->

| Description              | This container contains the combinations of SPNs s for a J1939 relevant freeze frame. |
| ------------------------ | ------------------------------------------------------------------------------------- |
| Configuration Parameters |                                                                                       |

| Name                             | DemSPNClassRef [ECUC Dem 00829] _ _                                                                                                                                                                                            |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description                      | Reference to an SPN. This reference defines requiresIndex = true since it represents a ordered list of references where the order describes the order of single SPNs in the J1939 Freeze Frame. Attributes: requiresIndex=true |     |              |
| Multiplicity                     | 1..255                                                                                                                                                                                                                         |     |              |
| Type                             | Reference to DemSPNClass                                                                                                                                                                                                       |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                                                                                          |     |              |
| Post-Build Variant Value         | false                                                                                                                                                                                                                          |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                                                                               | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                      | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                                                                               | X   | All Variants |
|                                  | Link time                                                                                                                                                                                                                      | –   |              |
|                                  | Post-build time                                                                                                                                                                                                                | –   |              |
| Scope / Dependency               | scope: ECU                                                                                                                                                                                                                     |     |              |

| SWS Item                 | [ECUC Dem 00830] _ _                                              |
| ------------------------ | ----------------------------------------------------------------- |
| Container Name           | DemSPNClass                                                       |
| Description              | This container contains the configuration (parameters) for a SPN. |
| Configuration Parameters |                                                                   |

| Name                     | DemSPNDataElementClassRef [ECUC Dem 00832] _ _            |
| ------------------------ | --------------------------------------------------------- |
| Description              | This reference contains the link to a data element class. |
| Multiplicity             | 1                                                         |
| Type                     | Reference to DemDataElementClass                          |
| Post-Build Variant Value | false                                                     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Description
This container contains the combinations of SPNs s for a J1939
relevant freeze frame.
Conﬁguration Parameters
Name
DemSPNClassRef [ECUC_Dem_00829]
Description
Reference to an SPN. This reference deﬁnes requiresIndex = true
since it represents a ordered list of references where the order
describes the order of single SPNs in the J1939 Freeze Frame.
Attributes:
requiresIndex=true
Multiplicity
1..255
Type
Reference to DemSPNClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.47
DemSPNClass
DemSPNClass
SWS Item
[ECUC_Dem_00830]
Container Name
DemSPNClass
Description
This container contains the conﬁguration (parameters) for a SPN.
Conﬁguration Parameters
Name
DemSPNDataElementClassRef [ECUC_Dem_00832]
Description
This reference contains the link to a data element class.
Multiplicity
Type
Reference to DemDataElementClass
Post-Build Variant
Value
false
452 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 453 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: ECU       |     |              |

| Name                      | DemSPNId [ECUC Dem 00831] _ _ |     |              |
| ------------------------- | ----------------------------- | --- | ------------ |
| Description               | Suspect parameter number      |     |              |
| Multiplicity              | 1                             |     |              |
| Type                      | EcucIntegerParamDef           |     |              |
| Range                     | 0 .. 524287                   |     |              |
| Default Value             |                               |     |              |
| Post-Build Variant Value  | false                         |     |              |
| Value Configuration Class | Pre-compile time              | X   | All Variants |
|                           | Link time                     | –   |              |
|                           | Post-build time               | –   |              |
| Scope / Dependency        | scope: local                  |     |              |

| SWS Item                 | [ECUC Dem 00801] _ _                                                                |
| ------------------------ | ----------------------------------------------------------------------------------- |
| Container Name           | DemFreezeFrameRecordClass                                                           |
| Description              | This container contains a list of dedicated, different freeze frame record numbers. |
| Configuration Parameters |                                                                                     |

| Name                      | DemFreezeFrameRecordNumber [ECUC Dem 00777] _ _                                                                                      |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description               | This parameter defines a record number for a freeze frame record. This record number is unique per freeze frame record number class. |     |              |
| Multiplicity              | 1                                                                                                                                    |     |              |
| Type                      | EcucIntegerParamDef                                                                                                                  |     |              |
| Range                     | 0 .. 254                                                                                                                             |     |              |
| Default Value             |                                                                                                                                      |     |              |
| Post-Build Variant Value  | false                                                                                                                                |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                     | X   | All Variants |
|                           | Link time                                                                                                                            | –   |              |
|                           | Post-build time                                                                                                                      | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                           |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemSPNId [ECUC_Dem_00831]
Description
Suspect parameter number
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 524287
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
No Included Containers
10.2.48
DemFreezeFrameRecordClass
DemFreezeFrameRecordClass
SWS Item
[ECUC_Dem_00801]
Container Name
DemFreezeFrameRecordClass
Description
This container contains a list of dedicated, different freeze frame record
numbers.
Conﬁguration Parameters
Name
DemFreezeFrameRecordNumber [ECUC_Dem_00777]
Description
This parameter deﬁnes a record number for a freeze frame record.
This record number is unique per freeze frame record number class.
Multiplicity
Type
EcucIntegerParamDef
Range
0 .. 254
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
453 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 454 -->

| Name                      | DemFreezeFrameRecordTrigger [ECUC Dem 00803] _ _                                                                                           |                                                                                                    |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------- | ------------ |
| Description               | Defines the trigger to store the FreezeFrameRecordTrigger.                                                                                 |                                                                                                    |              |
| Multiplicity              | 1                                                                                                                                          |                                                                                                    |              |
| Type                      | EcucEnumerationParamDef                                                                                                                    |                                                                                                    |              |
| Range                     | DEM TRIGGER ON CO _ _ _ NFIRMED                                                                                                            | Event Memory entries are triggered if the UDS DTC status bit 3 (confirmedDTC) changes from 0 to 1. |              |
|                           | DEM TRIGGER ON FD _ _ _ C THRESHOLD _                                                                                                      | Event Memory entries are triggered when the FDC threshold is reached.                              |              |
|                           | DEM TRIGGER ON PE _ _ _ NDING                                                                                                              | Event Memory entries are triggered if the UDS DTC status bit 2 (pendingDTC) changes from 0 to 1.   |              |
|                           | DEM TRIGGER ON TES Event Memory entries are triggered if _ _ _ T FAILED the UDS DTC status bit 0 (testFailed) _ changes from 0 to 1. false |                                                                                                    |              |
| Post-Build Variant Value  |                                                                                                                                            |                                                                                                    |              |
| Value Configuration Class | Pre-compile time                                                                                                                           | X                                                                                                  | All Variants |
|                           | Link time                                                                                                                                  | –                                                                                                  |              |
|                           | Post-build time                                                                                                                            | –                                                                                                  |              |
| Scope / Dependency        | scope: local dependency: DemTypeOfFreezeFrameRecordNumeration == DEM FF RECNUM CONFIGURED _ _ _                                            |                                                                                                    |              |

| Name                      | DemFreezeFrameRecordUpdate [ECUC Dem 00802] _ _                                  |                                                            |              |
| ------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------------- | ------------ |
| Description               | This parameter defines the case, when the freeze frame record is stored/updated. |                                                            |              |
| Multiplicity              | 1                                                                                |                                                            |              |
| Type                      | EcucEnumerationParamDef                                                          |                                                            |              |
| Range                     | DEM UPDATE RECORD _ _ NO _                                                       | This record is only captured for new event memory entries. |              |
|                           | DEM UPDATE RECORD This record is captured every time. _ _ YES _ false            |                                                            |              |
| Post-Build Variant Value  |                                                                                  |                                                            |              |
| Value Configuration Class | Pre-compile time                                                                 | X                                                          | All Variants |
|                           | Link time                                                                        | –                                                          |              |
|                           | Post-build time                                                                  | –                                                          |              |
| Scope / Dependency        | scope: ECU                                                                       |                                                            |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemFreezeFrameRecordTrigger [ECUC_Dem_00803]
Description
Deﬁnes the trigger to store the FreezeFrameRecordTrigger.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_TRIGGER_ON_CO
NFIRMED
Event Memory entries are triggered if
the UDS DTC status bit 3
(conﬁrmedDTC) changes from 0 to 1.
DEM_TRIGGER_ON_FD
C_THRESHOLD
Event Memory entries are triggered
when the FDC threshold is reached.
DEM_TRIGGER_ON_PE
NDING
Event Memory entries are triggered if
the UDS DTC status bit 2
(pendingDTC) changes from 0 to 1.
DEM_TRIGGER_ON_TES
T_FAILED
Event Memory entries are triggered if
the UDS DTC status bit 0 (testFailed)
changes from 0 to 1.
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
dependency: DemTypeOfFreezeFrameRecordNumeration ==
DEM_FF_RECNUM_CONFIGURED
Name
DemFreezeFrameRecordUpdate [ECUC_Dem_00802]
Description
This parameter deﬁnes the case, when the freeze frame record is
stored/updated.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_UPDATE_RECORD
_NO
This record is only captured for new
event memory entries.
DEM_UPDATE_RECORD
_YES
This record is captured every time.
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.49
DemFreezeFrameRecNumClass
DemFreezeFrameRecNumClass
454 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 455 -->

| SWS Item                 | [ECUC Dem 00775] _ _                                                                                                                                                                                                                                                                                              |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemFreezeFrameRecNumClass                                                                                                                                                                                                                                                                                         |
| Description              | This container contains a list of dedicated, different freeze frame record numbers assigned to an event. The order of record numbers in this list is assigned to the chronological order of the according freeze frame records. dependency: DemTypeOfFreezeFrameRecordNumeration = DEM FF RECNUM CONFIGURED _ _ _ |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                   |

| Name                             | DemFreezeFrameRecordClassRef [ECUC Dem 00800] _ _                                                    |     |              |
| -------------------------------- | ---------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This parameter references record number(s) for a freeze frame record. Attributes: requiresIndex=true |     |              |
| Multiplicity                     | 1..254                                                                                               |     |              |
| Type                             | Reference to DemFreezeFrameRecordClass                                                               |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                |     |              |
| Post-Build Variant Value         | false                                                                                                |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                     | X   | All Variants |
|                                  | Link time                                                                                            | –   |              |
|                                  | Post-build time                                                                                      | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                     | X   | All Variants |
|                                  | Link time                                                                                            | –   |              |
|                                  | Post-build time                                                                                      | –   |              |
| Scope / Dependency               | scope: ECU dependency: DemTypeOfFreezeFrameRecordNumeration = DEM FF RECNUM CONFIGURED _ _ _         |     |              |

| SWS Item                 | [ECUC Dem 00664] _ _                                                                      |
| ------------------------ | ----------------------------------------------------------------------------------------- |
| Container Name           | DemExtendedDataClass                                                                      |
| Description              | This class contains the combinations of extended data records for an extended data class. |
| Configuration Parameters |                                                                                           |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
SWS Item
[ECUC_Dem_00775]
Container Name
DemFreezeFrameRecNumClass
Description
This container contains a list of dedicated, different freeze frame record
numbers assigned to an event. The order of record numbers in this list
is assigned to the chronological order of the according freeze frame
records.
dependency: DemTypeOfFreezeFrameRecordNumeration =
DEM_FF_RECNUM_CONFIGURED
Conﬁguration Parameters
Name
DemFreezeFrameRecordClassRef [ECUC_Dem_00800]
Description
This parameter references record number(s) for a freeze frame record.
Attributes:
requiresIndex=true
Multiplicity
1..254
Type
Reference to DemFreezeFrameRecordClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemTypeOfFreezeFrameRecordNumeration =
DEM_FF_RECNUM_CONFIGURED
No Included Containers
10.2.50
DemExtendedDataClass
DemExtendedDataClass
SWS Item
[ECUC_Dem_00664]
Container Name
DemExtendedDataClass
Description
This class contains the combinations of extended data records for an
extended data class.
Conﬁguration Parameters
455 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 456 -->

| Name                             | DemExtendedDataRecordClassRef [ECUC Dem 00774] _ _                                                |     |              |
| -------------------------------- | ------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | This reference contains the link to an extended data class record. Attributes: requiresIndex=true |     |              |
| Multiplicity                     | 1..253                                                                                            |     |              |
| Type                             | Reference to DemExtendedDataRecordClass                                                           |     |              |
| Post-Build Variant Multiplicity  | false                                                                                             |     |              |
| Post-Build Variant Value         | false                                                                                             |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                  | X   | All Variants |
|                                  | Link time                                                                                         | –   |              |
|                                  | Post-build time                                                                                   | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                  | X   | All Variants |
|                                  | Link time                                                                                         | –   |              |
|                                  | Post-build time                                                                                   | –   |              |
| Scope / Dependency               |                                                                                                   |     |              |

| SWS Item                 | [ECUC Dem 00665] _ _                                                                                                                           |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemExtendedDataRecordClass                                                                                                                     |
| Description              | This container contains the configuration (parameters) for an extended data record class. It is assembled out of one or several data elements. |
| Configuration Parameters |                                                                                                                                                |

| Name                            | DemDataElementClassRef [ECUC Dem 00771] _ _                                              |
| ------------------------------- | ---------------------------------------------------------------------------------------- |
| Description                     | This reference contains the link to a data element class. Attributes: requiresIndex=true |
| Multiplicity                    | 1..255                                                                                   |
| Type                            | Reference to DemDataElementClass                                                         |
| Post-Build Variant Multiplicity | false                                                                                    |
| Post-Build Variant Value        | false                                                                                    |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemExtendedDataRecordClassRef [ECUC_Dem_00774]
Description
This reference contains the link to an extended data class record.
Attributes:
requiresIndex=true
Multiplicity
1..253
Type
Reference to DemExtendedDataRecordClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
No Included Containers
10.2.51
DemExtendedDataRecordClass
DemExtendedDataRecordClass
SWS Item
[ECUC_Dem_00665]
Container Name
DemExtendedDataRecordClass
Description
This container contains the conﬁguration (parameters) for an extended
data record class.
It is assembled out of one or several data elements.
Conﬁguration Parameters
Name
DemDataElementClassRef [ECUC_Dem_00771]
Description
This reference contains the link to a data element class.
Attributes:
requiresIndex=true
Multiplicity
1..255
Type
Reference to DemDataElementClass
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
456 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 457 -->

| Multiplicity Configuration Class | Pre-compile time | X   | All Variants |
| -------------------------------- | ---------------- | --- | ------------ |
|                                  | Link time        | –   |              |
|                                  | Post-build time  | –   |              |
| Value Configuration Class        | Pre-compile time | X   | All Variants |
|                                  | Link time        | –   |              |
|                                  | Post-build time  | –   |              |
| Scope / Dependency               |                  |     |              |

| Name                      | DemExtendedDataRecordNumber [ECUC Dem 00666] _ _                                                                                                                                                                                                                                                                 |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | This configuration parameter specifies an unique identifier for an extended data record. One or more extended data records can be assigned to one diagnostic event/DTC. 0x00 is reserved by ISO (therefore the minimal value equals 1) 0xF0 to 0xFF are reserved by ISO (therefore the maximal value equals 239) |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                                                |     |              |
| Type                      | EcucIntegerParamDef                                                                                                                                                                                                                                                                                              |     |              |
| Range                     | 1 .. 239                                                                                                                                                                                                                                                                                                         |     |              |
| Default Value             |                                                                                                                                                                                                                                                                                                                  |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                                                            |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                                 | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                                                        | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                                                  | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                                                                                                                                       |     |              |

| Name         | DemExtendedDataRecordTrigger [ECUC Dem 00804] _ _    |                                                                                                            |
| ------------ | ---------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Description  | Defines the trigger to store the ExtendedDataRecord. |                                                                                                            |
| Multiplicity | 1                                                    |                                                                                                            |
| Type         | EcucEnumerationParamDef                              |                                                                                                            |
| Range        | DEM TRIGGER ON CO _ _ _ NFIRMED                      | ExtendedDataRecord will be stored when the event status confirmed bit changes from 0 to 1.                 |
|              | DEM TRIGGER ON FD _ _ _ C THRESHOLD _                | ExtendedDataRecord will be stored when the FDC reaches its threshold.                                      |
|              | DEM TRIGGER ON MIR _ _ _ ROR                         | ExtendedDataRecord will be stored when the event is transferred to the mirror memory.                      |
|              | DEM TRIGGER ON PAS _ _ _ SED                         | ExtendedDataRecord will be stored when the event is reported as passed (testFailed bit transition 1 –> 0). |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
Name
DemExtendedDataRecordNumber [ECUC_Dem_00666]
Description
This conﬁguration parameter speciﬁes an unique identiﬁer for an
extended data record.
One or more extended data records can be assigned to one diagnostic
event/DTC.
0x00 is reserved by ISO (therefore the minimal value equals 1)
0xF0 to 0xFF are reserved by ISO (therefore the maximal value equals
239)
Multiplicity
Type
EcucIntegerParamDef
Range
1 .. 239
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemExtendedDataRecordTrigger [ECUC_Dem_00804]
Description
Deﬁnes the trigger to store the ExtendedDataRecord.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_TRIGGER_ON_CO
NFIRMED
ExtendedDataRecord will be stored
when the event status conﬁrmed bit
changes from 0 to 1.
DEM_TRIGGER_ON_FD
C_THRESHOLD
ExtendedDataRecord will be stored
when the FDC reaches its threshold.
DEM_TRIGGER_ON_MIR
ROR
ExtendedDataRecord will be stored
when the event is transferred to the
mirror memory.
DEM_TRIGGER_ON_PAS
SED
ExtendedDataRecord will be stored
when the event is reported as passed
(testFailed bit transition 1 –> 0).
457 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 458 -->

|                           | DEM TRIGGER ON PE _ _ _ NDING                                                                                                          | ExtendedDataRecord will be stored when the event status pending bit changes from 0 to 1. |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ------------ |
|                           | DEM TRIGGER ON TES ExtendedDataRecord will be stored _ _ _ T FAILED when the event status test failed bit _ changes from 0 to 1. false |                                                                                          |              |
| Post-Build Variant Value  |                                                                                                                                        |                                                                                          |              |
| Value Configuration Class | Pre-compile time                                                                                                                       | X                                                                                        | All Variants |
|                           | Link time                                                                                                                              | –                                                                                        |              |
|                           | Post-build time                                                                                                                        | –                                                                                        |              |
| Scope / Dependency        | scope: local                                                                                                                           |                                                                                          |              |

| Name                      | DemExtendedDataRecordUpdate [ECUC Dem 00621] _ _                                                                          |                                                                          |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ | ------------ |
| Description               | This extended data record is captured if the configured trigger condition in "DemExtendedDataRecordTrigger" is fulfilled. |                                                                          |              |
| Multiplicity              | 1                                                                                                                         |                                                                          |              |
| Type                      | EcucEnumerationParamDef                                                                                                   |                                                                          |              |
| Range                     | DEM UPDATE RECORD _ _ NO _                                                                                                | This extended data record is only captured for new event memory entries. |              |
|                           | DEM UPDATE RECORD This extended data record is captured _ _ YES every time. _ false                                       |                                                                          |              |
| Post-Build Variant Value  |                                                                                                                           |                                                                          |              |
| Value Configuration Class | Pre-compile time                                                                                                          | X                                                                        | All Variants |
|                           | Link time                                                                                                                 | –                                                                        |              |
|                           | Post-build time                                                                                                           | –                                                                        |              |
| Scope / Dependency        | scope: ECU                                                                                                                |                                                                          |              |

| SWS Item                 | [ECUC Dem 00610] _ _                                                                                |
| ------------------------ | --------------------------------------------------------------------------------------------------- |
| Container Name           | DemDataElementClass                                                                                 |
| Description              | This container contains the configuration (parameters) for an internal/external data element class. |
| Configuration Parameters |                                                                                                     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DEM_TRIGGER_ON_PE
NDING
ExtendedDataRecord will be stored
when the event status pending bit
changes from 0 to 1.
DEM_TRIGGER_ON_TES
T_FAILED
ExtendedDataRecord will be stored
when the event status test failed bit
changes from 0 to 1.
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
Name
DemExtendedDataRecordUpdate [ECUC_Dem_00621]
Description
This extended data record is captured if the conﬁgured trigger
condition in "DemExtendedDataRecordTrigger" is fulﬁlled.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_UPDATE_RECORD
_NO
This extended data record is only
captured for new event memory
entries.
DEM_UPDATE_RECORD
_YES
This extended data record is captured
every time.
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.52
DemDataElementClass
DemDataElementClass
SWS Item
[ECUC_Dem_00610]
Container Name
DemDataElementClass
Description
This container contains the conﬁguration (parameters) for an
internal/external data element class.
Conﬁguration Parameters
458 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 459 -->

| Container Choices              |              |                                                                                                                                                                                                                                                                                                                           |
| ------------------------------ | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name                 | Multiplicity | Scope / Dependency                                                                                                                                                                                                                                                                                                        |
| DemExternalCSData ElementClass | 0..1         | This container contains the configuration (parameters) for an external client/server based data element class. It defines, how the Dem can obtain the value of the data element from either a SW-C or another BSW module. Whether a client/server port or a C function-call is used, is defined by DemDataElementUsePort. |
| DemExternalSRData ElementClass | 0..1         | This container contains the configuration (parameters) for an external sender/receiver based data element class. It defines, how the Dem can obtain the value of the data element from a SW-C, by using a sender/receiver port.                                                                                           |
| DemInternalDataElement Class   | 0..1         | This container contains the configuration (parameters) for an internal data element class.                                                                                                                                                                                                                                |

| SWS Item                 | [ECUC Dem 00875] _ _                                                                                                                                 |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemDataElementInstance                                                                                                                               |
| Description              | Instance Reference to the primitive data in a port where the data element is typed with an ApplicationPrimitveDataType or an ImplementationDataType. |
| Configuration Parameters |                                                                                                                                                      |

| Name                      | DemDataElementInstanceRef [ECUC Dem 00861] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Instance Reference to the primitive data which shall be read or written. Supported are VariableDataPrototypes in SenderReceiverInterfaces and NvDataInterfaces and ParameterDataPrototypes in ParameterInterfaces (read only). This reference is applicable if the AutosarDataPrototype is typed with a ApplicationPrimitiveDataType of category VALUE or BOOLEAN or if the AutosarDataPrototype is typed with a ImplementationDataType of category VALUE or TYPE REFERENCE that in turn boils down to _ VALUE |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |     |              |
| Type                      | Instance reference to AUTOSAR-DATA-PROTOTYPE context: ROOT- SW-COMPOSITION-PROTOTYPE SW-COMPONENT-PROTOTYPE PORT-PROTOTYPE                                                                                                                                                                                                                                                                                                                                                                                     |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | –   |              |
| Scope / Dependency        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Container Choices
Container Name
Multiplicity
Scope / Dependency
DemExternalCSData
ElementClass
0..1
This container contains the conﬁguration (parameters)
for an external client/server based data element class.
It deﬁnes, how the Dem can obtain the value of the data
element from either a SW-C or another BSW module.
Whether a client/server port or a C function-call is used,
is deﬁned by DemDataElementUsePort.
DemExternalSRData
ElementClass
0..1
This container contains the conﬁguration (parameters)
for an external sender/receiver based data element
class. It deﬁnes, how the Dem can obtain the value of
the data element from a SW-C, by using a
sender/receiver port.
DemInternalDataElement
Class
0..1
This container contains the conﬁguration (parameters)
for an internal data element class.
10.2.53
DemDataElementInstance
DemDataElementInstance
SWS Item
[ECUC_Dem_00875]
Container Name
DemDataElementInstance
Description
Instance Reference to the primitive data in a port where the data
element is typed with an ApplicationPrimitveDataType or an
ImplementationDataType.
Conﬁguration Parameters
Name
DemDataElementInstanceRef [ECUC_Dem_00861]
Description
Instance Reference to the primitive data which shall be read or written.
Supported are VariableDataPrototypes in SenderReceiverInterfaces
and NvDataInterfaces and ParameterDataPrototypes in
ParameterInterfaces (read only).
This reference is applicable if the AutosarDataPrototype is typed with a
ApplicationPrimitiveDataType of category VALUE or BOOLEAN or if
the AutosarDataPrototype is typed with a ImplementationDataType of
category VALUE or TYPE_REFERENCE that in turn boils down to
VALUE
Multiplicity
Type
Instance reference to AUTOSAR-DATA-PROTOTYPE context: ROOT-
SW-COMPOSITION-PROTOTYPE SW-COMPONENT-PROTOTYPE
PORT-PROTOTYPE
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
459 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 460 -->

| SWS Item                 | [ECUC Dem 00684] _ _                                                                       |
| ------------------------ | ------------------------------------------------------------------------------------------ |
| Container Name           | DemInternalDataElementClass                                                                |
| Description              | This container contains the configuration (parameters) for an internal data element class. |
| Configuration Parameters |                                                                                            |

| Name                      | DemDataElementDataSize [ECUC Dem 00614] _ _    |     |              |
| ------------------------- | ---------------------------------------------- | --- | ------------ |
| Description               | Defines the size of the data element in bytes. |     |              |
| Multiplicity              | 1                                              |     |              |
| Type                      | EcucIntegerParamDef                            |     |              |
| Range                     | 1 .. 255                                       |     |              |
| Default Value             |                                                |     |              |
| Post-Build Variant Value  | false                                          |     |              |
| Value Configuration Class | Pre-compile time                               | X   | All Variants |
|                           | Link time                                      | –   |              |
|                           | Post-build time                                | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemInternalDataElement  |     |              |

| Name         | DemInternalDataElement [ECUC Dem 00616] _ _                                              |                                                                                          |
| ------------ | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Description  | This parameter defines the Dem-internal data value, which is mapped to the data element. |                                                                                          |
| Multiplicity | 1                                                                                        |                                                                                          |
| Type         | EcucEnumerationParamDef                                                                  |                                                                                          |
| Range        | DEM AGINGCTR DOWN _ _ CNT                                                                | map down-counting Dem-internal aging counter, max. range: 1 byte                         |
|              | DEM AGINGCTR UPCN _ _ T                                                                  | map up-counting Dem-internal aging counter, max. range: 1 byte                           |
|              | DEM CURRENT FDC _ _                                                                      | map Dem-internal fault detection counter, max. range: 1 byte                             |
|              | DEM CYCLES SINCE FI _ _ _ RST FAILED _                                                   | map Dem-internal Operation Cycle Counter - Cycles since first failed, max. range: 1 byte |
|              | DEM CYCLES SINCE L _ _ _ AST FAILED _                                                    | map Dem-internal Operation Cycle Counter - Cycles since last failed, max. range: 1 byte  |
|              | DEM FAILED CYCLES _ _                                                                    | map Dem-internal Operation Cycle Counter - Failed cycles, max. range: 1 byte             |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
No Included Containers
10.2.54
DemInternalDataElementClass
DemInternalDataElementClass
SWS Item
[ECUC_Dem_00684]
Container Name
DemInternalDataElementClass
Description
This container contains the conﬁguration (parameters) for an internal
data element class.
Conﬁguration Parameters
Name
DemDataElementDataSize [ECUC_Dem_00614]
Description
Deﬁnes the size of the data element in bytes.
Multiplicity
Type
EcucIntegerParamDef
Range
1 .. 255
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemInternalDataElement
Name
DemInternalDataElement [ECUC_Dem_00616]
Description
This parameter deﬁnes the Dem-internal data value, which is mapped
to the data element.
Multiplicity
Type
EcucEnumerationParamDef
Range
DEM_AGINGCTR_DOWN
CNT
map down-counting Dem-internal
aging counter, max. range: 1 byte
DEM_AGINGCTR_UPCN
T
map up-counting Dem-internal aging
counter, max. range: 1 byte
DEM_CURRENT_FDC
map Dem-internal fault detection
counter, max. range: 1 byte
DEM_CYCLES_SINCE_FI
RST_FAILED
map Dem-internal Operation Cycle
Counter - Cycles since ﬁrst failed, max.
range: 1 byte
DEM_CYCLES_SINCE_L
AST_FAILED
map Dem-internal Operation Cycle
Counter - Cycles since last failed, max.
range: 1 byte
DEM_FAILED_CYCLES
map Dem-internal Operation Cycle
Counter - Failed cycles, max. range: 1
byte
460 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 461 -->

|                           | DEM MAX FDC DURIN _ _ _ G CURRENT CYCLE _ _                                                                                                         | map Dem-internal DTC Fault Detection Counter maximum value during current operation cycle, max. range: 1 byte |              |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ------------ |
|                           | DEM MAX FDC SINCE _ _ _ _ LAST CLEAR _                                                                                                              | map Dem-internal DTC Fault Detection Counter maximum value since last clear, max. range: 1 byte               |              |
|                           | DEM OCCCTR _                                                                                                                                        | map Dem-internal occurrence counter, max. range: 1 byte                                                       |              |
|                           | DEM OVFLIND _                                                                                                                                       | map Dem-internal overflow indication, max. range: 1 byte (0 = False, 1 = True)                                |              |
|                           | DEM SIGNIFICANCE map (static) Dem-internal event _ significance (refer to DemDTCSignificance), max. range: 1 byte (0 = OCCURRENCE, 1 = FAULT) false |                                                                                                               |              |
| Post-Build Variant Value  |                                                                                                                                                     |                                                                                                               |              |
| Value Configuration Class | Pre-compile time                                                                                                                                    | X                                                                                                             | All Variants |
|                           | Link time                                                                                                                                           | –                                                                                                             |              |
|                           | Post-build time                                                                                                                                     | –                                                                                                             |              |
| Scope / Dependency        | scope: ECU                                                                                                                                          |                                                                                                               |              |

| SWS Item                 | [ECUC Dem 00668] _ _                                                                                                                                                                                                                                                                                                      |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemExternalCSDataElementClass                                                                                                                                                                                                                                                                                             |
| Description              | This container contains the configuration (parameters) for an external client/server based data element class. It defines, how the Dem can obtain the value of the data element from either a SW-C or another BSW module. Whether a client/server port or a C function-call is used, is defined by DemDataElementUsePort. |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                           |

| Name                     | DemDataElementDataSize [ECUC Dem 00646] _ _    |     |
| ------------------------ | ---------------------------------------------- | --- |
| Description              | Defines the size of the data element in bytes. |     |
| Multiplicity             | 1                                              |     |
| Type                     | EcucIntegerParamDef                            |     |
| Range                    | 1 .. 255                                       |     |
| Default Value            |                                                |     |
| Post-Build Variant Value | false                                          |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DEM_MAX_FDC_DURIN
G_CURRENT_CYCLE
map Dem-internal DTC Fault Detection
Counter maximum value during current
operation cycle, max. range: 1 byte
DEM_MAX_FDC_SINCE_
LAST_CLEAR
map Dem-internal DTC Fault Detection
Counter maximum value since last
clear, max. range: 1 byte
DEM_OCCCTR
map Dem-internal occurrence counter,
max. range: 1 byte
DEM_OVFLIND
map Dem-internal overﬂow indication,
max. range: 1 byte (0 = False, 1 =
True)
DEM_SIGNIFICANCE
map (static) Dem-internal event
signiﬁcance (refer to
DemDTCSigniﬁcance), max. range: 1
byte (0 = OCCURRENCE, 1 = FAULT)
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.55
DemExternalCSDataElementClass
DemExternalCSDataElementClass
SWS Item
[ECUC_Dem_00668]
Container Name
DemExternalCSDataElementClass
Description
This container contains the conﬁguration (parameters) for an external
client/server based data element class.
It deﬁnes, how the Dem can obtain the value of the data element from
either a SW-C or another BSW module. Whether a client/server port or
a C function-call is used, is deﬁned by DemDataElementUsePort.
Conﬁguration Parameters
Name
DemDataElementDataSize [ECUC_Dem_00646]
Description
Deﬁnes the size of the data element in bytes.
Multiplicity
Type
EcucIntegerParamDef
Range
1 .. 255
Default Value
Post-Build Variant
Value
false
461 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 462 -->

| Value Configuration Class | Pre-compile time | X   | All Variants |
| ------------------------- | ---------------- | --- | ------------ |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: ECU       |     |              |

| Name                             | DemDataElementReadFnc [ECUC Dem 00619] _ _                                                                                                           |     |              |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description                      | In case of DemDataElementUsePort is false, this parameter defines the prototype of the C function "ReadDataElement" used to get the according value. |     |              |
| Multiplicity                     | 0..1                                                                                                                                                 |     |              |
| Type                             | EcucFunctionNameDef                                                                                                                                  |     |              |
| Default Value                    |                                                                                                                                                      |     |              |
| Regular Expression               |                                                                                                                                                      |     |              |
| Post-Build Variant Multiplicity  | false                                                                                                                                                |     |              |
| Post-Build Variant Value         | false                                                                                                                                                |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                     | X   | All Variants |
|                                  | Link time                                                                                                                                            | –   |              |
|                                  | Post-build time                                                                                                                                      | –   |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                     | X   | All Variants |
|                                  | Link time                                                                                                                                            | –   |              |
|                                  | Post-build time                                                                                                                                      | –   |              |
| Scope / Dependency               | scope: ECU                                                                                                                                           |     |              |

| Name                      | DemDataElementUsePort [ECUC Dem 00647] _ _                                                                                                                                                                                                                                     |     |              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --- | ------------ |
| Description               | If the parameter is set to True, a R-Port is generated, to obtain the data element (interface DataServices {Data}). If the parameter is set to _ False, the information is obtained by C function-call on another BSW module specified by the parameter DemDataElementReadFnc. |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                              |     |              |
| Type                      | EcucBooleanParamDef                                                                                                                                                                                                                                                            |     |              |
| Default Value             |                                                                                                                                                                                                                                                                                |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                          |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                               | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                      | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                | –   |              |
| Scope / Dependency        | scope: ECU                                                                                                                                                                                                                                                                     |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDataElementReadFnc [ECUC_Dem_00619]
Description
In case of DemDataElementUsePort is false, this parameter deﬁnes
the prototype of the C function "ReadDataElement" used to get the
according value.
Multiplicity
0..1
Type
EcucFunctionNameDef
Default Value
Regular Expression
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDataElementUsePort [ECUC_Dem_00647]
Description
If the parameter is set to True, a R-Port is generated, to obtain the data
element (interface DataServices_{Data}). If the parameter is set to
False, the information is obtained by C function-call on another BSW
module speciﬁed by the parameter DemDataElementReadFnc.
Multiplicity
Type
EcucBooleanParamDef
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
462 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 463 -->

| SWS Item                 | [ECUC Dem 00669] _ _                                                                                                                                                                                                            |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemExternalSRDataElementClass                                                                                                                                                                                                   |
| Description              | This container contains the configuration (parameters) for an external sender/receiver based data element class. It defines, how the Dem can obtain the value of the data element from a SW-C, by using a sender/receiver port. |
| Configuration Parameters |                                                                                                                                                                                                                                 |

| Name                      | DemDataElementDataSize [ECUC Dem 00615] _ _   |     |              |
| ------------------------- | --------------------------------------------- | --- | ------------ |
| Description               | Defines the size of the data element in bits. |     |              |
| Multiplicity              | 1                                             |     |              |
| Type                      | EcucIntegerParamDef                           |     |              |
| Range                     | 1 .. 255                                      |     |              |
| Default Value             |                                               |     |              |
| Post-Build Variant Value  | false                                         |     |              |
| Value Configuration Class | Pre-compile time                              | X   | All Variants |
|                           | Link time                                     | –   |              |
|                           | Post-build time                               | –   |              |
| Scope / Dependency        | scope: ECU                                    |     |              |

| Name                             | DemDataElementDataType [ECUC Dem 00840] _ _                                |                              |              |
| -------------------------------- | -------------------------------------------------------------------------- | ---------------------------- | ------------ |
| Description                      | Provide the implementation data type of data belonging to a external data. |                              |              |
| Multiplicity                     | 1                                                                          |                              |              |
| Type                             | EcucEnumerationParamDef                                                    |                              |              |
| Range                            | BOOLEAN                                                                    | type of the data is boolean. |              |
|                                  | SINT16                                                                     | type of the data is sint16.  |              |
|                                  | SINT32                                                                     | type of the data is sint32.  |              |
|                                  | SINT8                                                                      | type of the data is sint8.   |              |
|                                  | UINT16                                                                     | type of the data is uint16.  |              |
|                                  | UINT32                                                                     | type of the data is uint32.  |              |
|                                  | UINT8 type of the data is uint8. false                                     |                              |              |
| Post-Build Variant Multiplicity  |                                                                            |                              |              |
| Post-Build Variant Value         | false                                                                      |                              |              |
| Multiplicity Configuration Class | Pre-compile time                                                           | X                            | All Variants |
|                                  | Link time                                                                  | –                            |              |
|                                  | Post-build time                                                            | –                            |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
10.2.56
DemExternalSRDataElementClass
DemExternalSRDataElementClass
SWS Item
[ECUC_Dem_00669]
Container Name
DemExternalSRDataElementClass
Description
This container contains the conﬁguration (parameters) for an external
sender/receiver based data element class. It deﬁnes, how the Dem can
obtain the value of the data element from a SW-C, by using a
sender/receiver port.
Conﬁguration Parameters
Name
DemDataElementDataSize [ECUC_Dem_00615]
Description
Deﬁnes the size of the data element in bits.
Multiplicity
Type
EcucIntegerParamDef
Range
1 .. 255
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDataElementDataType [ECUC_Dem_00840]
Description
Provide the implementation data type of data belonging to a external
data.
Multiplicity
Type
EcucEnumerationParamDef
Range
BOOLEAN
type of the data is boolean.
SINT16
type of the data is sint16.
SINT32
type of the data is sint32.
SINT8
type of the data is sint8.
UINT16
type of the data is uint16.
UINT32
type of the data is uint32.
UINT8
type of the data is uint8.
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
463 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 464 -->

| Value Configuration Class | Pre-compile time                   | X   | All Variants |
| ------------------------- | ---------------------------------- | --- | ------------ |
|                           | Link time                          | –   |              |
|                           | Post-build time                    | –   |              |
| Scope / Dependency        | scope: ECU dependency: DemDataSize |     |              |

| Name                             | DemDataElementEndianness [ECUC Dem 00841] _ _                                                                                                                           |                                                         |              |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- | ------------ |
| Description                      | Defines the endianness of the data belonging to an external data. If no DemDataElementEndianness is defined the value of DemDataElementDefaultEndianness is applicable. |                                                         |              |
| Multiplicity                     | 0..1                                                                                                                                                                    |                                                         |              |
| Type                             | EcucEnumerationParamDef                                                                                                                                                 |                                                         |              |
| Range                            | BIG ENDIAN _                                                                                                                                                            | Most significant byte shall come at the lowest address. |              |
|                                  | LITTLE ENDIAN _                                                                                                                                                         | Most significant byte shall come highest address        |              |
|                                  | OPAQUE opaque data endianness false                                                                                                                                     |                                                         |              |
| Post-Build Variant Multiplicity  |                                                                                                                                                                         |                                                         |              |
| Post-Build Variant Value         | false                                                                                                                                                                   |                                                         |              |
| Multiplicity Configuration Class | Pre-compile time                                                                                                                                                        | X                                                       | All Variants |
|                                  | Link time                                                                                                                                                               | –                                                       |              |
|                                  | Post-build time                                                                                                                                                         | –                                                       |              |
| Value Configuration Class        | Pre-compile time                                                                                                                                                        | X                                                       | All Variants |
|                                  | Link time                                                                                                                                                               | –                                                       |              |
|                                  | Post-build time                                                                                                                                                         | –                                                       |              |
| Scope / Dependency               | scope: local dependency: DemDataElementDefaultEndianness                                                                                                                |                                                         |              |

| Included Containers    |              |                                                                                                                                                                                                                                                                        |
| ---------------------- | ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name         | Multiplicity | Scope / Dependency                                                                                                                                                                                                                                                     |
| DemDiagnosisScaling    | 0..1         | This container contains the configuration (parameters) of an alternative Diagnosis Representation. Out if this the scaling between Diagnosis and ECU internal representation and vice versa can be calculated.                                                         |
| DemSRDataElement Class | 0..1         | This container defines the source of data in a provided port which shall be read for a external data element This container shall contain either one DemSubElementInDataElementInstance OR DemDataElementInstance OR DemSubElementInImplDataElementInstance reference. |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
dependency: DemDataSize
Name
DemDataElementEndianness [ECUC_Dem_00841]
Description
Deﬁnes the endianness of the data belonging to an external data.
If no DemDataElementEndianness is deﬁned the value of
DemDataElementDefaultEndianness is applicable.
Multiplicity
0..1
Type
EcucEnumerationParamDef
Range
BIG_ENDIAN
Most signiﬁcant byte shall come at the
lowest address.
LITTLE_ENDIAN
Most signiﬁcant byte shall come
highest address
OPAQUE
opaque data endianness
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: local
dependency: DemDataElementDefaultEndianness
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemDiagnosisScaling
0..1
This container contains the conﬁguration (parameters)
of an alternative Diagnosis Representation. Out if this
the scaling between Diagnosis and ECU internal
representation and vice versa can be calculated.
DemSRDataElement
Class
0..1
This container deﬁnes the source of data in a provided
port which shall be read for a external data element
This container shall contain either one
DemSubElementInDataElementInstance OR
DemDataElementInstance OR
DemSubElementInImplDataElementInstance reference.
464 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 465 -->

| SWS Item                 | [ECUC Dem 00842] _ _                                                                                                                                                                                                                                                   |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemSRDataElementClass                                                                                                                                                                                                                                                  |
| Description              | This container defines the source of data in a provided port which shall be read for a external data element This container shall contain either one DemSubElementInDataElementInstance OR DemDataElementInstance OR DemSubElementInImplDataElementInstance reference. |
| Configuration Parameters |                                                                                                                                                                                                                                                                        |

| Container Choices                       |              |                                                                                                                                                                                          |
| --------------------------------------- | ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name                          | Multiplicity | Scope / Dependency                                                                                                                                                                       |
| DemDataElement Instance                 | 0..1         | Instance Reference to the primitive data in a port where the data element is typed with an ApplicationPrimitveDataType or an ImplementationDataType.                                     |
| DemSubElementInData ElementInstance     | 0..1         | Instance Reference to the primitve sub-element (at any level) of composite data in a port where the data element is typed with an ApplicationCompositeDataType.                          |
| DemSubElementInImpl DataElementInstance | 0..1         | Instance Reference to the primitve sub-element (at any level) of composite data in a port where the data element is typed with an ImplementationDataType of category STRUCTURE or ARRAY. |

| SWS Item                 | [ECUC Dem 00874] _ _                                                                                                                                            |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemSubElementInDataElementInstance                                                                                                                              |
| Description              | Instance Reference to the primitve sub-element (at any level) of composite data in a port where the data element is typed with an ApplicationCompositeDataType. |
| Configuration Parameters |                                                                                                                                                                 |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
10.2.57
DemSRDataElementClass
DemSRDataElementClass
SWS Item
[ECUC_Dem_00842]
Container Name
DemSRDataElementClass
Description
This container deﬁnes the source of data in a provided port which shall
be read for a external data element
This container shall contain either one
DemSubElementInDataElementInstance OR
DemDataElementInstance OR
DemSubElementInImplDataElementInstance reference.
Conﬁguration Parameters
Container Choices
Container Name
Multiplicity
Scope / Dependency
DemDataElement
Instance
0..1
Instance Reference to the primitive data in a port where
the data element is typed with an
ApplicationPrimitveDataType or an
ImplementationDataType.
DemSubElementInData
ElementInstance
0..1
Instance Reference to the primitve sub-element (at any
level) of composite data in a port where the data element
is typed with an ApplicationCompositeDataType.
DemSubElementInImpl
DataElementInstance
0..1
Instance Reference to the primitve sub-element (at any
level) of composite data in a port where the data
element is typed with an ImplementationDataType of
category STRUCTURE or ARRAY.
10.2.58
DemSubElementInDataElementInstance
DemSubElementInDataElementInstance
SWS Item
[ECUC_Dem_00874]
Container Name
DemSubElementInDataElementInstance
Description
Instance Reference to the primitve sub-element (at any level) of
composite data in a port where the data element is typed with an
ApplicationCompositeDataType.
Conﬁguration Parameters
465 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 466 -->

| Name                      | DemSubElementInDataElementInstanceRef [ECUC Dem 00860] _ _                                                                                                                                                                                                                                                                                                                             |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Instance Reference to the primitve sub-element (at any level) of composite data in a port which shall be read or written. Supported are VariableDataPrototypes in SenderReceiverInterfaces and NvDataInterfaces and ParameterDataPrototypes in ParameterInterfaces (read only). This reference is applicable if the AutosarDataPrototype is typed with a ApplicationCompositeDataType. |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                                                                                                                      |     |              |
| Type                      | Instance reference to AUTOSAR-DATA-PROTOTYPE context: ROOT- SW-COMPOSITION-PROTOTYPE SW-COMPONENT-PROTOTYPE PORT-PROTOTYPE AUTOSAR-DATA-PROTOTYPE APPLICATION- COMPOSITE-ELEMENT-DATA-PROTOTYPE*                                                                                                                                                                                       |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                                                                                                                                  |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                                                                                                       | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                                                                                                                              | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                                                                                                                        | –   |              |
| Scope / Dependency        |                                                                                                                                                                                                                                                                                                                                                                                        |     |              |

| SWS Item                 | [ECUC Dem 00876] _ _                                                                                                                                                                     |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemSubElementInImplDataElementInstance                                                                                                                                                   |
| Description              | Instance Reference to the primitve sub-element (at any level) of composite data in a port where the data element is typed with an ImplementationDataType of category STRUCTURE or ARRAY. |
| Configuration Parameters |                                                                                                                                                                                          |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemSubElementInDataElementInstanceRef [ECUC_Dem_00860]
Description
Instance Reference to the primitve sub-element (at any level) of
composite data in a port which shall be read or written.
Supported are VariableDataPrototypes in SenderReceiverInterfaces
and NvDataInterfaces and ParameterDataPrototypes in
ParameterInterfaces (read only).
This reference is applicable if the AutosarDataPrototype is typed with a
ApplicationCompositeDataType.
Multiplicity
Type
Instance reference to AUTOSAR-DATA-PROTOTYPE context: ROOT-
SW-COMPOSITION-PROTOTYPE SW-COMPONENT-PROTOTYPE
PORT-PROTOTYPE AUTOSAR-DATA-PROTOTYPE APPLICATION-
COMPOSITE-ELEMENT-DATA-PROTOTYPE*
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
No Included Containers
10.2.59
DemSubElementInImplDataElementInstance
DemSubElementInImplDataElementInstance
SWS Item
[ECUC_Dem_00876]
Container Name
DemSubElementInImplDataElementInstance
Description
Instance Reference to the primitve sub-element (at any level) of
composite data in a port where the data element is typed with an
ImplementationDataType of category STRUCTURE or ARRAY.
Conﬁguration Parameters
466 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 467 -->

| Name                      | DemSubElementInImplDataElementInstanceRef [ECUC Dem 00862] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |     |              |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Instance Reference to the primitve sub-element (at any level) of composite data in a port which shall be read or written. Supported are VariableDataPrototypes in SenderReceiverInterfaces and NvDataInterfaces and ParameterDataPrototypes in ParameterInterfaces (read only). This reference is applicable if the AutosarDataPrototype is typed with a ImplementationDataType of category STRUCTURE or ARRAY. Please note that in case of ARRAY the index attribute in the target reference has to be set to select a single array element. |     |              |
| Multiplicity              | 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |     |              |
| Type                      | Instance reference to IMPLEMENTATION-DATA-TYPE-ELEMENT context: ROOT-SW-COMPOSITION-PROTOTYPE SW-COMPONENT- PROTOTYPE PORT-PROTOTYPE AUTOSAR-DATA-PROTOTYPE I MPLEMENTATION-DATA-TYPE-ELEMENT*                                                                                                                                                                                                                                                                                                                                                |     |              |
| Post-Build Variant Value  | false                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | X   | All Variants |
|                           | Link time                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | –   |              |
|                           | Post-build time                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | –   |              |
| Scope / Dependency        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |     |              |

| SWS Item                 | [ECUC Dem 00843] _ _                                                                                                                                                                                           |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemDiagnosisScaling                                                                                                                                                                                            |
| Description              | This container contains the configuration (parameters) of an alternative Diagnosis Representation. Out if this the scaling between Diagnosis and ECU internal representation and vice versa can be calculated. |
| Configuration Parameters |                                                                                                                                                                                                                |

| Container Choices            |              |                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ---------------------------- | ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name               | Multiplicity | Scope / Dependency                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| DemAlternativeData Interface | 0..1         | This container contains the configuration (parameters) of an alternative Diagnosis Representation by the means of a VariableDataPrototoype in a DataInterface. Additionally a reference to PortInterfaceMapping can be defined which provide already the mapping rules between the VariableDataPrototoype in a DataInterface used by the software component (DemSRDataElementClass) and the intended Diagnosis Representation defined by DemExternalSRDataElementClass. |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemSubElementInImplDataElementInstanceRef [ECUC_Dem_00862]
Description
Instance Reference to the primitve sub-element (at any level) of
composite data in a port which shall be read or written.
Supported are VariableDataPrototypes in SenderReceiverInterfaces
and NvDataInterfaces and ParameterDataPrototypes in
ParameterInterfaces (read only).
This reference is applicable if the AutosarDataPrototype is typed with a
ImplementationDataType of category STRUCTURE or ARRAY.
Please note that in case of ARRAY the index attribute in the target
reference has to be set to select a single array element.
Multiplicity
Type
Instance reference to IMPLEMENTATION-DATA-TYPE-ELEMENT
context: ROOT-SW-COMPOSITION-PROTOTYPE SW-COMPONENT-
PROTOTYPE PORT-PROTOTYPE AUTOSAR-DATA-PROTOTYPE I
MPLEMENTATION-DATA-TYPE-ELEMENT*
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
No Included Containers
10.2.60
DemDiagnosisScaling
DemDiagnosisScaling
SWS Item
[ECUC_Dem_00843]
Container Name
DemDiagnosisScaling
Description
This container contains the conﬁguration (parameters) of an alternative
Diagnosis Representation. Out if this the scaling between Diagnosis
and ECU internal representation and vice versa can be calculated.
Conﬁguration Parameters
Container Choices
Container Name
Multiplicity
Scope / Dependency
DemAlternativeData
Interface
0..1
This container contains the conﬁguration (parameters)
of an alternative Diagnosis Representation by the
means of a VariableDataPrototoype in a DataInterface.
Additionally a reference to PortInterfaceMapping can be
deﬁned which provide already the mapping rules
between the VariableDataPrototoype in a DataInterface
used by the software component
(DemSRDataElementClass) and the intended Diagnosis
Representation deﬁned by
DemExternalSRDataElementClass.
467 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 468 -->

| DemAlternativeData Props | 0..1 | This container contains the configuration (parameters) of an alternative Diagnosis Representation by the means of ECU configuration parameters. The physical unit of the alternative data representation is defined by the DataPrototype referenced by DemSRDataElementClass. Additionally the definition of a text table mapping can be a defined for DemDataTypeCategory TEXTTABLE and SCALE LINEAR AND TEXTTABLE _ _ _ |
| ------------------------ | ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| DemAlternativeDataType   | 0..1 | This container contains the configuration (parameters) of an alternative Diagnosis Representation by the means of an ApplicationDataType. Additionally the definition of a text table mapping can be a defined for ApplicationDataTypes of category TEXTTABLE and SCALE LINEAR AND TEXTTABLE. _ _ _                                                                                                                       |

| SWS Item                 | [ECUC Dem 00844] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemAlternativeDataInterface                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Description              | This container contains the configuration (parameters) of an alternative Diagnosis Representation by the means of a VariableDataPrototoype in a DataInterface. Additionally a reference to PortInterfaceMapping can be defined which provide already the mapping rules between the VariableDataPrototoype in a DataInterface used by the software component (DemSRDataElementClass) and the intended Diagnosis Representation defined by DemExternalSRDataElementClass. |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

| Name                      | DemDataElement [ECUC Dem 00845] _ _                                                                                    |     |              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Alternative Diagnosis Representation for the data defined by the means of a VariableDataPrototoype in a DataInterface. |     |              |
| Multiplicity              | 1                                                                                                                      |     |              |
| Type                      | Foreign reference to VARIABLE-DATA-PROTOTYPE                                                                           |     |              |
| Post-Build Variant Value  | false                                                                                                                  |     |              |
| Value Configuration Class | Pre-compile time                                                                                                       | X   | All Variants |
|                           | Link time                                                                                                              | –   |              |
|                           | Post-build time                                                                                                        | –   |              |
| Scope / Dependency        |                                                                                                                        |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
DemAlternativeData
Props
0..1
This container contains the conﬁguration (parameters)
of an alternative Diagnosis Representation by the
means of ECU conﬁguration parameters.
The physical unit of the alternative data representation is
deﬁned by the DataPrototype referenced by
DemSRDataElementClass.
Additionally the deﬁnition of a text table mapping can be
a deﬁned for DemDataTypeCategory TEXTTABLE and
SCALE_LINEAR_AND_TEXTTABLE
DemAlternativeDataType
0..1
This container contains the conﬁguration (parameters)
of an alternative Diagnosis Representation by the
means of an ApplicationDataType.
Additionally the deﬁnition of a text table mapping can be
a deﬁned for ApplicationDataTypes of category
TEXTTABLE and SCALE_LINEAR_AND_TEXTTABLE.
10.2.61
DemAlternativeDataInterface
DemAlternativeDataInterface
SWS Item
[ECUC_Dem_00844]
Container Name
DemAlternativeDataInterface
Description
This container contains the conﬁguration (parameters) of an alternative
Diagnosis Representation by the means of a VariableDataPrototoype in
a DataInterface.
Additionally a reference to PortInterfaceMapping can be deﬁned which
provide already the mapping rules between the
VariableDataPrototoype in a DataInterface used by the software
component (DemSRDataElementClass) and the intended Diagnosis
Representation deﬁned by DemExternalSRDataElementClass.
Conﬁguration Parameters
Name
DemDataElement [ECUC_Dem_00845]
Description
Alternative Diagnosis Representation for the data deﬁned by the
means of a VariableDataPrototoype in a DataInterface.
Multiplicity
Type
Foreign reference to VARIABLE-DATA-PROTOTYPE
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
468 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 469 -->

| Name                             | DemPortInterfaceMapping [ECUC Dem 00846] _ _                                |     |              |
| -------------------------------- | --------------------------------------------------------------------------- | --- | ------------ |
| Description                      | Optional reference to PortInterfaceMapping which defines the mapping rules. |     |              |
| Multiplicity                     | 0..1                                                                        |     |              |
| Type                             | Foreign reference to PORT-INTERFACE-MAPPING                                 |     |              |
| Post-Build Variant Multiplicity  | false                                                                       |     |              |
| Post-Build Variant Value         | false                                                                       |     |              |
| Multiplicity Configuration Class | Pre-compile time                                                            | X   | All Variants |
|                                  | Link time                                                                   | –   |              |
|                                  | Post-build time                                                             | –   |              |
| Value Configuration Class        | Pre-compile time                                                            | X   | All Variants |
|                                  | Link time                                                                   | –   |              |
|                                  | Post-build time                                                             | –   |              |
| Scope / Dependency               |                                                                             |     |              |

| SWS Item                 | [ECUC Dem 00847] _ _                                                                                                                                                                                                                                                                                |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemAlternativeDataType                                                                                                                                                                                                                                                                              |
| Description              | This container contains the configuration (parameters) of an alternative Diagnosis Representation by the means of an ApplicationDataType. Additionally the definition of a text table mapping can be a defined for ApplicationDataTypes of category TEXTTABLE and SCALE LINEAR AND TEXTTABLE. _ _ _ |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                     |

| Name                      | DemApplicationDataType [ECUC Dem 00848] _ _                                                                                            |     |              |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Alternative Diagnosis Representation for the data defined by the means of a ApplicationPrimitiveDataType of category VALUE or BOOLEAN. |     |              |
| Multiplicity              | 1                                                                                                                                      |     |              |
| Type                      | Foreign reference to APPLICATION-PRIMITIVE-DATA-TYPE                                                                                   |     |              |
| Post-Build Variant Value  | false                                                                                                                                  |     |              |
| Value Configuration Class | Pre-compile time                                                                                                                       | X   | All Variants |
|                           | Link time                                                                                                                              | –   |              |
|                           | Post-build time                                                                                                                        | –   |              |
| Scope / Dependency        |                                                                                                                                        |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Name
DemPortInterfaceMapping [ECUC_Dem_00846]
Description
Optional reference to PortInterfaceMapping which deﬁnes the mapping
rules.
Multiplicity
0..1
Type
Foreign reference to PORT-INTERFACE-MAPPING
Post-Build Variant
Multiplicity
false
Post-Build Variant
Value
false
Multiplicity
Conﬁguration Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
No Included Containers
10.2.62
DemAlternativeDataType
DemAlternativeDataType
SWS Item
[ECUC_Dem_00847]
Container Name
DemAlternativeDataType
Description
This container contains the conﬁguration (parameters) of an alternative
Diagnosis Representation by the means of an ApplicationDataType.
Additionally the deﬁnition of a text table mapping can be a deﬁned for
ApplicationDataTypes of category TEXTTABLE and
SCALE_LINEAR_AND_TEXTTABLE.
Conﬁguration Parameters
Name
DemApplicationDataType [ECUC_Dem_00848]
Description
Alternative Diagnosis Representation for the data deﬁned by the means
of a ApplicationPrimitiveDataType of category VALUE or BOOLEAN.
Multiplicity
Type
Foreign reference to APPLICATION-PRIMITIVE-DATA-TYPE
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
469 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 470 -->

| Included Containers |              |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name      | Multiplicity | Scope / Dependency                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| DemTextTableMapping | 0..*         | This container contains the configuration (parameters) of the mapping a DataPrototype typed by AutosarDataType that refer to a CompuMethods of category TEXTTABLE or SCALE LINEAR AND TEXTTABLE. _ _ _ Each DemTextTableMapping defines a value pair which is used to map the ECU internal value (DemInternalDataValue) to the vale used in the diagnosis representation (DemDiagnosisRepresentationDataValue) and vice versa. The set of all DemTextTableMapping defines the whole mapping of an data. |

| SWS Item                 | [ECUC Dem 00852] _ _                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemAlternativeDataProps                                                                                                                                                                                                                                                                                                                                                                                                   |
| Description              | This container contains the configuration (parameters) of an alternative Diagnosis Representation by the means of ECU configuration parameters. The physical unit of the alternative data representation is defined by the DataPrototype referenced by DemSRDataElementClass. Additionally the definition of a text table mapping can be a defined for DemDataTypeCategory TEXTTABLE and SCALE LINEAR AND TEXTTABLE _ _ _ |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                                                                                                                           |

| Name                      | DemDataTypeCategory [ECUC Dem 00857] _ _                   |                                              |              |
| ------------------------- | ---------------------------------------------------------- | -------------------------------------------- | ------------ |
| Description               | Data category of the alternative Diagnosis Representation. |                                              |              |
| Multiplicity              | 1                                                          |                                              |              |
| Type                      | EcucEnumerationParamDef                                    |                                              |              |
| Range                     | SCALE LINEAR AND TE _ _ _ XTTABLE                          | category is SCALE LINEAR AND TEXTTABLE _ _ _ |              |
|                           | TEXTTABLE category is TEXTTABLE false                      |                                              |              |
| Post-Build Variant Value  |                                                            |                                              |              |
| Value Configuration Class | Pre-compile time                                           | X                                            | All Variants |
|                           | Link time                                                  | –                                            |              |
|                           | Post-build time                                            | –                                            |              |
| Scope / Dependency        | scope: ECU                                                 |                                              |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemTextTableMapping
0..*
This container contains the conﬁguration (parameters) of
the mapping a DataPrototype typed by AutosarDataType
that refer to a CompuMethods of category TEXTTABLE
or SCALE_LINEAR_AND_TEXTTABLE.
Each DemTextTableMapping deﬁnes a value pair which
is used to map the ECU internal value
(DemInternalDataValue) to the vale used in the
diagnosis representation
(DemDiagnosisRepresentationDataValue) and vice
versa.
The set of all DemTextTableMapping deﬁnes the whole
mapping of an data.
10.2.63
DemAlternativeDataProps
DemAlternativeDataProps
SWS Item
[ECUC_Dem_00852]
Container Name
DemAlternativeDataProps
Description
This container contains the conﬁguration (parameters) of an alternative
Diagnosis Representation by the means of ECU conﬁguration
parameters.
The physical unit of the alternative data representation is deﬁned by
the DataPrototype referenced by DemSRDataElementClass.
Additionally the deﬁnition of a text table mapping can be a deﬁned for
DemDataTypeCategory TEXTTABLE and
SCALE_LINEAR_AND_TEXTTABLE
Conﬁguration Parameters
Name
DemDataTypeCategory [ECUC_Dem_00857]
Description
Data category of the alternative Diagnosis Representation.
Multiplicity
Type
EcucEnumerationParamDef
Range
SCALE_LINEAR_AND_TE
XTTABLE
category is
SCALE_LINEAR_AND_TEXTTABLE
TEXTTABLE
category is TEXTTABLE
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
470 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 471 -->

| Included Containers |              |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Container Name      | Multiplicity | Scope / Dependency                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| DemLinearScale      | 0..1         | This container contains the configuration (parameters) of an linear scale of the alternative Diagnosis Representation.                                                                                                                                                                                                                                                                                                                                                                                  |
| DemTextTableMapping | 0..*         | This container contains the configuration (parameters) of the mapping a DataPrototype typed by AutosarDataType that refer to a CompuMethods of category TEXTTABLE or SCALE LINEAR AND TEXTTABLE. _ _ _ Each DemTextTableMapping defines a value pair which is used to map the ECU internal value (DemInternalDataValue) to the vale used in the diagnosis representation (DemDiagnosisRepresentationDataValue) and vice versa. The set of all DemTextTableMapping defines the whole mapping of an data. |

| SWS Item                 | [ECUC Dem 00859] _ _                                                                                                   |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------- |
| Container Name           | DemLinearScale                                                                                                         |
| Description              | This container contains the configuration (parameters) of an linear scale of the alternative Diagnosis Representation. |
| Configuration Parameters |                                                                                                                        |

| Name                      | DemDiagnosisRepresentationDataLowerRange [ECUC Dem 00856] _ _                       |     |              |
| ------------------------- | ----------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Lower Range for this scale of the data in the alternative Diagnosis Representation. |     |              |
| Multiplicity              | 1                                                                                   |     |              |
| Type                      | EcucFloatParamDef                                                                   |     |              |
| Range                     | -INF .. INF                                                                         |     |              |
| Default Value             |                                                                                     |     |              |
| Post-Build Variant Value  | false                                                                               |     |              |
| Value Configuration Class | Pre-compile time                                                                    | X   | All Variants |
|                           | Link time                                                                           | –   |              |
|                           | Post-build time                                                                     | –   |              |
| Scope / Dependency        | scope: ECU                                                                          |     |              |

| Name         | DemDiagnosisRepresentationDataOffset [ECUC Dem 00854] _ _               |     |
| ------------ | ----------------------------------------------------------------------- | --- |
| Description  | Data offset of the alternative Diagnosis Representation for this scale. |     |
| Multiplicity | 1                                                                       |     |
| Type         | EcucFloatParamDef                                                       |     |
| Range        | 0 .. INF                                                                |     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Included Containers
Container Name
Multiplicity
Scope / Dependency
DemLinearScale
0..1
This container contains the conﬁguration (parameters)
of an linear scale of the alternative Diagnosis
Representation.
DemTextTableMapping
0..*
This container contains the conﬁguration (parameters) of
the mapping a DataPrototype typed by AutosarDataType
that refer to a CompuMethods of category TEXTTABLE
or SCALE_LINEAR_AND_TEXTTABLE.
Each DemTextTableMapping deﬁnes a value pair which
is used to map the ECU internal value
(DemInternalDataValue) to the vale used in the
diagnosis representation
(DemDiagnosisRepresentationDataValue) and vice
versa.
The set of all DemTextTableMapping deﬁnes the whole
mapping of an data.
10.2.64
DemLinearScale
DemLinearScale
SWS Item
[ECUC_Dem_00859]
Container Name
DemLinearScale
Description
This container contains the conﬁguration (parameters) of an linear
scale of the alternative Diagnosis Representation.
Conﬁguration Parameters
Name
DemDiagnosisRepresentationDataLowerRange [ECUC_Dem_00856]
Description
Lower Range for this scale of the data in the alternative Diagnosis
Representation.
Multiplicity
Type
EcucFloatParamDef
Range
-INF .. INF
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDiagnosisRepresentationDataOffset [ECUC_Dem_00854]
Description
Data offset of the alternative Diagnosis Representation for this scale.
Multiplicity
Type
EcucFloatParamDef
Range
0 .. INF
471 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 472 -->

| Default Value             | 0                |     |              |
| ------------------------- | ---------------- | --- | ------------ |
| Post-Build Variant Value  | false            |     |              |
| Value Configuration Class | Pre-compile time | X   | All Variants |
|                           | Link time        | –   |              |
|                           | Post-build time  | –   |              |
| Scope / Dependency        | scope: ECU       |     |              |

| Name                      | DemDiagnosisRepresentationDataResolution [ECUC Dem 00853] _ _               |     |              |
| ------------------------- | --------------------------------------------------------------------------- | --- | ------------ |
| Description               | Data resolution of the alternative Diagnosis Representation for this scale. |     |              |
| Multiplicity              | 1                                                                           |     |              |
| Type                      | EcucFloatParamDef                                                           |     |              |
| Range                     | 0 .. INF                                                                    |     |              |
| Default Value             |                                                                             |     |              |
| Post-Build Variant Value  | false                                                                       |     |              |
| Value Configuration Class | Pre-compile time                                                            | X   | All Variants |
|                           | Link time                                                                   | –   |              |
|                           | Post-build time                                                             | –   |              |
| Scope / Dependency        | scope: ECU                                                                  |     |              |

| Name                      | DemDiagnosisRepresentationDataUpperRange [ECUC Dem 00855] _ _                       |     |              |
| ------------------------- | ----------------------------------------------------------------------------------- | --- | ------------ |
| Description               | Upper Range for this scale of the data in the alternative Diagnosis Representation. |     |              |
| Multiplicity              | 1                                                                                   |     |              |
| Type                      | EcucFloatParamDef                                                                   |     |              |
| Range                     | -INF .. INF                                                                         |     |              |
| Default Value             |                                                                                     |     |              |
| Post-Build Variant Value  | false                                                                               |     |              |
| Value Configuration Class | Pre-compile time                                                                    | X   | All Variants |
|                           | Link time                                                                           | –   |              |
|                           | Post-build time                                                                     | –   |              |
| Scope / Dependency        | scope: ECU                                                                          |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDiagnosisRepresentationDataResolution [ECUC_Dem_00853]
Description
Data resolution of the alternative Diagnosis Representation for this
scale.
Multiplicity
Type
EcucFloatParamDef
Range
0 .. INF
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemDiagnosisRepresentationDataUpperRange [ECUC_Dem_00855]
Description
Upper Range for this scale of the data in the alternative Diagnosis
Representation.
Multiplicity
Type
EcucFloatParamDef
Range
-INF .. INF
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
10.2.65
DemTextTableMapping
DemTextTableMapping
SWS Item
[ECUC_Dem_00849]
472 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 473 -->

| Container Name           | DemTextTableMapping                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Description              | This container contains the configuration (parameters) of the mapping a DataPrototype typed by AutosarDataType that refer to a CompuMethods of category TEXTTABLE or SCALE LINEAR AND TEXTTABLE. _ _ _ Each DemTextTableMapping defines a value pair which is used to map the ECU internal value (DemInternalDataValue) to the vale used in the diagnosis representation (DemDiagnosisRepresentationDataValue) and vice versa. The set of all DemTextTableMapping defines the whole mapping of an data. |
| Configuration Parameters |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

| Name                      | DemDiagnosisRepresentationDataValue [ECUC Dem 00851] _ _ |     |              |
| ------------------------- | -------------------------------------------------------- | --- | ------------ |
| Description               | The data value in the diagnosis representation.          |     |              |
| Multiplicity              | 1                                                        |     |              |
| Type                      | EcucIntegerParamDef                                      |     |              |
| Range                     | 0 .. 18446744073709551615                                |     |              |
| Default Value             |                                                          |     |              |
| Post-Build Variant Value  | false                                                    |     |              |
| Value Configuration Class | Pre-compile time                                         | X   | All Variants |
|                           | Link time                                                | –   |              |
|                           | Post-build time                                          | –   |              |
| Scope / Dependency        | scope: ECU                                               |     |              |

| Name                      | DemInternalDataValue [ECUC Dem 00850] _ _ |     |              |
| ------------------------- | ----------------------------------------- | --- | ------------ |
| Description               | The ECU internal data value.              |     |              |
| Multiplicity              | 1                                         |     |              |
| Type                      | EcucIntegerParamDef                       |     |              |
| Range                     | 0 .. 18446744073709551615                 |     |              |
| Default Value             |                                           |     |              |
| Post-Build Variant Value  | false                                     |     |              |
| Value Configuration Class | Pre-compile time                          | X   | All Variants |
|                           | Link time                                 | –   |              |
|                           | Post-build time                           | –   |              |
| Scope / Dependency        | scope: ECU                                |     |              |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Container Name
DemTextTableMapping
Description
This container contains the conﬁguration (parameters) of the mapping
a DataPrototype typed by AutosarDataType that refer to a
CompuMethods of category TEXTTABLE or
SCALE_LINEAR_AND_TEXTTABLE.
Each DemTextTableMapping deﬁnes a value pair which is used to map
the ECU internal value (DemInternalDataValue) to the vale used in the
diagnosis representation (DemDiagnosisRepresentationDataValue)
and vice versa.
The set of all DemTextTableMapping deﬁnes the whole mapping of an
data.
Conﬁguration Parameters
Name
DemDiagnosisRepresentationDataValue [ECUC_Dem_00851]
Description
The data value in the diagnosis representation.
Multiplicity
Type
EcucIntegerParamDef
Range
0 ..
18446744073709551615
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
Name
DemInternalDataValue [ECUC_Dem_00850]
Description
The ECU internal data value.
Multiplicity
Type
EcucIntegerParamDef
Range
0 ..
18446744073709551615
Default Value
Post-Build Variant
Value
false
Value Conﬁguration
Class
Pre-compile time
X
All Variants
Link time
–
Post-build time
–
Scope / Dependency
scope: ECU
No Included Containers
473 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 474 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
10.3
Published information
For details refer to the chapter 10.3 “Published Information” in SWS_BSWGeneral.
474 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager
