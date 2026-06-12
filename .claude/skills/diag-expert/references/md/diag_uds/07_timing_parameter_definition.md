---
source: 183-ISO 14229-2 2013 Road vehicles -- Unified diagnostic services (UDS) -- Part 2 Session layer services.pdf
doc_short: UDS 14229-2
category: protocol
chapter: 7
title: 7 Timing parameter definition
pages: 15-26
generated: 2026-06-12
---

# 7 Timing parameter definition

[Original PDF pages 15-26]


<!-- page 15 -->

| S PDU parameter _ (Session layer Protocol Data Unit)                                                                                                                                                                           | Description                       | T PDU parameter _ (Transport/Network layer Protocol Data Unit) | Description                                 |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------- | -------------------------------------------------------------- | ------------------------------------------- |
| S Mtype _                                                                                                                                                                                                                      | Session layer Message type        | T Mtype _                                                      | Transport/Network layer Message type        |
| S SA _                                                                                                                                                                                                                         | Session layer Source Address      | T SA _                                                         | Transport/Network layer Source Address      |
| S TA _                                                                                                                                                                                                                         | Session layer Target Address      | T TA _                                                         | Transport/Network layer Target Address      |
| S TAtype _                                                                                                                                                                                                                     | Session layer Target Address type | T TAtype _                                                     | Transport/Network layer Target Address type |
| S AE a _                                                                                                                                                                                                                       | Session layer Address Extension   | T AEa _                                                        | Transport/Network layer Address Extension   |
| S Data[1] – S Data[n] _ _                                                                                                                                                                                                      | Session layer Data                | T Data[1] – T Data[n] _ _                                      | Transport/Network layer Application Data    |
| S Length _                                                                                                                                                                                                                     | Session layer Data Length         | T Length _                                                     | Transport/Network layer Data Length         |
| S Result _                                                                                                                                                                                                                     | Session layer Result              | T Result _                                                     | Transport/Network layer Result              |
| a If Mtype = diagnostics, then the address information shall consist of the parameters SA, TA, and TAtype. If Mtype = remote diagnostics, then the address information shall consist of the parameters SA, TA, TAtype, and AE. |                                   |                                                                |                                             |

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
6.3.9 
Mapping of S_PDU onto T_PDU and vice versa for message transmission 
The parameters of the session layer protocol data unit defined to request the transmission of a diagnostic 
service request/response are mapped as follows onto the parameters of the transport/network layer protocol 
data unit for the transmission of a message in the client/server. 
The parameters of the transport/network layer protocol data unit defined for the reception of a message are 
mapped as follows onto the parameters of the session layer protocol data unit for the indication of the 
reception of a diagnostic response/request. 
The transport/network layer confirmation of the successful transmission of the message (T_Data.con) is 
forwarded to the application, because it is needed in the application for starting those actions, which shall be 
executed immediately after the transmission of the request/response message (e.g. ECUReset, 
BaudrateChange, etc.). 
The transport/network layer indication for the reception of a StartOfMessage T_PDU (T_DataSOM.ind) is not 
forwarded to the application layer, because it is only used within the session layer to perform the session layer 
timing (see clause 7). Therefore, no mapping of the T_DataSOM.ind T_PDU onto an S_PDU is defined. 
Table 2 defines the mapping of Session layer S_PDU onto Transport/Network layer T_PDU and vice versa. 
Table 2 — Mapping of Session layer S_PDU onto Transport/Network layer T_PDU and vice versa 
S_PDU parameter 
(Session layer Protocol 
Data Unit) 
Description 
T_PDU parameter  
(Transport/Network layer 
Protocol Data Unit) 
Description 
S_Mtype 
Session layer Message 
type 
T_Mtype 
Transport/Network 
layer 
Message type 
S_SA 
Session 
layer 
Source 
Address 
T_SA 
Transport/Network layer Source 
Address 
S_TA 
Session 
layer 
Target 
Address 
T_TA 
Transport/Network layer Target 
Address 
S_TAtype 
Session 
layer 
Target 
Address type 
T_TAtype 
Transport/Network layer Target 
Address type 
S_AE a   
Session layer Address 
Extension 
T_AEa   
Transport/Network 
layer 
Address Extension 
S_Data[1] – S_Data[n] 
Session layer Data 
T_Data[1] – T_Data[n] 
Transport/Network 
layer 
Application Data 
S_Length  
Session 
layer 
Data 
Length 
T_Length 
Transport/Network layer Data 
Length 
S_Result 
Session layer Result 
T_Result 
Transport/Network layer Result 
a 
If Mtype = diagnostics, then the address information shall consist of the parameters SA, TA, and TAtype. 
 
If Mtype = remote diagnostics, then the address information shall consist of the parameters SA, TA, TAtype, and AE. 
 
Timing parameter definition 
7.1 General application timing considerations 
7.1.1 
Server 
A server uses a single application timer (P2Server) implementation which is triggered (started and stopped) by 
the T_Data service primitive interface (T_Data.ind, T_Data.con, T_Data.req).

<!-- page 16 -->

| A client uses a single application timer           | (P ) Client | implementation which is triggered (started, reloaded, and |
| -------------------------------------------------- | ----------- | --------------------------------------------------------- |
| stopped) by the T Data service primitive interface |             | (T Data.con, T DataSOM.ind, T Data.ind).                  |

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
The P2Server application timer is loaded with a P2Server_max/P2*Server_max parameter value. Both parameters and 
values are specified in this part of ISO 14229 (see definition in Table 3 and parameter value in Table 4). 
The timing parameter P4Server is the time between the reception of a request (T_Data.indication) and the start 
of transmission of the final response (T_Data.request). A final response is a positive response or a negative 
response other than negative response code 0x78 "requestCorrectlyReceived-ResponsePending". In case of 
a request to schedule periodic responses, the initial USDT positive or negative response that indicates the 
acceptance or non-acceptance of the request to schedule periodic responses shall be considered the final 
response. P4Server is a performance requirement. P4Server_max is the maximum value of P4Server. If P4Server_max is 
the same as P2Server_max, this means that a negative response with negative response code 0x78 is not 
allowed for that service or data. 
These requirements are applicable only to services that are supported by the server/ECU. Unsupported 
services shall always utilize a P4Server_max value equal to P2Server_max (i.e., NRC 0x78 not allowed). 
7.1.2 
Client 
A client uses a single application timer (PClient) implementation which is triggered (started, reloaded, and 
stopped) by the T_Data service primitive interface (T_Data.con, T_DataSOM.ind, T_Data.ind).  
The PClient application timer is always loaded with a P2Client_max/P2*Client_max for all protocols which in principle 
support a T_DataSOM.ind service primitive (e.g. DoCAN). The PClient application timer is always loaded with a 
P6Client_max/P6*Client_max parameter value for all protocols which in principle support a T_Data.ind service 
primitive only (e.g. DoIP). 
The PClient application timer is started, whenever the client application layer receives a T_Data.con service 
primitive. Depending on the protocol type (with T_DataSOM.ind or without T_DataSOM.ind) it is loaded with a 
P2Client_max or a P6Client_max parameter value. 
Depending on the protocol type (with T_DataSOM.ind or without T_DataSOM.ind) the PClient application timer 
is stopped, either when the T_DataSOM.ind or the T_Data.ind service primitive is received by the application. 
For protocols which support T_DataSOM.ind the client application verifies the correct application timing by 
comparing its actual PClient application timer with the P2Client_max parameter value. If T_DataSOM.ind or 
T_Data.ind is received while PClient is smaller or equal to P2Client_max the timing fulfils the requirements 
established by this standard. If no .ind is received while PClient is smaller or equal to P2Client_max an error 
condition is detected. This shall be flagged to the application layer with the parameters included in either 
T_DataSOM.ind or the T_Data.ind service primitive. 
For protocols which support T_Data.ind only the client application verifies the correct application timing by 
comparing its actual PClient application timer with the P6Client_max parameter value. If T_Data.ind is received 
while PClient is smaller or equal to P6Client_max the timing fulfils the requirements established by this part of 
ISO 14229. If no .ind is received while PClient is smaller or equal to P6Client_max an error condition is detected. 
This shall be flagged to the application layer with the parameters included in the T_Data.ind service primitive. 
All parameters and values are specified in this part of ISO 14229 (see definition in Table 3 and parameter 
values in Table 4). 
7.2 Application timing parameter definitions – defaultSession 
A server shall always start the defaultSession when powered up. If no other diagnostic session is started, then 
the defaultSession shall be run as long as the server is powered. The timing parameter definitions for the 
defaultSession shall be in accordance with Table 3 and the definitions for the values shall be in accordance 
with Table 4. 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---
最终响应的定义

<!-- page 17 -->

|     | Timing parameter | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |                       | Type                    |
| --- | ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------- | ----------------------- |
|     | ∆P2              | The ∆P2 parameter is defined to be the worst case vehicle network design-dependent message transmission delay such as delays introduced by gateways and bus-load dependent arbitration. The value of ∆P2 is divided into the time to transmit the request to the addressed server/ECU (∆P2 ) and in case the protocol supports T DataSOM.ind request _ till the start of the response transmission indicated by T DataSOM.ind or T Data.ind if the _ _ response is a single frame message (e.g. ISO 15765 DoCAN).                                     |                       | Performance requirement |
|     | ∆P6              | The ∆P6 parameter is defined to be the worst case vehicle network design-dependent message transmission delay such as delays introduced by gateways and bus-load dependent arbitration. The value of ∆P6 is divided into the time to transmit the request to the addressed server/ECU (∆P6 ) and the time to transmit the complete response to request the client/tester (∆P6 ). The ∆P6 is independent of whether a protocol supports a response T DataSOM.ind (e.g. ISO 15765 DoCAN) or does not support a T DataSOM.ind (e.g. _ _ ISO 13400 DoIP). |                       | Performance requirement |
|     | P2 Server        | Performance requirement for the server to start with the response message after the reception of a request message (indicated via T Data.ind). _                                                                                                                                                                                                                                                                                                                                                                                                      |                       | Performance requirement |
|     | P2 Client        | Timeout for the client to wait after the successful transmission of a request message (indicated via T Data.con) for the start of incoming response messages (indicated via _ T DataSOM.ind of a multi-frame message or T Data.ind of a SingleFrame message). _ _                                                                                                                                                                                                                                                                                     |                       | Timer reload value      |
|     | P6 Client        | Timeout for the client to wait after the successful transmission of a request message (indicated via T Data.con) for the complete reception of the corresponding response _ message (indicated via T Data.ind) e.g. ISO 13400 DoIP. _                                                                                                                                                                                                                                                                                                                 |                       | Timer reload value      |
|     | P2* Server       | Performance requirement for the server to start with the response message after the transmission of a negative response message (indicated via T Data.con) with negative _ response code 0x78 (enhanced response timing). 回0x78之后再次响应（含78）的最大时间                                                                                                                                                                                                                                                                                                       |                       | Performance requirement |
|     |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 回0x78之后再次响应（含78）的最大时间 |                         |
|     | P2* Client       | Enhanced timeout for the client to wait after the reception of a negative response message with negative response code 0x78 (indicated via T Data.ind) for the start of _ incoming response messages (indicated via T DataSOM.ind of a multi-frame message or _ T Data.ind of a SingleFrame message). 接收到78之后等待响应的最大超时时间 _                                                                                                                                                                                                                            |                       | Timer reload value      |
|     | P6* Client       | Enhanced timeout for the client to wait after the reception of a negative response message with negative response code 0x78 (indicated via T Data.ind) for the complete _ reception of the corresponding response messages (indicated via T Data.ind) e.g. _ ISO 13400 DoIP.                                                                                                                                                                                                                                                                          |                       | Timer reload value      |
|     | P3 Client Phys _ | Minimum time for the client to wait after the successful transmission of a physically addressed request message (indicated via T Data.con) with no response required before _ it can transmit the next physically addressed request message (see Figure 19).                                                                                                                                                                                                                                                                                          |                       | Timer reload value      |
|     | P3 Client Func _ | Minimum time for the client to wait after the successful transmission of a functionally addressed request message (indicated via T Data.con) before it can transmit the next _ functionally addressed request message in case no response is required or the requested data is only supported by a subset of the functionally addressed servers (see 8.3).                                                                                                                                                                                            |                       | Timer reload value      |
|     | P4 Server        | This is the time between the reception of a request (T Data.indication) and the start of the _ transmission of the final response (T Data.request) at the server side. _                                                                                                                                                                                                                                                                                                                                                                              |                       | Performance requirement |

|                                                                                           | The value of ∆P6 is divided into the time to transmit the request to |
| ----------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| the addressed server/ECU (∆P6 ) and the time to transmit the complete response to request |                                                                      |
| the client/tester (∆P6 ). response                                                        |                                                                      |

| Each server/ECU shall be able to process a new request message immediately after the successful |     |           |         |
| ----------------------------------------------------------------------------------------------- | --- | --------- | ------- |
| transmission of a response message (T Data.con) from the preceding request message.             | An  | exception | to this |

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
Table 3 — Message timing parameter definitions for the defaultSession 
Timing 
parameter 
Description 
Type 
∆P2 
The ∆P2 parameter is defined to be the worst case vehicle network design-dependent 
message transmission delay such as delays introduced by gateways and bus-load 
dependent arbitration. The value of ∆P2 is divided into the time to transmit the request to 
the addressed server/ECU (∆P2request) and in case the protocol supports T_DataSOM.ind 
till the start of the response transmission indicated by T_DataSOM.ind or T_Data.ind if the 
response is a single frame message (e.g. ISO 15765 DoCAN).  
Performance 
requirement  
∆P6 
The ∆P6 parameter is defined to be the worst case vehicle network design-dependent 
message transmission delay such as delays introduced by gateways and bus-load 
dependent arbitration. The value of ∆P6 is divided into the time to transmit the request to 
the addressed server/ECU (∆P6request) and the time to transmit the complete response to 
the client/tester (∆P6response). The ∆P6 is independent of whether a protocol supports a 
T_DataSOM.ind (e.g. ISO 15765 DoCAN) or does not support a T_DataSOM.ind (e.g. 
ISO 13400 DoIP). 
Performance 
requirement 
P2Server 
Performance requirement for the server to start with the response message after the 
reception of a request message (indicated via T_Data.ind). 
Performance 
requirement 
P2Client 
Timeout for the client to wait after the successful transmission of a request message 
(indicated via T_Data.con) for the start of incoming response messages (indicated via 
T_DataSOM.ind of a multi-frame message or T_Data.ind of a SingleFrame message). 
Timer reload 
value 
P6Client 
Timeout for the client to wait after the successful transmission of a request message 
(indicated via T_Data.con) for the complete reception of the corresponding response 
message (indicated via T_Data.ind) e.g. ISO 13400 DoIP.  
Timer reload 
value 
P2*Server 
Performance requirement for the server to start with the response message after the 
transmission of a negative response message (indicated via T_Data.con) with negative 
response code 0x78 (enhanced response timing). 
Performance 
requirement 
P2*Client 
Enhanced timeout for the client to wait after the reception of a negative response 
message with negative response code 0x78 (indicated via T_Data.ind) for the start of 
incoming response messages (indicated via T_DataSOM.ind of a multi-frame message or 
T_Data.ind of a SingleFrame message). 
Timer reload 
value 
P6*Client 
Enhanced timeout for the client to wait after the reception of a negative response 
message with negative response code 0x78 (indicated via T_Data.ind) for the complete 
reception of the corresponding response messages (indicated via T_Data.ind) e.g. 
ISO 13400 DoIP.  
Timer reload 
value 
P3Client_Phys 
Minimum time for the client to wait after the successful transmission of a physically 
addressed request message (indicated via T_Data.con) with no response required before 
it can transmit the next physically addressed request message (see Figure 19). 
Timer reload 
value 
P3Client_Func 
Minimum time for the client to wait after the successful transmission of a functionally 
addressed request message (indicated via T_Data.con) before it can transmit the next 
functionally addressed request message in case no response is required or the requested 
data is only supported by a subset of the functionally addressed servers (see 8.3). 
Timer reload 
value 
P4Server 
This is the time between the reception of a request (T_Data.indication) and the start of the 
transmission of the final response (T_Data.request) at the server side. 
Performance 
requirement 
 
Each server/ECU shall be able to process a new request message immediately after the successful 
transmission of a response message (T_Data.con) from the preceding request message. An exception to this 
requirement may be granted by the vehicle manufacturer for some use cases, where the server/ECU requires 
additional time after the execution of the previous service request e.g. EcuReset service. 
回0x78之后再次响应（含78）的最大时间
接收到78之后等待响应的最大超时时间
也是服务器回
0x78的时间要
求
例外情况：

<!-- page 18 -->

| Timing parameter                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Minimum                         | Maximum                                                                                                                         |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| ∆P2                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 0 ms                            | vehicle manufacturer specific value ∆P2 + ∆P2 request response                                                                  |
| ∆P6                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 0 ms                            | 由整车厂指定 vehicle manufacturer specific value ∆P6 + ∆P6 request response                                                           |
| P2 Server                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 0 ms                            | server specific value recommended value: 50 ms                                                                                  |
| P2 Client                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | P2 + ∆P2 Server max max _       | --- a)                                                                                                                          |
| P6 Client                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | P2 + ∆P6 Server max max _       | --- a)                                                                                                                          |
| P2* Server                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 0 ms b)                         | server specific value recommended value: 5 000 ms                                                                               |
| P2* Client                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | P2* + ∆P2 Server max response _ | --- c)                                                                                                                          |
| P6* Client                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | P2* + ∆P6 Server max response _ | --- c)                                                                                                                          |
| P3 Client Phys _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | P2 + ∆P2 Server max max _       | --- d)                                                                                                                          |
| P3 Client Func _                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | P2 + ∆P2 Server max max _       | --- d)                                                                                                                          |
| P4 Server                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | P2 Server                       | As defined by leglislation for OBD diagnostic use cases. Vehicle manufacturer specific value for enhanced diagnostic use cases. |
| a The maximum time a client waits for a response message is at the discretion of the client, provided that P2 /P6 is greater Client Client than the specified minimum value of P2 /P6 . Client Client b During the enhanced response timing, the minimum time between the transmission of consecutive negative messages (each with negative response code 0x78) shall be 0.3 * P2* , in order to avoid flooding the data link with unnecessary negative response Servermax code 0x78 messages. 两帧0x78之间的最小时间间隔要求 _ c The maximum value that a client uses for P2* /P6* is at the discretion of the client, provided it is greater than the specified Client Client minimum value of P2* /P6* . Client Client d The maximum time a client waits until it transmits the next request message is at the discretion of the client, provided that for non- default sessions the S3 timing is kept active in the server(s). Server |                                 |                                                                                                                                 |

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
Table 4 — Message timing parameter value definitions for the defaultSession 
Timing parameter 
Minimum 
Maximum 
∆P2 
0 ms 
vehicle manufacturer specific value 
 
∆P2request + ∆P2response  
∆P6 
0 ms 
vehicle manufacturer specific value 
 
∆P6request + ∆P6response 
P2Server 
0 ms  
server specific value 
 
recommended value: 50 ms 
P2Client 
P2Server_max + ∆P2max 
--- a) 
P6Client 
P2Server_max + ∆P6max 
--- a) 
P2*Server 
0 ms b) 
server specific value 
 
recommended value: 5 000 ms 
P2*Client 
P2*Server_max + ∆P2response 
--- c) 
P6*Client 
P2*Server_max + ∆P6response 
--- c) 
P3Client_Phys 
P2Server_max + ∆P2max 
--- d) 
P3Client_Func 
P2Server_max + ∆P2max 
--- d) 
P4Server 
P2Server 
As defined by leglislation for OBD diagnostic use cases. 
Vehicle manufacturer specific value for enhanced diagnostic use 
cases. 
a 
The maximum time a client waits for a response message is at the discretion of the client, provided that P2Client / P6Client is greater 
than the specified minimum value of P2Client / P6Client. 
b 
During the enhanced response timing, the minimum time between the transmission of consecutive negative messages (each with 
negative response code 0x78) shall be 0.3 * P2*Server_max, in order to avoid flooding the data link with unnecessary negative response 
code 0x78 messages. 
c 
The maximum value that a client uses for P2*Client / P6*Client is at the discretion of the client, provided it is greater than the specified 
minimum value of P2*Client / P6*Client.  
d 
The maximum time a client waits until it transmits the next request message is at the discretion of the client, provided that for non-
default sessions the S3Server timing is kept active in the server(s). 
 
The parameter ∆P2/∆P6 considers any system network design-dependent delays such as delays introduced 
by gateways and bus bandwidth plus a safety margin (e.g. 50 % of worst case). The worst-case scenario 
(transmission time necessary for one “round trip” from client to server and back from server to client), based 
on system design, is impacted by 
 the number of gateways involved, 
 frame transmission time (baud rate), 
 bus utilization, and  
 the device driver implementation method (polling vs. interrupt) and processing time of the 
transport/network layer. 
The value of ∆P2/∆P6 is divided into the time to transmit the request to the addressed server and the time to 
transmit the response to the client: 
∆P2 = ∆P2Request + ∆P2Response 
∆P6 = ∆P6Request + ∆P6Response  
两帧0x78之间的最小时间间隔要求
由整车厂指定

<!-- page 19 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
Figure 4 and Figure 5 provides an example of how ∆P2 and ∆P6 can be composed. 
 
 
Key 
 
Client T_Data.req: diagnostic application issues a request message to the transport/network layer. 
Server T_DataSOM.ind: transport/network layer issues to diagnostic application the StartOfMessage of the request message.  
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max. The value of the PClient timer shall consider 
any latency that is involved based on the vehicle network design (communication over gateways, bus bandwidth, etc.).  
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Server starts 
the P2Server timer using the default value of P2Server = P2Server_max. 
Server T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network layer 
within P2Server. Server stops the P2Server timer. 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the StartOfMessage of the response message. 
Client stops its PClient timer.  
Server T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
Client T_Data.ind: transport/network layer issues a T_Data.ind to diagnostic application to confirm the completion of the response 
message.  
Figure 4 — Example for ∆P2 and ∆P6 – Response message with SOM.ind

<!-- page 20 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
 
Key 
 
Client T_Data.req: diagnostic application issues a request message to the transport/network layer. 
Server T_DataSOM.ind: transport/network layer issues to diagnostic application the StartOfMessage of the request message.  
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P6Client = P6Client_max. The value of the PClient timer shall consider 
any latency that is involved based on the vehicle network design (communication over gateways, bus bandwidth, etc.).  
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Server starts 
the P2Server timer using the default value of P2Server = P2Server_max. 
Server T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network layer 
within P2Server. Server stops the P2Server timer. 
Server T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
Client T_Data.ind: transport/network layer issues a T_Data.ind to diagnostic application to confirm the completion of the response 
message. Client stops its PClient timer.  
Figure 5 — Example for ∆P2 and ∆P6 – Response message without SOM.ind 
 
NOTE 
For the sake of simplicity in describing the timing parameters, in all the figures that follow it is assumed that 
the client and the server are located on the same network. All descriptions and figures are presented in a time-related 
sequential order.  
 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 21 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
7.3 Example for P4Server without enhanced response timing 
Figure 6 shows an example where P4Server = P2Server.  In this scenario the server response performance timing 
parameter indicates that no negative responses including NRC 0x78 are allowed. 
 
 
Key 
 
Client T_Data.req: diagnostic application issues a request message to the transport/network layer. 
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Server starts 
the P2Server timer using the default value of P2Server = P2Server_max and the P4Server timer using the default value of P4Server = P4Server_max.  
 
If P4Server = P2Server applies for a certain T_Data.ind, the server shall ensure that the final positive or negative response is started 
prior to P2Server timer expiration (i.e. no negative responses with NRC 0x78 are allowed). 
 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max. The value of the PClient timer shall consider 
any latency that is involved based on the vehicle network design (communication over gateways, bus bandwidth, etc.). 
Server T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network layer 
within P2Server. Server stops the P2Server timer. 
 
The P4Server performance timer is stopped. 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage. Client stops 
the PClient timer. 
Server T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message.  
Figure 6 — Example for P4Server without enhanced response timing

<!-- page 22 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
7.4 Example for P4Server with enhanced response timing 
Figure 7 shows an example where P4Server > P2Server.  In this scenario the server response performance 
timing parameter indicates that negative responses including NRC 0x78 are allowed as long as P4Server is not 
exceeded. 
 
request
time
time
Server
T_Data
Client
T_Data
.req
.ind
.con
.ind
.req
.con
Stop
Start
neg. response 
NRC=0x78
.ind
.req
.con
response 
message
P2Server 
P2Server
PClient
(with 
SOM.ind)
P2Client
P2*Client
P4Server 
P2*Server
P4Server
performance
SOM.ind
.ind
 
Key 
 
Client T_Data.req: diagnostic application issues a request message to the transport/network layer. 
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Server starts 
the P2Server timer using the default value of P2Server = P2Server_max and the P4Server timer using the default value of P4Server = P4Server_max. 
 
If P4Server > P2Server applies for a certain T_Data.ind, the server shall ensure that the final positive or negative response is started 
prior to P2Server timer expiration  (i.e. negative responses with NRC 0x78 are allowed as long as P4Server is not exceeded). 
 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max. The value of the PClient timer shall consider 
any latency that is involved based on the vehicle network design (communication over gateways, bus bandwidth, etc.). 
Server T_Data.req: diagnostic application does not have the positive response message ready and issues negative response 
message with NRC = 0x78 by a T_Data.req to transport/network layer within P2Server. Server stops the P2Server timer. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the reception of a response message. Client stops the 
PClient timer. 
Server T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. Server 
starts the P2Server timer using the value of P2*Server = P2*Server_max (default enhanced timing). 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---
按照标准，只有会话层通知应用
层 0x78 传送完成才能切换到
P2*Server，

<!-- page 23 -->

| Timing parameter | Description                                                                                                                                                                                                                                                                                                                                                                                                                                  | Type               | Recommended reload ms | Timeout ms |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ | --------------------- | ---------- |
| S3 Client        | Time between functionally addressed TesterPresent (0x3E) request messages transmitted by the client to keep a diagnostic session other than the defaultSession active in multiple servers (functional communication) or maximum time between physically transmitted request messages to a single server (physical communication). The S3 timeout value includes the travel time of the Client message on the network (gateway delays, etc.). | Timer reload value | 2 000                 | <S3 Server |
| S3 Server        | Time for the server to keep a diagnostic session other than the defaultSession active while not receiving any diagnostic request message. 见后面描述 The tolerance of S3 is -0 ms, +200 ms. Server                                                                                                                                                                                                                                                | Timer reload value | N/A                   | 5 000      |

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
 
In case the server can still not provide the requested information within the enhanced P2*Server, then a further negative response 
message including negative response code 0x78 can be sent by the server. This will cause the client to restart its PClient timer, using 
the enhanced reload value P2*Client. For simplicity, the figure only shows a single negative response message with negative 
response code 0x78. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the reception of a response message. Client starts the 
PClient timer with the value of P2*Client = P2*Client_max (default enhanced timing). 
Server T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network layer 
within P2Server. Server stops the P2Server timer. 
 
The P4Server performance timer is stopped. 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage. Client stops 
the PClient timer. 
Server T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. 
Figure 7 — Example for P4Server with enhanced response timing 
7.5 Session timing parameter definitions for the non-default session 
When a diagnostic session other than the defaultSession is started, then a session handling is required which 
is achieved via the session layer timing parameters given in Table 5. 
Table 5 — Session timing parameter definitions for the non-default session 
Timing 
parameter 
Description 
Type 
Recommended 
reload 
ms 
Timeout 
 
ms 
S3Client 
Time between functionally addressed TesterPresent 
(0x3E) request messages transmitted by the client to 
keep a diagnostic session other than the defaultSession 
active in multiple servers (functional communication) or 
maximum time between physically transmitted request 
messages to a single server (physical communication). 
The S3Client timeout value includes the travel time of the 
message on the network (gateway delays, etc.). 
Timer 
reload 
value 
2 000 
<S3Server 
S3Server 
Time for the server to keep a diagnostic session other 
than the defaultSession active while not receiving any 
diagnostic request message. 
The tolerance of S3Server is -0 ms, +200 ms.  
Timer 
reload 
value 
N/A 
5 000 
 
The timing parameter definitions and values as specified in Table 3 and Table 4 are also valid for the non-
default session. Furthermore, the server might change its application layer timings P2Server and P2*Server when 
transitioning into a non-default session in order to achieve a certain performance or to compensate restrictions 
which might apply during a non-default diagnostic session. The applicable timing parameters for a non-default 
diagnostic session are reported in the DiagnosticSessionControl positive response message in the case 
where a response is required to be transmitted or have to be known in advance by the client in case no 
response is required to be transmitted. When the client starts a non-default session functionally, then it shall 
adapt to the timing parameters of the responding servers. 
Table 5 defines the conditions for the client and the server to start/restart its S3Client/S3Server timer. For the 
client a periodically transmitted functionally addressed TesterPresent (0x3E) request message shall be 
distinguished from a sequentially transmitted physically addressed TesterPresent (0x3E) request message, 
which is only transmitted in case of the absence of any other diagnostic request message. For the server 
there is no need to distinguish between that kind of TesterPresent (0x3E) handling. Furthermore, Table 5 
shows that the S3Server timer handling is based on the transport/network layer service primitives, which means 
见后面描述
对于客户端，定期发送的功能寻址TesterPresent(0x3E)请求消息应与顺序发送的物理地址TesterPresent(0x3E)请求消息相区别，该请求消息仅在没有任何其
他诊断请求消息的情况下传输。
对于服务器，不需要区分这种TesterPresent(0x3E)处理。

<!-- page 24 -->

| Timing parameter | Action           | Physical and functional communication, using functionally addressed, periodically transmitted TesterPresent request message                                                                                                                                                                                                                                                          | Physical communication only, using a physically addressed, sequentially transmitted TesterPresent request message                  |
| ---------------- | ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------- |
| S3 Client        | Initial start    | T Data.con that indicates the completion _ of the DiagnosticSessionControl (0x10) request message. This is only true if the session type is a non-default session.                                                                                                                                                                                                                   | T Data.con that indicates the completion _ of the DiagnosticSessionControl (0x10) request message in case no response is required. |
|                  |                  |                                                                                                                                                                                                                                                                                                                                                                                      | T Data.ind that indicates the reception of _ the DiagnosticSessionControl (0x10) response message in case a response is required.  |
|                  | Subsequent start | T Data.con that indicates the completion _ of the functionally addressed TesterPresent (0x3E) request message, which is transmitted each time the S3 Client timer times out.                                                                                                                                                                                                         | T Data.con that indicates the completion _ of any request message in case no response is required.                                 |
|                  |                  |                                                                                                                                                                                                                                                                                                                                                                                      | T Data.con that indicates an error during _ the transmission of either a single-frame or multi-frame request message.              |
|                  |                  |                                                                                                                                                                                                                                                                                                                                                                                      | T Data.ind that indicates the reception of _ any response message in case a response is required.                                  |
|                  |                  |                                                                                                                                                                                                                                                                                                                                                                                      | T Data.ind that indicates an error during _ the reception of a multi-frame response message.                                       |
| S3 Server        | Initial start    | T Data.con that indicates the completion of the transmission of a _ DiagnosticSessionControl positive response message for a transition from the default session to a non-default session, in case a response message is required.                                                                                                                                                   |                                                                                                                                    |
|                  |                  | Successful completion of the requested action of the service DiagnosticSessionControl (0x10) for a transition from the default session to a non-default session, in case no response message is required/allowed.                                                                                                                                                                    |                                                                                                                                    |
|                  | Subsequent stop  | T DataSOM.ind that indicates the start of a multi-frame request message or T Data.ind _ _ that indicates the reception of any SingleFrame request message. If the defaultSession is active, the S3 timer is disabled. Server                                                                                                                                                         |                                                                                                                                    |
|                  | Subsequent start | T Data.con that indicates the completion of any response message that concludes a _ service execution (final response message) in case a response message is required/allowed to be transmitted (this includes positive and negative response messages). A negative response with negative response code 0x78 does not restart the S3 timer. Server 多次0x78后要考虑到S3Server超时导致返回默认模式的问题 |                                                                                                                                    |
|                  |                  | Completion of the requested action (service conclusion) in case no response message (positive and negative) is required/allowed.                                                                                                                                                                                                                                                     |                                                                                                                                    |
|                  |                  | T Data.ind that indicates an error during the reception of a multi-frame request message. _                                                                                                                                                                                                                                                                                          |                                                                                                                                    |
|                  |                  | For further details regarding the S3 handling in the server when the server is Server requested to transmit unsolicited response message such as periodic data or responses based on an event see the data link specific implementation documents of ISO 14229.                                                                                                                      |                                                                                                                                    |

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
that the S3Server timer is also restarted upon the reception of a diagnostic request message that is not 
supported by the server. 
During a non-default session, the additional timer resource requirements given in Table 6 shall apply for the 
client and the server. 
Table 6 — Session layer timing start/stop conditions for the client and the server 
Timing 
parameter 
Action 
Physical and functional communication, 
using functionally addressed, 
periodically transmitted TesterPresent 
request message 
Physical communication only,  
using a physically addressed, 
sequentially transmitted TesterPresent 
request message 
S3Client 
Initial 
start 
T_Data.con that indicates the completion 
of the DiagnosticSessionControl (0x10) 
request message. This is only true if the 
session type is a non-default session. 
T_Data.con that indicates the completion 
of the DiagnosticSessionControl (0x10) 
request message in case no response is 
required. 
T_Data.ind that indicates the reception of 
the 
DiagnosticSessionControl 
(0x10) 
response message in case a response is 
required. 
Subsequent 
start 
T_Data.con that indicates the completion 
of 
the 
functionally 
addressed 
TesterPresent (0x3E) request message, 
which is transmitted each time the S3Client 
timer times out. 
T_Data.con that indicates the completion 
of any request message in case no 
response is required. 
T_Data.con that indicates an error during 
the transmission of either a single-frame or 
multi-frame request message. 
T_Data.ind that indicates the reception of 
any response message in case a response 
is required. 
T_Data.ind that indicates an error during 
the reception of a multi-frame response 
message. 
S3Server 
Initial start 
T_Data.con 
that 
indicates 
the 
completion 
of 
the 
transmission 
of 
a 
DiagnosticSessionControl positive response message for a transition from the default 
session to a non-default session, in case a response message is required. 
Successful completion of the requested action of the service DiagnosticSessionControl 
(0x10) for a transition from the default session to a non-default session, in case no 
response message is required/allowed. 
Subsequent 
stop 
T_DataSOM.ind that indicates the start of a multi-frame request message or T_Data.ind 
that indicates the reception of any SingleFrame request message. If the defaultSession is 
active, the S3Server timer is disabled. 
Subsequent 
start 
T_Data.con that indicates the completion of any response message that concludes a 
service execution (final response message) in case a response message is 
required/allowed to be transmitted (this includes positive and negative response 
messages). A negative response with negative response code 0x78 does not restart the 
S3Server timer. 
Completion of the requested action (service conclusion) in case no response message 
(positive and negative) is required/allowed. 
T_Data.ind that indicates an error during the reception of a multi-frame request message. 
For further details regarding the S3Server handling in the server when the server is 
requested to transmit unsolicited response message such as periodic data or responses 
based on an event see the data link specific implementation documents of ISO 14229. 
 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---
多次0x78后要考虑到S3Server超时导致返回默认模式的问题

<!-- page 25 -->

| Timing parameter | Client                                                                                                                                                                                       | Server                                                                                                                                                                                                       |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| P Client         | A single timer is required for each logical communication channel (physical and functional communication), e.g. each point-to-point communication requires a separate communication channel. | N/A                                                                                                                                                                                                          |
| P2 Server        | N/A                                                                                                                                                                                          | A single timer is required for the enhanced response timing in order to ensure that subsequent negative response messages with negative response code 0x78 are transmitted prior to the expired P2* . Server |
| P3 Client Phys _ | A single timer is required per logical physical communication channel.                                                                                                                       | N/A                                                                                                                                                                                                          |
| P3 Client Func _ | A single timer is required per logical functional communication channel.                                                                                                                     | N/A                                                                                                                                                                                                          |

| Timing parameter | Client                                                                                                                                                                                                                                                                                       | Server                                                                                                                         |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| S3 Client        | A single timer is required when using a periodically transmitted, functionally addressed TesterPresent (0x3E) request message to keep the servers in a non-defaultSession. There is no need for additional timers per activated diagnostic sessions.                                         | N/A                                                                                                                            |
|                  | A single timer is required for each point-to-point communication channel when using a sequentially transmitted, physically addressed TesterPresent (0x3E) request message to keep a single server in a non-defaultSession in case of the absence of another diagnostic request message then. |                                                                                                                                |
| S3 Server        | N/A                                                                                                                                                                                                                                                                                          | A single timer is required in the server, because only a single diagnostic session can be active at a time in a single server. |

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
7.6 Client and server timer resource requirements 
The timer resource required for the client and the server to fulfil the above given timing requirements during 
the default session and any non-default session shall be in accordance with the list in Table 7 and Table 8. 
Table 7 defines the timer resources requirements during defaultSession and non-defaultSession. 
Table 7 — Timer resources requirements during defaultSession 
Timing 
parameter 
Client 
Server 
PClient 
A single timer is required for each logical 
communication channel (physical and functional 
communication), 
e.g. 
each 
point-to-point 
communication 
requires 
a 
separate 
communication channel. 
N/A 
P2Server 
N/A 
A single timer is required for the enhanced 
response 
timing 
in 
order 
to 
ensure 
that 
subsequent negative response messages with 
negative response code 0x78 are transmitted 
prior to the expired P2*Server. 
P3Client_Phys 
A single timer is required per logical physical 
communication channel. 
N/A 
P3Client_Func 
A single timer is required per logical functional 
communication channel. 
N/A 
 
Table 8 defines the additional timer resources requirements during non-defaultSession. 
Table 8 — Additional timer resources requirements during non-defaultSession 
Timing 
parameter 
Client 
Server 
S3Client 
A single timer is required when using a 
periodically transmitted, functionally addressed 
TesterPresent (0x3E) request message to keep 
the servers in a non-defaultSession. There is no 
need for additional timers per activated diagnostic 
sessions. 
N/A 
A single timer is required for each point-to-point 
communication 
channel 
when 
using 
a 
sequentially transmitted, physically addressed 
TesterPresent (0x3E) request message to keep a 
single server in a non-defaultSession in case of 
the absence of another diagnostic request 
message then. 
S3Server 
N/A 
A single timer is required in the server, because 
only a single diagnostic session can be active at 
a time in a single server. 
 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 26 -->

| Communication phase                                                                                                                                              | Client error type                                                        | Client handling Physical communication Functional communication                                                                                                                                                                                                                               |                                                                                                                                                                                                                                                                                                                                      |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Request transmission                                                                                                                                             | T Data.con _ from transport/ne twork layer with a negative result value. | The client shall repeat the last request, after the time P3 following the Client Phys _ error indication. Restart S3 in the case of a Client physically addressed and sequentially transmitted TesterPresent (because S3 t has been stopped based on the Clien request message transmission). | The client shall repeat the last request, after the time P3 following the Client Func _ error indication.                                                                                                                                                                                                                            |
| P Client P* Client                                                                                                                                               | Timeout                                                                  | The client shall repeat the last request. Restart S3 in the case of a Client physically addressed and sequentially transmitted TesterPresent (because S3 has been stopped based on the Client request message transmission).                                                                  | Where the client does not know the number of servers responding, then this is the indication for the client that no further response messages are expected. No retry of the request message is required. The client shall completely receive all response messages that are in progress until it can continue with further requests. |
|                                                                                                                                                                  |                                                                          |                                                                                                                                                                                                                                                                                               | Where the client knows the number of responding servers, then this is the indication for the client that not all expected servers responded. The client shall repeat the request after it has completely received any response message that is in progress at the point in time the timeout occurs.                                  |
| Response reception                                                                                                                                               | T Data.ind _ from transport/ network layer with a negative result value. | The client shall repeat the last request. Restart S3 in the case of a Client physically addressed and sequentially transmitted TesterPresent (because S3 has been stopped based on the Client request message transmission).                                                                  | The client shall repeat the last request after it has completely received any response message that is in progress at the point in time the error has been indicated.                                                                                                                                                                |
| The client error handling defined shall be performed for a maximum of two times, which means that the worst-case of service request transmissions is three. 尝试次数 |                                                                          |                                                                                                                                                                                                                                                                                               |                                                                                                                                                                                                                                                                                                                                      |

| Communication phase | Server error type                                          | Server handling                                                                                                       |
| ------------------- | ---------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| Request reception   | T Data.ind from transport/ _ network layer with a negative | Restart S3 timer (because it has been stopped based on Server the previously received StartOfMessage indication). The |

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
7.7 Error handling 
Error handling for the application layer and session management to be fulfilled by the client and the server 
during physical and functional communication shall be in accordance with Table 9 and Table 10, in respect of 
which it is assumed that the client and the server implement the application and session layer timing 
according to this part of ISO 14229. 
Table 9 — Recommendation for a generic client error handling 
Communication 
phase 
Client error 
type 
Client handling 
Physical communication 
Functional communication 
Request 
transmission 
T_Data.con 
from 
transport/ne
twork layer 
with 
a 
negative 
result value. 
The client shall repeat the last request, 
after the time P3Client_Phys following the 
error indication.  
Restart S3Client in the case of a 
physically addressed and sequentially 
transmitted TesterPresent (because 
S3Client has been stopped based on the 
request message transmission). 
The client shall repeat the last request, 
after the time P3Client_Func following the 
error indication. 
PClient  
P*Client  
Timeout 
The client shall repeat the last request.  
Restart S3Client in the case of a 
physically addressed and sequentially 
transmitted TesterPresent (because 
S3Client has been stopped based on the 
request message transmission). 
Where the client does not know the 
number of servers responding, then 
this is the indication for the client that 
no further response messages are 
expected. No retry of the request 
message is required. 
The client shall completely receive all 
response 
messages 
that 
are 
in 
progress until it can continue with 
further requests. 
Where the client knows the number of 
responding servers, then this is the 
indication for the client that not all 
expected servers responded. 
The client shall repeat the request 
after it has completely received any 
response message that is in progress 
at the point in time the timeout occurs. 
Response 
reception 
T_Data.ind 
from 
transport/ 
network 
layer with a 
negative 
result value. 
The client shall repeat the last request. 
Restart S3Client in the case of a 
physically addressed and sequentially 
transmitted TesterPresent (because 
S3Client has been stopped based on the 
request message transmission). 
The client shall repeat the last request 
after it has completely received any 
response message that is in progress 
at the point in time the error has been 
indicated. 
The client error handling defined shall be performed for a maximum of two times, which means that the worst-case of 
service request transmissions is three. 
 
Table 10 defines the server error handling. 
Table 10 — Server error handling 
Communication 
phase 
Server error type 
Server handling 
Request reception 
T_Data.ind 
from 
transport/ 
network layer with a negative 
Restart S3Server timer (because it has been stopped based on 
the previously received StartOfMessage indication). The 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---
尝试次数
