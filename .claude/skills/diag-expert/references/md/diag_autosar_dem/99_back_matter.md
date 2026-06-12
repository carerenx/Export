---
source: AUTOSAR_CP_SWS_DiagnosticEventManager.pdf
doc_short: DEM R25-11
category: autosar
chapter: N/A
title: Back Matter
pages: 578-586
generated: 2026-06-12
---

# Back Matter

[Original PDF pages 578-586]


<!-- page 578 -->

Specification of Diagnostic Event Manager
AUTOSAR CP R25-11
A
Not Applicable Requirements
[SWS_Dem_NA_00999]
Upstream requirements: SRS_BSW_00005, SRS_BSW_00161, SRS_BSW_00162, SRS_BSW_
00164,
SRS_BSW_00168,
SRS_BSW_00170,
SRS_BSW_00327,
SRS_BSW_00331, SRS_BSW_00341, SRS_BSW_00347, SRS_BSW_
00348,
SRS_BSW_00350,
SRS_BSW_00353,
SRS_BSW_00357,
SRS_BSW_00359, SRS_BSW_00360, SRS_BSW_00374, SRS_BSW_
00375, SRS_BSW_00379, SRS_BSW_00433, RS_Diag_04005, RS_
Diag_04006, RS_Diag_04015, RS_Diag_04016, RS_Diag_04019, RS_
Diag_04020, RS_Diag_04021, RS_Diag_04032, RS_Diag_04033, RS_
Diag_04064, RS_Diag_04091, RS_Diag_04097, RS_Diag_04098, RS_
Diag_04119, RS_Diag_04120, RS_Diag_04121, RS_Diag_04135, RS_
Diag_04136, RS_Diag_04139
⌈These requirements are not applicable to this specification.⌋
578 of 586
Document ID 19: AUTOSAR_CP_SWS_DiagnosticEventManager

<!-- page 579 -->

| Number               | Heading                                                                        |
| -------------------- | ------------------------------------------------------------------------------ |
| [ECUC Dem 00995] _ _ | Definition of EcucBooleanParamDef DemFreezeMANWhenGeneral DenominatorInhibited |
| [SWS Dem 01297] _ _  | Freeze monitor activity numerator if the general denominator is inhibited      |
| [SWS Dem 01412] _ _  | Setting a filter for J1939 DTCs                                                |
| [SWS Dem 01413] _ _  | Selecting all J1939 DTCs                                                       |
| [SWS Dem 01414] _ _  | Selecting all J1939 emission related DTCs                                      |
| [SWS Dem 01415] _ _  | Selecting all J1939 emission related Class A DTCs _                            |
| [SWS Dem 01416] _ _  | Selecting all J1939 emission related Class B1 DTCs _                           |
| [SWS Dem 01417] _ _  | Selecting all J1939 emission related Class B2 DTCs _                           |
| [SWS Dem 01418] _ _  | Selecting all J1939 emission related Class C DTCs _                            |
| [SWS Dem 01419] _ _  | Monitor status availability                                                    |
| [SWS Dem 01420] _ _  | Acceptance of Requests During the Valid Initialization Sequence                |
| [SWS Dem 01421] _ _  | Handling of Requests Outside the Valid Initialization Sequence                 |
| [SWS Dem 01422] _ _  | Initialization and Storage Actions for Accepted Non-Volatile Memory Requests   |
| [SWS Dem 01423] _ _  | Successful Completion of Non-Volatile Memory Initialization and Storage        |
| [SWS Dem 01424] _ _  | Indication of Ongoing Non-Volatile Memory Storage                              |
| [SWS Dem 01425] _ _  | Error Indication for Unsuccessful or Invalid Non-Volatile Memory Operations    |
| [SWS Dem 91199] _ _  | Definition of API function Dem InitAllNvmBlocks _                              |
| [SWS Dem 91200] _ _  | Definition of API function Dem InitAllNvmBlocksGetResult _                     |
| [SWS Dem 91201] _ _  | Definition of Std ReturnType-extension for module Dem _                        |

Specification of Diagnostic Event Manager
AUTOSAR CP R25-11
B
Change history of AUTOSAR traceable items
Please note that the lists in this chapter also include traceable items that have been
removed from the specification in a later version. These items do not appear as hyper-
links in the document.
B.1
Traceable
item
history
of
this
document
according
to
AUTOSAR Release R25-11
B.1.1
Added Specification Items in R25-11
Number
Heading
[ECUC_Dem_00995]
Definition of EcucBooleanParamDef DemFreezeMANWhenGeneral
DenominatorInhibited
[SWS_Dem_01297]
Freeze monitor activity numerator if the general denominator is inhibited
[SWS_Dem_01412]
Setting a filter for J1939 DTCs
[SWS_Dem_01413]
Selecting all J1939 DTCs
[SWS_Dem_01414]
Selecting all J1939 emission related DTCs
[SWS_Dem_01415]
Selecting all J1939 emission related Class_A DTCs
[SWS_Dem_01416]
Selecting all J1939 emission related Class_B1 DTCs
[SWS_Dem_01417]
Selecting all J1939 emission related Class_B2 DTCs
[SWS_Dem_01418]
Selecting all J1939 emission related Class_C DTCs
[SWS_Dem_01419]
Monitor status availability
[SWS_Dem_01420]
Acceptance of Requests During the Valid Initialization Sequence
[SWS_Dem_01421]
Handling of Requests Outside the Valid Initialization Sequence
[SWS_Dem_01422]
Initialization and Storage Actions for Accepted Non-Volatile Memory
Requests
[SWS_Dem_01423]
Successful Completion of Non-Volatile Memory Initialization and Storage
[SWS_Dem_01424]
Indication of Ongoing Non-Volatile Memory Storage
[SWS_Dem_01425]
Error Indication for Unsuccessful or Invalid Non-Volatile Memory Operations
[SWS_Dem_91199]
Definition of API function Dem_InitAllNvmBlocks
[SWS_Dem_91200]
Definition of API function Dem_InitAllNvmBlocksGetResult
[SWS_Dem_91201]
Definition of Std_ReturnType-extension for module Dem
Table B.1: Added Specification Items in R25-11
579 of 586
Document ID 19: AUTOSAR_CP_SWS_DiagnosticEventManager

<!-- page 580 -->

| Number               | Heading                                                                     |
| -------------------- | --------------------------------------------------------------------------- |
| [ECUC Dem 00602] _ _ | Definition of EcucBooleanParamDef DemConsiderPtoStatus                      |
| [ECUC Dem 00623] _ _ | Definition of EcucIntegerParamDef DemAgingCycleCounterThreshold             |
| [ECUC Dem 00624] _ _ | Definition of EcucReferenceDef DemAgingCycleRef                             |
| [ECUC Dem 00626] _ _ | Definition of EcucParamConfContainerDef DemCallbackDTCStatusChanged         |
| [ECUC Dem 00634] _ _ | Definition of EcucParamConfContainerDef DemConfigSet                        |
| [ECUC Dem 00641] _ _ | Definition of EcucParamConfContainerDef DemDTCAttributes                    |
| [ECUC Dem 00643] _ _ | Definition of EcucIntegerParamDef DemDTCFunctionalUnit                      |
| [ECUC Dem 00662] _ _ | Definition of EcucIntegerParamDef DemDTCPriority                            |
| [ECUC Dem 00667] _ _ | Definition of EcucReferenceDef DemExtendedDataClassRef                      |
| [ECUC Dem 00673] _ _ | Definition of EcucParamConfContainerDef DemFreezeFrameClass                 |
| [ECUC Dem 00677] _ _ | Definition of EcucParamConfContainerDef DemGeneral                          |
| [ECUC Dem 00702] _ _ | Definition of EcucReferenceDef DemOperationCycleRef                         |
| [ECUC Dem 00707] _ _ | Definition of EcucReferenceDef DemDidClassRef                               |
| [ECUC Dem 00746] _ _ | Definition of EcucReferenceDef DemEnableConditionGroupRef                   |
| [ECUC Dem 00748] _ _ | Definition of EcucIntegerParamDef DemIndicatorHealingCycleCounter Threshold |
| [ECUC Dem 00755] _ _ | Definition of EcucEnumerationParamDef DemEventOBDReadinessGroup             |
| [ECUC Dem 00756] _ _ | Definition of EcucParamConfContainerDef DemGeneralOBD                       |
| [ECUC Dem 00823] _ _ | Definition of EcucParamConfContainerDef DemCallbackJ1939DTCStatus Changed   |
| [ECUC Dem 00825] _ _ | Definition of EcucParamConfContainerDef DemCallbackOBDDTCStatus Changed     |
| [ECUC Dem 00840] _ _ | Definition of EcucEnumerationParamDef DemDataElementDataType                |
| [ECUC Dem 00864] _ _ | Definition of EcucParamConfContainerDef DemGeneralJ1939                     |
| [ECUC Dem 00912] _ _ | Definition of EcucEnumerationParamDef DemWWHOBDDTCClass                     |
| [ECUC Dem 00924] _ _ | Definition of EcucIntegerParamDef DemEventConfirmationThreshold             |
| [ECUC Dem 00931] _ _ | Definition of EcucParamConfContainerDef DemClient                           |
| [ECUC Dem 00950] _ _ | Definition of EcucEnumerationParamDef DemDataElementDataType                |
| [SWS Dem 00124] _ _  |                                                                             |
| [SWS Dem 00171] _ _  |                                                                             |
| [SWS Dem 00172] _ _  |                                                                             |
| [SWS Dem 00284] _ _  |                                                                             |
| [SWS Dem 00493] _ _  |                                                                             |
| [SWS Dem 00503] _ _  |                                                                             |
| [SWS Dem 00907] _ _  |                                                                             |
| [SWS Dem 00927] _ _  | Definition of ImplementationDataType Dem DebounceResetStatusType _          |
| [SWS Dem 00932] _ _  | Definition of datatype Dem DTCKindType _                                    |

Specification of Diagnostic Event Manager
AUTOSAR CP R25-11
B.1.2
Changed Specification Items in R25-11
Number
Heading
[ECUC_Dem_00602]
Definition of EcucBooleanParamDef DemConsiderPtoStatus
[ECUC_Dem_00623]
Definition of EcucIntegerParamDef DemAgingCycleCounterThreshold
[ECUC_Dem_00624]
Definition of EcucReferenceDef DemAgingCycleRef
[ECUC_Dem_00626]
Definition of EcucParamConfContainerDef DemCallbackDTCStatusChanged
[ECUC_Dem_00634]
Definition of EcucParamConfContainerDef DemConfigSet
[ECUC_Dem_00641]
Definition of EcucParamConfContainerDef DemDTCAttributes
[ECUC_Dem_00643]
Definition of EcucIntegerParamDef DemDTCFunctionalUnit
[ECUC_Dem_00662]
Definition of EcucIntegerParamDef DemDTCPriority
[ECUC_Dem_00667]
Definition of EcucReferenceDef DemExtendedDataClassRef
[ECUC_Dem_00673]
Definition of EcucParamConfContainerDef DemFreezeFrameClass
[ECUC_Dem_00677]
Definition of EcucParamConfContainerDef DemGeneral
[ECUC_Dem_00702]
Definition of EcucReferenceDef DemOperationCycleRef
[ECUC_Dem_00707]
Definition of EcucReferenceDef DemDidClassRef
[ECUC_Dem_00746]
Definition of EcucReferenceDef DemEnableConditionGroupRef
[ECUC_Dem_00748]
Definition of EcucIntegerParamDef DemIndicatorHealingCycleCounter
Threshold
[ECUC_Dem_00755]
Definition of EcucEnumerationParamDef DemEventOBDReadinessGroup
[ECUC_Dem_00756]
Definition of EcucParamConfContainerDef DemGeneralOBD
[ECUC_Dem_00823]
Definition of EcucParamConfContainerDef DemCallbackJ1939DTCStatus
Changed
[ECUC_Dem_00825]
Definition of EcucParamConfContainerDef DemCallbackOBDDTCStatus
Changed
[ECUC_Dem_00840]
Definition of EcucEnumerationParamDef DemDataElementDataType
[ECUC_Dem_00864]
Definition of EcucParamConfContainerDef DemGeneralJ1939
[ECUC_Dem_00912]
Definition of EcucEnumerationParamDef DemWWHOBDDTCClass
[ECUC_Dem_00924]
Definition of EcucIntegerParamDef DemEventConfirmationThreshold
[ECUC_Dem_00931]
Definition of EcucParamConfContainerDef DemClient
[ECUC_Dem_00950]
Definition of EcucEnumerationParamDef DemDataElementDataType
[SWS_Dem_00124]
[SWS_Dem_00171]
[SWS_Dem_00172]
[SWS_Dem_00284]
[SWS_Dem_00493]
[SWS_Dem_00503]
[SWS_Dem_00907]
[SWS_Dem_00927]
Definition of ImplementationDataType Dem_DebounceResetStatusType
[SWS_Dem_00932]
Definition of datatype Dem_DTCKindType
▽
580 of 586
Document ID 19: AUTOSAR_CP_SWS_DiagnosticEventManager

<!-- page 581 -->

| Number              | Heading                                                               |
| ------------------- | --------------------------------------------------------------------- |
| [SWS Dem 00979] _ _ | Definition of API function Dem J1939DcmGetNextSPNInFreezeFrame _      |
| [SWS Dem 00987] _ _ |                                                                       |
| [SWS Dem 01007] _ _ | Definition of Port CBStatusDTC {Name} required by module Dem _        |
| [SWS Dem 01046] _ _ |                                                                       |
| [SWS Dem 01054] _ _ |                                                                       |
| [SWS Dem 01113] _ _ |                                                                       |
| [SWS Dem 01326] _ _ | Monitor status initialization                                         |
| [SWS Dem 91026] _ _ | Definition of ImplementationDataType Dem DataType {Data} _ _          |
| [SWS Dem 91033] _ _ | Definition of ImplementationDataType Dem DataPrimitiveType {Data} _ _ |
| [SWS Dem 91034] _ _ | Definition of ImplementationDataType Dem DataArrayType {Data} _ _     |

| Number               | Heading                                                                  |
| -------------------- | ------------------------------------------------------------------------ |
| [ECUC Dem 00897] _ _ | Definition of EcucIntegerParamDef DemAgingCycleCounterThresholdFor TFSLC |

| Number                       | Heading                                    |
| ---------------------------- | ------------------------------------------ |
| [SWS Dem _ _ CONSTR _ 06180] | Restriction on 64 bit array parameter size |
| [SWS Dem _ _ CONSTR _ 06181] | Restriction on 64 bit array parameter size |

Specification of Diagnostic Event Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dem_00979]
Definition of API function Dem_J1939DcmGetNextSPNInFreezeFrame
[SWS_Dem_00987]
[SWS_Dem_01007]
Definition of Port CBStatusDTC_{Name} required by module Dem
[SWS_Dem_01046]
[SWS_Dem_01054]
[SWS_Dem_01113]
[SWS_Dem_01326]
Monitor status initialization
[SWS_Dem_91026]
Definition of ImplementationDataType Dem_DataType_{Data}
[SWS_Dem_91033]
Definition of ImplementationDataType Dem_DataPrimitiveType_{Data}
[SWS_Dem_91034]
Definition of ImplementationDataType Dem_DataArrayType_{Data}
Table B.2: Changed Specification Items in R25-11
B.1.3
Deleted Specification Items in R25-11
Number
Heading
[ECUC_Dem_00897]
Definition of EcucIntegerParamDef DemAgingCycleCounterThresholdFor
TFSLC
Table B.3: Deleted Specification Items in R25-11
B.1.4
Added Constraints in R25-11
Number
Heading
[SWS_Dem_
CONSTR_
06180]
Restriction on 64 bit array parameter size
[SWS_Dem_
CONSTR_
06181]
Restriction on 64 bit array parameter size
Table B.4: Added Constraints in R25-11
581 of 586
Document ID 19: AUTOSAR_CP_SWS_DiagnosticEventManager

<!-- page 582 -->

| Number                       | Heading                          |
| ---------------------------- | -------------------------------- |
| [SWS Dem _ _ CONSTR _ 06147] | Limit readiness to OBD ECUs only |
| [SWS Dem _ _ CONSTR _ 06158] |                                  |
| [SWS Dem _ _ CONSTR _ 06161] |                                  |

| Number                       | Heading                                              |
| ---------------------------- | ---------------------------------------------------- |
| [SWS Dem _ _ CONSTR _ 06126] | Dependency for DemAgingCycleCounterThresholdForTFSLC |

| Number               | Heading                                                                                                    |
| -------------------- | ---------------------------------------------------------------------------------------------------------- |
| [ECUC Dem 00993] _ _ | Definition of EcucBooleanParamDef DemAffectedByControlDTCSetting                                           |
| [ECUC Dem 00994] _ _ | Definition of EcucBooleanParamDef DemDtcOBDRelevance                                                       |
| [SWS Dem 01402] _ _  |                                                                                                            |
| [SWS Dem 01403] _ _  |                                                                                                            |
| [SWS Dem 01404] _ _  | Latching of Internal Data Element DEM CYCLES TESTED SINCE LAST _ _ _ _ _ FAILED                            |
| [SWS Dem 01405] _ _  | Latching of Internal Data Element DEM CYCLES TESTED SINCE _ _ _ _ FIRST FAILED _                           |
| [SWS Dem 01406] _ _  | Availability of internal data element Internal Data Element DEM CYCLES _ _ TESTED SINCE LAST FAILED _ _ _  |
| [SWS Dem 01407] _ _  | Availability of internal data element Internal Data Element DEM CYCLES _ _ TESTED SINCE FIRST FAILED _ _ _ |

Specification of Diagnostic Event Manager
AUTOSAR CP R25-11
B.1.5
Changed Constraints in R25-11
Number
Heading
[SWS_Dem_
CONSTR_
06147]
Limit readiness to OBD ECUs only
[SWS_Dem_
CONSTR_
06158]
[SWS_Dem_
CONSTR_
06161]
Table B.5: Changed Constraints in R25-11
B.1.6
Deleted Constraints in R25-11
Number
Heading
[SWS_Dem_
CONSTR_
06126]
Dependency for DemAgingCycleCounterThresholdForTFSLC
Table B.6: Deleted Constraints in R25-11
B.2
Traceable
item
history
of
this
document
according
to
AUTOSAR Release R24-11
B.2.1
Added Specification Items in R24-11
Number
Heading
[ECUC_Dem_00993]
Definition of EcucBooleanParamDef DemAffectedByControlDTCSetting
[ECUC_Dem_00994]
Definition of EcucBooleanParamDef DemDtcOBDRelevance
[SWS_Dem_01402]
[SWS_Dem_01403]
[SWS_Dem_01404]
Latching of Internal Data Element DEM_CYCLES_TESTED_SINCE_LAST_
FAILED
[SWS_Dem_01405]
Latching of Internal Data Element DEM_CYCLES_TESTED_SINCE_
FIRST_FAILED
[SWS_Dem_01406]
Availability of internal data element Internal Data Element DEM_CYCLES_
TESTED_SINCE_LAST_FAILED
[SWS_Dem_01407]
Availability of internal data element Internal Data Element DEM_CYCLES_
TESTED_SINCE_FIRST_FAILED
▽
582 of 586
Document ID 19: AUTOSAR_CP_SWS_DiagnosticEventManager

<!-- page 583 -->

| Number              | Heading                                          |
| ------------------- | ------------------------------------------------ |
| [SWS Dem 01408] _ _ | Behavior on invalid use of pre qualified results |
| [SWS Dem 01409] _ _ | UDS relevant OBD DTCs                            |
| [SWS Dem 01410] _ _ |                                                  |
| [SWS Dem 01411] _ _ |                                                  |

| Number               | Heading                                                                    |
| -------------------- | -------------------------------------------------------------------------- |
| [ECUC Dem 00616] _ _ | Definition of EcucEnumerationParamDef DemInternalDataElement               |
| [ECUC Dem 00618] _ _ | Definition of EcucIntegerParamDef DemDebounceCounterFailedThreshold        |
| [ECUC Dem 00635] _ _ | Definition of EcucIntegerParamDef DemDebounceCounterDecrementStep Size     |
| [ECUC Dem 00636] _ _ | Definition of EcucIntegerParamDef DemDebounceCounterPassedThreshold        |
| [ECUC Dem 00637] _ _ | Definition of EcucIntegerParamDef DemDebounceCounterIncrementStep Size     |
| [ECUC Dem 00638] _ _ | Definition of EcucIntegerParamDef DemDebounceCounterJumpDownValue          |
| [ECUC Dem 00639] _ _ | Definition of EcucIntegerParamDef DemDebounceCounterJumpUpValue            |
| [ECUC Dem 00645] _ _ | Definition of EcucEnumerationParamDef DemDTCSeverity                       |
| [ECUC Dem 00685] _ _ | Definition of EcucBooleanParamDef DemDebounceCounterJumpDown               |
| [ECUC Dem 00686] _ _ | Definition of EcucBooleanParamDef DemDebounceCounterJumpUp                 |
| [ECUC Dem 00716] _ _ | Definition of EcucFloatParamDef DemDebounceTimeFailedThreshold             |
| [ECUC Dem 00717] _ _ | Definition of EcucFloatParamDef DemDebounceTimePassedThreshold             |
| [ECUC Dem 00883] _ _ | Definition of EcucReferenceDef DemDebounceCounterBasedClassRef             |
| [ECUC Dem 00886] _ _ | Definition of EcucParamConfContainerDef DemDTC                             |
| [ECUC Dem 00891] _ _ | Definition of EcucReferenceDef DemDebounceTimeBasedClassRef                |
| [ECUC Dem 00910] _ _ | Definition of EcucParamConfContainerDef DemUserDefinedMemory               |
| [ECUC Dem 00914] _ _ | Definition of EcucIntegerParamDef DemCounterBasedFdcThresholdStorage Value |
| [ECUC Dem 00915] _ _ | Definition of EcucFloatParamDef DemTimeBasedFdcThresholdStorage Value      |
| [SWS Dem 00079] _ _  |                                                                            |
| [SWS Dem 00212] _ _  | Definition of API function Dem GetStatusOfDTC _                            |
| [SWS Dem 00215] _ _  | Definition of API function Dem GetNextFilteredDTC _                        |
| [SWS Dem 00227] _ _  | Definition of API function Dem GetNextFilteredDTCAndFDC _                  |
| [SWS Dem 00281] _ _  | Definition of API function Dem GetNextFilteredDTCAndSeverity _             |
| [SWS Dem 00666] _ _  | Definition of ClientServerInterface ClearDTC                               |
| [SWS Dem 00973] _ _  | Definition of API function Dem J1939DcmGetNextFilteredDTC _                |

Specification of Diagnostic Event Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dem_01408]
Behavior on invalid use of pre qualified results
[SWS_Dem_01409]
UDS relevant OBD DTCs
[SWS_Dem_01410]
[SWS_Dem_01411]
Table B.7: Added Specification Items in R24-11
B.2.2
Changed Specification Items in R24-11
Number
Heading
[ECUC_Dem_00616]
Definition of EcucEnumerationParamDef DemInternalDataElement
[ECUC_Dem_00618]
Definition of EcucIntegerParamDef DemDebounceCounterFailedThreshold
[ECUC_Dem_00635]
Definition of EcucIntegerParamDef DemDebounceCounterDecrementStep
Size
[ECUC_Dem_00636]
Definition of EcucIntegerParamDef DemDebounceCounterPassedThreshold
[ECUC_Dem_00637]
Definition of EcucIntegerParamDef DemDebounceCounterIncrementStep
Size
[ECUC_Dem_00638]
Definition of EcucIntegerParamDef DemDebounceCounterJumpDownValue
[ECUC_Dem_00639]
Definition of EcucIntegerParamDef DemDebounceCounterJumpUpValue
[ECUC_Dem_00645]
Definition of EcucEnumerationParamDef DemDTCSeverity
[ECUC_Dem_00685]
Definition of EcucBooleanParamDef DemDebounceCounterJumpDown
[ECUC_Dem_00686]
Definition of EcucBooleanParamDef DemDebounceCounterJumpUp
[ECUC_Dem_00716]
Definition of EcucFloatParamDef DemDebounceTimeFailedThreshold
[ECUC_Dem_00717]
Definition of EcucFloatParamDef DemDebounceTimePassedThreshold
[ECUC_Dem_00883]
Definition of EcucReferenceDef DemDebounceCounterBasedClassRef
[ECUC_Dem_00886]
Definition of EcucParamConfContainerDef DemDTC
[ECUC_Dem_00891]
Definition of EcucReferenceDef DemDebounceTimeBasedClassRef
[ECUC_Dem_00910]
Definition of EcucParamConfContainerDef DemUserDefinedMemory
[ECUC_Dem_00914]
Definition of EcucIntegerParamDef DemCounterBasedFdcThresholdStorage
Value
[ECUC_Dem_00915]
Definition of EcucFloatParamDef DemTimeBasedFdcThresholdStorage
Value
[SWS_Dem_00079]
[SWS_Dem_00212]
Definition of API function Dem_GetStatusOfDTC
[SWS_Dem_00215]
Definition of API function Dem_GetNextFilteredDTC
[SWS_Dem_00227]
Definition of API function Dem_GetNextFilteredDTCAndFDC
[SWS_Dem_00281]
Definition of API function Dem_GetNextFilteredDTCAndSeverity
[SWS_Dem_00666]
Definition of ClientServerInterface ClearDTC
[SWS_Dem_00973]
Definition of API function Dem_J1939DcmGetNextFilteredDTC
▽
583 of 586
Document ID 19: AUTOSAR_CP_SWS_DiagnosticEventManager

<!-- page 584 -->

| Number              | Heading                                                           |
| ------------------- | ----------------------------------------------------------------- |
| [SWS Dem 00975] _ _ | Definition of API function Dem J1939DcmGetNextDTCwithLampStatus _ |
| [SWS Dem 00978] _ _ | Definition of API function Dem J1939DcmGetNextFreezeFrame _       |
| [SWS Dem 00981] _ _ | Definition of API function Dem J1939DcmGetNextFilteredRatio _     |
| [SWS Dem 01364] _ _ | Functionality of Dem SetDTCFilterByReadinessGroup _               |

| Number              | Heading |
| ------------------- | ------- |
| [SWS Dem 00437] _ _ |         |

| Number              | Heading                                                          |
| ------------------- | ---------------------------------------------------------------- |
| [SWS Dem 01394] _ _ |                                                                  |
| [SWS Dem 01395] _ _ | Configurable reset of the pendingDTC bit in case of displacement |
| [SWS Dem 01396] _ _ |                                                                  |

Specification of Diagnostic Event Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dem_00975]
Definition of API function Dem_J1939DcmGetNextDTCwithLampStatus
[SWS_Dem_00978]
Definition of API function Dem_J1939DcmGetNextFreezeFrame
[SWS_Dem_00981]
Definition of API function Dem_J1939DcmGetNextFilteredRatio
[SWS_Dem_01364]
Functionality of Dem_SetDTCFilterByReadinessGroup
Table B.8: Changed Specification Items in R24-11
B.2.3
Deleted Specification Items in R24-11
Number
Heading
[SWS_Dem_00437]
Table B.9: Deleted Specification Items in R24-11
B.2.4
Added Constraints in R24-11
none
B.2.5
Changed Constraints in R24-11
none
B.2.6
Deleted Constraints in R24-11
none
B.3
Traceable
item
history
of
this
document
according
to
AUTOSAR Release R23-11
B.3.1
Added Specification Items in R23-11
Number
Heading
[SWS_Dem_01394]
[SWS_Dem_01395]
Configurable reset of the pendingDTC bit in case of displacement
[SWS_Dem_01396]
▽
584 of 586
Document ID 19: AUTOSAR_CP_SWS_DiagnosticEventManager

<!-- page 585 -->

| Number              | Heading                                                                  |
| ------------------- | ------------------------------------------------------------------------ |
| [SWS Dem 01397] _ _ |                                                                          |
| [SWS Dem 01398] _ _ | Support of DTCExtendedDataRecordNumber 0xFE                              |
| [SWS Dem 01399] _ _ | Support of DTCExtendedDataRecordNumber 0xFF in primary fault memory      |
| [SWS Dem 01400] _ _ | Support of DTCExtendedDataRecordNumber 0xFF in user defined fault memory |
| [SWS Dem 01401] _ _ |                                                                          |

| Number              | Heading                                                                  |
| ------------------- | ------------------------------------------------------------------------ |
| [SWS Dem 00124] _ _ |                                                                          |
| [SWS Dem 00362] _ _ | Release of IUMPR Denominator                                             |
| [SWS Dem 00409] _ _ | Configurable reset of the confirmedDTC bit in case of displacement       |
| [SWS Dem 00626] _ _ |                                                                          |
| [SWS Dem 00913] _ _ | Reading IUMPR data for J1939                                             |
| [SWS Dem 01250] _ _ |                                                                          |
| [SWS Dem 01309] _ _ |                                                                          |
| [SWS Dem 01339] _ _ |                                                                          |
| [SWS Dem 01391] _ _ | Configuration of DTC priority as extended data record                    |
| [SWS Dem 01392] _ _ |                                                                          |
| [SWS Dem 91017] _ _ | Definition of API function Dem SelectExtendedDataRecord _                |
| [SWS Dem 91037] _ _ | Definition of API function Dem SetEventStatusWithMonitorData _           |
| [SWS Dem 91192] _ _ | Definition of API function Dem SetDTCFilterByExtendedDataRecord _ Number |
| [SWS Dem 91193] _ _ | Definition of API function Dem SetDTCFilterByReadinessGroup _            |
| [SWS Dem 91194] _ _ | Definition of datatype Dem EventOBDReadinessGroupType _                  |

| Number              | Heading                                                                  |
| ------------------- | ------------------------------------------------------------------------ |
| [SWS Dem 01352] _ _ | Setting event failed with synchronous freeze frame processing            |
| [SWS Dem 01353] _ _ | Synchronous snapshot record processing                                   |
| [SWS Dem 01354] _ _ | Only C-Callout data capturing for synchronous snapshot record processing |

Specification of Diagnostic Event Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dem_01397]
[SWS_Dem_01398]
Support of DTCExtendedDataRecordNumber 0xFE
[SWS_Dem_01399]
Support of DTCExtendedDataRecordNumber 0xFF in primary fault memory
[SWS_Dem_01400]
Support of DTCExtendedDataRecordNumber 0xFF in user defined fault
memory
[SWS_Dem_01401]
Table B.10: Added Specification Items in R23-11
B.3.2
Changed Specification Items in R23-11
Number
Heading
[SWS_Dem_00124]
[SWS_Dem_00362]
Release of IUMPR Denominator
[SWS_Dem_00409]
Configurable reset of the confirmedDTC bit in case of displacement
[SWS_Dem_00626]
[SWS_Dem_00913]
Reading IUMPR data for J1939
[SWS_Dem_01250]
[SWS_Dem_01309]
[SWS_Dem_01339]
[SWS_Dem_01391]
Configuration of DTC priority as extended data record
[SWS_Dem_01392]
[SWS_Dem_91017]
Definition of API function Dem_SelectExtendedDataRecord
[SWS_Dem_91037]
Definition of API function Dem_SetEventStatusWithMonitorData
[SWS_Dem_91192]
Definition of API function Dem_SetDTCFilterByExtendedDataRecord
Number
[SWS_Dem_91193]
Definition of API function Dem_SetDTCFilterByReadinessGroup
[SWS_Dem_91194]
Definition of datatype Dem_EventOBDReadinessGroupType
Table B.11: Changed Specification Items in R23-11
B.3.3
Deleted Specification Items in R23-11
Number
Heading
[SWS_Dem_01352]
Setting event failed with synchronous freeze frame processing
[SWS_Dem_01353]
Synchronous snapshot record processing
[SWS_Dem_01354]
Only C-Callout data capturing for synchronous snapshot record processing
▽
585 of 586
Document ID 19: AUTOSAR_CP_SWS_DiagnosticEventManager

<!-- page 586 -->

| Number              | Heading                                                                |
| ------------------- | ---------------------------------------------------------------------- |
| [SWS Dem 01355] _ _ | Optional callback after synchronous snapshot record processing         |
| [SWS Dem 01356] _ _ | CallbackEventSyncStorageProcessed only for synchronous reporting event |
| [SWS Dem 91041] _ _ |                                                                        |
| [SWS Dem 91042] _ _ |                                                                        |

Specification of Diagnostic Event Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dem_01355]
Optional callback after synchronous snapshot record processing
[SWS_Dem_01356]
CallbackEventSyncStorageProcessed only for synchronous reporting event
[SWS_Dem_91041]
[SWS_Dem_91042]
Table B.12: Deleted Specification Items in R23-11
B.3.4
Added Constraints in R23-11
none
B.3.5
Changed Constraints in R23-11
none
B.3.6
Deleted Constraints in R23-11
none
586 of 586
Document ID 19: AUTOSAR_CP_SWS_DiagnosticEventManager
