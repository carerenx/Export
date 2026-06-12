---
source: AUTOSAR_CP_SWS_DiagnosticCommunicationManager.pdf
doc_short: DCM R25-11
category: autosar
chapter: 6
title: 6 Requirements Tracing
pages: 37-42
generated: 2026-06-12
---

# 6 Requirements Tracing

[Original PDF pages 37-42]


<!-- page 37 -->

| Requirement         | Description                                                                                                                         | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [RS Diag 04003] _ _ | Network independent design                                                                                                          | [SWS Dcm 00030] _ _                                                                                                                                                                                                                                                                                                                                                                         |
| [RS Diag 04005] _ _ | Manage Security Access level handling                                                                                               | [SWS Dcm 00020] [SWS Dcm 00033] _ _ _ _ [SWS Dcm 00252] [SWS Dcm 00338] _ _ _ _ [SWS Dcm 01397] [SWS Dcm 01535] _ _ _ _ [SWS Dcm CONSTR 06083] _ _ _                                                                                                                                                                                                                                        |
| [RS Diag 04006] _ _ | Manage session handling                                                                                                             | [SWS Dcm 00022] [SWS Dcm 00250] _ _ _ _ [SWS Dcm 00339] [SWS Dcm 01373] _ _ _ _ [SWS Dcm 01374] [SWS Dcm 01375] _ _ _ _ [SWS Dcm 01376] [SWS Dcm 01377] _ _ _ _ [SWS Dcm 01378] [SWS Dcm 01535] _ _ _ _                                                                                                                                                                                     |
| [RS Diag 04011] _ _ | Provide diagnostic state information to applications                                                                                | [SWS Dcm 00338] [SWS Dcm 00339] _ _ _ _ [SWS Dcm 01321] [SWS Dcm 01322] _ _ _ _                                                                                                                                                                                                                                                                                                             |
| [RS Diag 04015] _ _ | Timing handling according to ISO14229-2                                                                                             | [SWS Dcm 00027] [SWS Dcm 00030] _ _ _ _ [SWS Dcm 00143] [SWS Dcm 01679] _ _ _ _                                                                                                                                                                                                                                                                                                             |
| [RS Diag 04016] _ _ | Support "Busy handling" by sending a negative response 0x78                                                                         | [SWS Dcm 00024] _ _                                                                                                                                                                                                                                                                                                                                                                         |
| [RS Diag 04020] _ _ | Suppress responses to diagnostic tool requests                                                                                      | [SWS Dcm 00001] [SWS Dcm 00200] _ _ _ _                                                                                                                                                                                                                                                                                                                                                     |
| [RS Diag 04021] _ _ | Handling of different diagnostic sessions in parallel                                                                               | [SWS Dcm 00015] [SWS Dcm 00079] _ _ _ _ [SWS Dcm 00460] [SWS Dcm 00575] _ _ _ _ [SWS Dcm 00576] [SWS Dcm 00727] _ _ _ _ [SWS Dcm 01046] [SWS Dcm 01602] _ _ _ _ [SWS Dcm 01603] [SWS Dcm 01604] _ _ _ _ [SWS Dcm 01605] _ _                                                                                                                                                                 |
| [RS Diag 04033] _ _ | Support the upload/download services for reading/writing data in an ECU in an extended and manufacturer specific diagnostic session | [SWS Dcm 00496] [SWS Dcm 00499] _ _ _ _ [SWS Dcm 00502] [SWS Dcm 00503] _ _ _ _ [SWS Dcm 00504] [SWS Dcm 00505] _ _ _ _ [SWS Dcm 01417] [SWS Dcm 01418] _ _ _ _ [SWS Dcm 01419] [SWS Dcm 01420] _ _ _ _ [SWS Dcm 01421] [SWS Dcm 01422] _ _ _ _ [SWS Dcm 01591] [SWS Dcm 01592] _ _ _ _ [SWS Dcm 01593] [SWS Dcm 01594] _ _ _ _ [SWS Dcm 01595] [SWS Dcm 01596] _ _ _ _ [SWS Dcm 01598] _ _ |
| [RS Diag 04058] _ _ | Ability to access different event memories                                                                                          | [SWS Dcm 00004] [SWS Dcm 00005] _ _ _ _ [SWS Dcm 00077] [SWS Dcm 00279] _ _ _ _ [SWS Dcm 00293] [SWS Dcm 00295] _ _ _ _ [SWS Dcm 00378] [SWS Dcm 00388] _ _ _ _ [SWS Dcm 00389] [SWS Dcm 00393] _ _ _ _ [SWS Dcm 00465] [SWS Dcm 01263] _ _ _ _                                                                                                                                             |
| [RS Diag 04067] _ _ | Provide the diagnostic status information according to ISO 14229-1                                                                  | [SWS Dcm 00293] [SWS Dcm 00378] _ _ _ _                                                                                                                                                                                                                                                                                                                                                     |
| [RS Diag 04098] _ _ | Interact with standard bootloader                                                                                                   | [SWS Dcm 00532] [SWS Dcm 00535] _ _ _ _ [SWS Dcm 00536] [SWS Dcm 00592] _ _ _ _ [SWS Dcm 00654] [SWS Dcm 00767] _ _ _ _ [SWS Dcm 01163] [SWS Dcm 01177] _ _ _ _ [SWS Dcm 01423] [SWS Dcm 01424] _ _ _ _ [SWS Dcm 01425] [SWS Dcm CONSTR 06080] _ _ _ _ _                                                                                                                                    |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
Requirements Tracing
The following tables reference the requirements specified in [10], [11] as well as [12]
and links to the fulfillment of these. Please note that if column “Satisfied by” is empty for
a specific requirement this means that this requirement is not fulfilled by this document.
Requirement
Description
Satisfied by
[RS_Diag_04003]
Network independent design
[SWS_Dcm_00030]
[RS_Diag_04005]
Manage Security Access level
handling
[SWS_Dcm_00020] [SWS_Dcm_00033]
[SWS_Dcm_00252] [SWS_Dcm_00338]
[SWS_Dcm_01397] [SWS_Dcm_01535]
[SWS_Dcm_CONSTR_06083]
[RS_Diag_04006]
Manage session handling
[SWS_Dcm_00022] [SWS_Dcm_00250]
[SWS_Dcm_00339] [SWS_Dcm_01373]
[SWS_Dcm_01374] [SWS_Dcm_01375]
[SWS_Dcm_01376] [SWS_Dcm_01377]
[SWS_Dcm_01378] [SWS_Dcm_01535]
[RS_Diag_04011]
Provide diagnostic state information
to applications
[SWS_Dcm_00338] [SWS_Dcm_00339]
[SWS_Dcm_01321] [SWS_Dcm_01322]
[RS_Diag_04015]
Timing handling according to
ISO14229-2
[SWS_Dcm_00027] [SWS_Dcm_00030]
[SWS_Dcm_00143] [SWS_Dcm_01679]
[RS_Diag_04016]
Support "Busy handling" by sending a
negative response 0x78
[SWS_Dcm_00024]
[RS_Diag_04020]
Suppress responses to diagnostic
tool requests
[SWS_Dcm_00001] [SWS_Dcm_00200]
[RS_Diag_04021]
Handling of different diagnostic
sessions in parallel
[SWS_Dcm_00015] [SWS_Dcm_00079]
[SWS_Dcm_00460] [SWS_Dcm_00575]
[SWS_Dcm_00576] [SWS_Dcm_00727]
[SWS_Dcm_01046] [SWS_Dcm_01602]
[SWS_Dcm_01603] [SWS_Dcm_01604]
[SWS_Dcm_01605]
[RS_Diag_04033]
Support the upload/download
services for reading/writing data in an
ECU in an extended and
manufacturer specific diagnostic
session
[SWS_Dcm_00496] [SWS_Dcm_00499]
[SWS_Dcm_00502] [SWS_Dcm_00503]
[SWS_Dcm_00504] [SWS_Dcm_00505]
[SWS_Dcm_01417] [SWS_Dcm_01418]
[SWS_Dcm_01419] [SWS_Dcm_01420]
[SWS_Dcm_01421] [SWS_Dcm_01422]
[SWS_Dcm_01591] [SWS_Dcm_01592]
[SWS_Dcm_01593] [SWS_Dcm_01594]
[SWS_Dcm_01595] [SWS_Dcm_01596]
[SWS_Dcm_01598]
[RS_Diag_04058]
Ability to access different event
memories
[SWS_Dcm_00004] [SWS_Dcm_00005]
[SWS_Dcm_00077] [SWS_Dcm_00279]
[SWS_Dcm_00293] [SWS_Dcm_00295]
[SWS_Dcm_00378] [SWS_Dcm_00388]
[SWS_Dcm_00389] [SWS_Dcm_00393]
[SWS_Dcm_00465] [SWS_Dcm_01263]
[RS_Diag_04067]
Provide the diagnostic status
information according to ISO 14229-1
[SWS_Dcm_00293] [SWS_Dcm_00378]
[RS_Diag_04098]
Interact with standard bootloader
[SWS_Dcm_00532] [SWS_Dcm_00535]
[SWS_Dcm_00536] [SWS_Dcm_00592]
[SWS_Dcm_00654] [SWS_Dcm_00767]
[SWS_Dcm_01163] [SWS_Dcm_01177]
[SWS_Dcm_01423] [SWS_Dcm_01424]
[SWS_Dcm_01425] [SWS_Dcm_CONSTR_06080]
▽
37 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 38 -->

| Requirement         | Description                                                                                                                   | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [RS Diag 04115] _ _ | The optional parameter DTCSetting ControlOptionRecord as part of UDS service ControlDTCSetting shall be limited to GroupOfDTC | [SWS Dcm 00406] [SWS Dcm 01063] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [RS Diag 04119] _ _ | Handle the execution of diagnostic services according to the assigned diagnostic session                                      | [SWS Dcm 00628] [SWS Dcm 00858] _ _ _ _ [SWS Dcm 00859] [SWS Dcm 01435] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [RS Diag 04135] _ _ | Support UDS service $38 (Request FileTransfer)                                                                                | [SWS Dcm 01083] [SWS Dcm 01088] _ _ _ _ [SWS Dcm 01090] [SWS Dcm 01091] _ _ _ _ [SWS Dcm 01446] [SWS Dcm 01447] _ _ _ _ [SWS Dcm 01448] [SWS Dcm 01449] _ _ _ _ [SWS Dcm 01450] [SWS Dcm 01451] _ _ _ _ [SWS Dcm 01452] [SWS Dcm 01453] _ _ _ _ [SWS Dcm 01454] [SWS Dcm 01455] _ _ _ _ [SWS Dcm 01456] [SWS Dcm 01457] _ _ _ _ [SWS Dcm 01458] [SWS Dcm 91064] _ _ _ _ [SWS Dcm 91065] [SWS Dcm 91066] _ _ _ _ [SWS Dcm 91078] [SWS Dcm 91079] _ _ _ _ [SWS Dcm 91080] [SWS Dcm 91081] _ _ _ _ [SWS Dcm 91082] [SWS Dcm 91083] _ _ _ _ [SWS Dcm 91084] [SWS Dcm 91085] _ _ _ _ |
| [RS Diag 04147] _ _ | Communication with the transport layers to receive and send diagnostic data                                                   | [SWS Dcm 00642] [SWS Dcm 01186] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [RS Diag 04153] _ _ | Support generic connections                                                                                                   | [SWS Dcm 00849] [SWS Dcm 01347] _ _ _ _ [SWS Dcm 01348] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [RS Diag 04159] _ _ | Control of DTC storage                                                                                                        | [SWS Dcm 00249] [SWS Dcm 01399] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [RS Diag 04160] _ _ | ResponseOnEvent according to ISO 14229-1                                                                                      | [SWS Dcm 00135] [SWS Dcm 00894] _ _ _ _ [SWS Dcm 01410] [SWS Dcm 01625] _ _ _ _ [SWS Dcm 01626] [SWS Dcm 01627] _ _ _ _ [SWS Dcm 01628] [SWS Dcm 01629] _ _ _ _ [SWS Dcm 01630] [SWS Dcm 01631] _ _ _ _ [SWS Dcm 01632] _ _                                                                                                                                                                                                                                                                                                                                                     |
| [RS Diag 04162] _ _ | Parallel fault memory access                                                                                                  | [SWS Dcm 01369] [SWS Dcm 01370] _ _ _ _ [SWS Dcm 01371] [SWS Dcm 01372] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [RS Diag 04163] _ _ | Parallel OBD and UDS processing                                                                                               | [SWS Dcm 01367] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [RS Diag 04180] _ _ | Process all UDS Services related to diagnostic fault memory of ISO 14229-1 internally                                         | [SWS Dcm 01623] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [RS Diag 04196] _ _ | UDS Service handling for all diagnostic services defined in ISO 14229-2                                                       | [SWS Dcm 01622] [SWS Dcm 01671] _ _ _ _ [SWS Dcm 01672] [SWS Dcm 01673] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [RS Diag 04203] _ _ | Common checks on all supported UDS Services Requests                                                                          | [SWS Dcm 01622] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [RS Diag 04205] _ _ | Support of SnapshotRecords                                                                                                    | [SWS Dcm 01623] [SWS Dcm 01624] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [RS Diag 04209] _ _ | Pseudo parallel client interaction according to ISO                                                                           | [SWS Dcm 01674] [SWS Dcm 01675] _ _ _ _ [SWS Dcm 01676] [SWS Dcm 01677] _ _ _ _ [SWS Dcm 01678] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Requirement
Description
Satisfied by
[RS_Diag_04115]
The optional parameter DTCSetting
ControlOptionRecord as part of UDS
service ControlDTCSetting shall be
limited to GroupOfDTC
[SWS_Dcm_00406] [SWS_Dcm_01063]
[RS_Diag_04119]
Handle the execution of diagnostic
services according to the assigned
diagnostic session
[SWS_Dcm_00628] [SWS_Dcm_00858]
[SWS_Dcm_00859] [SWS_Dcm_01435]
[RS_Diag_04135]
Support UDS service $38 (Request
FileTransfer)
[SWS_Dcm_01083] [SWS_Dcm_01088]
[SWS_Dcm_01090] [SWS_Dcm_01091]
[SWS_Dcm_01446] [SWS_Dcm_01447]
[SWS_Dcm_01448] [SWS_Dcm_01449]
[SWS_Dcm_01450] [SWS_Dcm_01451]
[SWS_Dcm_01452] [SWS_Dcm_01453]
[SWS_Dcm_01454] [SWS_Dcm_01455]
[SWS_Dcm_01456] [SWS_Dcm_01457]
[SWS_Dcm_01458] [SWS_Dcm_91064]
[SWS_Dcm_91065] [SWS_Dcm_91066]
[SWS_Dcm_91078] [SWS_Dcm_91079]
[SWS_Dcm_91080] [SWS_Dcm_91081]
[SWS_Dcm_91082] [SWS_Dcm_91083]
[SWS_Dcm_91084] [SWS_Dcm_91085]
[RS_Diag_04147]
Communication with the transport
layers to receive and send diagnostic
data
[SWS_Dcm_00642] [SWS_Dcm_01186]
[RS_Diag_04153]
Support generic connections
[SWS_Dcm_00849] [SWS_Dcm_01347]
[SWS_Dcm_01348]
[RS_Diag_04159]
Control of DTC storage
[SWS_Dcm_00249] [SWS_Dcm_01399]
[RS_Diag_04160]
ResponseOnEvent according to ISO
14229-1
[SWS_Dcm_00135] [SWS_Dcm_00894]
[SWS_Dcm_01410] [SWS_Dcm_01625]
[SWS_Dcm_01626] [SWS_Dcm_01627]
[SWS_Dcm_01628] [SWS_Dcm_01629]
[SWS_Dcm_01630] [SWS_Dcm_01631]
[SWS_Dcm_01632]
[RS_Diag_04162]
Parallel fault memory access
[SWS_Dcm_01369] [SWS_Dcm_01370]
[SWS_Dcm_01371] [SWS_Dcm_01372]
[RS_Diag_04163]
Parallel OBD and UDS processing
[SWS_Dcm_01367]
[RS_Diag_04180]
Process all UDS Services related to
diagnostic fault memory of ISO
14229-1 internally
[SWS_Dcm_01623]
[RS_Diag_04196]
UDS Service handling for all
diagnostic services defined in ISO
14229-2
[SWS_Dcm_01622] [SWS_Dcm_01671]
[SWS_Dcm_01672] [SWS_Dcm_01673]
[RS_Diag_04203]
Common checks on all supported
UDS Services Requests
[SWS_Dcm_01622]
[RS_Diag_04205]
Support of SnapshotRecords
[SWS_Dcm_01623] [SWS_Dcm_01624]
[RS_Diag_04209]
Pseudo parallel client interaction
according to ISO
[SWS_Dcm_01674] [SWS_Dcm_01675]
[SWS_Dcm_01676] [SWS_Dcm_01677]
[SWS_Dcm_01678]
▽
38 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 39 -->

| Requirement         | Description                                                            | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [RS Diag 04215] _ _ | Support of UDS service ReadDataBy PeriodicIdentifier (0x2A)            | [SWS Dcm 00721] [SWS Dcm 00722] _ _ _ _ [SWS Dcm 00820] [SWS Dcm 00843] _ _ _ _ [SWS Dcm 01096] [SWS Dcm 01097] _ _ _ _ [SWS Dcm 01098] [SWS Dcm 01099] _ _ _ _ [SWS Dcm 01101] [SWS Dcm 01103] _ _ _ _ [SWS Dcm 01104] [SWS Dcm 01105] _ _ _ _ [SWS Dcm 01106] [SWS Dcm 01111] _ _ _ _ [SWS Dcm 01112] [SWS Dcm 01115] _ _ _ _ [SWS Dcm 01117] [SWS Dcm 01118] _ _ _ _ [SWS Dcm 01568] [SWS Dcm 01569] _ _ _ _ [SWS Dcm 01570] [SWS Dcm 01571] _ _ _ _ [SWS Dcm 01572] [SWS Dcm 01573] _ _ _ _ [SWS Dcm 01574] [SWS Dcm 01575] _ _ _ _ [SWS Dcm 01576] [SWS Dcm 01577] _ _ _ _ [SWS Dcm 01578] [SWS Dcm 01613] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                           |
| [RS Diag 04218] _ _ | Support of UDS service 0x2F Input OutputControlByIDentifier            | [SWS Dcm 00256] [SWS Dcm 00396] _ _ _ _ [SWS Dcm 00397] [SWS Dcm 00398] _ _ _ _ [SWS Dcm 00399] [SWS Dcm 00563] _ _ _ _ [SWS Dcm 00564] [SWS Dcm 00565] _ _ _ _ [SWS Dcm 00579] [SWS Dcm 00580] _ _ _ _ [SWS Dcm 00581] [SWS Dcm 00640] _ _ _ _ [SWS Dcm 00680] [SWS Dcm 00682] _ _ _ _ [SWS Dcm 01273] [SWS Dcm 01274] _ _ _ _ [SWS Dcm 01275] [SWS Dcm 01277] _ _ _ _ [SWS Dcm 01313] [SWS Dcm 01434] _ _ _ _ [SWS Dcm 01436] [SWS Dcm 01437] _ _ _ _ [SWS Dcm 01438] [SWS Dcm 01439] _ _ _ _ [SWS Dcm 01440] [SWS Dcm 01441] _ _ _ _ [SWS Dcm 01554] [SWS Dcm 01600] _ _ _ _ [SWS Dcm 91057] [SWS Dcm 91058] _ _ _ _ [SWS Dcm 91059] [SWS Dcm 91060] _ _ _ _ [SWS Dcm 91061] [SWS Dcm CONSTR 06084] _ _ _ _ _ [SWS Dcm CONSTR 06085] _ _ _ [SWS Dcm CONSTR 06086] _ _ _                                                                                                                                                                                                                        |
| [RS Diag 04224] _ _ | Support the UDS service 0x31 (RoutineControl) according to ISO 14229-1 | [SWS Dcm 01135] [SWS Dcm 01442] _ _ _ _ [SWS Dcm 01443] [SWS Dcm 01580] _ _ _ _ [SWS Dcm 01581] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| [RS Diag 04230] _ _ | Support of UDS service 0x29 (Authentication)                           | [SWS Dcm 01459] [SWS Dcm 01460] _ _ _ _ [SWS Dcm 01461] [SWS Dcm 01463] _ _ _ _ [SWS Dcm 01464] [SWS Dcm 01465] _ _ _ _ [SWS Dcm 01466] [SWS Dcm 01467] _ _ _ _ [SWS Dcm 01468] [SWS Dcm 01469] _ _ _ _ [SWS Dcm 01477] [SWS Dcm 01478] _ _ _ _ [SWS Dcm 01479] [SWS Dcm 01480] _ _ _ _ [SWS Dcm 01481] [SWS Dcm 01482] _ _ _ _ [SWS Dcm 01483] [SWS Dcm 01484] _ _ _ _ [SWS Dcm 01485] [SWS Dcm 01486] _ _ _ _ [SWS Dcm 01487] [SWS Dcm 01488] _ _ _ _ [SWS Dcm 01489] [SWS Dcm 01493] _ _ _ _ [SWS Dcm 01503] [SWS Dcm 01504] _ _ _ _ [SWS Dcm 01506] [SWS Dcm 01507] _ _ _ _ [SWS Dcm 01508] [SWS Dcm 01509] _ _ _ _ [SWS Dcm 01510] [SWS Dcm 01511] _ _ _ _ [SWS Dcm 01512] [SWS Dcm 01513] _ _ _ _ [SWS Dcm 01515] [SWS Dcm 01518] _ _ _ _ [SWS Dcm 01528] [SWS Dcm 01529] _ _ _ _ [SWS Dcm 01530] [SWS Dcm 01532] _ _ _ _ [SWS Dcm 01533] [SWS Dcm 01534] _ _ _ _ [SWS Dcm 01535] [SWS Dcm 01536] _ _ _ _ [SWS Dcm 01537] [SWS Dcm 01538] _ _ _ _ [SWS Dcm 01542] [SWS Dcm 01544] _ _ _ _ ▽ |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Requirement
Description
Satisfied by
[RS_Diag_04215]
Support of UDS service ReadDataBy
PeriodicIdentifier (0x2A)
[SWS_Dcm_00721] [SWS_Dcm_00722]
[SWS_Dcm_00820] [SWS_Dcm_00843]
[SWS_Dcm_01096] [SWS_Dcm_01097]
[SWS_Dcm_01098] [SWS_Dcm_01099]
[SWS_Dcm_01101] [SWS_Dcm_01103]
[SWS_Dcm_01104] [SWS_Dcm_01105]
[SWS_Dcm_01106] [SWS_Dcm_01111]
[SWS_Dcm_01112] [SWS_Dcm_01115]
[SWS_Dcm_01117] [SWS_Dcm_01118]
[SWS_Dcm_01568] [SWS_Dcm_01569]
[SWS_Dcm_01570] [SWS_Dcm_01571]
[SWS_Dcm_01572] [SWS_Dcm_01573]
[SWS_Dcm_01574] [SWS_Dcm_01575]
[SWS_Dcm_01576] [SWS_Dcm_01577]
[SWS_Dcm_01578] [SWS_Dcm_01613]
[RS_Diag_04218]
Support of UDS service 0x2F Input
OutputControlByIDentifier
[SWS_Dcm_00256] [SWS_Dcm_00396]
[SWS_Dcm_00397] [SWS_Dcm_00398]
[SWS_Dcm_00399] [SWS_Dcm_00563]
[SWS_Dcm_00564] [SWS_Dcm_00565]
[SWS_Dcm_00579] [SWS_Dcm_00580]
[SWS_Dcm_00581] [SWS_Dcm_00640]
[SWS_Dcm_00680] [SWS_Dcm_00682]
[SWS_Dcm_01273] [SWS_Dcm_01274]
[SWS_Dcm_01275] [SWS_Dcm_01277]
[SWS_Dcm_01313] [SWS_Dcm_01434]
[SWS_Dcm_01436] [SWS_Dcm_01437]
[SWS_Dcm_01438] [SWS_Dcm_01439]
[SWS_Dcm_01440] [SWS_Dcm_01441]
[SWS_Dcm_01554] [SWS_Dcm_01600]
[SWS_Dcm_91057] [SWS_Dcm_91058]
[SWS_Dcm_91059] [SWS_Dcm_91060]
[SWS_Dcm_91061] [SWS_Dcm_CONSTR_06084]
[SWS_Dcm_CONSTR_06085]
[SWS_Dcm_CONSTR_06086]
[RS_Diag_04224]
Support the UDS service 0x31
(RoutineControl) according to ISO
14229-1
[SWS_Dcm_01135] [SWS_Dcm_01442]
[SWS_Dcm_01443] [SWS_Dcm_01580]
[SWS_Dcm_01581]
[RS_Diag_04230]
Support of UDS service 0x29
(Authentication)
[SWS_Dcm_01459] [SWS_Dcm_01460]
[SWS_Dcm_01461] [SWS_Dcm_01463]
[SWS_Dcm_01464] [SWS_Dcm_01465]
[SWS_Dcm_01466] [SWS_Dcm_01467]
[SWS_Dcm_01468] [SWS_Dcm_01469]
[SWS_Dcm_01477] [SWS_Dcm_01478]
[SWS_Dcm_01479] [SWS_Dcm_01480]
[SWS_Dcm_01481] [SWS_Dcm_01482]
[SWS_Dcm_01483] [SWS_Dcm_01484]
[SWS_Dcm_01485] [SWS_Dcm_01486]
[SWS_Dcm_01487] [SWS_Dcm_01488]
[SWS_Dcm_01489] [SWS_Dcm_01493]
[SWS_Dcm_01503] [SWS_Dcm_01504]
[SWS_Dcm_01506] [SWS_Dcm_01507]
[SWS_Dcm_01508] [SWS_Dcm_01509]
[SWS_Dcm_01510] [SWS_Dcm_01511]
[SWS_Dcm_01512] [SWS_Dcm_01513]
[SWS_Dcm_01515] [SWS_Dcm_01518]
[SWS_Dcm_01528] [SWS_Dcm_01529]
[SWS_Dcm_01530] [SWS_Dcm_01532]
[SWS_Dcm_01533] [SWS_Dcm_01534]
[SWS_Dcm_01535] [SWS_Dcm_01536]
[SWS_Dcm_01537] [SWS_Dcm_01538]
[SWS_Dcm_01542] [SWS_Dcm_01544]
▽
▽
39 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 40 -->

| Requirement         | Description                                              | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------- | -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
|                     |                                                          | △ [SWS Dcm 01551] [SWS Dcm 01558] _ _ _ _ [SWS Dcm 01559] [SWS Dcm 01560] _ _ _ _ [SWS Dcm 01561] [SWS Dcm 01565] _ _ _ _ [SWS Dcm 01579] [SWS Dcm 01588] _ _ _ _ [SWS Dcm CONSTR 06094] _ _ _ [SWS Dcm CONSTR 06096] _ _ _                                                                                                                                                                                                                                                          |
| [RS Diag 04232] _ _ | Access rights in client certificates                     | [SWS Dcm 01516] [SWS Dcm CONSTR 06087] _ _ _ _ _ [SWS Dcm CONSTR 06089] _ _ _                                                                                                                                                                                                                                                                                                                                                                                                        |
| [RS Diag 04233] _ _ | Access granularity of diagnostic services                | [SWS Dcm 01496] [SWS Dcm 01514] _ _ _ _ [SWS Dcm 01522] [SWS Dcm 01523] _ _ _ _ [SWS Dcm 01524] [SWS Dcm 01525] _ _ _ _ [SWS Dcm 01526] [SWS Dcm 01527] _ _ _ _ [SWS Dcm 01539] [SWS Dcm 01540] _ _ _ _ [SWS Dcm 01541] [SWS Dcm 01545] _ _ _ _ [SWS Dcm 01546] [SWS Dcm 01547] _ _ _ _ [SWS Dcm 01548] [SWS Dcm 01549] _ _ _ _ [SWS Dcm 01552] [SWS Dcm 01553] _ _ _ _ [SWS Dcm 01555] [SWS Dcm 01556] _ _ _ _ [SWS Dcm 01557] [SWS Dcm 01562] _ _ _ _ [SWS Dcm CONSTR 06088] _ _ _ |
| [RS Diag 04234] _ _ | Binary compatibility of white list for individual access | [SWS Dcm 01521] [SWS Dcm 01522] _ _ _ _ [SWS Dcm 01523] [SWS Dcm 01524] _ _ _ _ [SWS Dcm 01525] [SWS Dcm 01526] _ _ _ _ [SWS Dcm 01527] _ _                                                                                                                                                                                                                                                                                                                                          |
| [RS Diag 04235] _ _ | Client certificate validity                              | [SWS Dcm 01470] [SWS Dcm 01471] _ _ _ _ [SWS Dcm 01472] [SWS Dcm 01473] _ _ _ _ [SWS Dcm 01474] [SWS Dcm 01475] _ _ _ _ [SWS Dcm 01476] _ _                                                                                                                                                                                                                                                                                                                                          |
| [RS Diag 04243] _ _ | Update of constant parameters through diagnostics        | [SWS Dcm 01582] [SWS Dcm 01583] _ _ _ _ [SWS Dcm 01584] [SWS Dcm 01585] _ _ _ _ [SWS Dcm 01586] [SWS Dcm 01587] _ _ _ _ [SWS Dcm 91088] _ _                                                                                                                                                                                                                                                                                                                                          |
| [RS Diag 04248] _ _ | Support of session control service                       | [SWS Dcm 00311] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| [RS Diag 04249] _ _ | Support of session layer service                         | [SWS Dcm 00024] [SWS Dcm 00027] _ _ _ _ [SWS Dcm 00111] [SWS Dcm 00114] _ _ _ _ [SWS Dcm 00115] [SWS Dcm 00117] _ _ _ _ [SWS Dcm 00143] [SWS Dcm 00654] _ _ _ _ [SWS Dcm 00703] [SWS Dcm 00837] _ _ _ _ [SWS Dcm 00839] [SWS Dcm 01073] _ _ _ _ [SWS Dcm 01425] [SWS Dcm 01666] _ _ _ _ [SWS Dcm 01667] [SWS Dcm 01668] _ _ _ _ [SWS Dcm 01669] [SWS Dcm 01670] _ _ _ _ [SWS Dcm 01679] _ _                                                                                          |
| [RS Diag 04250] _ _ | Support subfunction 0x1A and 0x56 of UDS service 0x19    | [SWS Dcm 01607] [SWS Dcm 01608] _ _ _ _ [SWS Dcm 01609] [SWS Dcm 01610] _ _ _ _ [SWS Dcm 01611] [SWS Dcm 01612] _ _ _ _ [SWS Dcm 01640] _ _                                                                                                                                                                                                                                                                                                                                          |
| [RS Diag 04252] _ _ | Support of SAE J1979-2                                   | [SWS Dcm 00484] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| [RS Diag 04253] _ _ | Support separated DTCs for UDS and OBD based on J1979-2  | [SWS Dcm 01618] [SWS Dcm 01619] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| [RS Diag 04254] _ _ | Independent CP Software Cluster development              | [SWS Dcm 91090] [SWS Dcm 91091] _ _ _ _ [SWS Dcm 91092] [SWS Dcm 91093] _ _ _ _ [SWS Dcm 91094] [SWS Dcm 91095] _ _ _ _ [SWS Dcm 91098] [SWS Dcm 91099] _ _ _ _ [SWS Dcm 91100] [SWS Dcm 91101] _ _ _ _ [SWS Dcm 91102] [SWS Dcm 91103] _ _ _ _ [SWS Dcm 91104] [SWS Dcm 91105] _ _ _ _ [SWS Dcm 91106] [SWS Dcm 91107] _ _ _ _                                                                                                                                                      |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Requirement
Description
Satisfied by
△
[SWS_Dcm_01551] [SWS_Dcm_01558]
[SWS_Dcm_01559] [SWS_Dcm_01560]
[SWS_Dcm_01561] [SWS_Dcm_01565]
[SWS_Dcm_01579] [SWS_Dcm_01588]
[SWS_Dcm_CONSTR_06094]
[SWS_Dcm_CONSTR_06096]
[RS_Diag_04232]
Access rights in client certificates
[SWS_Dcm_01516] [SWS_Dcm_CONSTR_06087]
[SWS_Dcm_CONSTR_06089]
[RS_Diag_04233]
Access granularity of diagnostic
services
[SWS_Dcm_01496] [SWS_Dcm_01514]
[SWS_Dcm_01522] [SWS_Dcm_01523]
[SWS_Dcm_01524] [SWS_Dcm_01525]
[SWS_Dcm_01526] [SWS_Dcm_01527]
[SWS_Dcm_01539] [SWS_Dcm_01540]
[SWS_Dcm_01541] [SWS_Dcm_01545]
[SWS_Dcm_01546] [SWS_Dcm_01547]
[SWS_Dcm_01548] [SWS_Dcm_01549]
[SWS_Dcm_01552] [SWS_Dcm_01553]
[SWS_Dcm_01555] [SWS_Dcm_01556]
[SWS_Dcm_01557] [SWS_Dcm_01562]
[SWS_Dcm_CONSTR_06088]
[RS_Diag_04234]
Binary compatibility of white list for
individual access
[SWS_Dcm_01521] [SWS_Dcm_01522]
[SWS_Dcm_01523] [SWS_Dcm_01524]
[SWS_Dcm_01525] [SWS_Dcm_01526]
[SWS_Dcm_01527]
[RS_Diag_04235]
Client certificate validity
[SWS_Dcm_01470] [SWS_Dcm_01471]
[SWS_Dcm_01472] [SWS_Dcm_01473]
[SWS_Dcm_01474] [SWS_Dcm_01475]
[SWS_Dcm_01476]
[RS_Diag_04243]
Update of constant parameters
through diagnostics
[SWS_Dcm_01582] [SWS_Dcm_01583]
[SWS_Dcm_01584] [SWS_Dcm_01585]
[SWS_Dcm_01586] [SWS_Dcm_01587]
[SWS_Dcm_91088]
[RS_Diag_04248]
Support of session control service
[SWS_Dcm_00311]
[RS_Diag_04249]
Support of session layer service
[SWS_Dcm_00024] [SWS_Dcm_00027]
[SWS_Dcm_00111] [SWS_Dcm_00114]
[SWS_Dcm_00115] [SWS_Dcm_00117]
[SWS_Dcm_00143] [SWS_Dcm_00654]
[SWS_Dcm_00703] [SWS_Dcm_00837]
[SWS_Dcm_00839] [SWS_Dcm_01073]
[SWS_Dcm_01425] [SWS_Dcm_01666]
[SWS_Dcm_01667] [SWS_Dcm_01668]
[SWS_Dcm_01669] [SWS_Dcm_01670]
[SWS_Dcm_01679]
[RS_Diag_04250]
Support subfunction 0x1A and 0x56
of UDS service 0x19
[SWS_Dcm_01607] [SWS_Dcm_01608]
[SWS_Dcm_01609] [SWS_Dcm_01610]
[SWS_Dcm_01611] [SWS_Dcm_01612]
[SWS_Dcm_01640]
[RS_Diag_04252]
Support of SAE J1979-2
[SWS_Dcm_00484]
[RS_Diag_04253]
Support separated DTCs for UDS
and OBD based on J1979-2
[SWS_Dcm_01618] [SWS_Dcm_01619]
[RS_Diag_04254]
Independent CP Software Cluster
development
[SWS_Dcm_91090] [SWS_Dcm_91091]
[SWS_Dcm_91092] [SWS_Dcm_91093]
[SWS_Dcm_91094] [SWS_Dcm_91095]
[SWS_Dcm_91098] [SWS_Dcm_91099]
[SWS_Dcm_91100] [SWS_Dcm_91101]
[SWS_Dcm_91102] [SWS_Dcm_91103]
[SWS_Dcm_91104] [SWS_Dcm_91105]
[SWS_Dcm_91106] [SWS_Dcm_91107]
▽
40 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 41 -->

| Requirement         | Description                                                                                                        | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ------------------- | ------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [RS Diag 04271] _ _ | Support of Transmit Certificate                                                                                    | [SWS Dcm 01682] [SWS Dcm 01683] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [RS Diag 04272] _ _ | Support of secure data coding                                                                                      | [SWS Dcm 01684] [SWS Dcm 01685] _ _ _ _ [SWS Dcm 01686] [SWS Dcm 01687] _ _ _ _ [SWS Dcm 01688] [SWS Dcm 01689] _ _ _ _ [SWS Dcm 01690] [SWS Dcm 01691] _ _ _ _ [SWS Dcm 01692] [SWS Dcm 01693] _ _ _ _ [SWS Dcm 01694] [SWS Dcm 01695] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [RS Diag 04275] _ _ | Support of UDS service 0x22 Read DataByIdentifier                                                                  | [SWS Dcm 00484] [SWS Dcm 01335] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [RS Ids 00810] _ _  | Basic SW security events                                                                                           | [SWS Dcm 01589] [SWS Dcm 01590] _ _ _ _ [SWS Dcm 01702] [SWS Dcm 01703] _ _ _ _ [SWS Dcm 01704] [SWS Dcm 01705] _ _ _ _ [SWS Dcm 01706] [SWS Dcm 01707] _ _ _ _ [SWS Dcm 01708] [SWS Dcm 01709] _ _ _ _ [SWS Dcm 01710] [SWS Dcm 01711] _ _ _ _ [SWS Dcm 01712] [SWS Dcm 01713] _ _ _ _ [SWS Dcm 01714] [SWS Dcm 01715] _ _ _ _ [SWS Dcm 01716] [SWS Dcm 01717] _ _ _ _ [SWS Dcm 01718] [SWS Dcm 01719] _ _ _ _ [SWS Dcm 01720] [SWS Dcm 01721] _ _ _ _ [SWS Dcm 01722] [SWS Dcm 01723] _ _ _ _ [SWS Dcm 01724] [SWS Dcm 01725] _ _ _ _ [SWS Dcm 01726] [SWS Dcm 01727] _ _ _ _ [SWS Dcm 01728] [SWS Dcm 01729] _ _ _ _ [SWS Dcm 01730] [SWS Dcm 01731] _ _ _ _ [SWS Dcm 01732] [SWS Dcm 01733] _ _ _ _ [SWS Dcm 01734] [SWS Dcm 01735] _ _ _ _ [SWS Dcm 01736] [SWS Dcm 01737] _ _ _ _ [SWS Dcm 01738] [SWS Dcm 01739] _ _ _ _ [SWS Dcm 01740] [SWS Dcm 01741] _ _ _ _ [SWS Dcm 01742] [SWS Dcm 01743] _ _ _ _ [SWS Dcm 01744] [SWS Dcm 01745] _ _ _ _ [SWS Dcm 01746] [SWS Dcm 01747] _ _ _ _ [SWS Dcm 01748] [SWS Dcm 01749] _ _ _ _ [SWS Dcm 01750] [SWS Dcm 01751] _ _ _ _ [SWS Dcm 01752] [SWS Dcm 01753] _ _ _ _ |
| [SRS BSW 00003] _ _ | All software modules shall provide version and identification information                                          | [SWS Dcm 00065] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS BSW 00101] _ _ | The Basic Software Module shall be able to initialize variables and hardware in a separate initialization function | [SWS Dcm 00033] [SWS Dcm 00034] _ _ _ _ [SWS Dcm 00035] [SWS Dcm 00037] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS BSW 00337] _ _ | Classification of development errors                                                                               | [SWS Dcm 00040] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS BSW 00369] _ _ | All AUTOSAR Basic Software Modules shall not return specific development error codes via the API                   | [SWS Dcm 00044] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS BSW 00373] _ _ | The main processing function of each AUTOSAR Basic Software Module shall be named according the defined convention | [SWS Dcm 00053] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS BSW 00407] _ _ | Each BSW module shall provide a function to read out the version information of a dedicated module implementation  | [SWS Dcm 00065] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS BSW 00424] _ _ | BSW module main processing functions shall not be allowed to enter a wait state                                    | [SWS Dcm 00053] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Requirement
Description
Satisfied by
[RS_Diag_04271]
Support of Transmit Certificate
[SWS_Dcm_01682] [SWS_Dcm_01683]
[RS_Diag_04272]
Support of secure data coding
[SWS_Dcm_01684] [SWS_Dcm_01685]
[SWS_Dcm_01686] [SWS_Dcm_01687]
[SWS_Dcm_01688] [SWS_Dcm_01689]
[SWS_Dcm_01690] [SWS_Dcm_01691]
[SWS_Dcm_01692] [SWS_Dcm_01693]
[SWS_Dcm_01694] [SWS_Dcm_01695]
[RS_Diag_04275]
Support of UDS service 0x22 Read
DataByIdentifier
[SWS_Dcm_00484] [SWS_Dcm_01335]
[RS_Ids_00810]
Basic SW security events
[SWS_Dcm_01589] [SWS_Dcm_01590]
[SWS_Dcm_01702] [SWS_Dcm_01703]
[SWS_Dcm_01704] [SWS_Dcm_01705]
[SWS_Dcm_01706] [SWS_Dcm_01707]
[SWS_Dcm_01708] [SWS_Dcm_01709]
[SWS_Dcm_01710] [SWS_Dcm_01711]
[SWS_Dcm_01712] [SWS_Dcm_01713]
[SWS_Dcm_01714] [SWS_Dcm_01715]
[SWS_Dcm_01716] [SWS_Dcm_01717]
[SWS_Dcm_01718] [SWS_Dcm_01719]
[SWS_Dcm_01720] [SWS_Dcm_01721]
[SWS_Dcm_01722] [SWS_Dcm_01723]
[SWS_Dcm_01724] [SWS_Dcm_01725]
[SWS_Dcm_01726] [SWS_Dcm_01727]
[SWS_Dcm_01728] [SWS_Dcm_01729]
[SWS_Dcm_01730] [SWS_Dcm_01731]
[SWS_Dcm_01732] [SWS_Dcm_01733]
[SWS_Dcm_01734] [SWS_Dcm_01735]
[SWS_Dcm_01736] [SWS_Dcm_01737]
[SWS_Dcm_01738] [SWS_Dcm_01739]
[SWS_Dcm_01740] [SWS_Dcm_01741]
[SWS_Dcm_01742] [SWS_Dcm_01743]
[SWS_Dcm_01744] [SWS_Dcm_01745]
[SWS_Dcm_01746] [SWS_Dcm_01747]
[SWS_Dcm_01748] [SWS_Dcm_01749]
[SWS_Dcm_01750] [SWS_Dcm_01751]
[SWS_Dcm_01752] [SWS_Dcm_01753]
[SRS_BSW_00003]
All software modules shall provide
version and identification information
[SWS_Dcm_00065]
[SRS_BSW_00101]
The Basic Software Module shall be
able to initialize variables and
hardware in a separate initialization
function
[SWS_Dcm_00033] [SWS_Dcm_00034]
[SWS_Dcm_00035] [SWS_Dcm_00037]
[SRS_BSW_00337]
Classification of development errors
[SWS_Dcm_00040]
[SRS_BSW_00369]
All AUTOSAR Basic Software
Modules shall not return specific
development error codes via the API
[SWS_Dcm_00044]
[SRS_BSW_00373]
The main processing function of each
AUTOSAR Basic Software Module
shall be named according the defined
convention
[SWS_Dcm_00053]
[SRS_BSW_00407]
Each BSW module shall provide a
function to read out the version
information of a dedicated module
implementation
[SWS_Dcm_00065]
[SRS_BSW_00424]
BSW module main processing
functions shall not be allowed to enter
a wait state
[SWS_Dcm_00053]
▽
41 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager

<!-- page 42 -->

| Requirement         | Description                                                 | Satisfied by        |
| ------------------- | ----------------------------------------------------------- | ------------------- |
| [SRS BSW 00438] _ _ | Configuration data shall be defined in a structure          | [SWS Dcm 00037] _ _ |
| [SRS BSW 00452] _ _ | Classification of runtime errors                            | [SWS Dcm 01416] _ _ |
| [SRS BSW 00482] _ _ | Get version information function shall follow a naming rule | [SWS Dcm 00065] _ _ |

Specification of Diagnostic Communication
Manager
AUTOSAR CP R25-11
△
Requirement
Description
Satisfied by
[SRS_BSW_00438]
Configuration data shall be defined in
a structure
[SWS_Dcm_00037]
[SRS_BSW_00452]
Classification of runtime errors
[SWS_Dcm_01416]
[SRS_BSW_00482]
Get version information function shall
follow a naming rule
[SWS_Dcm_00065]
Table 6.1: Requirements Tracing
42 of 802
Document ID 18: AUTOSAR_CP_SWS_DiagnosticCommunicationManager
