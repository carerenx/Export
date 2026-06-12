---
source: AUTOSAR_SWS_DiagnosticEventManager.pdf
doc_short: DEM R4.2.2
category: autosar
chapter: 6
title: 6 Requirements traceability
pages: 30-43
generated: 2026-06-12
---

# 6 Requirements traceability

[Original PDF pages 30-43]


<!-- page 30 -->

| Requirement         | Description                                                                                                                                    | Satisfied by                                                |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| [SRS BSW 00005] _ _ | Modules of the µC Abstraction Layer (MCAL) may not have hard coded horizontal interfaces                                                       | [SWS Dem 00999] _ _                                         |
| [SRS BSW 00101] _ _ | The Basic Software Module shall be able to initialize variables and hardware in a separate initialization function                             | [SWS Dem 00181] [SWS Dem 00340] _ _ _ _ [SWS Dem 00550] _ _ |
| [SRS BSW 00161] _ _ | The AUTOSAR Basic Software shall provide a microcontroller abstraction layer which provides a standardized interface to higher software layers | [SWS Dem 00999] _ _                                         |
| [SRS BSW 00162] _ _ | The AUTOSAR Basic Software shall provide a hardware abstraction layer                                                                          | [SWS Dem 00999] _ _                                         |
| [SRS BSW 00164] _ _ | The Implementation of interrupt service routines shall be done by the Operating System, complex drivers or modules                             | [SWS Dem 00999] _ _                                         |
| [SRS BSW 00168] _ _ | SW components shall be tested by a function defined in a common API in the Basis-SW                                                            | [SWS Dem 00999] _ _                                         |
| [SRS BSW 00170] _ _ | The AUTOSAR SW Components shall provide information about their dependency from faults, signal qualities, driver demands                       | [SWS Dem 00999] _ _                                         |
| [SRS BSW 00171] _ _ | Optional functionality of a Basic-SW component that is not required in the ECU shall be configurable at pre-compile-time                       | [SWS Dem 00255] [SWS Dem 00579] _ _ _ _ [SWS Dem 00999] _ _ |
| [SRS BSW 00301] _ _ | All AUTOSAR Basic Software Modules shall only import the necessary information                                                                 | [SWS Dem 00176] _ _                                         |
| [SRS BSW 00324] _ _ | No description                                                                                                                                 | [SWS Dem 00999] _ _                                         |
| [SRS BSW 00326] _ _ | No description                                                                                                                                 | [SWS Dem 00999] _ _                                         |
| [SRS BSW 00327] _ _ | Error values naming convention                                                                                                                 | [SWS Dem 00999] _ _                                         |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirements traceability
The following table references the requirements speciﬁed in [11] as well as [12] and
links to the fulﬁllment of these.
Requirement
Description
Satisﬁed by
[SRS_BSW_00005]
Modules of the µC
Abstraction Layer (MCAL)
may not have hard coded
horizontal interfaces
[SWS_Dem_00999]
[SRS_BSW_00101]
The Basic Software Module
shall be able to initialize
variables and hardware in a
separate initialization
function
[SWS_Dem_00181] [SWS_Dem_00340]
[SWS_Dem_00550]
[SRS_BSW_00161]
The AUTOSAR Basic
Software shall provide a
microcontroller abstraction
layer which provides a
standardized interface to
higher software layers
[SWS_Dem_00999]
[SRS_BSW_00162]
The AUTOSAR Basic
Software shall provide a
hardware abstraction layer
[SWS_Dem_00999]
[SRS_BSW_00164]
The Implementation of
interrupt service routines
shall be done by the
Operating System, complex
drivers or modules
[SWS_Dem_00999]
[SRS_BSW_00168]
SW components shall be
tested by a function deﬁned
in a common API in the
Basis-SW
[SWS_Dem_00999]
[SRS_BSW_00170]
The AUTOSAR SW
Components shall provide
information about their
dependency from faults,
signal qualities, driver
demands
[SWS_Dem_00999]
[SRS_BSW_00171]
Optional functionality of a
Basic-SW component that
is not required in the ECU
shall be conﬁgurable at
pre-compile-time
[SWS_Dem_00255] [SWS_Dem_00579]
[SWS_Dem_00999]
[SRS_BSW_00301]
All AUTOSAR Basic
Software Modules shall
only import the necessary
information
[SWS_Dem_00176]
[SRS_BSW_00324]
No description
[SWS_Dem_00999]
[SRS_BSW_00326]
No description
[SWS_Dem_00999]
[SRS_BSW_00327]
Error values naming
convention
[SWS_Dem_00999]
30 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 31 -->

| Requirement         | Description                                                                                                                                    | Satisfied by                                                                                                                                |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| [SRS BSW 00331] _ _ | All Basic Software Modules shall strictly separate error and status information                                                                | [SWS Dem 00999] _ _                                                                                                                         |
| [SRS BSW 00334] _ _ | All Basic Software Modules shall provide an XML file that contains the meta data                                                               | [SWS Dem 00267] [SWS Dem 00268] _ _ _ _                                                                                                     |
| [SRS BSW 00336] _ _ | Basic SW module shall be able to shutdown                                                                                                      | [SWS Dem 00102] [SWS Dem 00182] _ _ _ _ [SWS Dem 00341] _ _                                                                                 |
| [SRS BSW 00337] _ _ | Classification of development errors                                                                                                           | [SWS Dem 00999] _ _                                                                                                                         |
| [SRS BSW 00338] _ _ | No description                                                                                                                                 | [SWS Dem 00999] _ _                                                                                                                         |
| [SRS BSW 00339] _ _ | Reporting of production relevant error status                                                                                                  | [SWS Dem 00107] [SWS Dem 00167] _ _ _ _ [SWS Dem 00207] [SWS Dem 00851] _ _ _ _ [SWS Dem 00852] [SWS Dem 00999] _ _ _ _ [SWS Dem 01079] _ _ |
| [SRS BSW 00341] _ _ | Module documentation shall contains all needed informations                                                                                    | [SWS Dem 00999] _ _                                                                                                                         |
| [SRS BSW 00345] _ _ | BSW Modules shall support pre-compile configuration                                                                                            | [SWS Dem 00267] [SWS Dem 00268] _ _ _ _                                                                                                     |
| [SRS BSW 00347] _ _ | A Naming seperation of different instances of BSW drivers shall be in place                                                                    | [SWS Dem 00999] _ _                                                                                                                         |
| [SRS BSW 00348] _ _ | All AUTOSAR standard types and constants shall be placed and organized in a standard type header file                                          | [SWS Dem 00999] _ _                                                                                                                         |
| [SRS BSW 00350] _ _ | All AUTOSAR Basic Software Modules shall apply a specific naming rule for enabling/disabling the detection and reporting of development errors | [SWS Dem 00999] _ _                                                                                                                         |
| [SRS BSW 00353] _ _ | All integer type definitions of target and compiler specific scope shall be placed and organized in a single type header                       | [SWS Dem 00999] _ _                                                                                                                         |
| [SRS BSW 00357] _ _ | For success/failure of an API call a standard return type shall be defined                                                                     | [SWS Dem 00999] _ _                                                                                                                         |
| [SRS BSW 00359] _ _ | All AUTOSAR Basic Software Modules callback functions shall avoid return types other than void if possible                                     | [SWS Dem 00999] _ _                                                                                                                         |
| [SRS BSW 00360] _ _ | AUTOSAR Basic Software Modules callback functions are allowed to have parameters                                                               | [SWS Dem 00999] _ _                                                                                                                         |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SRS_BSW_00331]
All Basic Software Modules
shall strictly separate error
and status information
[SWS_Dem_00999]
[SRS_BSW_00334]
All Basic Software Modules
shall provide an XML ﬁle
that contains the meta data
[SWS_Dem_00267] [SWS_Dem_00268]
[SRS_BSW_00336]
Basic SW module shall be
able to shutdown
[SWS_Dem_00102] [SWS_Dem_00182]
[SWS_Dem_00341]
[SRS_BSW_00337]
Classiﬁcation of
development errors
[SWS_Dem_00999]
[SRS_BSW_00338]
No description
[SWS_Dem_00999]
[SRS_BSW_00339]
Reporting of production
relevant error status
[SWS_Dem_00107] [SWS_Dem_00167]
[SWS_Dem_00207] [SWS_Dem_00851]
[SWS_Dem_00852] [SWS_Dem_00999]
[SWS_Dem_01079]
[SRS_BSW_00341]
Module documentation
shall contains all needed
informations
[SWS_Dem_00999]
[SRS_BSW_00345]
BSW Modules shall
support pre-compile
conﬁguration
[SWS_Dem_00267] [SWS_Dem_00268]
[SRS_BSW_00347]
A Naming seperation of
different instances of BSW
drivers shall be in place
[SWS_Dem_00999]
[SRS_BSW_00348]
All AUTOSAR standard
types and constants shall
be placed and organized in
a standard type header ﬁle
[SWS_Dem_00999]
[SRS_BSW_00350]
All AUTOSAR Basic
Software Modules shall
apply a speciﬁc naming
rule for enabling/disabling
the detection and reporting
of development errors
[SWS_Dem_00999]
[SRS_BSW_00353]
All integer type deﬁnitions
of target and compiler
speciﬁc scope shall be
placed and organized in a
single type header
[SWS_Dem_00999]
[SRS_BSW_00357]
For success/failure of an
API call a standard return
type shall be deﬁned
[SWS_Dem_00999]
[SRS_BSW_00359]
All AUTOSAR Basic
Software Modules callback
functions shall avoid return
types other than void if
possible
[SWS_Dem_00999]
[SRS_BSW_00360]
AUTOSAR Basic Software
Modules callback functions
are allowed to have
parameters
[SWS_Dem_00999]
31 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 32 -->

| Requirement         | Description                                                                                                                                                    | Satisfied by                            |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| [SRS BSW 00361] _ _ | All mappings of not standardized keywords of compiler specific scope shall be placed and organized in a compiler specific type and keyword header              | [SWS Dem 00999] _ _                     |
| [SRS BSW 00369] _ _ | All AUTOSAR Basic Software Modules shall not return specific development error codes via the API                                                               | [SWS Dem 00999] _ _                     |
| [SRS BSW 00374] _ _ | All Basic Software Modules shall provide a readable module vendor identification                                                                               | [SWS Dem 00999] _ _                     |
| [SRS BSW 00375] _ _ | Basic Software Modules shall report wake-up reasons                                                                                                            | [SWS Dem 00999] _ _                     |
| [SRS BSW 00379] _ _ | All software modules shall provide a module identifier in the header file and in the module XML description file.                                              | [SWS Dem 00999] _ _                     |
| [SRS BSW 00382] _ _ | No description                                                                                                                                                 | [SWS Dem 00999] _ _                     |
| [SRS BSW 00387] _ _ | No description                                                                                                                                                 | [SWS Dem 00999] _ _                     |
| [SRS BSW 00396] _ _ | The Basic Software Module specifications shall specify the supported configuration classes for changing values and multiplicities for each parameter/container | [SWS Dem 00267] [SWS Dem 00268] _ _ _ _ |
| [SRS BSW 00397] _ _ | The configuration parameters in pre-compile time are fixed before compilation starts                                                                           | [SWS Dem 00267] [SWS Dem 00268] _ _ _ _ |
| [SRS BSW 00398] _ _ | The link-time configuration is achieved on object code basis in the stage after compiling and before linking                                                   | [SWS Dem 00267] [SWS Dem 00268] _ _ _ _ |
| [SRS BSW 00399] _ _ | Parameter-sets shall be located in a separate segment and shall be loaded after the code                                                                       | [SWS Dem 00267] [SWS Dem 00268] _ _ _ _ |
| [SRS BSW 00400] _ _ | Parameter shall be selected from multiple sets of parameters after code has been loaded and started                                                            | [SWS Dem 00267] [SWS Dem 00268] _ _ _ _ |
| [SRS BSW 00401] _ _ | Documentation of multiple instances of configuration parameters shall be available                                                                             | [SWS Dem 00267] [SWS Dem 00268] _ _ _ _ |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SRS_BSW_00361]
All mappings of not
standardized keywords of
compiler speciﬁc scope
shall be placed and
organized in a compiler
speciﬁc type and keyword
header
[SWS_Dem_00999]
[SRS_BSW_00369]
All AUTOSAR Basic
Software Modules shall not
return speciﬁc development
error codes via the API
[SWS_Dem_00999]
[SRS_BSW_00374]
All Basic Software Modules
shall provide a readable
module vendor
identiﬁcation
[SWS_Dem_00999]
[SRS_BSW_00375]
Basic Software Modules
shall report wake-up
reasons
[SWS_Dem_00999]
[SRS_BSW_00379]
All software modules shall
provide a module identiﬁer
in the header ﬁle and in the
module XML description
ﬁle.
[SWS_Dem_00999]
[SRS_BSW_00382]
No description
[SWS_Dem_00999]
[SRS_BSW_00387]
No description
[SWS_Dem_00999]
[SRS_BSW_00396]
The Basic Software Module
speciﬁcations shall specify
the supported conﬁguration
classes for changing values
and multiplicities for each
parameter/container
[SWS_Dem_00267] [SWS_Dem_00268]
[SRS_BSW_00397]
The conﬁguration
parameters in pre-compile
time are ﬁxed before
compilation starts
[SWS_Dem_00267] [SWS_Dem_00268]
[SRS_BSW_00398]
The link-time conﬁguration
is achieved on object code
basis in the stage after
compiling and before
linking
[SWS_Dem_00267] [SWS_Dem_00268]
[SRS_BSW_00399]
Parameter-sets shall be
located in a separate
segment and shall be
loaded after the code
[SWS_Dem_00267] [SWS_Dem_00268]
[SRS_BSW_00400]
Parameter shall be
selected from multiple sets
of parameters after code
has been loaded and
started
[SWS_Dem_00267] [SWS_Dem_00268]
[SRS_BSW_00401]
Documentation of multiple
instances of conﬁguration
parameters shall be
available
[SWS_Dem_00267] [SWS_Dem_00268]
32 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 33 -->

| Requirement          | Description                                                                                                                                    | Satisfied by                                                                                                                                                                                            |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [SRS BSW 00402] _ _  | Each module shall provide version information                                                                                                  | [SWS Dem 00177] _ _                                                                                                                                                                                     |
| [SRS BSW 00404] _ _  | BSW Modules shall support post-build configuration                                                                                             | [SWS Dem 00267] [SWS Dem 00268] _ _ _ _                                                                                                                                                                 |
| [SRS BSW 00405] _ _  | BSW Modules shall support multiple configuration sets                                                                                          | [SWS Dem 00267] [SWS Dem 00268] _ _ _ _                                                                                                                                                                 |
| [SRS BSW 00406] _ _  | A static status variable denoting if a BSW module is initialized shall be initialized with value 0 before any APIs of the BSW module is called | [SWS Dem 00124] [SWS Dem 00169] _ _ _ _ [SWS Dem 00364] [SWS Dem 01112] _ _ _ _                                                                                                                         |
| [SRS BSW 00407] _ _  | Each BSW module shall provide a function to read out the version information of a dedicated module implementation                              | [SWS Dem 00177] _ _                                                                                                                                                                                     |
| [SRS BSW 00417] _ _  | Software which is not part of the SW-C shall report error events only after the DEM is fully operational.                                      | [SWS Dem 00107] _ _                                                                                                                                                                                     |
| [SRS BSW 00433] _ _  | Main processing functions are only allowed to be called from task bodies provided by the BSW Scheduler                                         | [SWS Dem 00999] _ _                                                                                                                                                                                     |
| [SRS BSW 00434] _ _  | No description                                                                                                                                 | [SWS Dem 00999] _ _                                                                                                                                                                                     |
| [SRS BSW 00447] _ _  | Standardizing Include file structure of BSW Modules Implementing Autosar Service                                                               | [SWS Dem 00151] _ _                                                                                                                                                                                     |
| [SRS Diag 04000] _ _ | The DEM and DCM shall support the Diagnostic Standard UDS (ISO14229-1)                                                                         | [SWS Dem 00013] [SWS Dem 00061] _ _ _ _ [SWS Dem 00080] [SWS Dem 00645] _ _ _ _                                                                                                                         |
| [SRS Diag 04001] _ _ | The DEM and DCM shall support the Diagnostic Standard OBD (ISO15031-5)                                                                         | [SWS Dem 00299] [SWS Dem 00359] _ _ _ _ [SWS Dem 00645] [SWS Dem 00697] _ _ _ _ [SWS Dem 00745] [SWS Dem 00753] _ _ _ _ [SWS Dem 00763] [SWS Dem 01076] _ _ _ _ [SWS Dem 01077] [SWS Dem 01092] _ _ _ _ |
| [SRS Diag 04002] _ _ | The Diagnostic event (fault) management shall be established as Basic SW Module                                                                | [SWS Dem 00126] _ _                                                                                                                                                                                     |
| [SRS Diag 04005] _ _ | The DCM shall manage Security Access level handling                                                                                            | [SWS Dem 00999] _ _                                                                                                                                                                                     |
| [SRS Diag 04006] _ _ | Session handling is managed by DCM                                                                                                             | [SWS Dem 00999] _ _                                                                                                                                                                                     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SRS_BSW_00402]
Each module shall provide
version information
[SWS_Dem_00177]
[SRS_BSW_00404]
BSW Modules shall
support post-build
conﬁguration
[SWS_Dem_00267] [SWS_Dem_00268]
[SRS_BSW_00405]
BSW Modules shall
support multiple
conﬁguration sets
[SWS_Dem_00267] [SWS_Dem_00268]
[SRS_BSW_00406]
A static status variable
denoting if a BSW module
is initialized shall be
initialized with value 0
before any APIs of the
BSW module is called
[SWS_Dem_00124] [SWS_Dem_00169]
[SWS_Dem_00364] [SWS_Dem_01112]
[SRS_BSW_00407]
Each BSW module shall
provide a function to read
out the version information
of a dedicated module
implementation
[SWS_Dem_00177]
[SRS_BSW_00417]
Software which is not part
of the SW-C shall report
error events only after the
DEM is fully operational.
[SWS_Dem_00107]
[SRS_BSW_00433]
Main processing functions
are only allowed to be
called from task bodies
provided by the BSW
Scheduler
[SWS_Dem_00999]
[SRS_BSW_00434]
No description
[SWS_Dem_00999]
[SRS_BSW_00447]
Standardizing Include ﬁle
structure of BSW Modules
Implementing Autosar
Service
[SWS_Dem_00151]
[SRS_Diag_04000]
The DEM and DCM shall
support the Diagnostic
Standard UDS
(ISO14229-1)
[SWS_Dem_00013] [SWS_Dem_00061]
[SWS_Dem_00080] [SWS_Dem_00645]
[SRS_Diag_04001]
The DEM and DCM shall
support the Diagnostic
Standard OBD
(ISO15031-5)
[SWS_Dem_00299] [SWS_Dem_00359]
[SWS_Dem_00645] [SWS_Dem_00697]
[SWS_Dem_00745] [SWS_Dem_00753]
[SWS_Dem_00763] [SWS_Dem_01076]
[SWS_Dem_01077] [SWS_Dem_01092]
[SRS_Diag_04002]
The Diagnostic event (fault)
management shall be
established as Basic SW
Module
[SWS_Dem_00126]
[SRS_Diag_04005]
The DCM shall manage
Security Access level
handling
[SWS_Dem_00999]
[SRS_Diag_04006]
Session handling is
managed by DCM
[SWS_Dem_00999]
33 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 34 -->

| Requirement          | Description                                                                                                                                                      | Satisfied by                                                                                                                                                                                                                                                                                                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [SRS Diag 04007] _ _ | The DCM shall provide a diagnostic service handling for the SW-Components which are using the DCM                                                                | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                 |
| [SRS Diag 04010] _ _ | The DEM module and DCM module shall ensure interaction in order to fulfill ISO 14229-1 and ISO 15031-5                                                           | [SWS Dem 00060] [SWS Dem 00079] _ _ _ _ [SWS Dem 00172] [SWS Dem 00204] _ _ _ _ [SWS Dem 00210] [SWS Dem 00216] _ _ _ _ [SWS Dem 00228] [SWS Dem 00264] _ _ _ _ [SWS Dem 00277] [SWS Dem 00415] _ _ _ _ [SWS Dem 00417] [SWS Dem 00439] _ _ _ _ [SWS Dem 00584] [SWS Dem 00645] _ _ _ _ [SWS Dem 00657] [SWS Dem 00671] _ _ _ _ [SWS Dem 00827] _ _ |
| [SRS Diag 04015] _ _ | The DCM shall support timing handling according to ISO15765-3                                                                                                    | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                 |
| [SRS Diag 04016] _ _ | The DCM shall support "Busy handling" by sending a negative response 0x78                                                                                        | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                 |
| [SRS Diag 04019] _ _ | The DCM shall confirm transmitting if complete to continue processing                                                                                            | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                 |
| [SRS Diag 04020] _ _ | DCM shall suppress responses to diagnostic tool requests                                                                                                         | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                 |
| [SRS Diag 04021] _ _ | The DCM shall support the handling of different diagnostic sessions in parallel                                                                                  | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                 |
| [SRS Diag 04024] _ _ | The DCM module shall be able to access and handle specific data elements and data element groups if requested by an external scan tool                           | [SWS Dem 00479] [SWS Dem 01194] _ _ _ _                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04030] _ _ | The DEM shall provide an interface via the RTE to monitoring SW components for reporting and processing diagnostic test results                                  | [SWS Dem 00331] [SWS Dem 00608] _ _ _ _ [SWS Dem 00744] [SWS Dem 00756] _ _ _ _ [SWS Dem 00759] [SWS Dem 00850] _ _ _ _                                                                                                                                                                                                                             |
| [SRS Diag 04031] _ _ | The DEM shall notify the Function Inhibition Manager (FIM) upon changes of the event status in order to process them according to the SW components dependencies | [SWS Dem 00029] [SWS Dem 01189] _ _ _ _                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04032] _ _ | Different diagnostic addresses shall be supported by multiple (physical) channels                                                                                | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                 |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SRS_Diag_04007]
The DCM shall provide a
diagnostic service handling
for the SW-Components
which are using the DCM
[SWS_Dem_00999]
[SRS_Diag_04010]
The DEM module and
DCM module shall ensure
interaction in order to fulﬁll
ISO 14229-1 and ISO
15031-5
[SWS_Dem_00060] [SWS_Dem_00079]
[SWS_Dem_00172] [SWS_Dem_00204]
[SWS_Dem_00210] [SWS_Dem_00216]
[SWS_Dem_00228] [SWS_Dem_00264]
[SWS_Dem_00277] [SWS_Dem_00415]
[SWS_Dem_00417] [SWS_Dem_00439]
[SWS_Dem_00584] [SWS_Dem_00645]
[SWS_Dem_00657] [SWS_Dem_00671]
[SWS_Dem_00827]
[SRS_Diag_04015]
The DCM shall support
timing handling according
to ISO15765-3
[SWS_Dem_00999]
[SRS_Diag_04016]
The DCM shall support
"Busy handling" by sending
a negative response 0x78
[SWS_Dem_00999]
[SRS_Diag_04019]
The DCM shall conﬁrm
transmitting if complete to
continue processing
[SWS_Dem_00999]
[SRS_Diag_04020]
DCM shall suppress
responses to diagnostic
tool requests
[SWS_Dem_00999]
[SRS_Diag_04021]
The DCM shall support the
handling of different
diagnostic sessions in
parallel
[SWS_Dem_00999]
[SRS_Diag_04024]
The DCM module shall be
able to access and handle
speciﬁc data elements and
data element groups if
requested by an external
scan tool
[SWS_Dem_00479] [SWS_Dem_01194]
[SRS_Diag_04030]
The DEM shall provide an
interface via the RTE to
monitoring SW
components for reporting
and processing diagnostic
test results
[SWS_Dem_00331] [SWS_Dem_00608]
[SWS_Dem_00744] [SWS_Dem_00756]
[SWS_Dem_00759] [SWS_Dem_00850]
[SRS_Diag_04031]
The DEM shall notify the
Function Inhibition
Manager (FIM) upon
changes of the event status
in order to process them
according to the SW
components dependencies
[SWS_Dem_00029] [SWS_Dem_01189]
[SRS_Diag_04032]
Different diagnostic
addresses shall be
supported by multiple
(physical) channels
[SWS_Dem_00999]
34 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 35 -->

| Requirement          | Description                                                                                                                                               | Satisfied by                                                                                                                                                                                                                                                                                                                    |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [SRS Diag 04033] _ _ | The DCM shall support the upload/download services for reading/writing data in an ECU in an extended and manufacturer specific diagnostic session         | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04036] _ _ | The DCM shall check the format of diagnostic service                                                                                                      | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04057] _ _ | The DEM shall support a classification of events for series production, OBD and expert usage                                                              | [SWS Dem 00057] [SWS Dem 00518] _ _ _ _ [SWS Dem 00593] [SWS Dem 00649] _ _ _ _ [SWS Dem 00906] _ _                                                                                                                                                                                                                             |
| [SRS Diag 04058] _ _ | The DCM module shall be able to access different event memories provided by the DEM module                                                                | [SWS Dem 00171] _ _                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04059] _ _ | The DCM and DEM shall support the configuration of timing parameters                                                                                      | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04061] _ _ | The DEM shall provide mechanisms to distinguish between the reported fault of different applications and basic software modules                           | [SWS Dem 00153] [SWS Dem 00602] _ _ _ _ [SWS Dem 00616] [SWS Dem 00621] _ _ _ _ [SWS Dem 00745] [SWS Dem 01092] _ _ _ _                                                                                                                                                                                                         |
| [SRS Diag 04063] _ _ | The DEM module shall process a dedicated event identifier (EventId) for each monitoring path to support an autonomous handling of different events/faults | [SWS Dem 00153] [SWS Dem 00154] _ _ _ _                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04064] _ _ | The DEM shall support buffers of scalable sizes for the storage of the events, status information and environmental data                                  | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04065] _ _ | The DEM and DCM shall be able to remove a specific event or event groups from the configured event memory                                                 | [SWS Dem 00009] [SWS Dem 00077] _ _ _ _ [SWS Dem 00569] [SWS Dem 00570] _ _ _ _ [SWS Dem 00571] [SWS Dem 00572] _ _ _ _ [SWS Dem 00573] [SWS Dem 00661] _ _ _ _ [SWS Dem 00662] [SWS Dem 00663] _ _ _ _ [SWS Dem 00664] [SWS Dem 01057] _ _ _ _ [SWS Dem 01059] [SWS Dem 01061] _ _ _ _ [SWS Dem 01075] [SWS Dem 01185] _ _ _ _ |
| [SRS Diag 04066] _ _ | The DEM module shall provide different event memories which have to be configurable per event                                                             | [SWS Dem 00010] [SWS Dem 00162] _ _ _ _ [SWS Dem 00212] [SWS Dem 00236] _ _ _ _ [SWS Dem 00238] [SWS Dem 00239] _ _ _ _ [SWS Dem 00240] [SWS Dem 00241] _ _ _ _ [SWS Dem 00548] _ _                                                                                                                                             |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SRS_Diag_04033]
The DCM shall support the
upload/download services
for reading/writing data in
an ECU in an extended and
manufacturer speciﬁc
diagnostic session
[SWS_Dem_00999]
[SRS_Diag_04036]
The DCM shall check the
format of diagnostic service
[SWS_Dem_00999]
[SRS_Diag_04057]
The DEM shall support a
classiﬁcation of events for
series production, OBD
and expert usage
[SWS_Dem_00057] [SWS_Dem_00518]
[SWS_Dem_00593] [SWS_Dem_00649]
[SWS_Dem_00906]
[SRS_Diag_04058]
The DCM module shall be
able to access different
event memories provided
by the DEM module
[SWS_Dem_00171]
[SRS_Diag_04059]
The DCM and DEM shall
support the conﬁguration of
timing parameters
[SWS_Dem_00999]
[SRS_Diag_04061]
The DEM shall provide
mechanisms to distinguish
between the reported fault
of different applications and
basic software modules
[SWS_Dem_00153] [SWS_Dem_00602]
[SWS_Dem_00616] [SWS_Dem_00621]
[SWS_Dem_00745] [SWS_Dem_01092]
[SRS_Diag_04063]
The DEM module shall
process a dedicated event
identiﬁer (EventId) for each
monitoring path to support
an autonomous handling of
different events/faults
[SWS_Dem_00153] [SWS_Dem_00154]
[SRS_Diag_04064]
The DEM shall support
buffers of scalable sizes for
the storage of the events,
status information and
environmental data
[SWS_Dem_00999]
[SRS_Diag_04065]
The DEM and DCM shall
be able to remove a
speciﬁc event or event
groups from the conﬁgured
event memory
[SWS_Dem_00009] [SWS_Dem_00077]
[SWS_Dem_00569] [SWS_Dem_00570]
[SWS_Dem_00571] [SWS_Dem_00572]
[SWS_Dem_00573] [SWS_Dem_00661]
[SWS_Dem_00662] [SWS_Dem_00663]
[SWS_Dem_00664] [SWS_Dem_01057]
[SWS_Dem_01059] [SWS_Dem_01061]
[SWS_Dem_01075] [SWS_Dem_01185]
[SRS_Diag_04066]
The DEM module shall
provide different event
memories which have to be
conﬁgurable per event
[SWS_Dem_00010] [SWS_Dem_00162]
[SWS_Dem_00212] [SWS_Dem_00236]
[SWS_Dem_00238] [SWS_Dem_00239]
[SWS_Dem_00240] [SWS_Dem_00241]
[SWS_Dem_00548]
35 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 36 -->

| Requirement          | Description                                                                                                                 | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [SRS Diag 04067] _ _ | The DCM and DEM shall provide the diagnostic status information according to ISO 14229-1                                    | [SWS Dem 00011] [SWS Dem 00016] _ _ _ _ [SWS Dem 00051] [SWS Dem 00052] _ _ _ _ [SWS Dem 00053] [SWS Dem 00059] _ _ _ _ [SWS Dem 00060] [SWS Dem 00187] _ _ _ _ [SWS Dem 00330] [SWS Dem 00333] _ _ _ _ [SWS Dem 00409] [SWS Dem 00523] _ _ _ _ [SWS Dem 00524] [SWS Dem 00529] _ _ _ _ [SWS Dem 00566] [SWS Dem 00638] _ _ _ _ [SWS Dem 00700] [SWS Dem 01186] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [SRS Diag 04068] _ _ | The DEM module shall provide event specific debounce algorithms                                                             | [SWS Dem 00019] [SWS Dem 00204] _ _ _ _ [SWS Dem 00264] [SWS Dem 00343] _ _ _ _ [SWS Dem 00344] [SWS Dem 00413] _ _ _ _ [SWS Dem 00414] [SWS Dem 00416] _ _ _ _ [SWS Dem 00417] [SWS Dem 00418] _ _ _ _ [SWS Dem 00419] [SWS Dem 00420] _ _ _ _ [SWS Dem 00421] [SWS Dem 00422] _ _ _ _ [SWS Dem 00423] [SWS Dem 00424] _ _ _ _ [SWS Dem 00425] [SWS Dem 00426] _ _ _ _ [SWS Dem 00427] [SWS Dem 00428] _ _ _ _ [SWS Dem 00429] [SWS Dem 00430] _ _ _ _ [SWS Dem 00431] [SWS Dem 00432] _ _ _ _ [SWS Dem 00433] [SWS Dem 00434] _ _ _ _ [SWS Dem 00435] [SWS Dem 00436] _ _ _ _ [SWS Dem 00437] [SWS Dem 00438] _ _ _ _ [SWS Dem 00439] [SWS Dem 00526] _ _ _ _ [SWS Dem 00527] [SWS Dem 00643] _ _ _ _ [SWS Dem 00684] [SWS Dem 00684] _ _ _ _ [SWS Dem 00772] [SWS Dem 00774] _ _ _ _ [SWS Dem 00778] [SWS Dem 00779] _ _ _ _ [SWS Dem 00818] [SWS Dem 00985] _ _ _ _ |
| [SRS Diag 04069] _ _ | The DEM module shall provide event specific information of warning indicators requested by SW-Cs or other BSW modules       | [SWS Dem 00046] [SWS Dem 00500] _ _ _ _ [SWS Dem 00506] [SWS Dem 00510] _ _ _ _ [SWS Dem 00511] [SWS Dem 00533] _ _ _ _ [SWS Dem 00535] [SWS Dem 00701] _ _ _ _ [SWS Dem 00865] [SWS Dem 00886] _ _ _ _ [SWS Dem 00896] [SWS Dem 00967] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04070] _ _ | The DEM module shall process the order of the event occurrences in an appropriate and obvious manner                        | [SWS Dem 00161] [SWS Dem 00219] _ _ _ _ [SWS Dem 00221] [SWS Dem 00410] _ _ _ _ [SWS Dem 00412] [SWS Dem 00787] _ _ _ _ [SWS Dem 00852] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04071] _ _ | The DEM module shall process events according to their defined importance like priority and/or severity                     | [SWS Dem 00033] [SWS Dem 00382] _ _ _ _ [SWS Dem 00383] [SWS Dem 00692] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04072] _ _ | The DEM shall provide additional event information to report the occurrence of an event by km-stamp, driving cycles or time | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04073] _ _ | DEM shall process combined events which shall consist of several different events                                           | [SWS Dem 00024] [SWS Dem 00163] _ _ _ _ [SWS Dem 00442] [SWS Dem 00539] _ _ _ _ [SWS Dem 00541] [SWS Dem 01051] _ _ _ _ [SWS Dem 01052] [SWS Dem 01053] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SRS_Diag_04067]
The DCM and DEM shall
provide the diagnostic
status information
according to ISO 14229-1
[SWS_Dem_00011] [SWS_Dem_00016]
[SWS_Dem_00051] [SWS_Dem_00052]
[SWS_Dem_00053] [SWS_Dem_00059]
[SWS_Dem_00060] [SWS_Dem_00187]
[SWS_Dem_00330] [SWS_Dem_00333]
[SWS_Dem_00409] [SWS_Dem_00523]
[SWS_Dem_00524] [SWS_Dem_00529]
[SWS_Dem_00566] [SWS_Dem_00638]
[SWS_Dem_00700] [SWS_Dem_01186]
[SRS_Diag_04068]
The DEM module shall
provide event speciﬁc
debounce algorithms
[SWS_Dem_00019] [SWS_Dem_00204]
[SWS_Dem_00264] [SWS_Dem_00343]
[SWS_Dem_00344] [SWS_Dem_00413]
[SWS_Dem_00414] [SWS_Dem_00416]
[SWS_Dem_00417] [SWS_Dem_00418]
[SWS_Dem_00419] [SWS_Dem_00420]
[SWS_Dem_00421] [SWS_Dem_00422]
[SWS_Dem_00423] [SWS_Dem_00424]
[SWS_Dem_00425] [SWS_Dem_00426]
[SWS_Dem_00427] [SWS_Dem_00428]
[SWS_Dem_00429] [SWS_Dem_00430]
[SWS_Dem_00431] [SWS_Dem_00432]
[SWS_Dem_00433] [SWS_Dem_00434]
[SWS_Dem_00435] [SWS_Dem_00436]
[SWS_Dem_00437] [SWS_Dem_00438]
[SWS_Dem_00439] [SWS_Dem_00526]
[SWS_Dem_00527] [SWS_Dem_00643]
[SWS_Dem_00684] [SWS_Dem_00684]
[SWS_Dem_00772] [SWS_Dem_00774]
[SWS_Dem_00778] [SWS_Dem_00779]
[SWS_Dem_00818] [SWS_Dem_00985]
[SRS_Diag_04069]
The DEM module shall
provide event speciﬁc
information of warning
indicators requested by
SW-Cs or other BSW
modules
[SWS_Dem_00046] [SWS_Dem_00500]
[SWS_Dem_00506] [SWS_Dem_00510]
[SWS_Dem_00511] [SWS_Dem_00533]
[SWS_Dem_00535] [SWS_Dem_00701]
[SWS_Dem_00865] [SWS_Dem_00886]
[SWS_Dem_00896] [SWS_Dem_00967]
[SRS_Diag_04070]
The DEM module shall
process the order of the
event occurrences in an
appropriate and obvious
manner
[SWS_Dem_00161] [SWS_Dem_00219]
[SWS_Dem_00221] [SWS_Dem_00410]
[SWS_Dem_00412] [SWS_Dem_00787]
[SWS_Dem_00852]
[SRS_Diag_04071]
The DEM module shall
process events according
to their deﬁned importance
like priority and/or severity
[SWS_Dem_00033] [SWS_Dem_00382]
[SWS_Dem_00383] [SWS_Dem_00692]
[SRS_Diag_04072]
The DEM shall provide
additional event information
to report the occurrence of
an event by km-stamp,
driving cycles or time
[SWS_Dem_00999]
[SRS_Diag_04073]
DEM shall process
combined events which
shall consist of several
different events
[SWS_Dem_00024] [SWS_Dem_00163]
[SWS_Dem_00442] [SWS_Dem_00539]
[SWS_Dem_00541] [SWS_Dem_01051]
[SWS_Dem_01052] [SWS_Dem_01053]
36 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 37 -->

| Requirement          | Description                                                                                                                             | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [SRS Diag 04074] _ _ | The DEM module shall process event related data (e.g. freeze frames and extended data records)                                          | [SWS Dem 00039] [SWS Dem 00040] _ _ _ _ [SWS Dem 00071] [SWS Dem 00074] _ _ _ _ [SWS Dem 00075] [SWS Dem 00076] _ _ _ _ [SWS Dem 00188] [SWS Dem 00189] _ _ _ _ [SWS Dem 00191] [SWS Dem 00193] _ _ _ _ [SWS Dem 00225] [SWS Dem 00271] _ _ _ _ [SWS Dem 00464] [SWS Dem 00465] _ _ _ _ [SWS Dem 00576] [SWS Dem 00582] _ _ _ _ [SWS Dem 00585] [SWS Dem 00630] _ _ _ _ [SWS Dem 00631] [SWS Dem 00775] _ _ _ _ [SWS Dem 00796] [SWS Dem 00807] _ _ _ _ [SWS Dem 00969] [SWS Dem 00995] _ _ _ _ [SWS Dem 00996] [SWS Dem 00997] _ _ _ _ |
| [SRS Diag 04075] _ _ | The DEM module shall support a configuration to assign specific event to a customer specific DTC                                        | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04076] _ _ | The DEM module shall provide a set of system cycles that may qualify the event in an additional manner                                  | [SWS Dem 00019] [SWS Dem 00194] _ _ _ _ [SWS Dem 00338] [SWS Dem 00481] _ _ _ _ [SWS Dem 00482] [SWS Dem 00483] _ _ _ _ [SWS Dem 00484] [SWS Dem 00577] _ _ _ _ [SWS Dem 00601] [SWS Dem 00602] _ _ _ _ [SWS Dem 00673] [SWS Dem 00693] _ _ _ _ [SWS Dem 00698] [SWS Dem 00773] _ _ _ _ [SWS Dem 00826] [SWS Dem 00968] _ _ _ _ [SWS Dem 00985] [SWS Dem 01078] _ _ _ _                                                                                                                                                                 |
| [SRS Diag 04077] _ _ | The DEM uses standard mechanisms provided by NVRAM-Manager                                                                              | [SWS Dem 00164] [SWS Dem 00329] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [SRS Diag 04079] _ _ | The size of a FreezeFrame shall be reported to the DCM by the DEM                                                                       | [SWS Dem 00074] [SWS Dem 00650] _ _ _ _ [SWS Dem 00822] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04082] _ _ | The diagnostic modules DCM and DEM shall provide standardized interfaces to support OBD services as defined in ISO15031-5 and SAE J1979 | [SWS Dem 00291] [SWS Dem 00293] _ _ _ _ [SWS Dem 00294] [SWS Dem 00296] _ _ _ _ [SWS Dem 00297] [SWS Dem 00298] _ _ _ _ [SWS Dem 00300] [SWS Dem 00301] _ _ _ _ [SWS Dem 00304] [SWS Dem 00308] _ _ _ _ [SWS Dem 00346] [SWS Dem 00347] _ _ _ _ [SWS Dem 00348] [SWS Dem 00349] _ _ _ _ [SWS Dem 00351] [SWS Dem 00354] _ _ _ _ [SWS Dem 00355] [SWS Dem 00356] _ _ _ _ [SWS Dem 00357] [SWS Dem 00358] _ _ _ _ [SWS Dem 00360] [SWS Dem 00361] _ _ _ _ [SWS Dem 00362] [SWS Dem 00377] _ _ _ _                                         |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SRS_Diag_04074]
The DEM module shall
process event related data
(e.g. freeze frames and
extended data records)
[SWS_Dem_00039] [SWS_Dem_00040]
[SWS_Dem_00071] [SWS_Dem_00074]
[SWS_Dem_00075] [SWS_Dem_00076]
[SWS_Dem_00188] [SWS_Dem_00189]
[SWS_Dem_00191] [SWS_Dem_00193]
[SWS_Dem_00225] [SWS_Dem_00271]
[SWS_Dem_00464] [SWS_Dem_00465]
[SWS_Dem_00576] [SWS_Dem_00582]
[SWS_Dem_00585] [SWS_Dem_00630]
[SWS_Dem_00631] [SWS_Dem_00775]
[SWS_Dem_00796] [SWS_Dem_00807]
[SWS_Dem_00969] [SWS_Dem_00995]
[SWS_Dem_00996] [SWS_Dem_00997]
[SRS_Diag_04075]
The DEM module shall
support a conﬁguration to
assign speciﬁc event to a
customer speciﬁc DTC
[SWS_Dem_00999]
[SRS_Diag_04076]
The DEM module shall
provide a set of system
cycles that may qualify the
event in an additional
manner
[SWS_Dem_00019] [SWS_Dem_00194]
[SWS_Dem_00338] [SWS_Dem_00481]
[SWS_Dem_00482] [SWS_Dem_00483]
[SWS_Dem_00484] [SWS_Dem_00577]
[SWS_Dem_00601] [SWS_Dem_00602]
[SWS_Dem_00673] [SWS_Dem_00693]
[SWS_Dem_00698] [SWS_Dem_00773]
[SWS_Dem_00826] [SWS_Dem_00968]
[SWS_Dem_00985] [SWS_Dem_01078]
[SRS_Diag_04077]
The DEM uses standard
mechanisms provided by
NVRAM-Manager
[SWS_Dem_00164] [SWS_Dem_00329]
[SRS_Diag_04079]
The size of a FreezeFrame
shall be reported to the
DCM by the DEM
[SWS_Dem_00074] [SWS_Dem_00650]
[SWS_Dem_00822]
[SRS_Diag_04082]
The diagnostic modules
DCM and DEM shall
provide standardized
interfaces to support OBD
services as deﬁned in
ISO15031-5 and SAE
J1979
[SWS_Dem_00291] [SWS_Dem_00293]
[SWS_Dem_00294] [SWS_Dem_00296]
[SWS_Dem_00297] [SWS_Dem_00298]
[SWS_Dem_00300] [SWS_Dem_00301]
[SWS_Dem_00304] [SWS_Dem_00308]
[SWS_Dem_00346] [SWS_Dem_00347]
[SWS_Dem_00348] [SWS_Dem_00349]
[SWS_Dem_00351] [SWS_Dem_00354]
[SWS_Dem_00355] [SWS_Dem_00356]
[SWS_Dem_00357] [SWS_Dem_00358]
[SWS_Dem_00360] [SWS_Dem_00361]
[SWS_Dem_00362] [SWS_Dem_00377]
37 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 38 -->

| Requirement          | Description                                                                                     | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------- | ----------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|                      |                                                                                                 | [SWS Dem 00378] [SWS Dem 00528] _ _ _ _ [SWS Dem 00590] [SWS Dem 00596] _ _ _ _ [SWS Dem 00597] [SWS Dem 00623] _ _ _ _ [SWS Dem 00703] [SWS Dem 00704] _ _ _ _ [SWS Dem 00709] [SWS Dem 00710] _ _ _ _ [SWS Dem 00711] [SWS Dem 00712] _ _ _ _ [SWS Dem 00715] [SWS Dem 00717] _ _ _ _ [SWS Dem 00718] [SWS Dem 00719] _ _ _ _ [SWS Dem 00721] [SWS Dem 00722] _ _ _ _ [SWS Dem 00723] [SWS Dem 00725] _ _ _ _ [SWS Dem 00728] [SWS Dem 00746] _ _ _ _ [SWS Dem 00748] [SWS Dem 00754] _ _ _ _ [SWS Dem 00755] [SWS Dem 00757] _ _ _ _ [SWS Dem 00762] [SWS Dem 00764] _ _ _ _ [SWS Dem 00966] [SWS Dem 01095] _ _ _ _ [SWS Dem 01096] [SWS Dem 01097] _ _ _ _ [SWS Dem 01098] [SWS Dem 01099] _ _ _ _ [SWS Dem 01137] [SWS Dem 01138] _ _ _ _ [SWS Dem 01139] [SWS Dem 01188] _ _ _ _ |
| [SRS Diag 04085] _ _ | The Default Error Tracer shall provide an interface to receive error reports                    | [SWS Dem 00463] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04086] _ _ | Report errors shall contain a dedicated set of information                                      | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04087] _ _ | The Default Error Tracer shall provide a development error report reception service             | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04089] _ _ | Fan-out of received error reports                                                               | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04090] _ _ | A configurable list of error report receivers shall be                                          | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04091] _ _ | Notifications about valid freeze frame data                                                     | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04092] _ _ | Control of event handling                                                                       | [SWS Dem 00514] [SWS Dem 00515] _ _ _ _ [SWS Dem 00516] [SWS Dem 00667] _ _ _ _ [SWS Dem 00668] [SWS Dem 00669] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [SRS Diag 04093] _ _ | Memory Overflow indication                                                                      | [SWS Dem 00397] [SWS Dem 00398] _ _ _ _ [SWS Dem 00399] [SWS Dem 00559] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04095] _ _ | The DEM module shall provide the ability to handle event specific enable and storage conditions | [SWS Dem 00202] [SWS Dem 00446] _ _ _ _ [SWS Dem 00447] [SWS Dem 00449] _ _ _ _ [SWS Dem 00450] [SWS Dem 00453] _ _ _ _ [SWS Dem 00455] [SWS Dem 00458] _ _ _ _ [SWS Dem 00459] [SWS Dem 00543] _ _ _ _ [SWS Dem 00591] [SWS Dem 00605] _ _ _ _ [SWS Dem 01113] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SWS_Dem_00378] [SWS_Dem_00528]
[SWS_Dem_00590] [SWS_Dem_00596]
[SWS_Dem_00597] [SWS_Dem_00623]
[SWS_Dem_00703] [SWS_Dem_00704]
[SWS_Dem_00709] [SWS_Dem_00710]
[SWS_Dem_00711] [SWS_Dem_00712]
[SWS_Dem_00715] [SWS_Dem_00717]
[SWS_Dem_00718] [SWS_Dem_00719]
[SWS_Dem_00721] [SWS_Dem_00722]
[SWS_Dem_00723] [SWS_Dem_00725]
[SWS_Dem_00728] [SWS_Dem_00746]
[SWS_Dem_00748] [SWS_Dem_00754]
[SWS_Dem_00755] [SWS_Dem_00757]
[SWS_Dem_00762] [SWS_Dem_00764]
[SWS_Dem_00966] [SWS_Dem_01095]
[SWS_Dem_01096] [SWS_Dem_01097]
[SWS_Dem_01098] [SWS_Dem_01099]
[SWS_Dem_01137] [SWS_Dem_01138]
[SWS_Dem_01139] [SWS_Dem_01188]
[SRS_Diag_04085]
The Default Error Tracer
shall provide an interface to
receive error reports
[SWS_Dem_00463]
[SRS_Diag_04086]
Report errors shall contain
a dedicated set of
information
[SWS_Dem_00999]
[SRS_Diag_04087]
The Default Error Tracer
shall provide a
development error report
reception service
[SWS_Dem_00999]
[SRS_Diag_04089]
Fan-out of received error
reports
[SWS_Dem_00999]
[SRS_Diag_04090]
A conﬁgurable list of error
report receivers shall be
[SWS_Dem_00999]
[SRS_Diag_04091]
Notiﬁcations about valid
freeze frame data
[SWS_Dem_00999]
[SRS_Diag_04092]
Control of event handling
[SWS_Dem_00514] [SWS_Dem_00515]
[SWS_Dem_00516] [SWS_Dem_00667]
[SWS_Dem_00668] [SWS_Dem_00669]
[SRS_Diag_04093]
Memory Overﬂow
indication
[SWS_Dem_00397] [SWS_Dem_00398]
[SWS_Dem_00399] [SWS_Dem_00559]
[SRS_Diag_04095]
The DEM module shall
provide the ability to handle
event speciﬁc enable and
storage conditions
[SWS_Dem_00202] [SWS_Dem_00446]
[SWS_Dem_00447] [SWS_Dem_00449]
[SWS_Dem_00450] [SWS_Dem_00453]
[SWS_Dem_00455] [SWS_Dem_00458]
[SWS_Dem_00459] [SWS_Dem_00543]
[SWS_Dem_00591] [SWS_Dem_00605]
[SWS_Dem_01113]
38 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 39 -->

| Requirement          | Description                                                                                                                      | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [SRS Diag 04096] _ _ | The DEM module shall support the UDS DTC status bit support & handling according to ISO14229-1                                   | [SWS Dem 00006] [SWS Dem 00036] _ _ _ _ [SWS Dem 00053] [SWS Dem 00195] _ _ _ _ [SWS Dem 00333] [SWS Dem 00379] _ _ _ _ [SWS Dem 00385] [SWS Dem 00386] _ _ _ _ [SWS Dem 00387] [SWS Dem 00388] _ _ _ _ [SWS Dem 00389] [SWS Dem 00390] _ _ _ _ [SWS Dem 00391] [SWS Dem 00392] _ _ _ _ [SWS Dem 00393] [SWS Dem 00394] _ _ _ _ [SWS Dem 00395] [SWS Dem 00409] _ _ _ _ [SWS Dem 00421] [SWS Dem 00431] _ _ _ _ [SWS Dem 00525] [SWS Dem 00539] _ _ _ _ [SWS Dem 01186] _ _ |
| [SRS Diag 04097] _ _ | Decentralized modular diagnostic configuration of SW-Cs                                                                          | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04098] _ _ | Standard bootloader interaction                                                                                                  | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04099] _ _ | The DEM should forward incoming events to the DLT interface                                                                      | [SWS Dem 00517] [SWS Dem 00633] _ _ _ _ [SWS Dem 00634] [SWS Dem 00635] _ _ _ _ [SWS Dem 00636] [SWS Dem 00637] _ _ _ _ [SWS Dem 00992] [SWS Dem 00993] _ _ _ _                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04100] _ _ | The DCM shall provide an interface for DLT to transport log and trace data over a diagnostic service                             | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04101] _ _ | The DET module shall forward its trace events to the DLT                                                                         | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04102] _ _ | The DEM module shall provide a chronological reporting order of the events located in the configured event memory                | [SWS Dem 00411] [SWS Dem 00412] _ _ _ _ [SWS Dem 00477] [SWS Dem 00695] _ _ _ _ [SWS Dem 00696] _ _                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04104] _ _ | The DEM module shall support a signal based configuration of event related data (define freeze frames and extended data records) | [SWS Dem 00469] [SWS Dem 00779] _ _ _ _ [SWS Dem 00821] [SWS Dem 00995] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04105] _ _ | Event memory management                                                                                                          | [SWS Dem 00580] [SWS Dem 00607] _ _ _ _ [SWS Dem 00783] [SWS Dem 00784] _ _ _ _ [SWS Dem 00785] [SWS Dem 00786] _ _ _ _ [SWS Dem 00829] [SWS Dem 00922] _ _ _ _ [SWS Dem 00923] _ _                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04107] _ _ | Defensive behavior of the DEM module                                                                                             | [SWS Dem 00339] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04109] _ _ | The DEM module shall provide an interface to retrieve the number of event memory entries                                         | [SWS Dem 00651] [SWS Dem 00652] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SRS_Diag_04096]
The DEM module shall
support the UDS DTC
status bit support &
handling according to
ISO14229-1
[SWS_Dem_00006] [SWS_Dem_00036]
[SWS_Dem_00053] [SWS_Dem_00195]
[SWS_Dem_00333] [SWS_Dem_00379]
[SWS_Dem_00385] [SWS_Dem_00386]
[SWS_Dem_00387] [SWS_Dem_00388]
[SWS_Dem_00389] [SWS_Dem_00390]
[SWS_Dem_00391] [SWS_Dem_00392]
[SWS_Dem_00393] [SWS_Dem_00394]
[SWS_Dem_00395] [SWS_Dem_00409]
[SWS_Dem_00421] [SWS_Dem_00431]
[SWS_Dem_00525] [SWS_Dem_00539]
[SWS_Dem_01186]
[SRS_Diag_04097]
Decentralized modular
diagnostic conﬁguration of
SW-Cs
[SWS_Dem_00999]
[SRS_Diag_04098]
Standard bootloader
interaction
[SWS_Dem_00999]
[SRS_Diag_04099]
The DEM should forward
incoming events to the DLT
interface
[SWS_Dem_00517] [SWS_Dem_00633]
[SWS_Dem_00634] [SWS_Dem_00635]
[SWS_Dem_00636] [SWS_Dem_00637]
[SWS_Dem_00992] [SWS_Dem_00993]
[SRS_Diag_04100]
The DCM shall provide an
interface for DLT to
transport log and trace data
over a diagnostic service
[SWS_Dem_00999]
[SRS_Diag_04101]
The DET module shall
forward its trace events to
the DLT
[SWS_Dem_00999]
[SRS_Diag_04102]
The DEM module shall
provide a chronological
reporting order of the
events located in the
conﬁgured event memory
[SWS_Dem_00411] [SWS_Dem_00412]
[SWS_Dem_00477] [SWS_Dem_00695]
[SWS_Dem_00696]
[SRS_Diag_04104]
The DEM module shall
support a signal based
conﬁguration of event
related data (deﬁne freeze
frames and extended data
records)
[SWS_Dem_00469] [SWS_Dem_00779]
[SWS_Dem_00821] [SWS_Dem_00995]
[SRS_Diag_04105]
Event memory
management
[SWS_Dem_00580] [SWS_Dem_00607]
[SWS_Dem_00783] [SWS_Dem_00784]
[SWS_Dem_00785] [SWS_Dem_00786]
[SWS_Dem_00829] [SWS_Dem_00922]
[SWS_Dem_00923]
[SRS_Diag_04107]
Defensive behavior of the
DEM module
[SWS_Dem_00339]
[SRS_Diag_04109]
The DEM module shall
provide an interface to
retrieve the number of
event memory entries
[SWS_Dem_00651] [SWS_Dem_00652]
39 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 40 -->

| Requirement          | Description                                                                                                                    | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [SRS Diag 04110] _ _ | The DEM module shall support SAE J1939 lamp status                                                                             | [SWS Dem 00858] [SWS Dem 00859] _ _ _ _ [SWS Dem 00860] [SWS Dem 00861] _ _ _ _ [SWS Dem 00862] [SWS Dem 00863] _ _ _ _ [SWS Dem 00866] [SWS Dem 00868] _ _ _ _ [SWS Dem 00872] [SWS Dem 00873] _ _ _ _ [SWS Dem 00883] [SWS Dem 00884] _ _ _ _ [SWS Dem 00885] [SWS Dem 00887] _ _ _ _ [SWS Dem 00889] [SWS Dem 00893] _ _ _ _ [SWS Dem 00894] [SWS Dem 00895] _ _ _ _ [SWS Dem 00897] _ _ |
| [SRS Diag 04111] _ _ | The DEM module shall support SAE J1939 Expanded- / FreezeFrame                                                                 | [SWS Dem 00877] [SWS Dem 00899] _ _ _ _ [SWS Dem 00900] [SWS Dem 00901] _ _ _ _ [SWS Dem 00902] [SWS Dem 00903] _ _ _ _ [SWS Dem 00904] [SWS Dem 00905] _ _ _ _ [SWS Dem 00906] [SWS Dem 00907] _ _ _ _                                                                                                                                                                                     |
| [SRS Diag 04112] _ _ | The DEM module shall support DTCs according to SAE J1939                                                                       | [SWS Dem 00645] [SWS Dem 00845] _ _ _ _ [SWS Dem 00856] [SWS Dem 00864] _ _ _ _ [SWS Dem 00874] _ _                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04113] _ _ | The DEM module shall support a set of SAE J1939 DM-messages                                                                    | [SWS Dem 00880] [SWS Dem 00881] _ _ _ _ [SWS Dem 00882] [SWS Dem 00913] _ _ _ _ [SWS Dem 00921] [SWS Dem 01180] _ _ _ _                                                                                                                                                                                                                                                                     |
| [SRS Diag 04115] _ _ | The optional parameter DTCSettingControlOption Record as part of UDS service ControlDTCSetting shall be limited to GroupOf DTC | [SWS Dem 00080] [SWS Dem 00626] _ _ _ _                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04117] _ _ | The DEM shall provide a configurable behavior for the deletion of DTC                                                          | [SWS Dem 00343] [SWS Dem 00620] _ _ _ _ [SWS Dem 00670] [SWS Dem 00679] _ _ _ _ [SWS Dem 00680] [SWS Dem 00879] _ _ _ _                                                                                                                                                                                                                                                                     |
| [SRS Diag 04118] _ _ | The DEM shall optionally support event displacement                                                                            | [SWS Dem 00382] [SWS Dem 00383] _ _ _ _ [SWS Dem 00400] [SWS Dem 00401] _ _ _ _ [SWS Dem 00402] [SWS Dem 00403] _ _ _ _ [SWS Dem 00404] [SWS Dem 00405] _ _ _ _ [SWS Dem 00406] [SWS Dem 00407] _ _ _ _ [SWS Dem 00408] [SWS Dem 00409] _ _ _ _ [SWS Dem 00443] [SWS Dem 00692] _ _ _ _ [SWS Dem 01186] _ _                                                                                 |
| [SRS Diag 04119] _ _ | The DCM shall handle the execution of diagnostic services according to the assigned diagnostic session                         | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04120] _ _ | The DCM shall support a predefined AddressAnd LengthFormatIdentifier                                                           | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04121] _ _ | The DCM shall provide the handling of service DynamicallyDefineData Identifier according to ISO 14229-1                        | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                         |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SRS_Diag_04110]
The DEM module shall
support SAE J1939 lamp
status
[SWS_Dem_00858] [SWS_Dem_00859]
[SWS_Dem_00860] [SWS_Dem_00861]
[SWS_Dem_00862] [SWS_Dem_00863]
[SWS_Dem_00866] [SWS_Dem_00868]
[SWS_Dem_00872] [SWS_Dem_00873]
[SWS_Dem_00883] [SWS_Dem_00884]
[SWS_Dem_00885] [SWS_Dem_00887]
[SWS_Dem_00889] [SWS_Dem_00893]
[SWS_Dem_00894] [SWS_Dem_00895]
[SWS_Dem_00897]
[SRS_Diag_04111]
The DEM module shall
support SAE J1939
Expanded- / FreezeFrame
[SWS_Dem_00877] [SWS_Dem_00899]
[SWS_Dem_00900] [SWS_Dem_00901]
[SWS_Dem_00902] [SWS_Dem_00903]
[SWS_Dem_00904] [SWS_Dem_00905]
[SWS_Dem_00906] [SWS_Dem_00907]
[SRS_Diag_04112]
The DEM module shall
support DTCs according to
SAE J1939
[SWS_Dem_00645] [SWS_Dem_00845]
[SWS_Dem_00856] [SWS_Dem_00864]
[SWS_Dem_00874]
[SRS_Diag_04113]
The DEM module shall
support a set of SAE J1939
DM-messages
[SWS_Dem_00880] [SWS_Dem_00881]
[SWS_Dem_00882] [SWS_Dem_00913]
[SWS_Dem_00921] [SWS_Dem_01180]
[SRS_Diag_04115]
The optional parameter
DTCSettingControlOption
Record as part of UDS
service ControlDTCSetting
shall be limited to GroupOf
DTC
[SWS_Dem_00080] [SWS_Dem_00626]
[SRS_Diag_04117]
The DEM shall provide a
conﬁgurable behavior for
the deletion of DTC
[SWS_Dem_00343] [SWS_Dem_00620]
[SWS_Dem_00670] [SWS_Dem_00679]
[SWS_Dem_00680] [SWS_Dem_00879]
[SRS_Diag_04118]
The DEM shall optionally
support event displacement
[SWS_Dem_00382] [SWS_Dem_00383]
[SWS_Dem_00400] [SWS_Dem_00401]
[SWS_Dem_00402] [SWS_Dem_00403]
[SWS_Dem_00404] [SWS_Dem_00405]
[SWS_Dem_00406] [SWS_Dem_00407]
[SWS_Dem_00408] [SWS_Dem_00409]
[SWS_Dem_00443] [SWS_Dem_00692]
[SWS_Dem_01186]
[SRS_Diag_04119]
The DCM shall handle the
execution of diagnostic
services according to the
assigned diagnostic
session
[SWS_Dem_00999]
[SRS_Diag_04120]
The DCM shall support a
predeﬁned AddressAnd
LengthFormatIdentiﬁer
[SWS_Dem_00999]
[SRS_Diag_04121]
The DCM shall provide the
handling of service
DynamicallyDeﬁneData
Identiﬁer according to ISO
14229-1
[SWS_Dem_00999]
40 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 41 -->

| Requirement          | Description                                                                                               | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| -------------------- | --------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [SRS Diag 04122] _ _ | The ClearDTC command in DEM shall be usable for a Complex Device Driver                                   | [SWS Dem 00514] [SWS Dem 00515] _ _ _ _ [SWS Dem 00516] [SWS Dem 00569] _ _ _ _ [SWS Dem 00570] [SWS Dem 00571] _ _ _ _ [SWS Dem 00572] [SWS Dem 00573] _ _ _ _ [SWS Dem 00659] [SWS Dem 00660] _ _ _ _ [SWS Dem 00661] [SWS Dem 00662] _ _ _ _ [SWS Dem 00663] [SWS Dem 00664] _ _ _ _ [SWS Dem 00665] [SWS Dem 00667] _ _ _ _ [SWS Dem 00668] [SWS Dem 00669] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04123] _ _ | The DEM module shall support harmonized Driving-/WarmUp cycles                                            | [SWS Dem 00699] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04124] _ _ | The DEM shall be able to store the current debounce counter value non-volatile to over a power-down cycle | [SWS Dem 00674] [SWS Dem 00675] _ _ _ _ [SWS Dem 00676] [SWS Dem 00782] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [SRS Diag 04125] _ _ | The behaviour of the event debounce counter shall be configurable                                         | [SWS Dem 00625] [SWS Dem 00654] _ _ _ _ [SWS Dem 00655] [SWS Dem 00656] _ _ _ _ [SWS Dem 00677] [SWS Dem 00678] _ _ _ _ [SWS Dem 00681] [SWS Dem 00682] _ _ _ _ [SWS Dem 00776] [SWS Dem 00788] _ _ _ _ [SWS Dem 00789] [SWS Dem 00790] _ _ _ _ [SWS Dem 00791] [SWS Dem 00792] _ _ _ _ [SWS Dem 00793] [SWS Dem 00794] _ _ _ _ [SWS Dem 00795] _ _                                                                                                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04126] _ _ | Configurable suppression of events                                                                        | [SWS Dem 00586] [SWS Dem 00687] _ _ _ _ [SWS Dem 01080] [SWS Dem 01103] _ _ _ _ [SWS Dem 01104] [SWS Dem 01105] _ _ _ _ [SWS Dem 01106] [SWS Dem 01107] _ _ _ _ [SWS Dem 01108] [SWS Dem 01109] _ _ _ _ [SWS Dem 01110] [SWS Dem 01111] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [SRS Diag 04127] _ _ | Configurable record numbers and trigger options for DTCSnapshot Records and DTCExtended DataRecords       | [SWS Dem 00002] [SWS Dem 00334] _ _ _ _ [SWS Dem 00337] [SWS Dem 00461] _ _ _ _ [SWS Dem 00471] [SWS Dem 00581] _ _ _ _ [SWS Dem 00797] [SWS Dem 00798] _ _ _ _ [SWS Dem 00799] [SWS Dem 00800] _ _ _ _ [SWS Dem 00801] [SWS Dem 00802] _ _ _ _ [SWS Dem 00803] [SWS Dem 00804] _ _ _ _ [SWS Dem 00805] [SWS Dem 00806] _ _ _ _ [SWS Dem 00808] [SWS Dem 00809] _ _ _ _ [SWS Dem 00810] [SWS Dem 00811] _ _ _ _ [SWS Dem 00812] [SWS Dem 00813] _ _ _ _ [SWS Dem 00814] [SWS Dem 00815] _ _ _ _ [SWS Dem 00816] [SWS Dem 00817] _ _ _ _ [SWS Dem 00819] [SWS Dem 00820] _ _ _ _ [SWS Dem 00991] [SWS Dem 01068] _ _ _ _ [SWS Dem 01069] [SWS Dem 01070] _ _ _ _ [SWS Dem 01071] [SWS Dem 01081] _ _ _ _ [SWS Dem 01082] [SWS Dem 01083] _ _ _ _ |
| [SRS Diag 04128] _ _ | DEM interface to set/reset the WarningIndicator Requested bit                                             | [SWS Dem 00606] [SWS Dem 00831] _ _ _ _ [SWS Dem 00832] [SWS Dem 00833] _ _ _ _ [SWS Dem 00834] [SWS Dem 00835] _ _ _ _ [SWS Dem 00836] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SRS_Diag_04122]
The ClearDTC command in
DEM shall be usable for a
Complex Device Driver
[SWS_Dem_00514] [SWS_Dem_00515]
[SWS_Dem_00516] [SWS_Dem_00569]
[SWS_Dem_00570] [SWS_Dem_00571]
[SWS_Dem_00572] [SWS_Dem_00573]
[SWS_Dem_00659] [SWS_Dem_00660]
[SWS_Dem_00661] [SWS_Dem_00662]
[SWS_Dem_00663] [SWS_Dem_00664]
[SWS_Dem_00665] [SWS_Dem_00667]
[SWS_Dem_00668] [SWS_Dem_00669]
[SRS_Diag_04123]
The DEM module shall
support harmonized
Driving-/WarmUp cycles
[SWS_Dem_00699]
[SRS_Diag_04124]
The DEM shall be able to
store the current debounce
counter value non-volatile
to over a power-down cycle
[SWS_Dem_00674] [SWS_Dem_00675]
[SWS_Dem_00676] [SWS_Dem_00782]
[SRS_Diag_04125]
The behaviour of the event
debounce counter shall be
conﬁgurable
[SWS_Dem_00625] [SWS_Dem_00654]
[SWS_Dem_00655] [SWS_Dem_00656]
[SWS_Dem_00677] [SWS_Dem_00678]
[SWS_Dem_00681] [SWS_Dem_00682]
[SWS_Dem_00776] [SWS_Dem_00788]
[SWS_Dem_00789] [SWS_Dem_00790]
[SWS_Dem_00791] [SWS_Dem_00792]
[SWS_Dem_00793] [SWS_Dem_00794]
[SWS_Dem_00795]
[SRS_Diag_04126]
Conﬁgurable suppression
of events
[SWS_Dem_00586] [SWS_Dem_00687]
[SWS_Dem_01080] [SWS_Dem_01103]
[SWS_Dem_01104] [SWS_Dem_01105]
[SWS_Dem_01106] [SWS_Dem_01107]
[SWS_Dem_01108] [SWS_Dem_01109]
[SWS_Dem_01110] [SWS_Dem_01111]
[SRS_Diag_04127]
Conﬁgurable record
numbers and trigger
options for DTCSnapshot
Records and DTCExtended
DataRecords
[SWS_Dem_00002] [SWS_Dem_00334]
[SWS_Dem_00337] [SWS_Dem_00461]
[SWS_Dem_00471] [SWS_Dem_00581]
[SWS_Dem_00797] [SWS_Dem_00798]
[SWS_Dem_00799] [SWS_Dem_00800]
[SWS_Dem_00801] [SWS_Dem_00802]
[SWS_Dem_00803] [SWS_Dem_00804]
[SWS_Dem_00805] [SWS_Dem_00806]
[SWS_Dem_00808] [SWS_Dem_00809]
[SWS_Dem_00810] [SWS_Dem_00811]
[SWS_Dem_00812] [SWS_Dem_00813]
[SWS_Dem_00814] [SWS_Dem_00815]
[SWS_Dem_00816] [SWS_Dem_00817]
[SWS_Dem_00819] [SWS_Dem_00820]
[SWS_Dem_00991] [SWS_Dem_01068]
[SWS_Dem_01069] [SWS_Dem_01070]
[SWS_Dem_01071] [SWS_Dem_01081]
[SWS_Dem_01082] [SWS_Dem_01083]
[SRS_Diag_04128]
DEM interface to set/reset
the WarningIndicator
Requested bit
[SWS_Dem_00606] [SWS_Dem_00831]
[SWS_Dem_00832] [SWS_Dem_00833]
[SWS_Dem_00834] [SWS_Dem_00835]
[SWS_Dem_00836]
41 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 42 -->

| Requirement          | Description                                                                               | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| -------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [SRS Diag 04129] _ _ | The DCM and DEM shall provide OBD-specific configuration capabilities                     | [SWS Dem 00700] [SWS Dem 00752] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04130] _ _ | The DEM shall provide the capability to process a new request                             | [SWS Dem 01042] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04131] _ _ | Event management mechanisms in DEM                                                        | [SWS Dem 01063] [SWS Dem 01064] _ _ _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [SRS Diag 04133] _ _ | The DEM module shall support Aging                                                        | [SWS Dem 00019] [SWS Dem 00442] _ _ _ _ [SWS Dem 00489] [SWS Dem 00492] _ _ _ _ [SWS Dem 00493] [SWS Dem 00498] _ _ _ _ [SWS Dem 00698] [SWS Dem 00824] _ _ _ _ [SWS Dem 00985] [SWS Dem 01054] _ _ _ _ [SWS Dem 01185] _ _                                                                                                                                                                                                                                                                     |
| [SRS Diag 04134] _ _ | The DEM shall be able to store internal data to Extended Data Records and Snaphot Records | [SWS Dem 00469] [SWS Dem 00470] _ _ _ _ [SWS Dem 00471] [SWS Dem 00472] _ _ _ _ [SWS Dem 00473] [SWS Dem 00592] _ _ _ _ [SWS Dem 00643] [SWS Dem 00673] _ _ _ _ [SWS Dem 00775] [SWS Dem 00779] _ _ _ _ [SWS Dem 00817] [SWS Dem 00818] _ _ _ _ [SWS Dem 00819] [SWS Dem 00820] _ _ _ _ [SWS Dem 00821] [SWS Dem 00822] _ _ _ _ [SWS Dem 00984] [SWS Dem 01043] _ _ _ _ [SWS Dem 01044] [SWS Dem 01045] _ _ _ _ [SWS Dem 01084] _ _                                                             |
| [SRS Diag 04135] _ _ | The DCM shall support UDS service $38 (Request FileTransfer)                              | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04136] _ _ | Support of configurable "confirmed" threshold                                             | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04137] _ _ | Definition of replacement failure in DEM                                                  | [SWS Dem 01085] [SWS Dem 01086] _ _ _ _ [SWS Dem 01087] [SWS Dem 01088] _ _ _ _ [SWS Dem 01089] [SWS Dem 01090] _ _ _ _ [SWS Dem 01091] _ _                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04138] _ _ | Limitatation of execution of diagnostic requests                                          | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04139] _ _ | The DCM and DEM shall support subfunction 0x42 of UDS service 0x19                        | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [SRS Diag 04141] _ _ | The DCM and DEM shall support ISO27145 (WWH-OBD)                                          | [SWS Dem 00351] [SWS Dem 00748] _ _ _ _ [SWS Dem 01137] [SWS Dem 01138] _ _ _ _ [SWS Dem 01139] [SWS Dem 01140] _ _ _ _ [SWS Dem 01141] [SWS Dem 01142] _ _ _ _ [SWS Dem 01143] [SWS Dem 01144] _ _ _ _ [SWS Dem 01145] [SWS Dem 01146] _ _ _ _ [SWS Dem 01147] [SWS Dem 01148] _ _ _ _ [SWS Dem 01149] [SWS Dem 01150] _ _ _ _ [SWS Dem 01151] [SWS Dem 01152] _ _ _ _ [SWS Dem 01153] [SWS Dem 01154] _ _ _ _ [SWS Dem 01155] [SWS Dem 01156] _ _ _ _ [SWS Dem 01157] [SWS Dem 01158] _ _ _ _ |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SRS_Diag_04129]
The DCM and DEM shall
provide OBD-speciﬁc
conﬁguration capabilities
[SWS_Dem_00700] [SWS_Dem_00752]
[SRS_Diag_04130]
The DEM shall provide the
capability to process a new
request
[SWS_Dem_01042]
[SRS_Diag_04131]
Event management
mechanisms in DEM
[SWS_Dem_01063] [SWS_Dem_01064]
[SRS_Diag_04133]
The DEM module shall
support Aging
[SWS_Dem_00019] [SWS_Dem_00442]
[SWS_Dem_00489] [SWS_Dem_00492]
[SWS_Dem_00493] [SWS_Dem_00498]
[SWS_Dem_00698] [SWS_Dem_00824]
[SWS_Dem_00985] [SWS_Dem_01054]
[SWS_Dem_01185]
[SRS_Diag_04134]
The DEM shall be able to
store internal data to
Extended Data Records
and Snaphot Records
[SWS_Dem_00469] [SWS_Dem_00470]
[SWS_Dem_00471] [SWS_Dem_00472]
[SWS_Dem_00473] [SWS_Dem_00592]
[SWS_Dem_00643] [SWS_Dem_00673]
[SWS_Dem_00775] [SWS_Dem_00779]
[SWS_Dem_00817] [SWS_Dem_00818]
[SWS_Dem_00819] [SWS_Dem_00820]
[SWS_Dem_00821] [SWS_Dem_00822]
[SWS_Dem_00984] [SWS_Dem_01043]
[SWS_Dem_01044] [SWS_Dem_01045]
[SWS_Dem_01084]
[SRS_Diag_04135]
The DCM shall support
UDS service $38 (Request
FileTransfer)
[SWS_Dem_00999]
[SRS_Diag_04136]
Support of conﬁgurable
"conﬁrmed" threshold
[SWS_Dem_00999]
[SRS_Diag_04137]
Deﬁnition of replacement
failure in DEM
[SWS_Dem_01085] [SWS_Dem_01086]
[SWS_Dem_01087] [SWS_Dem_01088]
[SWS_Dem_01089] [SWS_Dem_01090]
[SWS_Dem_01091]
[SRS_Diag_04138]
Limitatation of execution of
diagnostic requests
[SWS_Dem_00999]
[SRS_Diag_04139]
The DCM and DEM shall
support subfunction 0x42
of UDS service 0x19
[SWS_Dem_00999]
[SRS_Diag_04141]
The DCM and DEM shall
support ISO27145
(WWH-OBD)
[SWS_Dem_00351] [SWS_Dem_00748]
[SWS_Dem_01137] [SWS_Dem_01138]
[SWS_Dem_01139] [SWS_Dem_01140]
[SWS_Dem_01141] [SWS_Dem_01142]
[SWS_Dem_01143] [SWS_Dem_01144]
[SWS_Dem_01145] [SWS_Dem_01146]
[SWS_Dem_01147] [SWS_Dem_01148]
[SWS_Dem_01149] [SWS_Dem_01150]
[SWS_Dem_01151] [SWS_Dem_01152]
[SWS_Dem_01153] [SWS_Dem_01154]
[SWS_Dem_01155] [SWS_Dem_01156]
[SWS_Dem_01157] [SWS_Dem_01158]
42 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager

<!-- page 43 -->

| Requirement          | Description                                                                                           | Satisfied by                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------- | ----------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|                      |                                                                                                       | [SWS Dem 01159] [SWS Dem 01160] _ _ _ _ [SWS Dem 01161] [SWS Dem 01162] _ _ _ _ [SWS Dem 01163] [SWS Dem 01164] _ _ _ _ [SWS Dem 01165] [SWS Dem 01166] _ _ _ _ [SWS Dem 01170] [SWS Dem 01171] _ _ _ _ [SWS Dem 01172] [SWS Dem 01173] _ _ _ _ [SWS Dem 01174] [SWS Dem 01175] _ _ _ _ [SWS Dem 01176] [SWS Dem 01177] _ _ _ _ [SWS Dem 01178] [SWS Dem 01179] _ _ _ _ [SWS Dem 01181] [SWS Dem 01182] _ _ _ _ [SWS Dem 01183] _ _                                                                                                     |
| [SRS Diag 04142] _ _ | The DEM module shall support component dependencies                                                   | [SWS Dem 00999] [SWS Dem 01114] _ _ _ _ [SWS Dem 01115] [SWS Dem 01116] _ _ _ _ [SWS Dem 01117] [SWS Dem 01118] _ _ _ _ [SWS Dem 01119] [SWS Dem 01120] _ _ _ _ [SWS Dem 01121] [SWS Dem 01122] _ _ _ _ [SWS Dem 01123] [SWS Dem 01124] _ _ _ _ [SWS Dem 01125] [SWS Dem 01126] _ _ _ _ [SWS Dem 01127] [SWS Dem 01128] _ _ _ _ [SWS Dem 01129] [SWS Dem 01130] _ _ _ _ [SWS Dem 01131] [SWS Dem 01132] _ _ _ _ [SWS Dem 01133] [SWS Dem 01134] _ _ _ _ [SWS Dem 01135] [SWS Dem 01136] _ _ _ _ [SWS Dem 01195] [SWS Dem 01197] _ _ _ _ |
| [SRS Diag 04143] _ _ | The Default Error Tracer shall provide an interface to receive runtime error reports                  | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04144] _ _ | The Default Error Tracer shall provide an interface to receive transient fault reports                | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04145] _ _ | The Default Error Tracer shall forward received runtime error reports to configured integrator code   | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Diag 04146] _ _ | The Default Error Tracer shall forward received transient fault reports to configured integrator code | [SWS Dem 00999] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SRS Rte 00182] _ _  | Self Scaling Signals at Port Interfaces                                                               | [SWS Dem 00850] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SWS BSW 00050] _ _  | Check parameters passed to Initialization functions                                                   | [SWS Dem 00173] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [SWS BSW 00212] _ _  | NULL pointer checking                                                                                 | [SWS Dem 00173] _ _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Requirement
Description
Satisﬁed by
[SWS_Dem_01159] [SWS_Dem_01160]
[SWS_Dem_01161] [SWS_Dem_01162]
[SWS_Dem_01163] [SWS_Dem_01164]
[SWS_Dem_01165] [SWS_Dem_01166]
[SWS_Dem_01170] [SWS_Dem_01171]
[SWS_Dem_01172] [SWS_Dem_01173]
[SWS_Dem_01174] [SWS_Dem_01175]
[SWS_Dem_01176] [SWS_Dem_01177]
[SWS_Dem_01178] [SWS_Dem_01179]
[SWS_Dem_01181] [SWS_Dem_01182]
[SWS_Dem_01183]
[SRS_Diag_04142]
The DEM module shall
support component
dependencies
[SWS_Dem_00999] [SWS_Dem_01114]
[SWS_Dem_01115] [SWS_Dem_01116]
[SWS_Dem_01117] [SWS_Dem_01118]
[SWS_Dem_01119] [SWS_Dem_01120]
[SWS_Dem_01121] [SWS_Dem_01122]
[SWS_Dem_01123] [SWS_Dem_01124]
[SWS_Dem_01125] [SWS_Dem_01126]
[SWS_Dem_01127] [SWS_Dem_01128]
[SWS_Dem_01129] [SWS_Dem_01130]
[SWS_Dem_01131] [SWS_Dem_01132]
[SWS_Dem_01133] [SWS_Dem_01134]
[SWS_Dem_01135] [SWS_Dem_01136]
[SWS_Dem_01195] [SWS_Dem_01197]
[SRS_Diag_04143]
The Default Error Tracer
shall provide an interface to
receive runtime error
reports
[SWS_Dem_00999]
[SRS_Diag_04144]
The Default Error Tracer
shall provide an interface to
receive transient fault
reports
[SWS_Dem_00999]
[SRS_Diag_04145]
The Default Error Tracer
shall forward received
runtime error reports to
conﬁgured integrator code
[SWS_Dem_00999]
[SRS_Diag_04146]
The Default Error Tracer
shall forward received
transient fault reports to
conﬁgured integrator code
[SWS_Dem_00999]
[SRS_Rte_00182]
Self Scaling Signals at Port
Interfaces
[SWS_Dem_00850]
[SWS_BSW_00050]
Check parameters passed
to Initialization functions
[SWS_Dem_00173]
[SWS_BSW_00212]
NULL pointer checking
[SWS_Dem_00173]
43 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager
