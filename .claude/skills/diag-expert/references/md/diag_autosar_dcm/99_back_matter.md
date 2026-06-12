---
source: AUTOSAR_CP_SWS_DiagnosticCommunicationManager.pdf
doc_short: DCM R25-11
category: autosar
chapter: N/A
title: Back Matter
pages: 778-802
generated: 2026-06-12
---

# Back Matter

[Original PDF pages 778-802]


<!-- page 778 -->

| Number               | Heading                                                                                  |
| -------------------- | ---------------------------------------------------------------------------------------- |
| [ECUC Dcm 01276] _ _ | Definition of EcucReferenceDef DcmDspAuthenticationMileageInformation                    |
| [ECUC Dcm 01277] _ _ | Definition of EcucIntegerParamDef DcmDspAuthenticationMileageOffset Limit                |
| [SWS Dcm 00484] _ _  | Maximum number of DIDs in a OBD DID request                                              |
| [SWS Dcm 01135] _ _  | Routine info byte support                                                                |
| [SWS Dcm 01566] _ _  | Authentication distance supervision                                                      |
| [SWS Dcm 91126] _ _  | Definition of configurable interface Xxx GetInfotypeValueData for two byte _ data length |

| Number               | Heading                                                         |
| -------------------- | --------------------------------------------------------------- |
| [ECUC Dcm 00638] _ _ | Definition of EcucIntegerParamDef DcmDspMaxDidToRead            |
| [ECUC Dcm 00826] _ _ | Definition of EcucIntegerParamDef DcmDslProtocolRxConnectionId  |
| [ECUC Dcm 00881] _ _ | Definition of EcucEnumerationParamDef DcmDspRoutineSignalType   |
| [ECUC Dcm 00882] _ _ | Definition of EcucEnumerationParamDef DcmDspRoutineSignalType   |
| [ECUC Dcm 00883] _ _ | Definition of EcucEnumerationParamDef DcmDspRoutineSignalType   |
| [ECUC Dcm 00884] _ _ | Definition of EcucEnumerationParamDef DcmDspRoutineSignalType   |
| [ECUC Dcm 00885] _ _ | Definition of EcucEnumerationParamDef DcmDspRoutineSignalType   |
| [ECUC Dcm 00890] _ _ | Definition of EcucIntegerParamDef DcmDspVehInfoDataSize         |
| [ECUC Dcm 00935] _ _ | Definition of EcucParamConfContainerDef DcmDspControlDTCSetting |
| [ECUC Dcm 00985] _ _ | Definition of EcucEnumerationParamDef DcmDspDataType            |
| [ECUC Dcm 01018] _ _ | Definition of EcucEnumerationParamDef DcmDspPidDataType         |
| [ECUC Dcm 01063] _ _ | Definition of EcucIntegerParamDef DcmDspRoutineInfoByte         |
| [ECUC Dcm 01078] _ _ | Definition of EcucIntegerParamDef DcmDspRequestControlInfoByte  |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
A
Change history of AUTOSAR traceable items
Please note that the lists in this chapter also include traceable items that have been
removed from the specification in a later version. These items do not appear as hyper-
links in the document.
A.1
Traceable
item
history
of
this
document
according
to
AUTOSAR Release R25-11
A.1.1
Added Specification Items in R25-11
Number
Heading
[ECUC_Dcm_01276]
Definition of EcucReferenceDef DcmDspAuthenticationMileageInformation
[ECUC_Dcm_01277]
Definition of EcucIntegerParamDef DcmDspAuthenticationMileageOffset
Limit
[SWS_Dcm_00484]
Maximum number of DIDs in a OBD DID request
[SWS_Dcm_01135]
Routine info byte support
[SWS_Dcm_01566]
Authentication distance supervision
[SWS_Dcm_91126]
Definition of configurable interface Xxx_GetInfotypeValueData for two byte
data length
Table A.1: Added Specification Items in R25-11
A.1.2
Changed Specification Items in R25-11
Number
Heading
[ECUC_Dcm_00638]
Definition of EcucIntegerParamDef DcmDspMaxDidToRead
[ECUC_Dcm_00826]
Definition of EcucIntegerParamDef DcmDslProtocolRxConnectionId
[ECUC_Dcm_00881]
Definition of EcucEnumerationParamDef DcmDspRoutineSignalType
[ECUC_Dcm_00882]
Definition of EcucEnumerationParamDef DcmDspRoutineSignalType
[ECUC_Dcm_00883]
Definition of EcucEnumerationParamDef DcmDspRoutineSignalType
[ECUC_Dcm_00884]
Definition of EcucEnumerationParamDef DcmDspRoutineSignalType
[ECUC_Dcm_00885]
Definition of EcucEnumerationParamDef DcmDspRoutineSignalType
[ECUC_Dcm_00890]
Definition of EcucIntegerParamDef DcmDspVehInfoDataSize
[ECUC_Dcm_00935]
Definition of EcucParamConfContainerDef DcmDspControlDTCSetting
[ECUC_Dcm_00985]
Definition of EcucEnumerationParamDef DcmDspDataType
[ECUC_Dcm_01018]
Definition of EcucEnumerationParamDef DcmDspPidDataType
[ECUC_Dcm_01063]
Definition of EcucIntegerParamDef DcmDspRoutineInfoByte
[ECUC_Dcm_01078]
Definition of EcucIntegerParamDef DcmDspRequestControlInfoByte
▽
778 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 779 -->

| Number               | Heading                                                                                       |
| -------------------- | --------------------------------------------------------------------------------------------- |
| [ECUC Dcm 01083] _ _ | Definition of EcucReferenceDef DcmDemClientRef                                                |
| [ECUC Dcm 01088] _ _ | Definition of EcucReferenceDef DcmDspReadMemoryRangeSessionLevel Ref                          |
| [ECUC Dcm 01090] _ _ | Definition of EcucFunctionNameDef DcmDspRequestRoutineResults ConfirmationFnc                 |
| [ECUC Dcm 01091] _ _ | Definition of EcucBooleanParamDef DcmDspRequestRoutineResults ConfirmationEnabled             |
| [ECUC Dcm 01120] _ _ | Definition of EcucEnumerationParamDef DcmDspRoutineSignalType                                 |
| [ECUC Dcm 01151] _ _ | Definition of EcucParamConfContainerDef DcmDspAuthentication                                  |
| [ECUC Dcm 01162] _ _ | Definition of EcucParamConfContainerDef DcmDspAuthentication Connection                       |
| [SWS Dcm 00093] _ _  | Definition of API function Dcm TpRxIndication _                                               |
| [SWS Dcm 00253] _ _  | Support of UDS Service ReadDataByIdentifier (0x22)                                            |
| [SWS Dcm 00333] _ _  | Definition of imported datatypes of module Dcm                                                |
| [SWS Dcm 00351] _ _  | Definition of API function Dcm TpTxConfirmation _                                             |
| [SWS Dcm 00688] _ _  | Definition of ClientServerInterface InfotypeServices {VehInfoData} _                          |
| [SWS Dcm 00948] _ _  |                                                                                               |
| [SWS Dcm 00980] _ _  | Definition of ImplementationDataType Dcm NegativeResponseCodeType _                           |
| [SWS Dcm 01018] _ _  | Definition of ImplementationDataType Dcm RequestData _ Out {Routine} {Signal}PrimitivType _ _ |
| [SWS Dcm 01020] _ _  | Definition of ImplementationDataType Dcm StartData _ In {Routine} {Signal}PrimitivType _ _    |
| [SWS Dcm 01021] _ _  | Definition of ImplementationDataType Dcm StartData _ Out {Routine} {Signal}PrimitivType _ _   |
| [SWS Dcm 01024] _ _  | Definition of ImplementationDataType Dcm StopData _ In {Routine} {Signal}PrimitivType _ _     |
| [SWS Dcm 01025] _ _  | Definition of ImplementationDataType Dcm StopData _ Out {Routine} {Signal}PrimitivType _ _    |
| [SWS Dcm 01083] _ _  |                                                                                               |
| [SWS Dcm 01088] _ _  |                                                                                               |
| [SWS Dcm 01090] _ _  |                                                                                               |
| [SWS Dcm 01091] _ _  |                                                                                               |
| [SWS Dcm 01335] _ _  | Maximum number of DIDs in non-OBD DID request                                                 |
| [SWS Dcm 01392] _ _  |                                                                                               |
| [SWS Dcm 01393] _ _  |                                                                                               |
| [SWS Dcm 01446] _ _  |                                                                                               |
| [SWS Dcm 01447] _ _  |                                                                                               |
| [SWS Dcm 01448] _ _  |                                                                                               |
| [SWS Dcm 01449] _ _  |                                                                                               |
| [SWS Dcm 01450] _ _  |                                                                                               |
| [SWS Dcm 01451] _ _  |                                                                                               |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[ECUC_Dcm_01083]
Definition of EcucReferenceDef DcmDemClientRef
[ECUC_Dcm_01088]
Definition of EcucReferenceDef DcmDspReadMemoryRangeSessionLevel
Ref
[ECUC_Dcm_01090]
Definition of EcucFunctionNameDef DcmDspRequestRoutineResults
ConfirmationFnc
[ECUC_Dcm_01091]
Definition of EcucBooleanParamDef DcmDspRequestRoutineResults
ConfirmationEnabled
[ECUC_Dcm_01120]
Definition of EcucEnumerationParamDef DcmDspRoutineSignalType
[ECUC_Dcm_01151]
Definition of EcucParamConfContainerDef DcmDspAuthentication
[ECUC_Dcm_01162]
Definition of EcucParamConfContainerDef DcmDspAuthentication
Connection
[SWS_Dcm_00093]
Definition of API function Dcm_TpRxIndication
[SWS_Dcm_00253]
Support of UDS Service ReadDataByIdentifier (0x22)
[SWS_Dcm_00333]
Definition of imported datatypes of module Dcm
[SWS_Dcm_00351]
Definition of API function Dcm_TpTxConfirmation
[SWS_Dcm_00688]
Definition of ClientServerInterface InfotypeServices_{VehInfoData}
[SWS_Dcm_00948]
[SWS_Dcm_00980]
Definition of ImplementationDataType Dcm_NegativeResponseCodeType
[SWS_Dcm_01018]
Definition of ImplementationDataType Dcm_RequestData
Out_{Routine}_{Signal}PrimitivType
[SWS_Dcm_01020]
Definition of ImplementationDataType Dcm_StartData
In_{Routine}_{Signal}PrimitivType
[SWS_Dcm_01021]
Definition of ImplementationDataType Dcm_StartData
Out_{Routine}_{Signal}PrimitivType
[SWS_Dcm_01024]
Definition of ImplementationDataType Dcm_StopData
In_{Routine}_{Signal}PrimitivType
[SWS_Dcm_01025]
Definition of ImplementationDataType Dcm_StopData
Out_{Routine}_{Signal}PrimitivType
[SWS_Dcm_01083]
[SWS_Dcm_01088]
[SWS_Dcm_01090]
[SWS_Dcm_01091]
[SWS_Dcm_01335]
Maximum number of DIDs in non-OBD DID request
[SWS_Dcm_01392]
[SWS_Dcm_01393]
[SWS_Dcm_01446]
[SWS_Dcm_01447]
[SWS_Dcm_01448]
[SWS_Dcm_01449]
[SWS_Dcm_01450]
[SWS_Dcm_01451]
▽
779 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 780 -->

| Number              | Heading                                                                                       |
| ------------------- | --------------------------------------------------------------------------------------------- |
| [SWS Dcm 01452] _ _ |                                                                                               |
| [SWS Dcm 01453] _ _ |                                                                                               |
| [SWS Dcm 01454] _ _ |                                                                                               |
| [SWS Dcm 01455] _ _ |                                                                                               |
| [SWS Dcm 01456] _ _ |                                                                                               |
| [SWS Dcm 01457] _ _ |                                                                                               |
| [SWS Dcm 01458] _ _ |                                                                                               |
| [SWS Dcm 01462] _ _ | Required configuration for bidirectional authentication                                       |
| [SWS Dcm 91002] _ _ | Definition of optional interfaces requested by module Dcm                                     |
| [SWS Dcm 91040] _ _ | Definition of ImplementationDataType Dcm RequestData _ Out {Routine} {Signal}Type _ _         |
| [SWS Dcm 91041] _ _ | Definition of ImplementationDataType Dcm RequestData _ Out {Routine} {Signal}ArrayType _ _    |
| [SWS Dcm 91042] _ _ | Definition of ImplementationDataType Dcm StartData _ In {Routine} {Signal}Type _ _            |
| [SWS Dcm 91043] _ _ | Definition of ImplementationDataType Dcm StartData _ In {Routine} {Signal}ArrayType _ _       |
| [SWS Dcm 91044] _ _ | Definition of ImplementationDataType Dcm StartData _ Out {Routine} {Signal}Type _ _           |
| [SWS Dcm 91045] _ _ | Definition of ImplementationDataType Dcm StartData _ Out {Routine} {Signal}ArrayType _ _      |
| [SWS Dcm 91046] _ _ | Definition of ImplementationDataType Dcm StopData _ In {Routine} {Signal}Type _ _             |
| [SWS Dcm 91047] _ _ | Definition of ImplementationDataType Dcm StopData _ In {Routine} {Signal}ArrayType _ _        |
| [SWS Dcm 91048] _ _ | Definition of ImplementationDataType Dcm StopData _ Out {Routine} {Signal}Type _ _            |
| [SWS Dcm 91049] _ _ | Definition of ImplementationDataType Dcm StopData _ Out {Routine} {Signal}ArrayType _ _       |
| [SWS Dcm 91051] _ _ | Definition of ImplementationDataType Dcm DataElement {Data}Type _ _                           |
| [SWS Dcm 91052] _ _ | Definition of ImplementationDataType Dcm RequestData _ In {Routine} {Signal}Type _ _          |
| [SWS Dcm 91054] _ _ | Definition of ImplementationDataType Dcm RequestData _ In {Routine} {Signal}PrimitiveType _ _ |
| [SWS Dcm 91055] _ _ | Definition of ImplementationDataType Dcm RequestData _ In {Routine} {Signal}ArrayType _ _     |
| [SWS Dcm 91062] _ _ | Definition of ImplementationDataType Dcm DataElement {Data} Primitive _ _ _ Type              |
| [SWS Dcm 91063] _ _ | Definition of ImplementationDataType Dcm DataElement {Data} ArrayType _ _ _                   |
| [SWS Dcm 91064] _ _ | Definition of ImplementationDataType Dcm ResponseDataArrayType _                              |
| [SWS Dcm 91065] _ _ | Definition of ClientServerInterface UploadDownloadServices                                    |
| [SWS Dcm 91066] _ _ | Definition of ImplementationDataType Dcm FileAndDirNameType _                                 |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_01452]
[SWS_Dcm_01453]
[SWS_Dcm_01454]
[SWS_Dcm_01455]
[SWS_Dcm_01456]
[SWS_Dcm_01457]
[SWS_Dcm_01458]
[SWS_Dcm_01462]
Required configuration for bidirectional authentication
[SWS_Dcm_91002]
Definition of optional interfaces requested by module Dcm
[SWS_Dcm_91040]
Definition of ImplementationDataType Dcm_RequestData
Out_{Routine}_{Signal}Type
[SWS_Dcm_91041]
Definition of ImplementationDataType Dcm_RequestData
Out_{Routine}_{Signal}ArrayType
[SWS_Dcm_91042]
Definition of ImplementationDataType Dcm_StartData
In_{Routine}_{Signal}Type
[SWS_Dcm_91043]
Definition of ImplementationDataType Dcm_StartData
In_{Routine}_{Signal}ArrayType
[SWS_Dcm_91044]
Definition of ImplementationDataType Dcm_StartData
Out_{Routine}_{Signal}Type
[SWS_Dcm_91045]
Definition of ImplementationDataType Dcm_StartData
Out_{Routine}_{Signal}ArrayType
[SWS_Dcm_91046]
Definition of ImplementationDataType Dcm_StopData
In_{Routine}_{Signal}Type
[SWS_Dcm_91047]
Definition of ImplementationDataType Dcm_StopData
In_{Routine}_{Signal}ArrayType
[SWS_Dcm_91048]
Definition of ImplementationDataType Dcm_StopData
Out_{Routine}_{Signal}Type
[SWS_Dcm_91049]
Definition of ImplementationDataType Dcm_StopData
Out_{Routine}_{Signal}ArrayType
[SWS_Dcm_91051]
Definition of ImplementationDataType Dcm_DataElement_{Data}Type
[SWS_Dcm_91052]
Definition of ImplementationDataType Dcm_RequestData
In_{Routine}_{Signal}Type
[SWS_Dcm_91054]
Definition of ImplementationDataType Dcm_RequestData
In_{Routine}_{Signal}PrimitiveType
[SWS_Dcm_91055]
Definition of ImplementationDataType Dcm_RequestData
In_{Routine}_{Signal}ArrayType
[SWS_Dcm_91062]
Definition of ImplementationDataType Dcm_DataElement_{Data}_Primitive
Type
[SWS_Dcm_91063]
Definition of ImplementationDataType Dcm_DataElement_{Data}_ArrayType
[SWS_Dcm_91064]
Definition of ImplementationDataType Dcm_ResponseDataArrayType
[SWS_Dcm_91065]
Definition of ClientServerInterface UploadDownloadServices
[SWS_Dcm_91066]
Definition of ImplementationDataType Dcm_FileAndDirNameType
▽
780 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 781 -->

| Number              | Heading                                                              |
| ------------------- | -------------------------------------------------------------------- |
| [SWS Dcm 91078] _ _ | Definition of configurable interface Dcm ProcessRequestAddFile _     |
| [SWS Dcm 91079] _ _ | Definition of configurable interface Dcm ProcessRequestDeleteFile _  |
| [SWS Dcm 91080] _ _ | Definition of configurable interface Dcm ProcessRequestReplaceFile _ |
| [SWS Dcm 91081] _ _ | Definition of configurable interface Dcm ProcessRequestReadFile _    |
| [SWS Dcm 91082] _ _ | Definition of configurable interface Dcm ProcessRequestReadDir _     |
| [SWS Dcm 91083] _ _ | Definition of configurable interface Dcm WriteFile _                 |
| [SWS Dcm 91084] _ _ | Definition of Port UploadDownloadServices required by module Dcm     |
| [SWS Dcm 91085] _ _ | Definition of configurable interface Dcm ReadFileOrDir _             |

| Number               | Heading                                                                             |
| -------------------- | ----------------------------------------------------------------------------------- |
| [ECUC Dcm 00700] _ _ | Definition of EcucEnumerationParamDef DcmDslProtocolTransType                       |
| [ECUC Dcm 00965] _ _ | Definition of EcucBooleanParamDef DcmSupportDTCSettingControlOption Record          |
| [ECUC Dcm 01166] _ _ | Definition of EcucReferenceDef DcmDspAuthenticationPublicKeyElement Ref             |
| [ECUC Dcm 01176] _ _ | Definition of EcucReferenceDef DcmDspAuthenticationCertificatePublicKey StoreJobRef |
| [ECUC Dcm 01178] _ _ | Definition of EcucReferenceDef DcmDspAuthenticationECUCertificateKey ElementRef     |
| [SWS Dcm 00162] _ _  |                                                                                     |
| [SWS Dcm 00701] _ _  |                                                                                     |
| [SWS Dcm 00829] _ _  |                                                                                     |
| [SWS Dcm 00852] _ _  |                                                                                     |
| [SWS Dcm 00976] _ _  | Definition of datatype Dcm StatusType _                                             |
| [SWS Dcm 01564] _ _  |                                                                                     |

| Number                       | Heading                                          |
| ---------------------------- | ------------------------------------------------ |
| [SWS Dcm _ _ CONSTR _ 06037] | Restrictions on size parameter for 64 Bit arrays |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_91078]
Definition of configurable interface Dcm_ProcessRequestAddFile
[SWS_Dcm_91079]
Definition of configurable interface Dcm_ProcessRequestDeleteFile
[SWS_Dcm_91080]
Definition of configurable interface Dcm_ProcessRequestReplaceFile
[SWS_Dcm_91081]
Definition of configurable interface Dcm_ProcessRequestReadFile
[SWS_Dcm_91082]
Definition of configurable interface Dcm_ProcessRequestReadDir
[SWS_Dcm_91083]
Definition of configurable interface Dcm_WriteFile
[SWS_Dcm_91084]
Definition of Port UploadDownloadServices required by module Dcm
[SWS_Dcm_91085]
Definition of configurable interface Dcm_ReadFileOrDir
Table A.2: Changed Specification Items in R25-11
A.1.3
Deleted Specification Items in R25-11
Number
Heading
[ECUC_Dcm_00700]
Definition of EcucEnumerationParamDef DcmDslProtocolTransType
[ECUC_Dcm_00965]
Definition of EcucBooleanParamDef DcmSupportDTCSettingControlOption
Record
[ECUC_Dcm_01166]
Definition of EcucReferenceDef DcmDspAuthenticationPublicKeyElement
Ref
[ECUC_Dcm_01176]
Definition of EcucReferenceDef DcmDspAuthenticationCertificatePublicKey
StoreJobRef
[ECUC_Dcm_01178]
Definition of EcucReferenceDef DcmDspAuthenticationECUCertificateKey
ElementRef
[SWS_Dcm_00162]
[SWS_Dcm_00701]
[SWS_Dcm_00829]
[SWS_Dcm_00852]
[SWS_Dcm_00976]
Definition of datatype Dcm_StatusType
[SWS_Dcm_01564]
Table A.3: Deleted Specification Items in R25-11
A.1.4
Added Constraints in R25-11
Number
Heading
[SWS_Dcm_
CONSTR_
06037]
Restrictions on size parameter for 64 Bit arrays
▽
781 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 782 -->

| Number                       | Heading                                              |
| ---------------------------- | ---------------------------------------------------- |
| [SWS Dcm _ _ CONSTR _ 06042] | Restrictions on size parameter for 64 Bit arrays     |
| [SWS Dcm _ _ CONSTR _ 06114] | Complete distance offset configuration               |
| [SWS Dcm _ _ CONSTR _ 06115] | Limiting data configuration for distance information |

| Number                       | Heading                                                  |
| ---------------------------- | -------------------------------------------------------- |
| [SWS Dcm _ _ CONSTR _ 06002] | Existence of size parameter                              |
| [SWS Dcm _ _ CONSTR _ 06008] | Define the usage of DcmDspRoutineParameterSize parameter |
| [SWS Dcm _ _ CONSTR _ 06012] | Existence of size parameter                              |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_
CONSTR_
06042]
Restrictions on size parameter for 64 Bit arrays
[SWS_Dcm_
CONSTR_
06114]
Complete distance offset configuration
[SWS_Dcm_
CONSTR_
06115]
Limiting data configuration for distance information
Table A.4: Added Constraints in R25-11
A.1.5
Changed Constraints in R25-11
Number
Heading
[SWS_Dcm_
CONSTR_
06002]
Existence of size parameter
[SWS_Dcm_
CONSTR_
06008]
Define the usage of DcmDspRoutineParameterSize parameter
[SWS_Dcm_
CONSTR_
06012]
Existence of size parameter
Table A.5: Changed Constraints in R25-11
A.1.6
Deleted Constraints in R25-11
none
782 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 783 -->

| Number               | Heading                                                                           |
| -------------------- | --------------------------------------------------------------------------------- |
| [ECUC Dcm 01250] _ _ | Definition of EcucReferenceDef SEV UDS SECURITY ACCESS NEEDED _ _ _ _             |
| [ECUC Dcm 01251] _ _ | Definition of EcucReferenceDef SEV UDS AUTHENTICATION NEEDED _ _ _                |
| [ECUC Dcm 01252] _ _ | Definition of EcucReferenceDef SEV UDS SECURITY ACCESS _ _ _ _ SUCCESSFUL         |
| [ECUC Dcm 01253] _ _ | Definition of EcucReferenceDef SEV UDS SECURITY ACCESS FAILED _ _ _ _             |
| [ECUC Dcm 01254] _ _ | Definition of EcucReferenceDef SEV UDS AUTHENTICATION _ _ _ SUCCESSFUL            |
| [ECUC Dcm 01255] _ _ | Definition of EcucReferenceDef SEV UDS AUTHENTICATION FAILED _ _ _                |
| [ECUC Dcm 01256] _ _ | Definition of EcucReferenceDef SEV UDS WRITE DATA SUCCESSFUL _ _ _ _              |
| [ECUC Dcm 01257] _ _ | Definition of EcucReferenceDef SEV UDS WRITE DATA FAILED _ _ _ _                  |
| [ECUC Dcm 01258] _ _ | Definition of EcucReferenceDef SEV UDS WRITE MEMORY _ _ _ _ SUCCESSFUL            |
| [ECUC Dcm 01259] _ _ | Definition of EcucReferenceDef SEV UDS WRITE MEMORY FAILED _ _ _ _                |
| [ECUC Dcm 01260] _ _ | Definition of EcucReferenceDef SEV UDS REQUEST UP DOWNLOAD _ _ _ _ _ SUCCESSFUL   |
| [ECUC Dcm 01261] _ _ | Definition of EcucReferenceDef SEV UDS REQUEST UP DOWNLOAD _ _ _ _ _ FAILED       |
| [ECUC Dcm 01262] _ _ | Definition of EcucReferenceDef SEV UDS REQUEST FILE TRANSFER _ _ _ _ _ SUCCESSFUL |
| [ECUC Dcm 01263] _ _ | Definition of EcucReferenceDef SEV UDS REQUEST FILE TRANSFER _ _ _ _ _ FAILED     |
| [ECUC Dcm 01264] _ _ | Definition of EcucReferenceDef SEV UDS COMMUNICATION _ _ _ CONTROL SUCCESSFUL _   |
| [ECUC Dcm 01265] _ _ | Definition of EcucReferenceDef SEV UDS COMMUNICATION _ _ _ CONTROL FAILED _       |
| [ECUC Dcm 01266] _ _ | Definition of EcucReferenceDef SEV UDS CLEAR DTC SUCCESSFUL _ _ _ _               |
| [ECUC Dcm 01267] _ _ | Definition of EcucReferenceDef SEV UDS CLEAR DTC FAILED _ _ _ _                   |
| [ECUC Dcm 01268] _ _ | Definition of EcucReferenceDef SEV UDS CONTROL DTC SETTING _ _ _ _ _ SUCCESSFUL   |
| [ECUC Dcm 01269] _ _ | Definition of EcucReferenceDef SEV UDS CONTROL DTC SETTING _ _ _ _ _ FAILED       |
| [ECUC Dcm 01270] _ _ | Definition of EcucReferenceDef SEV UDS ECU RESET SUCCESSFUL _ _ _ _               |
| [ECUC Dcm 01271] _ _ | Definition of EcucReferenceDef SEV UDS ECU RESET FAILED _ _ _ _                   |
| [ECUC Dcm 01272] _ _ | Definition of EcucReferenceDef SEV UDS ROUTINE CONTROL _ _ _ _ SUCCESSFUL         |
| [ECUC Dcm 01273] _ _ | Definition of EcucReferenceDef SEV UDS ROUTINE CONTROL FAILED _ _ _ _             |
| [ECUC Dcm 01274] _ _ | Definition of EcucReferenceDef SEV UDS IO CONTROL SUCCESSFUL _ _ _ _              |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
A.2
Traceable
item
history
of
this
document
according
to
AUTOSAR Release R24-11
A.2.1
Added Specification Items in R24-11
Number
Heading
[ECUC_Dcm_01250]
Definition of EcucReferenceDef SEV_UDS_SECURITY_ACCESS_NEEDED
[ECUC_Dcm_01251]
Definition of EcucReferenceDef SEV_UDS_AUTHENTICATION_NEEDED
[ECUC_Dcm_01252]
Definition of EcucReferenceDef SEV_UDS_SECURITY_ACCESS_
SUCCESSFUL
[ECUC_Dcm_01253]
Definition of EcucReferenceDef SEV_UDS_SECURITY_ACCESS_FAILED
[ECUC_Dcm_01254]
Definition of EcucReferenceDef SEV_UDS_AUTHENTICATION_
SUCCESSFUL
[ECUC_Dcm_01255]
Definition of EcucReferenceDef SEV_UDS_AUTHENTICATION_FAILED
[ECUC_Dcm_01256]
Definition of EcucReferenceDef SEV_UDS_WRITE_DATA_SUCCESSFUL
[ECUC_Dcm_01257]
Definition of EcucReferenceDef SEV_UDS_WRITE_DATA_FAILED
[ECUC_Dcm_01258]
Definition of EcucReferenceDef SEV_UDS_WRITE_MEMORY_
SUCCESSFUL
[ECUC_Dcm_01259]
Definition of EcucReferenceDef SEV_UDS_WRITE_MEMORY_FAILED
[ECUC_Dcm_01260]
Definition of EcucReferenceDef SEV_UDS_REQUEST_UP_DOWNLOAD_
SUCCESSFUL
[ECUC_Dcm_01261]
Definition of EcucReferenceDef SEV_UDS_REQUEST_UP_DOWNLOAD_
FAILED
[ECUC_Dcm_01262]
Definition of EcucReferenceDef SEV_UDS_REQUEST_FILE_TRANSFER_
SUCCESSFUL
[ECUC_Dcm_01263]
Definition of EcucReferenceDef SEV_UDS_REQUEST_FILE_TRANSFER_
FAILED
[ECUC_Dcm_01264]
Definition of EcucReferenceDef SEV_UDS_COMMUNICATION_
CONTROL_SUCCESSFUL
[ECUC_Dcm_01265]
Definition of EcucReferenceDef SEV_UDS_COMMUNICATION_
CONTROL_FAILED
[ECUC_Dcm_01266]
Definition of EcucReferenceDef SEV_UDS_CLEAR_DTC_SUCCESSFUL
[ECUC_Dcm_01267]
Definition of EcucReferenceDef SEV_UDS_CLEAR_DTC_FAILED
[ECUC_Dcm_01268]
Definition of EcucReferenceDef SEV_UDS_CONTROL_DTC_SETTING_
SUCCESSFUL
[ECUC_Dcm_01269]
Definition of EcucReferenceDef SEV_UDS_CONTROL_DTC_SETTING_
FAILED
[ECUC_Dcm_01270]
Definition of EcucReferenceDef SEV_UDS_ECU_RESET_SUCCESSFUL
[ECUC_Dcm_01271]
Definition of EcucReferenceDef SEV_UDS_ECU_RESET_FAILED
[ECUC_Dcm_01272]
Definition of EcucReferenceDef SEV_UDS_ROUTINE_CONTROL_
SUCCESSFUL
[ECUC_Dcm_01273]
Definition of EcucReferenceDef SEV_UDS_ROUTINE_CONTROL_FAILED
[ECUC_Dcm_01274]
Definition of EcucReferenceDef SEV_UDS_IO_CONTROL_SUCCESSFUL
▽
783 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 784 -->

| Number               | Heading                                                                                    |
| -------------------- | ------------------------------------------------------------------------------------------ |
| [ECUC Dcm 01275] _ _ | Definition of EcucReferenceDef SEV UDS IO CONTROL FAILED _ _ _ _                           |
| [SWS Dcm 01702] _ _  | Reporting security access denied to IdsM                                                   |
| [SWS Dcm 01703] _ _  | Security event context data definition: SEV UDS SECURITY ACCESS _ _ _ _ NEEDED             |
| [SWS Dcm 01704] _ _  | Reporting authentication required to IdsM                                                  |
| [SWS Dcm 01705] _ _  | Security event context data definition: SEV UDS AUTHENTICATION _ _ _ NEEDED                |
| [SWS Dcm 01706] _ _  | Reporting successful security access to IdsM                                               |
| [SWS Dcm 01707] _ _  | Security event context data definition: SEV UDS SECURITY ACCESS _ _ _ _ SUCCESSFUL         |
| [SWS Dcm 01708] _ _  | Reporting failed security access to IdsM                                                   |
| [SWS Dcm 01709] _ _  | Security event context data definition: SEV UDS SECURITY ACCESS _ _ _ _ FAILED             |
| [SWS Dcm 01710] _ _  | Reporting successful authentication to IdsM                                                |
| [SWS Dcm 01711] _ _  | Security event context data definition: SEV UDS AUTHENTICATION _ _ _ SUCCESSFUL            |
| [SWS Dcm 01712] _ _  | Reporting failed authentication to IdsM                                                    |
| [SWS Dcm 01713] _ _  | Security event context data definition: SEV UDS AUTHENTICATION _ _ _ FAILED                |
| [SWS Dcm 01714] _ _  | Reporting successful writing of data to IdsM                                               |
| [SWS Dcm 01715] _ _  | Security event context data definition: SEV UDS WRITE DATA _ _ _ _ SUCCESSFUL              |
| [SWS Dcm 01716] _ _  | Reporting writing of data failed to IdsM                                                   |
| [SWS Dcm 01717] _ _  | Security event context data definition: SEV UDS WRITE DATA FAILED _ _ _ _                  |
| [SWS Dcm 01718] _ _  | Reporting successful up download to IdsM                                                   |
| [SWS Dcm 01719] _ _  | Security event context data definition: SEV UDS REQUEST UP _ _ _ _ DOWNLOAD SUCCESSFUL _   |
| [SWS Dcm 01720] _ _  | Reporting up download failed to IdsM                                                       |
| [SWS Dcm 01721] _ _  | Security event context data definition: SEV UDS REQUEST UP _ _ _ _ DOWNLOAD FAILED _       |
| [SWS Dcm 01722] _ _  | Reporting successful file transfer to IdsM                                                 |
| [SWS Dcm 01723] _ _  | Security event context data definition: SEV UDS REQUEST FILE _ _ _ _ TRANSFER SUCCESSFUL _ |
| [SWS Dcm 01724] _ _  | Reporting file transfer failed to IdsM                                                     |
| [SWS Dcm 01725] _ _  | Security event context data definition: SEV UDS REQUEST FILE _ _ _ _ TRANSFER FAILED _     |
| [SWS Dcm 01726] _ _  | Reporting successful communication control to IdsM                                         |
| [SWS Dcm 01727] _ _  | Security event context data definition: SEV UDS COMMUNICATION _ _ _ CONTROL SUCCESSFUL _   |
| [SWS Dcm 01728] _ _  | Reporting communication control failed to IdsM                                             |
| [SWS Dcm 01729] _ _  | Security event context data definition: SEV UDS COMMUNICATION _ _ _ CONTROL FAILED _       |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[ECUC_Dcm_01275]
Definition of EcucReferenceDef SEV_UDS_IO_CONTROL_FAILED
[SWS_Dcm_01702]
Reporting security access denied to IdsM
[SWS_Dcm_01703]
Security event context data definition: SEV_UDS_SECURITY_ACCESS_
NEEDED
[SWS_Dcm_01704]
Reporting authentication required to IdsM
[SWS_Dcm_01705]
Security event context data definition: SEV_UDS_AUTHENTICATION_
NEEDED
[SWS_Dcm_01706]
Reporting successful security access to IdsM
[SWS_Dcm_01707]
Security event context data definition: SEV_UDS_SECURITY_ACCESS_
SUCCESSFUL
[SWS_Dcm_01708]
Reporting failed security access to IdsM
[SWS_Dcm_01709]
Security event context data definition: SEV_UDS_SECURITY_ACCESS_
FAILED
[SWS_Dcm_01710]
Reporting successful authentication to IdsM
[SWS_Dcm_01711]
Security event context data definition: SEV_UDS_AUTHENTICATION_
SUCCESSFUL
[SWS_Dcm_01712]
Reporting failed authentication to IdsM
[SWS_Dcm_01713]
Security event context data definition: SEV_UDS_AUTHENTICATION_
FAILED
[SWS_Dcm_01714]
Reporting successful writing of data to IdsM
[SWS_Dcm_01715]
Security event context data definition: SEV_UDS_WRITE_DATA_
SUCCESSFUL
[SWS_Dcm_01716]
Reporting writing of data failed to IdsM
[SWS_Dcm_01717]
Security event context data definition: SEV_UDS_WRITE_DATA_FAILED
[SWS_Dcm_01718]
Reporting successful up download to IdsM
[SWS_Dcm_01719]
Security event context data definition: SEV_UDS_REQUEST_UP_
DOWNLOAD_SUCCESSFUL
[SWS_Dcm_01720]
Reporting up download failed to IdsM
[SWS_Dcm_01721]
Security event context data definition: SEV_UDS_REQUEST_UP_
DOWNLOAD_FAILED
[SWS_Dcm_01722]
Reporting successful file transfer to IdsM
[SWS_Dcm_01723]
Security event context data definition: SEV_UDS_REQUEST_FILE_
TRANSFER_SUCCESSFUL
[SWS_Dcm_01724]
Reporting file transfer failed to IdsM
[SWS_Dcm_01725]
Security event context data definition: SEV_UDS_REQUEST_FILE_
TRANSFER_FAILED
[SWS_Dcm_01726]
Reporting successful communication control to IdsM
[SWS_Dcm_01727]
Security event context data definition: SEV_UDS_COMMUNICATION_
CONTROL_SUCCESSFUL
[SWS_Dcm_01728]
Reporting communication control failed to IdsM
[SWS_Dcm_01729]
Security event context data definition: SEV_UDS_COMMUNICATION_
CONTROL_FAILED
▽
784 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 785 -->

| Number              | Heading                                                                                  |
| ------------------- | ---------------------------------------------------------------------------------------- |
| [SWS Dcm 01730] _ _ | Reporting successful clearing of dtc to IdsM                                             |
| [SWS Dcm 01731] _ _ | Security event context data definition: SEV UDS CLEAR DTC _ _ _ _ SUCCESSFUL             |
| [SWS Dcm 01732] _ _ | Reporting clearing of dtc failed to IdsM                                                 |
| [SWS Dcm 01733] _ _ | Security event context data definition: SEV UDS CLEAR DTC FAILED _ _ _ _                 |
| [SWS Dcm 01734] _ _ | Reporting successful control of dtc to IdsM                                              |
| [SWS Dcm 01735] _ _ | Security event context data definition: SEV UDS CONTROL DTC _ _ _ _ SETTING SUCCESSFUL _ |
| [SWS Dcm 01736] _ _ | Reporting control of dtc failed to IdsM                                                  |
| [SWS Dcm 01737] _ _ | Security event context data definition: SEV UDS CONTROL DTC _ _ _ _ SETTING FAILED _     |
| [SWS Dcm 01738] _ _ | Reporting successful reset of ECU to IdsM                                                |
| [SWS Dcm 01739] _ _ | Security event context data definition: SEV UDS ECU RESET _ _ _ _ SUCCESSFUL             |
| [SWS Dcm 01740] _ _ | Reporting reset of ECU failed to IdsM                                                    |
| [SWS Dcm 01741] _ _ | Security event context data definition: SEV UDS ECU RESET FAILED _ _ _ _                 |
| [SWS Dcm 01742] _ _ | Reporting successful routine control to IdsM                                             |
| [SWS Dcm 01743] _ _ | Security event context data definition: SEV UDS ROUTINE CONTROL _ _ _ _ SUCCESSFUL       |
| [SWS Dcm 01744] _ _ | Reporting routine control failed to IdsM                                                 |
| [SWS Dcm 01745] _ _ | Security event context data definition: SEV UDS ROUTINE CONTROL _ _ _ _ FAILED           |
| [SWS Dcm 01746] _ _ | Reporting successful IO control to IdsM                                                  |
| [SWS Dcm 01747] _ _ | Security event context data definition: SEV UDS IO CONTROL _ _ _ _ SUCCESSFUL            |
| [SWS Dcm 01748] _ _ | Reporting IO control failed to IdsM                                                      |
| [SWS Dcm 01749] _ _ | Security event context data definition: SEV UDS IO CONTROL FAILED _ _ _ _                |
| [SWS Dcm 01750] _ _ | Reporting successful Memory Write operation to IdsM                                      |
| [SWS Dcm 01751] _ _ | Security event context data definition: SEV UDS WRITE MEMORY _ _ _ _ SUCCESSFUL          |
| [SWS Dcm 01752] _ _ | Reporting Write Memory failed to IdsM                                                    |
| [SWS Dcm 01753] _ _ | Security event context data definition: SEV UDS WRITE MEMORY _ _ _ _ FAILED              |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_01730]
Reporting successful clearing of dtc to IdsM
[SWS_Dcm_01731]
Security event context data definition: SEV_UDS_CLEAR_DTC_
SUCCESSFUL
[SWS_Dcm_01732]
Reporting clearing of dtc failed to IdsM
[SWS_Dcm_01733]
Security event context data definition: SEV_UDS_CLEAR_DTC_FAILED
[SWS_Dcm_01734]
Reporting successful control of dtc to IdsM
[SWS_Dcm_01735]
Security event context data definition: SEV_UDS_CONTROL_DTC_
SETTING_SUCCESSFUL
[SWS_Dcm_01736]
Reporting control of dtc failed to IdsM
[SWS_Dcm_01737]
Security event context data definition: SEV_UDS_CONTROL_DTC_
SETTING_FAILED
[SWS_Dcm_01738]
Reporting successful reset of ECU to IdsM
[SWS_Dcm_01739]
Security event context data definition: SEV_UDS_ECU_RESET_
SUCCESSFUL
[SWS_Dcm_01740]
Reporting reset of ECU failed to IdsM
[SWS_Dcm_01741]
Security event context data definition: SEV_UDS_ECU_RESET_FAILED
[SWS_Dcm_01742]
Reporting successful routine control to IdsM
[SWS_Dcm_01743]
Security event context data definition: SEV_UDS_ROUTINE_CONTROL_
SUCCESSFUL
[SWS_Dcm_01744]
Reporting routine control failed to IdsM
[SWS_Dcm_01745]
Security event context data definition: SEV_UDS_ROUTINE_CONTROL_
FAILED
[SWS_Dcm_01746]
Reporting successful IO control to IdsM
[SWS_Dcm_01747]
Security event context data definition: SEV_UDS_IO_CONTROL_
SUCCESSFUL
[SWS_Dcm_01748]
Reporting IO control failed to IdsM
[SWS_Dcm_01749]
Security event context data definition: SEV_UDS_IO_CONTROL_FAILED
[SWS_Dcm_01750]
Reporting successful Memory Write operation to IdsM
[SWS_Dcm_01751]
Security event context data definition: SEV_UDS_WRITE_MEMORY_
SUCCESSFUL
[SWS_Dcm_01752]
Reporting Write Memory failed to IdsM
[SWS_Dcm_01753]
Security event context data definition: SEV_UDS_WRITE_MEMORY_
FAILED
Table A.6: Added Specification Items in R24-11
785 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 786 -->

| Number               | Heading                                                                             |
| -------------------- | ----------------------------------------------------------------------------------- |
| [ECUC Dcm 00690] _ _ | Definition of EcucParamConfContainerDef DcmDsl                                      |
| [ECUC Dcm 00784] _ _ | Definition of EcucParamConfContainerDef DcmDspMemory                                |
| [ECUC Dcm 00858] _ _ | Definition of EcucParamConfContainerDef DcmDspRoe                                   |
| [ECUC Dcm 00911] _ _ | Definition of EcucParamConfContainerDef DcmDspMemoryIdInfo                          |
| [ECUC Dcm 01162] _ _ | Definition of EcucParamConfContainerDef DcmDspAuthentication Connection             |
| [ECUC Dcm 01166] _ _ | Definition of EcucReferenceDef DcmDspAuthenticationPublicKeyElement Ref             |
| [ECUC Dcm 01168] _ _ | Definition of EcucReferenceDef DcmDspAuthenticationWhiteListServices ElementRef     |
| [ECUC Dcm 01176] _ _ | Definition of EcucReferenceDef DcmDspAuthenticationCertificatePublicKey StoreJobRef |
| [ECUC Dcm 01177] _ _ | Definition of EcucReferenceDef DcmDspAuthenticationECUCertificateRef                |
| [ECUC Dcm 01188] _ _ | Definition of EcucParamConfContainerDef DcmSecurityEventRefs                        |
| [ECUC Dcm 01237] _ _ | Definition of EcucIntegerParamDef DcmDspRoeMaxNumComparisonOf ValueEvents           |
| [ECUC Dcm 01238] _ _ | Definition of EcucIntegerParamDef DcmDspRoeMaxSupportedDIDLength                    |
| [ECUC Dcm 01239] _ _ | Definition of EcucIntegerParamDef DcmDspRoeMaxNumOfStored DTCStatusChangedEvents    |
| [SWS Dcm 00250] _ _  |                                                                                     |
| [SWS Dcm 00481] _ _  |                                                                                     |
| [SWS Dcm 00482] _ _  |                                                                                     |
| [SWS Dcm 00483] _ _  |                                                                                     |
| [SWS Dcm 00539] _ _  | Definition of configurable interface Dcm ReadMemory _                               |
| [SWS Dcm 00594] _ _  |                                                                                     |
| [SWS Dcm 00755] _ _  | Definition of configurable interface Dcm ProcessRequestTransferExit _               |
| [SWS Dcm 00763] _ _  | Definition of configurable interface <Module> <DiagnosticService> _                 |
| [SWS Dcm 00796] _ _  | Definition of configurable interface Xxx ReadDataLength _                           |
| [SWS Dcm 00804] _ _  | Definition of configurable interface Xxx ReadDidData _                              |
| [SWS Dcm 00988] _ _  | Definition of datatype Dcm ProgConditionsType _                                     |
| [SWS Dcm 01151] _ _  | Definition of configurable interface Xxx GetSeed _                                  |
| [SWS Dcm 01182] _ _  |                                                                                     |
| [SWS Dcm 01183] _ _  |                                                                                     |
| [SWS Dcm 01204] _ _  | Definition of configurable interface Xxx Stop _                                     |
| [SWS Dcm 01429] _ _  |                                                                                     |
| [SWS Dcm 01473] _ _  | Check certificate content                                                           |
| [SWS Dcm 01478] _ _  | Mode declaration group per connection                                               |
| [SWS Dcm 01489] _ _  | No persistency for deauthenticated roles by SWC                                     |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
A.2.2
Changed Specification Items in R24-11
Number
Heading
[ECUC_Dcm_00690]
Definition of EcucParamConfContainerDef DcmDsl
[ECUC_Dcm_00784]
Definition of EcucParamConfContainerDef DcmDspMemory
[ECUC_Dcm_00858]
Definition of EcucParamConfContainerDef DcmDspRoe
[ECUC_Dcm_00911]
Definition of EcucParamConfContainerDef DcmDspMemoryIdInfo
[ECUC_Dcm_01162]
Definition of EcucParamConfContainerDef DcmDspAuthentication
Connection
[ECUC_Dcm_01166]
Definition of EcucReferenceDef DcmDspAuthenticationPublicKeyElement
Ref
[ECUC_Dcm_01168]
Definition of EcucReferenceDef DcmDspAuthenticationWhiteListServices
ElementRef
[ECUC_Dcm_01176]
Definition of EcucReferenceDef DcmDspAuthenticationCertificatePublicKey
StoreJobRef
[ECUC_Dcm_01177]
Definition of EcucReferenceDef DcmDspAuthenticationECUCertificateRef
[ECUC_Dcm_01188]
Definition of EcucParamConfContainerDef DcmSecurityEventRefs
[ECUC_Dcm_01237]
Definition of EcucIntegerParamDef DcmDspRoeMaxNumComparisonOf
ValueEvents
[ECUC_Dcm_01238]
Definition of EcucIntegerParamDef DcmDspRoeMaxSupportedDIDLength
[ECUC_Dcm_01239]
Definition of EcucIntegerParamDef DcmDspRoeMaxNumOfStored
DTCStatusChangedEvents
[SWS_Dcm_00250]
[SWS_Dcm_00481]
[SWS_Dcm_00482]
[SWS_Dcm_00483]
[SWS_Dcm_00539]
Definition of configurable interface Dcm_ReadMemory
[SWS_Dcm_00594]
[SWS_Dcm_00755]
Definition of configurable interface Dcm_ProcessRequestTransferExit
[SWS_Dcm_00763]
Definition of configurable interface <Module>_<DiagnosticService>
[SWS_Dcm_00796]
Definition of configurable interface Xxx_ReadDataLength
[SWS_Dcm_00804]
Definition of configurable interface Xxx_ReadDidData
[SWS_Dcm_00988]
Definition of datatype Dcm_ProgConditionsType
[SWS_Dcm_01151]
Definition of configurable interface Xxx_GetSeed
[SWS_Dcm_01182]
[SWS_Dcm_01183]
[SWS_Dcm_01204]
Definition of configurable interface Xxx_Stop
[SWS_Dcm_01429]
[SWS_Dcm_01473]
Check certificate content
[SWS_Dcm_01478]
Mode declaration group per connection
[SWS_Dcm_01489]
No persistency for deauthenticated roles by SWC
▽
786 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 787 -->

| Number              | Heading                                                                 |
| ------------------- | ----------------------------------------------------------------------- |
| [SWS Dcm 01508] _ _ | Sending positive response on verifyCertificateBidirectional             |
| [SWS Dcm 01517] _ _ | White list access                                                       |
| [SWS Dcm 01518] _ _ | White list size check                                                   |
| [SWS Dcm 01528] _ _ | Transition into authenticated state                                     |
| [SWS Dcm 01540] _ _ | Diagnostic service execution rights verification                        |
| [SWS Dcm 01545] _ _ | Read user defined memory by status mask authentication check            |
| [SWS Dcm 01546] _ _ | Read user defined memory snapshot record authentication check           |
| [SWS Dcm 01547] _ _ | Read user defined memory extended data record authentication check      |
| [SWS Dcm 01590] _ _ | Security events for Dcm                                                 |
| [SWS Dcm 01604] _ _ | Delay parallel processing on the same application interface change      |
| [SWS Dcm 01630] _ _ | Maximum number of comparison of value DIDs per scheduler                |
| [SWS Dcm 01632] _ _ | Maximum number of changed DTCs per scheduler                            |
| [SWS Dcm 01641] _ _ | Support of UDS Services                                                 |
| [SWS Dcm 01656] _ _ | Subfunction 0x42 response values                                        |
| [SWS Dcm 91002] _ _ | Definition of optional interfaces requested by module Dcm               |
| [SWS Dcm 91003] _ _ | Definition of configurable interface Xxx GetSeed _                      |
| [SWS Dcm 91013] _ _ | Definition of configurable interface Xxx RequestResults _               |
| [SWS Dcm 91069] _ _ | Definition of API function Dcm SetDeauthenticatedRole _                 |
| [SWS Dcm 91071] _ _ | Definition of configurable interface Dcm ProcessTransferDataWrite _     |
| [SWS Dcm 91073] _ _ | Definition of Port Authentication {Connection} provided by module Dcm _ |
| [SWS Dcm 91091] _ _ | Definition of configurable interface Xxx ReadData _                     |
| [SWS Dcm 91092] _ _ | Definition of configurable interface Xxx WriteData _                    |
| [SWS Dcm 91093] _ _ | Definition of configurable interface Xxx GetScalingInformation _        |
| [SWS Dcm 91094] _ _ | Definition of configurable interface Xxx GetScalingInformation _        |
| [SWS Dcm 91095] _ _ | Definition of configurable interface Xxx WriteData _                    |
| [SWS Dcm 91097] _ _ | Definition of configurable interface Xxx ReadDataLength _               |
| [SWS Dcm 91098] _ _ | Definition of configurable interface Xxx ReturnControlToECU _           |
| [SWS Dcm 91099] _ _ | Definition of configurable interface Xxx ResetToDefault _               |
| [SWS Dcm 91100] _ _ | Definition of configurable interface Xxx ResetToDefault _               |
| [SWS Dcm 91102] _ _ | Definition of configurable interface Xxx FreezeCurrentState _           |
| [SWS Dcm 91103] _ _ | Definition of configurable interface Xxx ShortTermAdjustment _          |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_01508]
Sending positive response on verifyCertificateBidirectional
[SWS_Dcm_01517]
White list access
[SWS_Dcm_01518]
White list size check
[SWS_Dcm_01528]
Transition into authenticated state
[SWS_Dcm_01540]
Diagnostic service execution rights verification
[SWS_Dcm_01545]
Read user defined memory by status mask authentication check
[SWS_Dcm_01546]
Read user defined memory snapshot record authentication check
[SWS_Dcm_01547]
Read user defined memory extended data record authentication check
[SWS_Dcm_01590]
Security events for Dcm
[SWS_Dcm_01604]
Delay parallel processing on the same application interface change
[SWS_Dcm_01630]
Maximum number of comparison of value DIDs per scheduler
[SWS_Dcm_01632]
Maximum number of changed DTCs per scheduler
[SWS_Dcm_01641]
Support of UDS Services
[SWS_Dcm_01656]
Subfunction 0x42 response values
[SWS_Dcm_91002]
Definition of optional interfaces requested by module Dcm
[SWS_Dcm_91003]
Definition of configurable interface Xxx_GetSeed
[SWS_Dcm_91013]
Definition of configurable interface Xxx_RequestResults
[SWS_Dcm_91069]
Definition of API function Dcm_SetDeauthenticatedRole
[SWS_Dcm_91071]
Definition of configurable interface Dcm_ProcessTransferDataWrite
[SWS_Dcm_91073]
Definition of Port Authentication_{Connection} provided by module Dcm
[SWS_Dcm_91091]
Definition of configurable interface Xxx_ReadData
[SWS_Dcm_91092]
Definition of configurable interface Xxx_WriteData
[SWS_Dcm_91093]
Definition of configurable interface Xxx_GetScalingInformation
[SWS_Dcm_91094]
Definition of configurable interface Xxx_GetScalingInformation
[SWS_Dcm_91095]
Definition of configurable interface Xxx_WriteData
[SWS_Dcm_91097]
Definition of configurable interface Xxx_ReadDataLength
[SWS_Dcm_91098]
Definition of configurable interface Xxx_ReturnControlToECU
[SWS_Dcm_91099]
Definition of configurable interface Xxx_ResetToDefault
[SWS_Dcm_91100]
Definition of configurable interface Xxx_ResetToDefault
[SWS_Dcm_91102]
Definition of configurable interface Xxx_FreezeCurrentState
[SWS_Dcm_91103]
Definition of configurable interface Xxx_ShortTermAdjustment
Table A.7: Changed Specification Items in R24-11
787 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 788 -->

| Number               | Heading                                                                                               |
| -------------------- | ----------------------------------------------------------------------------------------------------- |
| [ECUC Dcm 00679] _ _ | Definition of EcucParamConfContainerDef DcmDslCallbackDCMRequestService                               |
| [ECUC Dcm 01189] _ _ | Definition of EcucReferenceDef SEV UDS WRITE INVALID DATA _ _ _ _                                     |
| [ECUC Dcm 01190] _ _ | Definition of EcucReferenceDef SEV UDS SECURITY ACCESS DENIED _ _ _ _                                 |
| [ECUC Dcm 01191] _ _ | Definition of EcucReferenceDef SEV UDS COMMUNICATION CONTROL SWITCHED OFF _ _ _ _ _                   |
| [ECUC Dcm 01192] _ _ | Definition of EcucReferenceDef SEV UDS SERVICE NOT SUPPORTED _ _ _ _                                  |
| [ECUC Dcm 01193] _ _ | Definition of EcucReferenceDef SEV UDS SUBFUNCTION NOT SUPPORTED _ _ _ _                              |
| [ECUC Dcm 01194] _ _ | Definition of EcucReferenceDef SEV UDS INCORRECT MESSAGE LENGTH OR FORMAT _ _ _ _ _ _                 |
| [ECUC Dcm 01195] _ _ | Definition of EcucReferenceDef SEV UDS REQUEST SEQUENCE ERROR _ _ _ _                                 |
| [ECUC Dcm 01196] _ _ | Definition of EcucReferenceDef SEV UDS ECU UNLOCK SUCCESSFUL _ _ _ _                                  |
| [ECUC Dcm 01197] _ _ | Definition of EcucReferenceDef SEV UDS AUTHENTICATION SUCCESSFUL _ _ _                                |
| [ECUC Dcm 01198] _ _ | Definition of EcucReferenceDef SEV UDS CLEAR DTC SUCCESSFUL _ _ _ _                                   |
| [ECUC Dcm 01199] _ _ | Definition of EcucReferenceDef SEV UDS ECU RESET _ _ _                                                |
| [ECUC Dcm 01200] _ _ | Definition of EcucReferenceDef SEV UDS WRITE DATA _ _ _                                               |
| [ECUC Dcm 01201] _ _ | Definition of EcucReferenceDef SEV UDS REQUEST DOWNLOAD _ _ _                                         |
| [ECUC Dcm 01202] _ _ | Definition of EcucReferenceDef SEV UDS DTC SETTING SWITCHED OFF _ _ _ _ _                             |
| [ECUC Dcm 01203] _ _ | Definition of EcucReferenceDef SEV UDS REQUEST OUT OF RANGE _ _ _ _ _                                 |
| [ECUC Dcm 01204] _ _ | Definition of EcucReferenceDef SEV UDS REQUESTED ACTIONS REQUIRES AUTHENTICATION _ _ _ _ _            |
| [ECUC Dcm 01205] _ _ | Definition of EcucReferenceDef SEV UDS SECURITY ACCESS NUMBER OF ATTEMPTS EXCEEDED _ _ _ _ _ _ _      |
| [ECUC Dcm 01206] _ _ | Definition of EcucReferenceDef SEV UDS SECURITY ACCESS INVALID KEY _ _ _ _ _                          |
| [ECUC Dcm 01207] _ _ | Definition of EcucReferenceDef SEV UDS SECURITY ACCESS REQUIRED TIME DELAY NOT EXPIRE _ _ _ _ _ _ _ _ |
| [ECUC Dcm 01208] _ _ | Definition of EcucReferenceDef SEV UDS NUMBER OF FAILED AUTHENTICATION ATTEMPTS EXCEE _ _ _ _ _ _ _   |
| [ECUC Dcm 01209] _ _ | Definition of EcucReferenceDef SEV UDS CERTIFICATE FAILURE _ _ _                                      |
| [SWS Dcm 00036] _ _  |                                                                                                       |
| [SWS Dcm 00144] _ _  |                                                                                                       |
| [SWS Dcm 00145] _ _  |                                                                                                       |
| [SWS Dcm 00146] _ _  |                                                                                                       |
| [SWS Dcm 00147] _ _  |                                                                                                       |
| [SWS Dcm 00459] _ _  | Callback notification for preempted protocols                                                         |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
A.2.3
Deleted Specification Items in R24-11
Number
Heading
[ECUC_Dcm_00679]
Definition of EcucParamConfContainerDef
DcmDslCallbackDCMRequestService
[ECUC_Dcm_01189]
Definition of EcucReferenceDef SEV_UDS_WRITE_INVALID_DATA
[ECUC_Dcm_01190]
Definition of EcucReferenceDef SEV_UDS_SECURITY_ACCESS_DENIED
[ECUC_Dcm_01191]
Definition of EcucReferenceDef
SEV_UDS_COMMUNICATION_CONTROL_SWITCHED_OFF
[ECUC_Dcm_01192]
Definition of EcucReferenceDef SEV_UDS_SERVICE_NOT_SUPPORTED
[ECUC_Dcm_01193]
Definition of EcucReferenceDef
SEV_UDS_SUBFUNCTION_NOT_SUPPORTED
[ECUC_Dcm_01194]
Definition of EcucReferenceDef
SEV_UDS_INCORRECT_MESSAGE_LENGTH_OR_FORMAT
[ECUC_Dcm_01195]
Definition of EcucReferenceDef
SEV_UDS_REQUEST_SEQUENCE_ERROR
[ECUC_Dcm_01196]
Definition of EcucReferenceDef SEV_UDS_ECU_UNLOCK_SUCCESSFUL
[ECUC_Dcm_01197]
Definition of EcucReferenceDef
SEV_UDS_AUTHENTICATION_SUCCESSFUL
[ECUC_Dcm_01198]
Definition of EcucReferenceDef SEV_UDS_CLEAR_DTC_SUCCESSFUL
[ECUC_Dcm_01199]
Definition of EcucReferenceDef SEV_UDS_ECU_RESET
[ECUC_Dcm_01200]
Definition of EcucReferenceDef SEV_UDS_WRITE_DATA
[ECUC_Dcm_01201]
Definition of EcucReferenceDef SEV_UDS_REQUEST_DOWNLOAD
[ECUC_Dcm_01202]
Definition of EcucReferenceDef
SEV_UDS_DTC_SETTING_SWITCHED_OFF
[ECUC_Dcm_01203]
Definition of EcucReferenceDef SEV_UDS_REQUEST_OUT_OF_RANGE
[ECUC_Dcm_01204]
Definition of EcucReferenceDef
SEV_UDS_REQUESTED_ACTIONS_REQUIRES_AUTHENTICATION
[ECUC_Dcm_01205]
Definition of EcucReferenceDef
SEV_UDS_SECURITY_ACCESS_NUMBER_OF_ATTEMPTS_EXCEEDED
[ECUC_Dcm_01206]
Definition of EcucReferenceDef
SEV_UDS_SECURITY_ACCESS_INVALID_KEY
[ECUC_Dcm_01207]
Definition of EcucReferenceDef
SEV_UDS_SECURITY_ACCESS_REQUIRED_TIME_DELAY_NOT_EXPIRED
[ECUC_Dcm_01208]
Definition of EcucReferenceDef
SEV_UDS_NUMBER_OF_FAILED_AUTHENTICATION_ATTEMPTS_EXCEEDED
[ECUC_Dcm_01209]
Definition of EcucReferenceDef SEV_UDS_CERTIFICATE_FAILURE
[SWS_Dcm_00036]
[SWS_Dcm_00144]
[SWS_Dcm_00145]
[SWS_Dcm_00146]
[SWS_Dcm_00147]
[SWS_Dcm_00459]
Callback notification for preempted protocols
▽
788 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 789 -->

| Number              | Heading                                                                       |
| ------------------- | ----------------------------------------------------------------------------- |
| [SWS Dcm 00624] _ _ |                                                                               |
| [SWS Dcm 00625] _ _ |                                                                               |
| [SWS Dcm 00668] _ _ |                                                                               |
| [SWS Dcm 00669] _ _ |                                                                               |
| [SWS Dcm 00670] _ _ |                                                                               |
| [SWS Dcm 00671] _ _ |                                                                               |
| [SWS Dcm 00672] _ _ |                                                                               |
| [SWS Dcm 00673] _ _ |                                                                               |
| [SWS Dcm 00674] _ _ |                                                                               |
| [SWS Dcm 00692] _ _ | Definition of ClientServerInterface CallbackDCMRequestServices                |
| [SWS Dcm 00728] _ _ |                                                                               |
| [SWS Dcm 00775] _ _ |                                                                               |
| [SWS Dcm 00943] _ _ |                                                                               |
| [SWS Dcm 00945] _ _ |                                                                               |
| [SWS Dcm 00949] _ _ |                                                                               |
| [SWS Dcm 01033] _ _ | Definition of Port CallbackDCMRequestServices {Name} required by _ module Dcm |
| [SWS Dcm 01190] _ _ |                                                                               |
| [SWS Dcm 01194] _ _ |                                                                               |
| [SWS Dcm 01339] _ _ | Definition of configurable interface Xxx StartProtocol _                      |
| [SWS Dcm 01340] _ _ | Definition of configurable interface Xxx StopProtocol _                       |
| [SWS Dcm 01394] _ _ |                                                                               |

| Number                       | Heading                                                  |
| ---------------------------- | -------------------------------------------------------- |
| [SWS Dcm _ _ CONSTR _ 06002] | Existence of size parameter                              |
| [SWS Dcm _ _ CONSTR _ 06008] | Define the usage of DcmDspRoutineParameterSize parameter |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_00624]
[SWS_Dcm_00625]
[SWS_Dcm_00668]
[SWS_Dcm_00669]
[SWS_Dcm_00670]
[SWS_Dcm_00671]
[SWS_Dcm_00672]
[SWS_Dcm_00673]
[SWS_Dcm_00674]
[SWS_Dcm_00692]
Definition of ClientServerInterface CallbackDCMRequestServices
[SWS_Dcm_00728]
[SWS_Dcm_00775]
[SWS_Dcm_00943]
[SWS_Dcm_00945]
[SWS_Dcm_00949]
[SWS_Dcm_01033]
Definition of Port CallbackDCMRequestServices_{Name} required by
module Dcm
[SWS_Dcm_01190]
[SWS_Dcm_01194]
[SWS_Dcm_01339]
Definition of configurable interface Xxx_StartProtocol
[SWS_Dcm_01340]
Definition of configurable interface Xxx_StopProtocol
[SWS_Dcm_01394]
Table A.8: Deleted Specification Items in R24-11
A.2.4
Added Constraints in R24-11
none
A.2.5
Changed Constraints in R24-11
Number
Heading
[SWS_Dcm_
CONSTR_
06002]
Existence of size parameter
[SWS_Dcm_
CONSTR_
06008]
Define the usage of DcmDspRoutineParameterSize parameter
▽
789 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 790 -->

| Number                       | Heading |
| ---------------------------- | ------- |
| [SWS Dcm _ _ CONSTR _ 06105] |         |
| [SWS Dcm _ _ CONSTR _ 06106] |         |
| [SWS Dcm _ _ CONSTR _ 06107] |         |

| Number              | Heading                                                                                     |
| ------------------- | ------------------------------------------------------------------------------------------- |
| [SWS Dcm 01641] _ _ | Support of UDS Services                                                                     |
| [SWS Dcm 01642] _ _ | Subfunction 0x01, 0x07 and 0x12 response values                                             |
| [SWS Dcm 01643] _ _ | Dem SetDTCFilter() parameters values for subfunctions 0x01, 0x07 and _ 0x12                 |
| [SWS Dcm 01644] _ _ | Subfunction 0x02, 0x0A, 0x13, 0x15 and 0x17 response values                                 |
| [SWS Dcm 01645] _ _ | Dem SetDTCFilter() parameters values for subfunctions 0x02, 0x0A, 0x13, _ 0x15 and0x17      |
| [SWS Dcm 01646] _ _ | Subfunction 0x08 response values                                                            |
| [SWS Dcm 01647] _ _ | Dem SetDTCFilter() parameters values for Subfunction 0x08 _                                 |
| [SWS Dcm 01648] _ _ | Subfunction 0x09 response values                                                            |
| [SWS Dcm 01649] _ _ | Dem SelectDTC() parameters values for subfunctions 0x06 and 0x19 _                          |
| [SWS Dcm 01650] _ _ | Dem SelectExtendedDataRecord() parameters values for subfunctions _ 0x06 and 0x19           |
| [SWS Dcm 01651] _ _ | Subfunction 0x05 response values                                                            |
| [SWS Dcm 01652] _ _ | Subfunctions 0x0B, 0x0C, 0x0D and 0x0E response values                                      |
| [SWS Dcm 01653] _ _ | Dem GetDTCByOccurrenceTime() parameters values for subfunctions _ 0x0B, 0x0C, 0x0D and 0x0E |
| [SWS Dcm 01654] _ _ | Subfunction 0x14 response values                                                            |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_
CONSTR_
06105]
[SWS_Dcm_
CONSTR_
06106]
[SWS_Dcm_
CONSTR_
06107]
Table A.9: Changed Constraints in R24-11
A.2.6
Deleted Constraints in R24-11
none
A.3
Traceable
item
history
of
this
document
according
to
AUTOSAR Release R23-11
A.3.1
Added Specification Items in R23-11
Number
Heading
[SWS_Dcm_01641]
Support of UDS Services
[SWS_Dcm_01642]
Subfunction 0x01, 0x07 and 0x12 response values
[SWS_Dcm_01643]
Dem_SetDTCFilter() parameters values for subfunctions 0x01, 0x07 and
0x12
[SWS_Dcm_01644]
Subfunction 0x02, 0x0A, 0x13, 0x15 and 0x17 response values
[SWS_Dcm_01645]
Dem_SetDTCFilter() parameters values for subfunctions 0x02, 0x0A, 0x13,
0x15 and0x17
[SWS_Dcm_01646]
Subfunction 0x08 response values
[SWS_Dcm_01647]
Dem_SetDTCFilter() parameters values for Subfunction 0x08
[SWS_Dcm_01648]
Subfunction 0x09 response values
[SWS_Dcm_01649]
Dem_SelectDTC() parameters values for subfunctions 0x06 and 0x19
[SWS_Dcm_01650]
Dem_SelectExtendedDataRecord() parameters values for subfunctions
0x06 and 0x19
[SWS_Dcm_01651]
Subfunction 0x05 response values
[SWS_Dcm_01652]
Subfunctions 0x0B, 0x0C, 0x0D and 0x0E response values
[SWS_Dcm_01653]
Dem_GetDTCByOccurrenceTime() parameters values for subfunctions
0x0B, 0x0C, 0x0D and 0x0E
[SWS_Dcm_01654]
Subfunction 0x14 response values
▽
790 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 791 -->

| Number              | Heading                                                                       |
| ------------------- | ----------------------------------------------------------------------------- |
| [SWS Dcm 01655] _ _ | Dem GetNextFilteredDTCAndFDC() parameters values for subfunctions _ 0x14      |
| [SWS Dcm 01656] _ _ | Subfunction 0x42 response values                                              |
| [SWS Dcm 01657] _ _ | Dem GetNextFilteredDTCAndSeverity() parameters values for subfunctions _ 0x42 |
| [SWS Dcm 01658] _ _ | Dem GetNextFilteredDTCAndSeverity return values _                             |
| [SWS Dcm 01659] _ _ | Subfunction 0x55 response values                                              |
| [SWS Dcm 01660] _ _ | Dem SetDTCFilter() parameters values for subfunction 0x55 _                   |
| [SWS Dcm 01661] _ _ | InputOutputControlParameter definitions                                       |
| [SWS Dcm 01662] _ _ | NRC managed by callout function for service 0x34                              |
| [SWS Dcm 01663] _ _ | NRC managed by callout function for service 0x35                              |
| [SWS Dcm 01664] _ _ | NRC managed by callout function for service 0x37                              |
| [SWS Dcm 01665] _ _ | NRC managed by callout function for service 0x36                              |
| [SWS Dcm 01666] _ _ | Concurrent tester present support                                             |
| [SWS Dcm 01667] _ _ | Concurrent tester present from different connections                          |
| [SWS Dcm 01668] _ _ | S3Server session timer support                                                |
| [SWS Dcm 01669] _ _ | Sessions and connections                                                      |
| [SWS Dcm 01670] _ _ | Change to default session upon S3Server elapses                               |
| [SWS Dcm 01671] _ _ | Message reception according to ISO 14229-2                                    |
| [SWS Dcm 01672] _ _ | Mapping of T DataSOM.ind _                                                    |
| [SWS Dcm 01673] _ _ | Mapping of T Data.ind _                                                       |
| [SWS Dcm 01674] _ _ | Multi client handling                                                         |
| [SWS Dcm 01675] _ _ | Protocol resource availability                                                |
| [SWS Dcm 01676] _ _ | Decline a second request with NRC 0x21                                        |
| [SWS Dcm 01677] _ _ | Ignoring a second request                                                     |
| [SWS Dcm 01678] _ _ | Mulitple requests on the same connection                                      |
| [SWS Dcm 01679] _ _ | Default S3 timeout value                                                      |
| [SWS Dcm 01680] _ _ | Overwritten S3 timeout value                                                  |
| [SWS Dcm 01681] _ _ | Support of subfunction transmitCertificate                                    |
| [SWS Dcm 01682] _ _ | Verify certificateEvaluationId                                                |
| [SWS Dcm 01683] _ _ | Certificate storage parsing and verification                                  |
| [SWS Dcm 01684] _ _ | Starting the secure coding sequence                                           |
| [SWS Dcm 01685] _ _ | Write Secure Coding DID for started secure coding sequence                    |
| [SWS Dcm 01686] _ _ | Write Secure Coding DID without a started secure coding sequence              |
| [SWS Dcm 01687] _ _ | Write Secure Coding DID buffer overflow                                       |
| [SWS Dcm 01688] _ _ | Secure Coding validation trigger on inactive secure coding sequence           |
| [SWS Dcm 01689] _ _ | Secure Coding validation trigger without written data                         |
| [SWS Dcm 01690] _ _ | Dcm internal processing of secure coding validation routine                   |
| [SWS Dcm 01691] _ _ | Authentication of secure coding data                                          |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_01655]
Dem_GetNextFilteredDTCAndFDC() parameters values for subfunctions
0x14
[SWS_Dcm_01656]
Subfunction 0x42 response values
[SWS_Dcm_01657]
Dem_GetNextFilteredDTCAndSeverity() parameters values for subfunctions
0x42
[SWS_Dcm_01658]
Dem_GetNextFilteredDTCAndSeverity return values
[SWS_Dcm_01659]
Subfunction 0x55 response values
[SWS_Dcm_01660]
Dem_SetDTCFilter() parameters values for subfunction 0x55
[SWS_Dcm_01661]
InputOutputControlParameter definitions
[SWS_Dcm_01662]
NRC managed by callout function for service 0x34
[SWS_Dcm_01663]
NRC managed by callout function for service 0x35
[SWS_Dcm_01664]
NRC managed by callout function for service 0x37
[SWS_Dcm_01665]
NRC managed by callout function for service 0x36
[SWS_Dcm_01666]
Concurrent tester present support
[SWS_Dcm_01667]
Concurrent tester present from different connections
[SWS_Dcm_01668]
S3Server session timer support
[SWS_Dcm_01669]
Sessions and connections
[SWS_Dcm_01670]
Change to default session upon S3Server elapses
[SWS_Dcm_01671]
Message reception according to ISO 14229-2
[SWS_Dcm_01672]
Mapping of T_DataSOM.ind
[SWS_Dcm_01673]
Mapping of T_Data.ind
[SWS_Dcm_01674]
Multi client handling
[SWS_Dcm_01675]
Protocol resource availability
[SWS_Dcm_01676]
Decline a second request with NRC 0x21
[SWS_Dcm_01677]
Ignoring a second request
[SWS_Dcm_01678]
Mulitple requests on the same connection
[SWS_Dcm_01679]
Default S3 timeout value
[SWS_Dcm_01680]
Overwritten S3 timeout value
[SWS_Dcm_01681]
Support of subfunction transmitCertificate
[SWS_Dcm_01682]
Verify certificateEvaluationId
[SWS_Dcm_01683]
Certificate storage parsing and verification
[SWS_Dcm_01684]
Starting the secure coding sequence
[SWS_Dcm_01685]
Write Secure Coding DID for started secure coding sequence
[SWS_Dcm_01686]
Write Secure Coding DID without a started secure coding sequence
[SWS_Dcm_01687]
Write Secure Coding DID buffer overflow
[SWS_Dcm_01688]
Secure Coding validation trigger on inactive secure coding sequence
[SWS_Dcm_01689]
Secure Coding validation trigger without written data
[SWS_Dcm_01690]
Dcm internal processing of secure coding validation routine
[SWS_Dcm_01691]
Authentication of secure coding data
▽
791 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 792 -->

| Number              | Heading                                                                                         |
| ------------------- | ----------------------------------------------------------------------------------------------- |
| [SWS Dcm 01692] _ _ | Successful authenticated secure coding data                                                     |
| [SWS Dcm 01693] _ _ | Successfully completed secure coding procedure                                                  |
| [SWS Dcm 01694] _ _ | Failed secure coding write                                                                      |
| [SWS Dcm 01695] _ _ | Wrong signature for secure coding data                                                          |
| [SWS Dcm 01696] _ _ | Behavior on too long signature validation                                                       |
| [SWS Dcm 91075] _ _ | Definition of Port AuthenticationStateModeSwitchInterface {Connection} _ provided by module Dcm |

| Number              | Heading                                                |
| ------------------- | ------------------------------------------------------ |
| [SWS Dcm 00027] _ _ |                                                        |
| [SWS Dcm 00030] _ _ |                                                        |
| [SWS Dcm 00092] _ _ | Definition of API function Dcm CopyTxData _            |
| [SWS Dcm 00094] _ _ | Definition of callback function Dcm StartOfReception _ |
| [SWS Dcm 00143] _ _ |                                                        |
| [SWS Dcm 00293] _ _ |                                                        |
| [SWS Dcm 00295] _ _ |                                                        |
| [SWS Dcm 00333] _ _ | Definition of imported datatypes of module Dcm         |
| [SWS Dcm 00338] _ _ | Definition of API function Dcm GetSecurityLevel _      |
| [SWS Dcm 00339] _ _ | Definition of API function Dcm GetSesCtrlType _        |
| [SWS Dcm 00376] _ _ |                                                        |
| [SWS Dcm 00377] _ _ |                                                        |
| [SWS Dcm 00378] _ _ |                                                        |
| [SWS Dcm 00379] _ _ |                                                        |
| [SWS Dcm 00380] _ _ |                                                        |
| [SWS Dcm 00381] _ _ |                                                        |
| [SWS Dcm 00382] _ _ |                                                        |
| [SWS Dcm 00392] _ _ |                                                        |
| [SWS Dcm 00442] _ _ |                                                        |
| [SWS Dcm 00464] _ _ |                                                        |
| [SWS Dcm 00465] _ _ |                                                        |
| [SWS Dcm 00466] _ _ |                                                        |
| [SWS Dcm 00520] _ _ | Definition of API function Dcm ResetToDefaultSession _ |
| [SWS Dcm 00539] _ _ | Definition of configurable interface Dcm ReadMemory _  |
| [SWS Dcm 00540] _ _ | Definition of configurable interface Dcm WriteMemory _ |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_01692]
Successful authenticated secure coding data
[SWS_Dcm_01693]
Successfully completed secure coding procedure
[SWS_Dcm_01694]
Failed secure coding write
[SWS_Dcm_01695]
Wrong signature for secure coding data
[SWS_Dcm_01696]
Behavior on too long signature validation
[SWS_Dcm_91075]
Definition of Port AuthenticationStateModeSwitchInterface_{Connection}
provided by module Dcm
Table A.10: Added Specification Items in R23-11
A.3.2
Changed Specification Items in R23-11
Number
Heading
[SWS_Dcm_00027]
[SWS_Dcm_00030]
[SWS_Dcm_00092]
Definition of API function Dcm_CopyTxData
[SWS_Dcm_00094]
Definition of callback function Dcm_StartOfReception
[SWS_Dcm_00143]
[SWS_Dcm_00293]
[SWS_Dcm_00295]
[SWS_Dcm_00333]
Definition of imported datatypes of module Dcm
[SWS_Dcm_00338]
Definition of API function Dcm_GetSecurityLevel
[SWS_Dcm_00339]
Definition of API function Dcm_GetSesCtrlType
[SWS_Dcm_00376]
[SWS_Dcm_00377]
[SWS_Dcm_00378]
[SWS_Dcm_00379]
[SWS_Dcm_00380]
[SWS_Dcm_00381]
[SWS_Dcm_00382]
[SWS_Dcm_00392]
[SWS_Dcm_00442]
[SWS_Dcm_00464]
[SWS_Dcm_00465]
[SWS_Dcm_00466]
[SWS_Dcm_00520]
Definition of API function Dcm_ResetToDefaultSession
[SWS_Dcm_00539]
Definition of configurable interface Dcm_ReadMemory
[SWS_Dcm_00540]
Definition of configurable interface Dcm_WriteMemory
▽
792 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 793 -->

| Number              | Heading                                                                             |
| ------------------- | ----------------------------------------------------------------------------------- |
| [SWS Dcm 00543] _ _ | Definition of configurable interface Dcm SetProgConditions _                        |
| [SWS Dcm 00544] _ _ | Definition of configurable interface Dcm GetProgConditions _                        |
| [SWS Dcm 00556] _ _ | Definition of API function Dcm CopyRxData _                                         |
| [SWS Dcm 00574] _ _ |                                                                                     |
| [SWS Dcm 00579] _ _ |                                                                                     |
| [SWS Dcm 00614] _ _ | Definition of API function Dcm DemTriggerOnDTCStatus _                              |
| [SWS Dcm 00641] _ _ |                                                                                     |
| [SWS Dcm 00685] _ _ | Definition of ClientServerInterface SecurityAccess {SecurityLevel} _                |
| [SWS Dcm 00686] _ _ | Definition of ClientServerInterface DataServices {Data} _                           |
| [SWS Dcm 00687] _ _ | Definition of SenderReceiverInterface DataServices {Data} _                         |
| [SWS Dcm 00688] _ _ | Definition of ClientServerInterface InfotypeServices {VehInfoData} _                |
| [SWS Dcm 00690] _ _ | Definition of ClientServerInterface RoutineServices {RoutineName} _                 |
| [SWS Dcm 00691] _ _ | Definition of ClientServerInterface RequestControlServices {Tid} _                  |
| [SWS Dcm 00694] _ _ | Definition of ClientServerInterface ServiceRequestNotification                      |
| [SWS Dcm 00698] _ _ | Definition of ClientServerInterface DCMServices                                     |
| [SWS Dcm 00754] _ _ | Definition of configurable interface Dcm ProcessRequestDownload _                   |
| [SWS Dcm 00755] _ _ | Definition of configurable interface Dcm ProcessRequestTransferExit _               |
| [SWS Dcm 00756] _ _ | Definition of configurable interface Dcm ProcessRequestUpload _                     |
| [SWS Dcm 00763] _ _ | Definition of configurable interface <Module> <DiagnosticService> _                 |
| [SWS Dcm 00764] _ _ | Definition of configurable interface <Module> <DiagnosticService> <Sub _ _ Service> |
| [SWS Dcm 00769] _ _ | Definition of ClientServerInterface DataServices DIDRange {Range} _ _               |
| [SWS Dcm 00793] _ _ | Definition of configurable interface Xxx ReadData _                                 |
| [SWS Dcm 00794] _ _ | Definition of configurable interface Xxx WriteData _                                |
| [SWS Dcm 00796] _ _ | Definition of configurable interface Xxx ReadDataLength _                           |
| [SWS Dcm 00797] _ _ | Definition of configurable interface Xxx ConditionCheckRead _                       |
| [SWS Dcm 00798] _ _ | Definition of configurable interface Xxx GetScalingInformation _                    |
| [SWS Dcm 00802] _ _ | Definition of configurable interface Xxx ShortTermAdjustment _                      |
| [SWS Dcm 00803] _ _ | Definition of configurable interface Xxx IsDidAvailable _                           |
| [SWS Dcm 00804] _ _ | Definition of configurable interface Xxx ReadDidData _                              |
| [SWS Dcm 00805] _ _ | Definition of configurable interface Xxx WriteDidData _                             |
| [SWS Dcm 00950] _ _ | Definition of API function Dcm GetVin _                                             |
| [SWS Dcm 00976] _ _ | Definition of datatype Dcm StatusType _                                             |
| [SWS Dcm 00977] _ _ | Definition of ImplementationDataType Dcm SecLevelType _                             |
| [SWS Dcm 00978] _ _ | Definition of ImplementationDataType Dcm SesCtrlType _                              |
| [SWS Dcm 00979] _ _ | Definition of ImplementationDataType Dcm ProtocolType _                             |
| [SWS Dcm 00980] _ _ | Definition of ImplementationDataType Dcm NegativeResponseCodeType _                 |
| [SWS Dcm 00981] _ _ | Definition of datatype Dcm CommunicationModeType _                                  |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_00543]
Definition of configurable interface Dcm_SetProgConditions
[SWS_Dcm_00544]
Definition of configurable interface Dcm_GetProgConditions
[SWS_Dcm_00556]
Definition of API function Dcm_CopyRxData
[SWS_Dcm_00574]
[SWS_Dcm_00579]
[SWS_Dcm_00614]
Definition of API function Dcm_DemTriggerOnDTCStatus
[SWS_Dcm_00641]
[SWS_Dcm_00685]
Definition of ClientServerInterface SecurityAccess_{SecurityLevel}
[SWS_Dcm_00686]
Definition of ClientServerInterface DataServices_{Data}
[SWS_Dcm_00687]
Definition of SenderReceiverInterface DataServices_{Data}
[SWS_Dcm_00688]
Definition of ClientServerInterface InfotypeServices_{VehInfoData}
[SWS_Dcm_00690]
Definition of ClientServerInterface RoutineServices_{RoutineName}
[SWS_Dcm_00691]
Definition of ClientServerInterface RequestControlServices_{Tid}
[SWS_Dcm_00694]
Definition of ClientServerInterface ServiceRequestNotification
[SWS_Dcm_00698]
Definition of ClientServerInterface DCMServices
[SWS_Dcm_00754]
Definition of configurable interface Dcm_ProcessRequestDownload
[SWS_Dcm_00755]
Definition of configurable interface Dcm_ProcessRequestTransferExit
[SWS_Dcm_00756]
Definition of configurable interface Dcm_ProcessRequestUpload
[SWS_Dcm_00763]
Definition of configurable interface <Module>_<DiagnosticService>
[SWS_Dcm_00764]
Definition of configurable interface <Module>_<DiagnosticService>_<Sub
Service>
[SWS_Dcm_00769]
Definition of ClientServerInterface DataServices_DIDRange_{Range}
[SWS_Dcm_00793]
Definition of configurable interface Xxx_ReadData
[SWS_Dcm_00794]
Definition of configurable interface Xxx_WriteData
[SWS_Dcm_00796]
Definition of configurable interface Xxx_ReadDataLength
[SWS_Dcm_00797]
Definition of configurable interface Xxx_ConditionCheckRead
[SWS_Dcm_00798]
Definition of configurable interface Xxx_GetScalingInformation
[SWS_Dcm_00802]
Definition of configurable interface Xxx_ShortTermAdjustment
[SWS_Dcm_00803]
Definition of configurable interface Xxx_IsDidAvailable
[SWS_Dcm_00804]
Definition of configurable interface Xxx_ReadDidData
[SWS_Dcm_00805]
Definition of configurable interface Xxx_WriteDidData
[SWS_Dcm_00950]
Definition of API function Dcm_GetVin
[SWS_Dcm_00976]
Definition of datatype Dcm_StatusType
[SWS_Dcm_00977]
Definition of ImplementationDataType Dcm_SecLevelType
[SWS_Dcm_00978]
Definition of ImplementationDataType Dcm_SesCtrlType
[SWS_Dcm_00979]
Definition of ImplementationDataType Dcm_ProtocolType
[SWS_Dcm_00980]
Definition of ImplementationDataType Dcm_NegativeResponseCodeType
[SWS_Dcm_00981]
Definition of datatype Dcm_CommunicationModeType
▽
793 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 794 -->

| Number              | Heading                                                                                            |
| ------------------- | -------------------------------------------------------------------------------------------------- |
| [SWS Dcm 00982] _ _ | Definition of datatype Dcm ConfigType _                                                            |
| [SWS Dcm 00983] _ _ | Definition of ImplementationDataType Dcm ConfirmationStatusType _                                  |
| [SWS Dcm 00984] _ _ | Definition of ImplementationDataType Dcm OpStatusType _                                            |
| [SWS Dcm 00985] _ _ | Definition of datatype Dcm ReturnReadMemoryType _                                                  |
| [SWS Dcm 00986] _ _ | Definition of datatype Dcm ReturnWriteMemoryType _                                                 |
| [SWS Dcm 00987] _ _ | Definition of datatype Dcm EcuStartModeType _                                                      |
| [SWS Dcm 00988] _ _ | Definition of datatype Dcm ProgConditionsType _                                                    |
| [SWS Dcm 00989] _ _ | Definition of datatype Dcm MsgItemType _                                                           |
| [SWS Dcm 00990] _ _ | Definition of datatype Dcm MsgType _                                                               |
| [SWS Dcm 00991] _ _ | Definition of datatype Dcm MsgLenType _                                                            |
| [SWS Dcm 00993] _ _ | Definition of datatype Dcm IdContextType _                                                         |
| [SWS Dcm 00994] _ _ | Definition of datatype Dcm MsgContextType _                                                        |
| [SWS Dcm 01012] _ _ | Definition of ImplementationDataType Dcm RangeArray {Range}Type _ _                                |
| [SWS Dcm 01013] _ _ | Definition of ImplementationDataType Dcm InfoTypeServicesArray {VehInfo _ _ Data}Type              |
| [SWS Dcm 01014] _ _ | Definition of ImplementationDataType Dcm RequestControlServicesIn _ Array {Tid}Type _              |
| [SWS Dcm 01015] _ _ | Definition of ImplementationDataType Dcm RequestControlServicesOut _ Array {Tid}Type _             |
| [SWS Dcm 01017] _ _ | Definition of ImplementationDataType Dcm ScalingInfoArray {Data}Type _ _                           |
| [SWS Dcm 01018] _ _ | Definition of ImplementationDataType Dcm RequestData _ Out {Routine} {Signal}PrimitivType _ _      |
| [SWS Dcm 01019] _ _ | Definition of ImplementationDataType Dcm RequestFlexibleOutArray _ Data {Routine} {Signal}Type _ _ |
| [SWS Dcm 01020] _ _ | Definition of ImplementationDataType Dcm StartData _ In {Routine} {Signal}PrimitivType _ _         |
| [SWS Dcm 01021] _ _ | Definition of ImplementationDataType Dcm StartData _ Out {Routine} {Signal}PrimitivType _ _        |
| [SWS Dcm 01022] _ _ | Definition of ImplementationDataType Dcm StartFlexibleInArray _ Data {Routine} {Signal}Type _ _    |
| [SWS Dcm 01023] _ _ | Definition of ImplementationDataType Dcm StartFlexibleOutArray _ Data {Routine} {Signal}Type _ _   |
| [SWS Dcm 01024] _ _ | Definition of ImplementationDataType Dcm StopData _ In {Routine} {Signal}PrimitivType _ _          |
| [SWS Dcm 01025] _ _ | Definition of ImplementationDataType Dcm StopData _ Out {Routine} {Signal}PrimitivType _ _         |
| [SWS Dcm 01026] _ _ | Definition of ImplementationDataType Dcm StopFlexibleInArray _ Data {Routine} {Signal}Type _ _     |
| [SWS Dcm 01027] _ _ | Definition of ImplementationDataType Dcm StopFlexibleOutArray _ Data {Routine} {Signal}Type _ _    |
| [SWS Dcm 01028] _ _ | Definition of ImplementationDataType Dcm KeyArray {SecurityLevel}Type _ _                          |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_00982]
Definition of datatype Dcm_ConfigType
[SWS_Dcm_00983]
Definition of ImplementationDataType Dcm_ConfirmationStatusType
[SWS_Dcm_00984]
Definition of ImplementationDataType Dcm_OpStatusType
[SWS_Dcm_00985]
Definition of datatype Dcm_ReturnReadMemoryType
[SWS_Dcm_00986]
Definition of datatype Dcm_ReturnWriteMemoryType
[SWS_Dcm_00987]
Definition of datatype Dcm_EcuStartModeType
[SWS_Dcm_00988]
Definition of datatype Dcm_ProgConditionsType
[SWS_Dcm_00989]
Definition of datatype Dcm_MsgItemType
[SWS_Dcm_00990]
Definition of datatype Dcm_MsgType
[SWS_Dcm_00991]
Definition of datatype Dcm_MsgLenType
[SWS_Dcm_00993]
Definition of datatype Dcm_IdContextType
[SWS_Dcm_00994]
Definition of datatype Dcm_MsgContextType
[SWS_Dcm_01012]
Definition of ImplementationDataType Dcm_RangeArray_{Range}Type
[SWS_Dcm_01013]
Definition of ImplementationDataType Dcm_InfoTypeServicesArray_{VehInfo
Data}Type
[SWS_Dcm_01014]
Definition of ImplementationDataType Dcm_RequestControlServicesIn
Array_{Tid}Type
[SWS_Dcm_01015]
Definition of ImplementationDataType Dcm_RequestControlServicesOut
Array_{Tid}Type
[SWS_Dcm_01017]
Definition of ImplementationDataType Dcm_ScalingInfoArray_{Data}Type
[SWS_Dcm_01018]
Definition of ImplementationDataType Dcm_RequestData
Out_{Routine}_{Signal}PrimitivType
[SWS_Dcm_01019]
Definition of ImplementationDataType Dcm_RequestFlexibleOutArray
Data_{Routine}_{Signal}Type
[SWS_Dcm_01020]
Definition of ImplementationDataType Dcm_StartData
In_{Routine}_{Signal}PrimitivType
[SWS_Dcm_01021]
Definition of ImplementationDataType Dcm_StartData
Out_{Routine}_{Signal}PrimitivType
[SWS_Dcm_01022]
Definition of ImplementationDataType Dcm_StartFlexibleInArray
Data_{Routine}_{Signal}Type
[SWS_Dcm_01023]
Definition of ImplementationDataType Dcm_StartFlexibleOutArray
Data_{Routine}_{Signal}Type
[SWS_Dcm_01024]
Definition of ImplementationDataType Dcm_StopData
In_{Routine}_{Signal}PrimitivType
[SWS_Dcm_01025]
Definition of ImplementationDataType Dcm_StopData
Out_{Routine}_{Signal}PrimitivType
[SWS_Dcm_01026]
Definition of ImplementationDataType Dcm_StopFlexibleInArray
Data_{Routine}_{Signal}Type
[SWS_Dcm_01027]
Definition of ImplementationDataType Dcm_StopFlexibleOutArray
Data_{Routine}_{Signal}Type
[SWS_Dcm_01028]
Definition of ImplementationDataType Dcm_KeyArray_{SecurityLevel}Type
▽
794 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 795 -->

| Number              | Heading                                                                                         |
| ------------------- | ----------------------------------------------------------------------------------------------- |
| [SWS Dcm 01029] _ _ | Definition of ImplementationDataType Dcm SeedArray {SecurityLevel}Type _ _                      |
| [SWS Dcm 01030] _ _ | Definition of Port DCMServices provided by module Dcm                                           |
| [SWS Dcm 01031] _ _ | Definition of Port DataServices {Data} provided by module Dcm _                                 |
| [SWS Dcm 01034] _ _ | Definition of Port DataServices DIDRange {Range} required by module _ _ Dcm                     |
| [SWS Dcm 01035] _ _ | Definition of Port DataServices {Data} required by module Dcm _                                 |
| [SWS Dcm 01037] _ _ | Definition of Port InfotypeServices {VehInfoData} required by module Dcm _                      |
| [SWS Dcm 01038] _ _ | Definition of Port RequestControlServices {Tid} required by module Dcm _                        |
| [SWS Dcm 01039] _ _ | Definition of Port ServiceRequestManufacturerNotification {Name} required _ by module Dcm       |
| [SWS Dcm 01040] _ _ | Definition of Port RoutineServices {RoutineName} required by module Dcm _                       |
| [SWS Dcm 01041] _ _ | Definition of Port SecurityAccess {SecurityLevel} required by module Dcm _                      |
| [SWS Dcm 01042] _ _ | Definition of Port ServiceRequestSupplierNotification {Name} required by _ module Dcm           |
| [SWS Dcm 01068] _ _ | Definition of API function Dcm SetActiveDiagnostic _                                            |
| [SWS Dcm 01121] _ _ | Definition of ImplementationDataType Dcm DataArrayTypeUint8 {Data}Type _ _                      |
| [SWS Dcm 01129] _ _ |                                                                                                 |
| [SWS Dcm 01130] _ _ |                                                                                                 |
| [SWS Dcm 01131] _ _ |                                                                                                 |
| [SWS Dcm 01132] _ _ |                                                                                                 |
| [SWS Dcm 01133] _ _ |                                                                                                 |
| [SWS Dcm 01134] _ _ |                                                                                                 |
| [SWS Dcm 01138] _ _ | Definition of ImplementationDataType Dcm DidSupportedType _                                     |
| [SWS Dcm 01151] _ _ | Definition of configurable interface Xxx GetSeed _                                              |
| [SWS Dcm 01152] _ _ | Definition of configurable interface Xxx GetSecurityAttemptCounter _                            |
| [SWS Dcm 01153] _ _ | Definition of configurable interface Xxx SetSecurityAttemptCounter _                            |
| [SWS Dcm 01159] _ _ | Definition of ImplementationDataType Dcm SecurityAccessDataRecord _ Array {SecurityLevel}Type _ |
| [SWS Dcm 01165] _ _ | Definition of ImplementationDataType Dcm RequestDataArrayType _                                 |
| [SWS Dcm 01173] _ _ |                                                                                                 |
| [SWS Dcm 01203] _ _ | Definition of configurable interface Xxx Start _                                                |
| [SWS Dcm 01204] _ _ | Definition of configurable interface Xxx Stop _                                                 |
| [SWS Dcm 01270] _ _ | Definition of configurable interface Xxx ClearDTCCheckFnc _                                     |
| [SWS Dcm 01271] _ _ | Definition of configurable interface Xxx ReadDidRangeDataLength _                               |
| [SWS Dcm 01273] _ _ |                                                                                                 |
| [SWS Dcm 01285] _ _ | Definition of configurable interface Xxx ReturnControlToECU _                                   |
| [SWS Dcm 01286] _ _ | Definition of configurable interface Xxx ResetToDefault _                                       |
| [SWS Dcm 01290] _ _ | Definition of configurable interface Xxx FreezeCurrentState _                                   |
| [SWS Dcm 01305] _ _ | Definition of ImplementationDataType Dcm InputOutputControlParameter _ Type                     |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_01029]
Definition of ImplementationDataType Dcm_SeedArray_{SecurityLevel}Type
[SWS_Dcm_01030]
Definition of Port DCMServices provided by module Dcm
[SWS_Dcm_01031]
Definition of Port DataServices_{Data} provided by module Dcm
[SWS_Dcm_01034]
Definition of Port DataServices_DIDRange_{Range} required by module
Dcm
[SWS_Dcm_01035]
Definition of Port DataServices_{Data} required by module Dcm
[SWS_Dcm_01037]
Definition of Port InfotypeServices_{VehInfoData} required by module Dcm
[SWS_Dcm_01038]
Definition of Port RequestControlServices_{Tid} required by module Dcm
[SWS_Dcm_01039]
Definition of Port ServiceRequestManufacturerNotification_{Name} required
by module Dcm
[SWS_Dcm_01040]
Definition of Port RoutineServices_{RoutineName} required by module Dcm
[SWS_Dcm_01041]
Definition of Port SecurityAccess_{SecurityLevel} required by module Dcm
[SWS_Dcm_01042]
Definition of Port ServiceRequestSupplierNotification_{Name} required by
module Dcm
[SWS_Dcm_01068]
Definition of API function Dcm_SetActiveDiagnostic
[SWS_Dcm_01121]
Definition of ImplementationDataType Dcm_DataArrayTypeUint8_{Data}Type
[SWS_Dcm_01129]
[SWS_Dcm_01130]
[SWS_Dcm_01131]
[SWS_Dcm_01132]
[SWS_Dcm_01133]
[SWS_Dcm_01134]
[SWS_Dcm_01138]
Definition of ImplementationDataType Dcm_DidSupportedType
[SWS_Dcm_01151]
Definition of configurable interface Xxx_GetSeed
[SWS_Dcm_01152]
Definition of configurable interface Xxx_GetSecurityAttemptCounter
[SWS_Dcm_01153]
Definition of configurable interface Xxx_SetSecurityAttemptCounter
[SWS_Dcm_01159]
Definition of ImplementationDataType Dcm_SecurityAccessDataRecord
Array_{SecurityLevel}Type
[SWS_Dcm_01165]
Definition of ImplementationDataType Dcm_RequestDataArrayType
[SWS_Dcm_01173]
[SWS_Dcm_01203]
Definition of configurable interface Xxx_Start
[SWS_Dcm_01204]
Definition of configurable interface Xxx_Stop
[SWS_Dcm_01270]
Definition of configurable interface Xxx_ClearDTCCheckFnc
[SWS_Dcm_01271]
Definition of configurable interface Xxx_ReadDidRangeDataLength
[SWS_Dcm_01273]
[SWS_Dcm_01285]
Definition of configurable interface Xxx_ReturnControlToECU
[SWS_Dcm_01286]
Definition of configurable interface Xxx_ResetToDefault
[SWS_Dcm_01290]
Definition of configurable interface Xxx_FreezeCurrentState
[SWS_Dcm_01305]
Definition of ImplementationDataType Dcm_InputOutputControlParameter
Type
▽
795 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 796 -->

| Number              | Heading                                                                     |
| ------------------- | --------------------------------------------------------------------------- |
| [SWS Dcm 01306] _ _ | Definition of ImplementationDataType Dcm IOOperationRequest {DID}Type _ _   |
| [SWS Dcm 01307] _ _ | Definition of ImplementationDataType Dcm IOOperationResponseType _          |
| [SWS Dcm 01308] _ _ | Definition of SenderReceiverInterface IOControlRequest {DID} _              |
| [SWS Dcm 01309] _ _ | Definition of SenderReceiverInterface IOControlResponse {DID} _             |
| [SWS Dcm 01310] _ _ | Definition of Port DataServices {Data} required by module Dcm _             |
| [SWS Dcm 01311] _ _ | Definition of Port DataServices {Data} provided/required by module Dcm _    |
| [SWS Dcm 01312] _ _ | Definition of Port IOControlRequest {DID} provided/required by module Dcm _ |
| [SWS Dcm 01313] _ _ | Definition of Port IOControlResponse {DID} required by module Dcm _         |
| [SWS Dcm 01314] _ _ | Definition of configurable interface Xxx ResetToDefault _                   |
| [SWS Dcm 01315] _ _ | Definition of configurable interface Xxx FreezeCurrentState _               |
| [SWS Dcm 01316] _ _ | Definition of configurable interface Xxx ShortTermAdjustment _              |
| [SWS Dcm 01320] _ _ | Definition of ImplementationDataType Dcm ControlMask {DID}Type _ _          |
| [SWS Dcm 01338] _ _ | Definition of configurable interface Xxx RequestControl _                   |
| [SWS Dcm 01341] _ _ | Definition of configurable interface Xxx Indication _                       |
| [SWS Dcm 01342] _ _ | Definition of configurable interface Xxx Confirmation _                     |
| [SWS Dcm 01345] _ _ |                                                                             |
| [SWS Dcm 01415] _ _ | Behavior on application returning unexpected return code                    |
| [SWS Dcm 01590] _ _ | Security events for Dcm                                                     |
| [SWS Dcm 91001] _ _ | Definition of mandatory interfaces in module Dcm                            |
| [SWS Dcm 91002] _ _ | Definition of optional interfaces in module Dcm                             |
| [SWS Dcm 91003] _ _ | Definition of configurable interface Xxx GetSeed _                          |
| [SWS Dcm 91004] _ _ | Definition of configurable interface Xxx CompareKey _                       |
| [SWS Dcm 91005] _ _ | Definition of configurable interface Xxx ReadData _                         |
| [SWS Dcm 91006] _ _ | Definition of configurable interface Xxx ReadData _                         |
| [SWS Dcm 91007] _ _ | Definition of configurable interface Xxx WriteData _                        |
| [SWS Dcm 91008] _ _ | Definition of configurable interface Xxx WriteData _                        |
| [SWS Dcm 91009] _ _ | Definition of configurable interface Xxx WriteData _                        |
| [SWS Dcm 91010] _ _ | Definition of configurable interface Xxx ReadDataLength _                   |
| [SWS Dcm 91011] _ _ | Definition of configurable interface Xxx ConditionCheckRead _               |
| [SWS Dcm 91012] _ _ | Definition of configurable interface Xxx GetScalingInformation _            |
| [SWS Dcm 91013] _ _ | Definition of configurable interface Xxx RequestResults _                   |
| [SWS Dcm 91014] _ _ | Definition of configurable interface Xxx GetInfotypeValueData _             |
| [SWS Dcm 91015] _ _ | Definition of datatype Dcm ExtendedOpStatusType _                           |
| [SWS Dcm 91016] _ _ | Definition of configurable interface Xxx StartConfirmation _                |
| [SWS Dcm 91017] _ _ | Definition of configurable interface Xxx StopConfirmation _                 |
| [SWS Dcm 91018] _ _ | Definition of configurable interface Xxx RequestResultsConfirmation _       |
| [SWS Dcm 91019] _ _ | Definition of ModeDeclarationGroup DcmDiagnosticSessionControl              |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_01306]
Definition of ImplementationDataType Dcm_IOOperationRequest_{DID}Type
[SWS_Dcm_01307]
Definition of ImplementationDataType Dcm_IOOperationResponseType
[SWS_Dcm_01308]
Definition of SenderReceiverInterface IOControlRequest_{DID}
[SWS_Dcm_01309]
Definition of SenderReceiverInterface IOControlResponse_{DID}
[SWS_Dcm_01310]
Definition of Port DataServices_{Data} required by module Dcm
[SWS_Dcm_01311]
Definition of Port DataServices_{Data} provided/required by module Dcm
[SWS_Dcm_01312]
Definition of Port IOControlRequest_{DID} provided/required by module Dcm
[SWS_Dcm_01313]
Definition of Port IOControlResponse_{DID} required by module Dcm
[SWS_Dcm_01314]
Definition of configurable interface Xxx_ResetToDefault
[SWS_Dcm_01315]
Definition of configurable interface Xxx_FreezeCurrentState
[SWS_Dcm_01316]
Definition of configurable interface Xxx_ShortTermAdjustment
[SWS_Dcm_01320]
Definition of ImplementationDataType Dcm_ControlMask_{DID}Type
[SWS_Dcm_01338]
Definition of configurable interface Xxx_RequestControl
[SWS_Dcm_01341]
Definition of configurable interface Xxx_Indication
[SWS_Dcm_01342]
Definition of configurable interface Xxx_Confirmation
[SWS_Dcm_01345]
[SWS_Dcm_01415]
Behavior on application returning unexpected return code
[SWS_Dcm_01590]
Security events for Dcm
[SWS_Dcm_91001]
Definition of mandatory interfaces in module Dcm
[SWS_Dcm_91002]
Definition of optional interfaces in module Dcm
[SWS_Dcm_91003]
Definition of configurable interface Xxx_GetSeed
[SWS_Dcm_91004]
Definition of configurable interface Xxx_CompareKey
[SWS_Dcm_91005]
Definition of configurable interface Xxx_ReadData
[SWS_Dcm_91006]
Definition of configurable interface Xxx_ReadData
[SWS_Dcm_91007]
Definition of configurable interface Xxx_WriteData
[SWS_Dcm_91008]
Definition of configurable interface Xxx_WriteData
[SWS_Dcm_91009]
Definition of configurable interface Xxx_WriteData
[SWS_Dcm_91010]
Definition of configurable interface Xxx_ReadDataLength
[SWS_Dcm_91011]
Definition of configurable interface Xxx_ConditionCheckRead
[SWS_Dcm_91012]
Definition of configurable interface Xxx_GetScalingInformation
[SWS_Dcm_91013]
Definition of configurable interface Xxx_RequestResults
[SWS_Dcm_91014]
Definition of configurable interface Xxx_GetInfotypeValueData
[SWS_Dcm_91015]
Definition of datatype Dcm_ExtendedOpStatusType
[SWS_Dcm_91016]
Definition of configurable interface Xxx_StartConfirmation
[SWS_Dcm_91017]
Definition of configurable interface Xxx_StopConfirmation
[SWS_Dcm_91018]
Definition of configurable interface Xxx_RequestResultsConfirmation
[SWS_Dcm_91019]
Definition of ModeDeclarationGroup DcmDiagnosticSessionControl
▽
796 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 797 -->

| Number              | Heading                                                                                                |
| ------------------- | ------------------------------------------------------------------------------------------------------ |
| [SWS Dcm 91020] _ _ | Definition of ModeSwitchInterface Dcm DiagnosticSessionControlMode _ SwitchInterface                   |
| [SWS Dcm 91021] _ _ | Definition of ModeDeclarationGroup DcmEcuReset                                                         |
| [SWS Dcm 91022] _ _ | Definition of ModeSwitchInterface Dcm EcuResetModeSwitchInterface _                                    |
| [SWS Dcm 91023] _ _ | Definition of ModeDeclarationGroup DcmModeRapidPowerShutDown                                           |
| [SWS Dcm 91024] _ _ | Definition of ModeSwitchInterface Dcm ModeRapidPowerShutDownMode _ SwitchInterface                     |
| [SWS Dcm 91025] _ _ | Definition of ModeDeclarationGroup DcmCommunicationControl                                             |
| [SWS Dcm 91026] _ _ | Definition of ModeSwitchInterface CommunicationControlModeSwitch Interface {ComMChannelName} _         |
| [SWS Dcm 91027] _ _ | Definition of ModeDeclarationGroup DcmControlDTCSetting                                                |
| [SWS Dcm 91028] _ _ | Definition of ModeSwitchInterface Dcm ControlDTCSettingModeSwitch _ Interface                          |
| [SWS Dcm 91031] _ _ | Definition of ModeDeclarationGroup DcmSecurityAccess                                                   |
| [SWS Dcm 91032] _ _ | Definition of ModeSwitchInterface Dcm SecurityAccessModeSwitch _ Interface                             |
| [SWS Dcm 91033] _ _ | Definition of Port DiagnosticSessionControlModeSwitchInterface provided by module Dcm                  |
| [SWS Dcm 91034] _ _ | Definition of Port EcuResetModeSwitchInterface provided by module Dcm                                  |
| [SWS Dcm 91035] _ _ | Definition of Port ModeRapidPowerShutDownModeSwitchInterface provided by module Dcm                    |
| [SWS Dcm 91036] _ _ | Definition of Port CommunicationControlModeSwitchInterface {Com _ MChannelName} provided by module Dcm |
| [SWS Dcm 91037] _ _ | Definition of Port ControlDTCSettingModeSwitchInterface provided by module Dcm                         |
| [SWS Dcm 91039] _ _ | Definition of Port SecurityAccessModeSwitchInterface provided by module Dcm                            |
| [SWS Dcm 91040] _ _ | Definition of ImplementationDataType Dcm RequestData _ Out {Routine} {Signal}Type _ _                  |
| [SWS Dcm 91041] _ _ | Definition of ImplementationDataType Dcm RequestData _ Out {Routine} {Signal}ArrayType _ _             |
| [SWS Dcm 91042] _ _ | Definition of ImplementationDataType Dcm StartData _ In {Routine} {Signal}Type _ _                     |
| [SWS Dcm 91043] _ _ | Definition of ImplementationDataType Dcm StartData _ In {Routine} {Signal}ArrayType _ _                |
| [SWS Dcm 91044] _ _ | Definition of ImplementationDataType Dcm StartData _ Out {Routine} {Signal}Type _ _                    |
| [SWS Dcm 91045] _ _ | Definition of ImplementationDataType Dcm StartData _ Out {Routine} {Signal}ArrayType _ _               |
| [SWS Dcm 91046] _ _ | Definition of ImplementationDataType Dcm StopData _ In {Routine} {Signal}Type _ _                      |
| [SWS Dcm 91047] _ _ | Definition of ImplementationDataType Dcm StopData _ In {Routine} {Signal}ArrayType _ _                 |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_91020]
Definition of ModeSwitchInterface Dcm_DiagnosticSessionControlMode
SwitchInterface
[SWS_Dcm_91021]
Definition of ModeDeclarationGroup DcmEcuReset
[SWS_Dcm_91022]
Definition of ModeSwitchInterface Dcm_EcuResetModeSwitchInterface
[SWS_Dcm_91023]
Definition of ModeDeclarationGroup DcmModeRapidPowerShutDown
[SWS_Dcm_91024]
Definition of ModeSwitchInterface Dcm_ModeRapidPowerShutDownMode
SwitchInterface
[SWS_Dcm_91025]
Definition of ModeDeclarationGroup DcmCommunicationControl
[SWS_Dcm_91026]
Definition of ModeSwitchInterface CommunicationControlModeSwitch
Interface_{ComMChannelName}
[SWS_Dcm_91027]
Definition of ModeDeclarationGroup DcmControlDTCSetting
[SWS_Dcm_91028]
Definition of ModeSwitchInterface Dcm_ControlDTCSettingModeSwitch
Interface
[SWS_Dcm_91031]
Definition of ModeDeclarationGroup DcmSecurityAccess
[SWS_Dcm_91032]
Definition of ModeSwitchInterface Dcm_SecurityAccessModeSwitch
Interface
[SWS_Dcm_91033]
Definition of Port DiagnosticSessionControlModeSwitchInterface provided by
module Dcm
[SWS_Dcm_91034]
Definition of Port EcuResetModeSwitchInterface provided by module Dcm
[SWS_Dcm_91035]
Definition of Port ModeRapidPowerShutDownModeSwitchInterface provided
by module Dcm
[SWS_Dcm_91036]
Definition of Port CommunicationControlModeSwitchInterface_{Com
MChannelName} provided by module Dcm
[SWS_Dcm_91037]
Definition of Port ControlDTCSettingModeSwitchInterface provided by
module Dcm
[SWS_Dcm_91039]
Definition of Port SecurityAccessModeSwitchInterface provided by module
Dcm
[SWS_Dcm_91040]
Definition of ImplementationDataType Dcm_RequestData
Out_{Routine}_{Signal}Type
[SWS_Dcm_91041]
Definition of ImplementationDataType Dcm_RequestData
Out_{Routine}_{Signal}ArrayType
[SWS_Dcm_91042]
Definition of ImplementationDataType Dcm_StartData
In_{Routine}_{Signal}Type
[SWS_Dcm_91043]
Definition of ImplementationDataType Dcm_StartData
In_{Routine}_{Signal}ArrayType
[SWS_Dcm_91044]
Definition of ImplementationDataType Dcm_StartData
Out_{Routine}_{Signal}Type
[SWS_Dcm_91045]
Definition of ImplementationDataType Dcm_StartData
Out_{Routine}_{Signal}ArrayType
[SWS_Dcm_91046]
Definition of ImplementationDataType Dcm_StopData
In_{Routine}_{Signal}Type
[SWS_Dcm_91047]
Definition of ImplementationDataType Dcm_StopData
In_{Routine}_{Signal}ArrayType
▽
797 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 798 -->

| Number              | Heading                                                                                           |
| ------------------- | ------------------------------------------------------------------------------------------------- |
| [SWS Dcm 91048] _ _ | Definition of ImplementationDataType Dcm StopData _ Out {Routine} {Signal}Type _ _                |
| [SWS Dcm 91049] _ _ | Definition of ImplementationDataType Dcm StopData _ Out {Routine} {Signal}ArrayType _ _           |
| [SWS Dcm 91050] _ _ | Definition of ImplementationDataType Dcm ControlMask {Data}ArrayType _ _                          |
| [SWS Dcm 91051] _ _ | Definition of ImplementationDataType Dcm DataElement {Data}Type _ _                               |
| [SWS Dcm 91052] _ _ | Definition of ImplementationDataType Dcm RequestData _ In {Routine} {Signal}Type _ _              |
| [SWS Dcm 91053] _ _ | Definition of ImplementationDataType Dcm RequestFlexibleInArray _ Data {Routine} {Signal}Type _ _ |
| [SWS Dcm 91054] _ _ | Definition of ImplementationDataType Dcm RequestData _ In {Routine} {Signal}PrimitiveType _ _     |
| [SWS Dcm 91055] _ _ | Definition of ImplementationDataType Dcm RequestData _ In {Routine} {Signal}ArrayType _ _         |
| [SWS Dcm 91057] _ _ | Definition of SenderReceiverInterface DataServices {DID} _                                        |
| [SWS Dcm 91058] _ _ | Definition of Port DataServices {DID} provided by module Dcm _                                    |
| [SWS Dcm 91059] _ _ | Definition of Port DataServices {DID} required by module Dcm _                                    |
| [SWS Dcm 91060] _ _ | Definition of Port DataServices {DID} provided/required by module Dcm _                           |
| [SWS Dcm 91061] _ _ | Definition of SenderReceiverInterface DataServices {DID} _                                        |
| [SWS Dcm 91062] _ _ | Definition of ImplementationDataType Dcm DataElement {Data} Primitive _ _ _ Type                  |
| [SWS Dcm 91063] _ _ | Definition of ImplementationDataType Dcm DataElement {Data} ArrayType _ _ _                       |
| [SWS Dcm 91064] _ _ | Definition of ImplementationDataType Dcm ResponseDataArrayType _                                  |
| [SWS Dcm 91065] _ _ | Definition of ClientServerInterface UploadDownloadServices                                        |
| [SWS Dcm 91066] _ _ | Definition of ImplementationDataType Dcm FileAndDirNameType _                                     |
| [SWS Dcm 91067] _ _ | Definition of ModeDeclarationGroup DcmAuthenticationState {Connection} _                          |
| [SWS Dcm 91068] _ _ | Definition of ImplementationDataType Dcm AuthenticationRoleType _                                 |
| [SWS Dcm 91069] _ _ | Definition of API function Dcm SetDeauthenticatedRole _                                           |
| [SWS Dcm 91070] _ _ | Definition of configurable interface Dcm ProcessTransferDataRead _                                |
| [SWS Dcm 91071] _ _ | Definition of configurable interface Dcm ProcessTransferDataWrite _                               |
| [SWS Dcm 91072] _ _ | Definition of ClientServerInterface Authentication                                                |
| [SWS Dcm 91073] _ _ | Definition of Port Authentication {Connection} required by module Dcm _                           |
| [SWS Dcm 91074] _ _ | Definition of ModeSwitchInterface Dcm AuthenticationStateModeSwitch _ Interface {Connection} _    |
| [SWS Dcm 91076] _ _ | Definition of configurable interface Dcm CsmAsyncJobFinished _                                    |
| [SWS Dcm 91077] _ _ | Definition of configurable interface Dcm KeyMAsyncCertificateVerify _ Finished                    |
| [SWS Dcm 91078] _ _ | Definition of configurable interface Dcm ProcessRequestAddFile _                                  |
| [SWS Dcm 91079] _ _ | Definition of configurable interface Dcm ProcessRequestDeleteFile _                               |
| [SWS Dcm 91080] _ _ | Definition of configurable interface Dcm ProcessRequestReplaceFile _                              |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_91048]
Definition of ImplementationDataType Dcm_StopData
Out_{Routine}_{Signal}Type
[SWS_Dcm_91049]
Definition of ImplementationDataType Dcm_StopData
Out_{Routine}_{Signal}ArrayType
[SWS_Dcm_91050]
Definition of ImplementationDataType Dcm_ControlMask_{Data}ArrayType
[SWS_Dcm_91051]
Definition of ImplementationDataType Dcm_DataElement_{Data}Type
[SWS_Dcm_91052]
Definition of ImplementationDataType Dcm_RequestData
In_{Routine}_{Signal}Type
[SWS_Dcm_91053]
Definition of ImplementationDataType Dcm_RequestFlexibleInArray
Data_{Routine}_{Signal}Type
[SWS_Dcm_91054]
Definition of ImplementationDataType Dcm_RequestData
In_{Routine}_{Signal}PrimitiveType
[SWS_Dcm_91055]
Definition of ImplementationDataType Dcm_RequestData
In_{Routine}_{Signal}ArrayType
[SWS_Dcm_91057]
Definition of SenderReceiverInterface DataServices_{DID}
[SWS_Dcm_91058]
Definition of Port DataServices_{DID} provided by module Dcm
[SWS_Dcm_91059]
Definition of Port DataServices_{DID} required by module Dcm
[SWS_Dcm_91060]
Definition of Port DataServices_{DID} provided/required by module Dcm
[SWS_Dcm_91061]
Definition of SenderReceiverInterface DataServices_{DID}
[SWS_Dcm_91062]
Definition of ImplementationDataType Dcm_DataElement_{Data}_Primitive
Type
[SWS_Dcm_91063]
Definition of ImplementationDataType Dcm_DataElement_{Data}_ArrayType
[SWS_Dcm_91064]
Definition of ImplementationDataType Dcm_ResponseDataArrayType
[SWS_Dcm_91065]
Definition of ClientServerInterface UploadDownloadServices
[SWS_Dcm_91066]
Definition of ImplementationDataType Dcm_FileAndDirNameType
[SWS_Dcm_91067]
Definition of ModeDeclarationGroup DcmAuthenticationState_{Connection}
[SWS_Dcm_91068]
Definition of ImplementationDataType Dcm_AuthenticationRoleType
[SWS_Dcm_91069]
Definition of API function Dcm_SetDeauthenticatedRole
[SWS_Dcm_91070]
Definition of configurable interface Dcm_ProcessTransferDataRead
[SWS_Dcm_91071]
Definition of configurable interface Dcm_ProcessTransferDataWrite
[SWS_Dcm_91072]
Definition of ClientServerInterface Authentication
[SWS_Dcm_91073]
Definition of Port Authentication_{Connection} required by module Dcm
[SWS_Dcm_91074]
Definition of ModeSwitchInterface Dcm_AuthenticationStateModeSwitch
Interface_{Connection}
[SWS_Dcm_91076]
Definition of configurable interface Dcm_CsmAsyncJobFinished
[SWS_Dcm_91077]
Definition of configurable interface Dcm_KeyMAsyncCertificateVerify
Finished
[SWS_Dcm_91078]
Definition of configurable interface Dcm_ProcessRequestAddFile
[SWS_Dcm_91079]
Definition of configurable interface Dcm_ProcessRequestDeleteFile
[SWS_Dcm_91080]
Definition of configurable interface Dcm_ProcessRequestReplaceFile
▽
798 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 799 -->

| Number              | Heading                                                                                         |
| ------------------- | ----------------------------------------------------------------------------------------------- |
| [SWS Dcm 91081] _ _ | Definition of configurable interface Dcm ProcessRequestReadFile _                               |
| [SWS Dcm 91082] _ _ | Definition of configurable interface Dcm ProcessRequestReadDir _                                |
| [SWS Dcm 91083] _ _ | Definition of configurable interface Dcm WriteFile _                                            |
| [SWS Dcm 91084] _ _ | Definition of Port UploadDownloadServices required by module Dcm                                |
| [SWS Dcm 91085] _ _ | Definition of configurable interface Dcm ReadFileOrDir _                                        |
| [SWS Dcm 91087] _ _ | Definition of ImplementationDataType Dcm Cemr {DID}Type _ _                                     |
| [SWS Dcm 91089] _ _ | Definition of ImplementationDataType Dcm ControlMask {Data} Primitive _ _ _ Type                |
| [SWS Dcm 91090] _ _ | Definition of configurable interface Xxx ReadData _                                             |
| [SWS Dcm 91091] _ _ | Definition of configurable interface Xxx ReadData _                                             |
| [SWS Dcm 91092] _ _ | Definition of configurable interface Xxx WriteData _                                            |
| [SWS Dcm 91093] _ _ | Definition of configurable interface Xxx GetScalingInformation _                                |
| [SWS Dcm 91094] _ _ | Definition of configurable interface Xxx GetScalingInformation _                                |
| [SWS Dcm 91095] _ _ | Definition of configurable interface Xxx WriteData _                                            |
| [SWS Dcm 91096] _ _ | Definition of configurable interface Xxx ReadDataLength _                                       |
| [SWS Dcm 91097] _ _ | Definition of configurable interface Xxx ReadDataLength _                                       |
| [SWS Dcm 91098] _ _ | Definition of configurable interface Xxx ReturnControlToECU _                                   |
| [SWS Dcm 91099] _ _ | Definition of configurable interface Xxx ResetToDefault _                                       |
| [SWS Dcm 91100] _ _ | Definition of configurable interface Xxx ResetToDefault _                                       |
| [SWS Dcm 91101] _ _ | Definition of configurable interface Xxx FreezeCurrentState _                                   |
| [SWS Dcm 91102] _ _ | Definition of configurable interface Xxx FreezeCurrentState _                                   |
| [SWS Dcm 91103] _ _ | Definition of configurable interface Xxx ShortTermAdjustment _                                  |
| [SWS Dcm 91104] _ _ | Definition of configurable interface Xxx ShortTermAdjustment _                                  |
| [SWS Dcm 91105] _ _ | Definition of configurable interface Xxx Start _                                                |
| [SWS Dcm 91106] _ _ | Definition of configurable interface Xxx Stop _                                                 |
| [SWS Dcm 91107] _ _ | Definition of configurable interface Xxx RequestResults _                                       |
| [SWS Dcm 91118] _ _ | Definition of ImplementationDataType Dcm DataElement {Data} Structured _ _ _ Type               |
| [SWS Dcm 91119] _ _ | Definition of ImplementationDataType Dcm RequestData _ Out {Routine} {Signal}StructuredType _ _ |
| [SWS Dcm 91120] _ _ | Definition of ImplementationDataType Dcm RequestData _ In {Routine} {Signal}StructuredType _ _  |
| [SWS Dcm 91121] _ _ | Definition of ImplementationDataType Dcm StartData _ In {Routine} {Signal}StructuredType _ _    |
| [SWS Dcm 91122] _ _ | Definition of ImplementationDataType Dcm StartData _ Out {Routine} {Signal}StructuredType _ _   |
| [SWS Dcm 91123] _ _ | Definition of ImplementationDataType Dcm StopData _ In {Routine} {Signal}StructuredType _ _     |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_91081]
Definition of configurable interface Dcm_ProcessRequestReadFile
[SWS_Dcm_91082]
Definition of configurable interface Dcm_ProcessRequestReadDir
[SWS_Dcm_91083]
Definition of configurable interface Dcm_WriteFile
[SWS_Dcm_91084]
Definition of Port UploadDownloadServices required by module Dcm
[SWS_Dcm_91085]
Definition of configurable interface Dcm_ReadFileOrDir
[SWS_Dcm_91087]
Definition of ImplementationDataType Dcm_Cemr_{DID}Type
[SWS_Dcm_91089]
Definition of ImplementationDataType Dcm_ControlMask_{Data}_Primitive
Type
[SWS_Dcm_91090]
Definition of configurable interface Xxx_ReadData
[SWS_Dcm_91091]
Definition of configurable interface Xxx_ReadData
[SWS_Dcm_91092]
Definition of configurable interface Xxx_WriteData
[SWS_Dcm_91093]
Definition of configurable interface Xxx_GetScalingInformation
[SWS_Dcm_91094]
Definition of configurable interface Xxx_GetScalingInformation
[SWS_Dcm_91095]
Definition of configurable interface Xxx_WriteData
[SWS_Dcm_91096]
Definition of configurable interface Xxx_ReadDataLength
[SWS_Dcm_91097]
Definition of configurable interface Xxx_ReadDataLength
[SWS_Dcm_91098]
Definition of configurable interface Xxx_ReturnControlToECU
[SWS_Dcm_91099]
Definition of configurable interface Xxx_ResetToDefault
[SWS_Dcm_91100]
Definition of configurable interface Xxx_ResetToDefault
[SWS_Dcm_91101]
Definition of configurable interface Xxx_FreezeCurrentState
[SWS_Dcm_91102]
Definition of configurable interface Xxx_FreezeCurrentState
[SWS_Dcm_91103]
Definition of configurable interface Xxx_ShortTermAdjustment
[SWS_Dcm_91104]
Definition of configurable interface Xxx_ShortTermAdjustment
[SWS_Dcm_91105]
Definition of configurable interface Xxx_Start
[SWS_Dcm_91106]
Definition of configurable interface Xxx_Stop
[SWS_Dcm_91107]
Definition of configurable interface Xxx_RequestResults
[SWS_Dcm_91118]
Definition of ImplementationDataType Dcm_DataElement_{Data}_Structured
Type
[SWS_Dcm_91119]
Definition of ImplementationDataType Dcm_RequestData
Out_{Routine}_{Signal}StructuredType
[SWS_Dcm_91120]
Definition of ImplementationDataType Dcm_RequestData
In_{Routine}_{Signal}StructuredType
[SWS_Dcm_91121]
Definition of ImplementationDataType Dcm_StartData
In_{Routine}_{Signal}StructuredType
[SWS_Dcm_91122]
Definition of ImplementationDataType Dcm_StartData
Out_{Routine}_{Signal}StructuredType
[SWS_Dcm_91123]
Definition of ImplementationDataType Dcm_StopData
In_{Routine}_{Signal}StructuredType
▽
799 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 800 -->

| Number              | Heading                                                                                      |
| ------------------- | -------------------------------------------------------------------------------------------- |
| [SWS Dcm 91124] _ _ | Definition of ImplementationDataType Dcm StopData _ Out {Routine} {Signal}StructuredType _ _ |

| Number              | Heading |
| ------------------- | ------- |
| [SWS Dcm 00112] _ _ |         |
| [SWS Dcm 00113] _ _ |         |
| [SWS Dcm 00140] _ _ |         |
| [SWS Dcm 00141] _ _ |         |
| [SWS Dcm 00541] _ _ |         |
| [SWS Dcm 00557] _ _ |         |
| [SWS Dcm 00560] _ _ |         |
| [SWS Dcm 00655] _ _ |         |
| [SWS Dcm 00656] _ _ |         |
| [SWS Dcm 00788] _ _ |         |
| [SWS Dcm 00789] _ _ |         |
| [SWS Dcm 00790] _ _ |         |
| [SWS Dcm 01128] _ _ |         |
| [SWS Dcm 01145] _ _ |         |
| [SWS Dcm 01146] _ _ |         |
| [SWS Dcm 01168] _ _ |         |

| Number                       | Heading                                         |
| ---------------------------- | ----------------------------------------------- |
| [SWS Dcm _ _ CONSTR _ 06108] | Not supported port interfaces for secure coding |
| [SWS Dcm _ _ CONSTR _ 06109] | Static length of secure coding DIDs             |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_91124]
Definition of ImplementationDataType Dcm_StopData
Out_{Routine}_{Signal}StructuredType
Table A.11: Changed Specification Items in R23-11
A.3.3
Deleted Specification Items in R23-11
Number
Heading
[SWS_Dcm_00112]
[SWS_Dcm_00113]
[SWS_Dcm_00140]
[SWS_Dcm_00141]
[SWS_Dcm_00541]
[SWS_Dcm_00557]
[SWS_Dcm_00560]
[SWS_Dcm_00655]
[SWS_Dcm_00656]
[SWS_Dcm_00788]
[SWS_Dcm_00789]
[SWS_Dcm_00790]
[SWS_Dcm_01128]
[SWS_Dcm_01145]
[SWS_Dcm_01146]
[SWS_Dcm_01168]
Table A.12: Deleted Specification Items in R23-11
A.3.4
Added Constraints in R23-11
Number
Heading
[SWS_Dcm_
CONSTR_
06108]
Not supported port interfaces for secure coding
[SWS_Dcm_
CONSTR_
06109]
Static length of secure coding DIDs
▽
800 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 801 -->

| Number                       | Heading                                           |
| ---------------------------- | ------------------------------------------------- |
| [SWS Dcm _ _ CONSTR _ 06110] | Secure Coding validation routine input parameter  |
| [SWS Dcm _ _ CONSTR _ 06111] | Secure Coding validation routine output parameter |
| [SWS Dcm _ _ CONSTR _ 06112] | Secure Coding validation routine is synchronous   |
| [SWS Dcm _ _ CONSTR _ 06113] | Require asynchronous signature verification       |

| Number                       | Heading                                                                                       |
| ---------------------------- | --------------------------------------------------------------------------------------------- |
| [SWS Dcm _ _ CONSTR _ 06026] | Usage of variable data length in case of S/R communication, NvRam access or ECU signal access |

| Number                       | Heading                             |
| ---------------------------- | ----------------------------------- |
| [SWS Dcm _ _ CONSTR _ 06038] | Restrictions on datatype usage      |
| [SWS Dcm _ _ CONSTR _ 06067] | Dependency for DcmDspDataBlockIdRef |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Number
Heading
[SWS_Dcm_
CONSTR_
06110]
Secure Coding validation routine input parameter
[SWS_Dcm_
CONSTR_
06111]
Secure Coding validation routine output parameter
[SWS_Dcm_
CONSTR_
06112]
Secure Coding validation routine is synchronous
[SWS_Dcm_
CONSTR_
06113]
Require asynchronous signature verification
Table A.13: Added Constraints in R23-11
A.3.5
Changed Constraints in R23-11
Number
Heading
[SWS_Dcm_
CONSTR_
06026]
Usage of variable data length in case of S/R communication, NvRam access or
ECU signal access
Table A.14: Changed Constraints in R23-11
A.3.6
Deleted Constraints in R23-11
Number
Heading
[SWS_Dcm_
CONSTR_
06038]
Restrictions on datatype usage
[SWS_Dcm_
CONSTR_
06067]
Dependency for DcmDspDataBlockIdRef
Table A.15: Deleted Constraints in R23-11
801 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 802 -->

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
A.4
Not applicable requirements
[SWS_Dcm_NA_00999]
Upstream requirements: SRS_BSW_00159, SRS_BSW_00167, SRS_BSW_00168, SRS_BSW_
00170,
SRS_BSW_00171,
SRS_BSW_00323,
SRS_BSW_00336,
SRS_BSW_00339, SRS_BSW_00344, SRS_BSW_00345, SRS_BSW_
00375,
SRS_BSW_00380,
SRS_BSW_00383,
SRS_BSW_00384,
SRS_BSW_00385, SRS_BSW_00386, SRS_BSW_00388, SRS_BSW_
00389,
SRS_BSW_00390,
SRS_BSW_00392,
SRS_BSW_00393,
SRS_BSW_00395, SRS_BSW_00396, SRS_BSW_00397, SRS_BSW_
00398,
SRS_BSW_00399,
SRS_BSW_00400,
SRS_BSW_00402,
SRS_BSW_00403, SRS_BSW_00404, SRS_BSW_00405, SRS_BSW_
00406,
SRS_BSW_00409,
SRS_BSW_00416,
SRS_BSW_00417,
SRS_BSW_00419, SRS_BSW_00422, SRS_BSW_00423, SRS_BSW_
00425,
SRS_BSW_00426,
SRS_BSW_00427,
SRS_BSW_00428,
SRS_BSW_00429, SRS_BSW_00432, SRS_BSW_00433, SRS_BSW_
00437,
SRS_BSW_00450,
SRS_BSW_00451,
SRS_BSW_00458,
SRS_BSW_00461, SRS_BSW_00466, SRS_BSW_00467, SRS_BSW_
00469,
SRS_BSW_00470,
SRS_BSW_00471,
SRS_BSW_00472,
SRS_BSW_00478, RS_Diag_04002, RS_Diag_04019, RS_Diag_04024,
RS_Diag_04031, RS_Diag_04032, RS_Diag_04057, RS_Diag_04063,
RS_Diag_04064, RS_Diag_04068, RS_Diag_04071, RS_Diag_04077,
RS_Diag_04091, RS_Diag_04093, RS_Diag_04097, RS_Diag_04105,
RS_Diag_04107, RS_Diag_04109, RS_Diag_04110, RS_Diag_04111,
RS_Diag_04112, RS_Diag_04113, RS_Diag_04117, RS_Diag_04118,
RS_Diag_04120, RS_Diag_04121, RS_Diag_04123, RS_Diag_04124,
RS_Diag_04125, RS_Diag_04126, RS_Diag_04127, RS_Diag_04129,
RS_Diag_04131, RS_Diag_04133, RS_Diag_04135, RS_Diag_04136,
RS_Diag_04137, RS_Diag_04139, RS_Diag_04140, RS_Diag_04148,
RS_Diag_04150, RS_Diag_04151
⌈These requirements are not applicable to this specification.⌋
802 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager
