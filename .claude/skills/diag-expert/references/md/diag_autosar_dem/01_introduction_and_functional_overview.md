---
source: AUTOSAR_SWS_DiagnosticEventManager.pdf
doc_short: DEM R4.2.2
category: autosar
chapter: 1
title: 1 Introduction and functional overview
pages: 17-17
generated: 2026-06-12
---

# 1 Introduction and functional overview

[Original PDF pages 17-17]


<!-- page 17 -->

Speciﬁcation of Diagnostic Event Manager
AUTOSAR Release 4.2.2
Introduction and functional overview
The service component Diagnostic Event Manager (Dem) is responsible for processing
and storing diagnostic events (errors) and associated data. Further, the Dem provides
fault information to the Dcm (e.g. read all stored DTCs from the event memory). The
Dem offers interfaces to the application layer and to other BSW modules.
The basic target of the Dem speciﬁcation document is to deﬁne the ability for a common
approach of a "diagnostic fault memory" for automotive manufacturers and component
suppliers
This speciﬁcation deﬁnes the functionality, API and the conﬁguration of the AUTOSAR
basic software module Diagnostic Event Manager (Dem). Parts of the internal behavior
are manufacturer speciﬁc and described in the Limitations chapter.
17 of 475
— AUTOSAR CONFIDENTIAL —
Document ID 019: AUTOSAR_SWS_DiagnosticEventManager
