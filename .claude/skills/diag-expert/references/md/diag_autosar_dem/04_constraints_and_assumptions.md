---
source: AUTOSAR_SWS_DiagnosticEventManager.pdf
doc_short: DEM R4.2.2
category: autosar
chapter: 4
title: 4 Constraints and assumptions
pages: 24-25
generated: 2026-06-12
---

# 4 Constraints and assumptions

[Original PDF pages 24-25]


<!-- page 24 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Constraints and assumptions
Some of the synchronous API calls deﬁned within the Dem might take variable time to
complete. Thus, this variable time must be considered in the system conﬁguration.
[SWS_Dem_00126] ⌈There shall only be one Dem module available per ECU.
⌋(SRS_Diag_04002)
The Dem can have multiple different sections of event memory. The mapping of a
DTC to the respective section is done with the parameter DTC Origin. A speciﬁc ECU’s
Dem is only accessible by software components located inside the same ECU.
4.1
Limitations
Timing constrains have to be considered for the whole ECU. If there are explicit needs
for faster responses from the Dem than the Dem basic cycle time, special measures
have to be implemented, that are not speciﬁed in this AUTOSAR document. This is
especially the case in ECUs with many events.
Callbacks for Event and DTCStatusChange are not deterministic in rare cases, where-
fore it shall not be used for safety-relevant use-cases. Consider the general statement
in ISO-14229-1[1] that it is not recommended to link the DTC status with failsafe strate-
gies.
The handling of infrastructure errors reported by the RTE during Dem <=> SW-C in-
teractions is missing from the SWS and might have to be taken into account by imple-
menters if they need it.
The Dem is able to support additional event memories (permanent memory, mirror
memory and used deﬁned memory), but the speciﬁc event memory processing is
not deﬁned in detail.
Some details on the interaction between Dem and speciﬁc emission-related SW-C are
not speciﬁed in this speciﬁcation, since they are dependent on the SW-C implementa-
tion. The following functionality is not deﬁned:
• Malfunction Indicator Lamp (MIL)-activation (MIL handler interaction to Dem, MIL-
bulb check, readiness blinking, blinking in case of catalyst damaging misﬁre, etc.)
• misﬁre fault handling (debouncing over all cylinders, ﬁltering single / multiple mis-
ﬁre faults)
• support of similar conditions for the speciﬁc healing of misﬁre and fuel system
faults
Note: For OBD2, it is required that misﬁre and fuel system fault shall only be healed
(yielding leaving Service $07) under the similar conditions as they have been detected.
The "similarity" is derived from a "window" spanned by ranges on engine speed, engine
load and temperature conditions being present at the time of fault detection.
24 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 25 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
For the handling of similar conditions it is assumed that the SW-C modules of misﬁre
detection / fuelsystem diagnostics carry out the necessary computations themselves.
That is, it is not globally solved within the Dem.
However, based on speciﬁc interface requirements of the respective misﬁre detection
/ fuelsystem diagnostics this may result in an extension of the Dem. Any further im-
plementations on that need to be deﬁned for a particular engine control unit project
depending on the diagnostics and the Dem implementation.
The DTCStoredDataRecordNumber (absolute freeze frame record addressing func-
tionality) is limited to 0x00 (OBD freeze frame, refer to subsubsection 7.10.2.2).
The structure of a speciﬁc extended data record identiﬁed by its record number is
unique per ECU.
The Dcm may lock the event memory update (refer to [SWS_Dem_00270]) while
processing the “read diagnostic data” service, due to architectural design.
This speciﬁcation covers a subset of SAE J1939 related diagnostic requirements (see
Table 1: Supported DMx messages in [7, SWS J1939 Dcm]). The SPN Conversion
Method is limited to Version 4 (CM = 0).
Post build time loadable conﬁguration is not supported by the Dem conﬁguration model
and respective parameter set.
AUTOSAR only supports user deﬁned memories with IDs from 0x10 to 0xFF as pro-
posed to ISO 14229:1[1] by AUTOSAR.
4.2
Applicability to car domains
The Dem is designed to fulﬁll the design demands for ECUs with OBD requirements as
well as for ECUs without OBD requirements. The immediate domains of applicability
are currently body, chassis and powertrain ECUs. However, there is no reason why the
Dem cannot be used to implement ECUs for other car domains like infotainment.
25 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager
