---
source: 183-ISO 14229-2 2013 Road vehicles -- Unified diagnostic services (UDS) -- Part 2 Session layer services.pdf
doc_short: UDS 14229-2
category: protocol
chapter: 8
title: 8 Timing handling during communication
pages: 27-48
generated: 2026-06-12
---

# 8 Timing handling during communication

[Original PDF pages 27-48]


<!-- page 27 -->

| Communicatio phase    | n Server error type                                                      | Server handling                                                                                                                                                                |
| --------------------- | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
|                       | result value.                                                            | server shall ignore the request.                                                                                                                                               |
| Response transmission | T Data.con from transport/ _ network layer with a negative result value. | Restart S3 timer (because it has been stopped based on Server the previously received request message). The server shall not perform a retransmission of the response message. |

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
Communication 
phase 
Server error type 
Server handling 
result value. 
server shall ignore the request. 
Response 
transmission 
T_Data.con from transport/ 
network layer with a negative 
result value. 
Restart S3Server timer (because it has been stopped based on 
the previously received request message). The server shall 
not perform a retransmission of the response message. 
 
Timing handling during communication 
8.1 Physical communication 
8.1.1 
Physical communication during defaultSession – without SOM.ind 
Figure 8 graphically depicts the timing handling in the client and the server for a physically addressed request 
message without SOM.ind during the default session. 
 
Key 
 
Client T_Data.req: diagnostic application issues a request message to the transport/network layer. 
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Server starts 
the P2Server timer using the default value of P2Server = P2Server_max. 
 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P6Client = P6Client_max. The value of the PClient timer shall consider 
any latency that is involved based on the vehicle network design (communication over gateways, bus bandwidth, etc.).  
Server T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network layer 
within P2Server. Server stops the P2Server timer. 
Server T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. The client 
stops its PClient timer. 
Figure 8 — Physical communication during default session - without SOM.ind 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 28 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
8.1.2 
Physical communication during defaultSession – with SOM.ind 
Figure 9 graphically depicts the timing handling in the client and the server for a physically addressed request 
message with SOM.ind during the default session. 
 
 
Key 
 
Client T_Data.req: diagnostic application issues a request message to transport/network layer. 
Server T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage of a request 
message. 
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Server starts 
the P2Server timer using the default value of P2Server = P2Server_max. 
 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max. The value of the PClient timer shall consider 
any latency that is involved based on the vehicle network design (communication over gateways, bus bandwidth, etc.). For 
simplicity, the figure assumes that the client and the server are located on the same network. 
Server T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network layer 
within P2Server. Server stops the P2Server timer. 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage. Client stops 
the PClient timer. 
Server T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. 
Figure 9 — Physical communication during default session – with SOM.ind 
 
8.1.3 
Physical communication during defaultSession with enhanced response timing 
Figure 10 graphically depicts the timing handling in the client and the server for a physically addressed 
request message during the default session and the request of the server for an enhanced response timing 
(negative response code 0x78 handling). 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 29 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
 
Key 
 
Client T_Data.req: diagnostic application issues a request message to transport/network layer. 
Server T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage of a request 
message, if the transport/network layer supports the T_DataSOM.ind interfaces 
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Server starts 
the P2Server timer using the default value of P2Server = P2Server_max. 
 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max. 
Server T_Data.req: diagnostic application does not have the positive response message ready and issues negative response 
message with NRC = 0x78 by a T_Data.req to transport/network layer within P2Server. Server stops the P2Server timer. 
Server T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. Server starts 
the P2Server timer using the value of P2Server = P2*Server_max (default enhanced timing). 
 
In case the server can still not provide the requested information within the enhanced P2*Server, then a further negative response 
message including negative response code 0x78 can be sent by the server. This will cause the client to restart its PClient timer, using 
the enhanced reload value P2*Client. For simplicity, the figure only shows a single negative response message with negative 
response code 0x78. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the reception of a response message. Client stops the 
PClient timer and reloads the PClient timer with the value of P2*Client = P2*Client_max (default enhanced timing). 
Server T_Data.req: diagnostic application issues a response message (positive or negative response other than negative 
response code 0x78) to transport/network layer. Server stops the P2Server timer. 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application reception of a StartOfMessage of a response 
message, if the transport/network layer supports the T_DataSOM.ind interfaces. Client stops the PClient timer. 
Server T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the reception of a response message. When receiving 
this indication, the client stops its PClient timer if the transport/network protocol does not support a T_DataSOM.ind interface. 
Figure 10 — Physical communication during default session – Enhanced response timing 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 30 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
8.1.4 
Physical communication during a non-default session 
8.1.4.1 
Functionally addressed TesterPresent (0x3E) message 
Figure 11 graphically depicts the timing handling in the client and the server when performing physical 
communication during a non-default session (e.g. programmingSession) and using a functionally addressed, 
periodically transmitted TesterPresent (0x3E) request message that does not require a response message 
from the server.  
The handling of the PClient and P2Server timing is identical to the handling as described in 8.1.2. The only 
exception is that the reload values on the client side and the resulting time where the server shall send its final 
response time might differ. This is based on the transition into a session other than the default session where 
different PClient timing parameters might apply (see DiagnosticSessionControl (0x10) service in ISO 14229-1 
for details on how the timing parameters are reported to the client). 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---
但要重启S3Server计时

<!-- page 31 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
 
Key 
 
a 
Any testerPresent that is received during a disabled S3Server timer will be ignored by the server 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 32 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
Client T_Data.req: diagnostic application issues the DiagnosticSessionControl (0x10) request message to transport/network layer. 
 
The transport/network layer transmits the request message to the server.  
Client T_Data.con: transport/network layer issues to diagnostic application the reception of the DiagnosticSessionControl (0x10) 
request message. Now the response timing PClient as described in 8.1.2 applies. The generated T_Data.con in the client causes the 
start of the S3Client timer (session timer). Client starts its PClient timer using the default reload value P2Client = P2Client_max. 
 
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the DiagnosticSessionControl (0x10) 
request message. Now the response timing P2Server as described in 8.1.2 applies. 
Server T_Data.req: diagnostic application issues the DiagnosticSessionControl (0x10) positive response message to 
transport/network layer. For the figure given, it is assumed that the client requires a response from the server. 
Server T_Data.con: the completion of the transmission of the response message is indicated in the server via T_Data.con. Now 
the server starts its S3Server timer, which keeps the activated non-default session active as long as it does not time out. It is the 
client's responsibility to ensure that the S3Server timer is reset prior to its timeout to keep the server in the non-default session. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. Client stops 
the PClient timer. 
Client T_Data.req: diagnostic application issues a new request message to transport/network layer. 
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Any time the 
server is in the process of handling any diagnostic service, it stops its S3Server timer. Client starts its PClient timer using the default 
reload value P2Client = P2Client_max. 
 
Client T_Data.con: transport/network layer issues to diagnostic application the completion of the request message. 
Server T_Data.req: diagnostic application issues the positive response message to transport/network. 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage, if the 
T_DataSOM.ind interface is supported by the transport/network layer. Client stops the PClient timer. 
Client T_Data.req: once the S3Client timer is started in the client, this causes the transmission of a functionally addressed 
TesterPresent (0x3E) request message, which does not require a response message, each time the S3Client timer times out. 
Client T_Data.con: upon the indication of the completed transmission of the TesterPresent (0x3E) request message via 
T_Data.con of its transport/network layer, the client once again starts its S3Client timer. This means that the functionally addressed 
TesterPresent (0x3E) request message is sent on a periodic basis every time S3Client times out. 
 
Server T_Data.ind: any TesterPresent (0x3E) request message that is received during processing another request message can 
be ignored by the server, because it has already stopped its S3Server timer and will restart it once the service that is in progress is 
processed completely. 
Client T_Data.ind: upon transport/network layer issues to diagnostic application the completion of the response message. 
 
Server T_Data.con: when the diagnostic service is completely processed, then the server restarts its S3Server timer. This means 
that any diagnostic service, including TesterPresent (0x3E), resets the S3Server timer. A diagnostic service is considered to be in 
progress any time between the start of the reception of the request message (T_DataSOM.ind or T_Data.ind receive) and the 
completion of the transmission of the final response message, where a response message is required, or the completion of any 
action that is caused by the request, where no response message is required (point In time reached that would cause the start of 
the response message). 
Client T_Data.req: once the S3Client timer is started in the client, this causes the transmission of a functionally addressed 
TesterPresent (0x3E) request message, which does not require a response message, each time the S3Client timer times out. 
Client T_Data.con: upon the indication of the completed transmission of the TesterPresent (0x3E) request message via 
T_Data.con of its transport/network layer, the client once again starts its S3Client timer. This means that the functionally addressed 
TesterPresent (0x3E) request message is sent on a periodic basis every time S3Client times out. 
 
Server T_Data.ind: any TesterPresent (0x3E) request message that is received during an activated S3Server timer will reload the 
S3Server timer. 
Client T_Data.req: once the S3Client timer is started in the client, this causes the transmission of a functionally addressed 
TesterPresent (0x3E) request message, which does not require a response message, each time the S3Client timer times out. 
Client T_Data.con: upon the indication of the completed transmission of the TesterPresent (0x3E) request message via 
T_Data.con of its transport/network layer, the client once again starts its S3Client timer. This means that the functionally addressed 
TesterPresent (0x3E) request message is sent on a periodic basis every time S3Client times out. 
 
Server T_Data.ind: any TesterPresent (0x3E) request message that is received during an activated S3Server timer will reload the 
S3Server timer. 
Figure 11 — Physical communication during non-default session – functionally addressed 
TesterPresent

<!-- page 33 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
8.1.4.2 
Physically addressed TesterPresent (0x3E) message 
Figure 12 graphically depicts the timing handling in the client and the server when performing physical 
communication during a non-default session (e.g. programmingSession) and using a physically addressed 
TesterPresent (0x3E) request message that requires a response message from the server to keep the 
diagnostic session active in case of the absence of any other diagnostic service.

<!-- page 34 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
Key 
 
Client T_Data.req: diagnostic application issues the DiagnosticSessionControl (0x10) request message to transport/network layer. 
 
The transport/network layer transmits the request message to the server.  
Client T_Data.con: transport/network layer issues to diagnostic application the reception of the DiagnosticSessionControl (0x10) 
request message. Now the response timing PClient as described in 8.1.2 applies. The generated T_Data.con in the client causes the 
start of the S3Client timer (session timer). Client starts its PClient timer using the default reload value P2Client = P2Client_max. 
 
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the DiagnosticSessionControl (0x10) 
request message. Now the response timing P2Server as described in 8.1.2 applies. 
Server T_Data.req: diagnostic application issues the DiagnosticSessionControl (0x10) positive response message to 
transport/network layer. For the figure given, it is assumed that the client requires a response from the server. 
Server T_Data.con: the completion of the transmission of the response message is indicated in the server via T_Data.con. Now 
the server starts its S3Server timer, which keeps the activated non-default session active as long as it does not time out. It is the 
client's responsibility to ensure that the S3Server timer is reset prior to its timeout to keep the server in the non-default session. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. Client stops 
the PClient timer. 
Client T_Data.req: diagnostic application issues a new request message to transport/network layer. Whenever the client transmits 
a request message to the server (including the physically addressed TesterPresent (0x3E) message), it stops its S3Client timer. 
Server T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage, if the 
T_DataSOM.ind interface is supported by the transport/network layer. The reception of a StartOfMessage of the request message 
stops the S3Server timer in the server. 
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. 
 
Client T_Data.con: transport/network layer issues to diagnostic application the completion of the request message. In the case 
where the client does not require a response message it shall start its S3Client timer when it receives confirmation of the completion 
of the request message, which is indicated via T_Data.con. In this case the server starts its S3Server timer when it has completed the 
requested action. Client starts its PClient timer using the default reload value P2Client = P2Client_max. 
Server T_Data.req: diagnostic application issues the positive response message to transport/network. 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage, if the 
T_DataSOM.ind interface is supported by the transport/network layer. Client stops the PClient timer. 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. The 
generated T_Data.ind in the client causes the start of the S3Client timer (session timer). 
 
Server T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. Now the 
server starts its S3Server timer. 
Client T_Data.req: in case the client would not send any diagnostic request message prior to the timeout of S3Client, then the 
timeout of the S3Client timer causes the client to transmit a physically addressed TesterPresent (0x3E) request message.  
Server T_Data.ind: the reception of the TesterPresent (0x3E) request message is indicated in the server via T_Data.ind. This 
causes the server to stop its S3Server timer. Now the response timing as described in 8.1.2 applies. 
 
Client T_Data.con: the completion of the TesterPresent (0x3E) request message is indicated in the client via T_Data.con. Client 
starts its PClient timer using the default reload value P2Client = P2Client_max.  
Server T_Data.req: diagnostic application issues the TesterPresent (0x3E) response message to transport/network. 
Client T_Data.ind: the completion of the TesterPresent (0x3E) response message is indicated in the client via T_Data.ind, which 
causes the client to start its S3Client timer. 
 
Server T_Data.con: the completion of the TesterPresent (0x3E) response message is indicated in the server via T_Data.con, 
which causes the server to start its S3Server. In the case where the client would not require a response message, then it shall start 
its S3Client timer when it receives confirmation of the completion of the TesterPresent (0x3E) request message, which is indicated 
via T_Data.con. The server would start its S3Server timer when it has completed the requested action. For simplicity, the figure 
shows that a response is required. Client stops the PClient timer. 
Client T_Data.req: in case the client would not send any diagnostic request message prior to the timeout of S3Client, then the 
timeout of the S3Client timer causes the client to transmit a physically addressed TesterPresent (0x3E) request message. 
Server T_Data.ind: the reception of the TesterPresent (0x3E) request message is indicated in the server via T_Data.ind. This 
causes the server to stop its S3Server timer. Now the response timing as described in 8.1.2 applies. 
 
Client T_Data.con: the completion of the TesterPresent (0x3E) request message is indicated in the client via T_Data.con. Client 
starts its PClient timer using the default reload value P2Client = P2Client_max. 
Server T_Data.req: diagnostic application issues the TesterPresent (0x3E) response message to transport/network. 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 35 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
Client T_Data.ind: the completion of the TesterPresent (0x3E) response message is indicated in the client via T_Data.ind, which 
causes the client to start its S3Client timer. 
 
Server T_Data.con: the completion of the TesterPresent (0x3E) response message is indicated in the server via T_Data.con, 
which causes the server to start its S3Server. In the case where the client would not require a response message, then it shall start 
its S3Client timer when it receives confirmation of the completion of the TesterPresent (0x3E) request message, which is indicated 
via T_Data.con. The server would start its S3Server timer when it has completed the requested action. For simplicity, the figure 
shows that a response is required. 
Figure 12 — Physical communication during non-default session – Physically addressed 
TesterPresent 
 
8.2 Functional communication 
8.2.1 
Functional communication during defaultSession – without SOM.ind 
Figure 13 graphically depicts the timing handling in the client and two servers for a functionally addressed 
request message during the default session. From a server point of view, there is no difference in the timing 
handling compared to a physically addressed request message, but the client shall handle the timing different 
compared to physical communication. 
 
Key 
 
Client T_Data.req: diagnostic application issues functionally addressed request message to transport/network layer.  
All server T_Data.ind: transport/network layer issues to diagnostic application the completion of a request message. All servers 
start the P2Server timer using the value of P2Server = P2Server_max. 
 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P6Client = P6Client_max. The value of the PClient timer shall consider 
any latency that is involved based on the vehicle network design (e.g. communication over gateways, bus bandwidth, etc.). For 
simplicity, the figure assumes that the client and the server are located on the same network. 
Server #1 T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network 
layer within P2Server. Server stops the P2Server timer.  
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 36 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
Server #2 T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network 
layer within P2Server_max. Server stops the P2Server timer.  
Server #1 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. This will 
cause the client to restart its PClient timer, using the default reload value P6Client_max. 
Server #2 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. This will 
cause the client to restart its PClient timer, using the default reload value P6Client_max. 
Client: this is the indication for the client that no further response messages are expected and can continue with further requests. 
Figure 13 — Functional communication during default session – without SOM.ind 
 
8.2.2 
Functional communication during defaultSession – with SOM.ind 
Figure 14 graphically depicts the timing handling in the client and two servers for a functionally addressed 
request message during the default session. From a server point of view, there is no difference in the timing 
handling compared to a physically addressed request message, but the client shall handle the timing different 
compared to physical communication. 
 
Key 
 
Client T_Data.req: diagnostic application issues functionally addressed request message to transport/network layer.  
All server T_Data.ind: transport/network layer issues to diagnostic application the completion of a request message. All servers 
start the P2Server timer using the value of P2Server = P2Server_max. 
 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max. The value of the PClient timer shall consider 
any latency that is involved based on the vehicle network design (e.g. communication over gateways, bus bandwidth, etc.). For 
simplicity, the figure assumes that the client and the server are located on the same network. 
Server #1 T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network 
layer within P2Server. Server#1 stops the P2Server timer.  
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage. This will cause 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 37 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
the client to restart its PClient timer, using the default reload value P2Client_max. 
Server #2 T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network 
layer within P2Server_max. Server#2 stops the P2Server timer. 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage. This will cause 
the client to restart its PClient timer, using the default reload value P2Client_max. 
Server #1 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. 
Server #2 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. 
Client: this is the indication for the client that no further response messages are expected and can continue with further requests. 
Figure 14 — Functional communication during default session – with SOM.ind 
 
8.2.3 
Functional communication during defaultSession with enhanced response timing – with 
SOM.ind 
Figure 15 graphically depicts the timing handling in the client and two servers for a functionally addressed 
request message during the default session, where one server requests the enhanced response timing via a 
negative response message including negative response code 0x78.  
From a server point of view there is no difference in the timing handling compared to a physically addressed 
request message that requires enhanced response timing, but the client shall handle the timing differently 
compared to physical communication. 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 38 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
 
Key 
 
Client T_Data.req: diagnostic application issues functionally addressed request message to transport/network layer.  
All server T_Data.ind: transport/network layer issues to diagnostic application the completion of a request message. All servers 
start the P2Server timer using the value of P2Server = P2Server_max. 
 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max. The NRC 0x78 pending list is empty. The 
value of the PClient timer shall consider any latency that is involved based on the vehicle network design (e.g. communication over 
gateways, bus bandwidth, etc.). For simplicity, the figure assumes that the client and the server are located on the same network. 
Server #1 T_Data.req: diagnostic application does not have the positive response message ready and issues negative response 
message with NRC = 0x78 by a T_Data.req to transport/network layer within P2Server. Server#1 stops the P2Server timer. In case any 
of the addressed servers cannot provide the requested information within the P2Server response timing, it can request an enhanced 
response timing window by sending a negative response message including negative response code 0x78. 
Server#1 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. Server#1 
starts the P2Server timer using the value of P2*Server#1 = P2*Server_max (default enhanced timing). 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the reception of a response message. Client reloads 
the PClient timer with the value of P2*Client= P2*Client_max (default enhanced timing). An entry containing the response message address 
is added to the NRC 0x78 pending list.  
Server#2 T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network 
layer within P2Server. Server#2 stops the P2Server timer. 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage. This will cause 
the client to restart its PClient timer, using the default reload value P2*Client (default enhanced timing). 
Server #2 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 39 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. 
Server#1 T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network 
layer within P2*Server. Server#1 stops the P2Server timer. 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage. The entry 
matching the response message address is removed from the pending list and the list is now empty. That means no further 
response messages are pending. This causes the client to restart its PClient timer using the default reload value P2Client. 
Server #1 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. 
Figure 15 — Functional communication during default session – Enhanced response timing – with 
SOM.ind 
 
8.2.4 
Functional communication during non-default session – with SOM.ind 
Figure 16 graphically depicts the timing handling in the client and two servers for a functionally addressed 
request message during the non-default session (e.g. programmingSession), where one server requests an 
enhanced response timing via a negative response message including negative response code 0x78.

<!-- page 40 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 41 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
Key 
 
a 
Any testerPresent that is received during a disabled S3server timer will be ignored by the server 
Client T_Data.req: diagnostic application issues the functional addressed DiagnosticSessionControl (0x10) request message to 
transport/network layer. The transport/network layer transmits the request message to the servers.  
Client T_Data.con: transport/network layer issues to diagnostic application the reception of the DiagnosticSessionControl (0x10) 
request message. Now the response timing PClient as described in 8.1.2 and 8.1.3 applies. The value of the PClient timer shall 
consider any latency that is involved based on the vehicle network design (e.g. communication over gateways, bus bandwidth, 
etc.). For simplicity, the figure assumes that the client and the servers are located on the same network. The generated T_Data.con 
in the client causes the start of the S3Client timer (session timer). 
 
All Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the DiagnosticSessionControl 
(0x10) request message. All servers start the P2Server timer using the value of P2Server = P2Server_max. Now the response timing P2Server 
as described in 8.1.2 and 8.1.3 applies. 
Server#1 T_Data.req: diagnostic application issues the DiagnosticSessionControl (0x10) positive response message to 
transport/network layer within P2Server_max. Server#1 stops the P2Server timer. For the figure given, it is assumed that the client 
requires a response from the server. 
Server#1 T_Data.con: the completion of the transmission of the DiagnosticSessionControl (0x10) positive response message is 
indicated in the server#1 via T_Data.con. Now the server#1 starts its S3Server timer, which keeps the activated non-default session 
active as long as it does not time out. It is the client's responsibility to ensure that the S3Server timer is reset prior to its timeout to 
keep the server#1 in the non-default session. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. This will 
cause the client to restart its PClient timer, using the default reload value P2Client. 
Server#2 T_Data.req: diagnostic application issues the DiagnosticSessionControl (0x10) positive response message to 
transport/network layer within P2Server. Server#2 stops the P2Server timer. For the figure given, it is assumed that the client requires a 
response from the server. 
Server#2 T_Data.con: the completion of the transmission of the DiagnosticSessionControl (0x10) positive response message is 
indicated in the server#2 via T_Data.con. Now the server#2 starts its S3Server timer, which keeps the activated non-default session 
active as long as it does not time out. It is the client's responsibility to ensure that the S3Server timer is reset prior to its timeout to 
keep the server#2 in the non-default session. 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. This will 
cause the client to restart its PClient timer, using the default reload value P2Client. 
Client T_Data.req: once the S3Client timer is started in the client, this causes the transmission of a functionally addressed 
TesterPresent (0x3E) request message, which does not require a response message, each time the S3Client timer times out. 
Client T_Data.con: upon the indication of the completed transmission of the TesterPresent (0x3E) request message via 
T_Data.con of its transport/network layer, the client once again starts its S3Client timer. This means that the functionally addressed 
TesterPresent (0x3E) request message is sent on a periodic basis every time S3Client times out. 
 
All Server T_Data.ind: any TesterPresent (0x3E) request message that is received during an activated S3Server timer will reload the 
S3Server timer. 
Client: this is the indication for the client that no further response messages are expected and can continue with further requests. 
Client T_Data.req: diagnostic application issues functionally addressed request message to transport/network layer.  
All server T_Data.ind: transport/network layer issues to diagnostic application the completion of a request message. All servers 
start the P2Server timer using the value of P2Server = P2Server_max. Any time the server is in the process of handling any diagnostic 
service, it stops its S3Server timer. 
 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max. The value of the PClient timer shall consider 
any latency that is involved based on the vehicle network design (e.g. communication over gateways, bus bandwidth, etc.). For 
simplicity, the figure assumes that the client and the servers are located on the same network. 
Server #1 T_Data.req: diagnostic application does not have the positive response message ready and issues negative response 
message with NRC = 0x78 by a T_Data.req to transport/network layer within P2Server. Server#1 stops the P2Server timer. In case any 
of the addressed servers cannot provide the requested information within the P2Server response timing, it can request an enhanced 
response timing window by sending a negative response message including negative response code 0x78. 
Server#1 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. Server#1 
starts the P2Server timer using the value of P2*Server = P2*Server_max (default enhanced timing). 
 
Client T_Data.ind: transport/network layer issues to diagnostic application the reception of a response message. Client reloads the 
PClient timer with the value of P2*Client = P2*Client_max (default enhanced timing). An entry containing the response message address is 
added to the NRC 0x78 pending list. 
Server#2 T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network 
layer within P2Server. Server#2 stops the P2Server timer.

<!-- page 42 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage. This will cause 
the client to restart its PClient timer, using the default reload value P2*Client (default enhanced timing). 
Client T_Data.req: once the S3Client timer is started in the client, this causes the transmission of a functionally addressed 
TesterPresent (0x3E) request message, which does not require a response message, each time the S3Client timer times out. 
Client T_Data.con: upon the indication of the completed transmission of the TesterPresent (0x3E) request message via 
T_Data.con of its transport/network layer, the client once again starts its S3Client timer. This means that the functionally addressed 
TesterPresent (0x3E) request message is sent on a periodic basis every time S3Client times out. 
 
All Server T_Data.ind: any TesterPresent (0x3E) request message that is received during an activated S3Server timer will reload the 
S3Server timer. Any TesterPresent that is received during a disabled S3Server timer will be ignored by the server(s). 
Client T_Data.ind: upon transport/network layer issues to diagnostic application the completion of the response message. 
 
Server#2 T_Data.con: when the diagnostic service is completely processed, then the server#2 restarts its S3Server timer. This 
means that any diagnostic service, including TesterPresent (0x3E), resets the S3Server timer. A diagnostic service is considered to 
be in progress any time between the start of the reception of the request message (T_DataSOM.ind or T_Data.ind receive) and the 
completion of the transmission of the final response message, where a response message is required, or the completion of any 
action that is caused by the request, where no response message is required (point in time reached that would cause the start of 
the response message). 
Server#1 T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network 
layer within P2*Server. Server#1 stops the P2Server timer. 
Client T_DataSOM.ind: transport/network layer issues to diagnostic application the reception of a StartOfMessage. The entry 
matching the response message address is removed from the pending list and the list is now empty. That means no further 
response messages are pending. This causes the client to restart its PClient timer using the default reload value P2Client. 
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. 
 
Server#1 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. Now the 
server#1 starts its S3Server timer. 
Client T_Data.req: Each time the S3Client timer times out causes the transmission of a functionally addressed TesterPresent (0x3E) 
request message, which does not require a response message. 
Client T_Data.con: upon the indication of the completed transmission of the TesterPresent (0x3E) request message via 
T_Data.con of its transport/network layer, the client once again starts its S3Client timer. This means that the functionally addressed 
TesterPresent (0x3E) request message is sent on a periodic basis every time S3Client times out. 
 
All Server T_Data.ind: any TesterPresent (0x3E) request message that is received during an activated S3Server timer will reload the 
S3Server timer. 
Client T_Data.req: once the S3Client timer is started in the client, this causes the transmission of a functionally addressed 
TesterPresent (0x3E) request message, which does not require a response message, each time the S3Client timer times out. 
Client T_Data.con: upon the indication of the completed transmission of the TesterPresent (0x3E) request message via 
T_Data.con of its transport/network layer, the client once again starts its S3Client timer. This means that the functionally addressed 
TesterPresent (0x3E) request message is sent on a periodic basis every time S3Client times out. 
 
All Server T_Data.ind: any TesterPresent (0x3E) request message that is received during an activated S3Server timer will reload the 
S3Server timer. 
Figure 16 — Functional communication during non-default session – with SOM.ind 
 
The handling of the PClient and P2Server timing is identical to the handling as described in 8.1.2 and 8.1.3, the 
only exception being that the reload values on the client side and the resulting time the server shall send its 
final response time might differ. This is based on the transition into a session other than the default session 
where different PClient timing parameters might apply (see DiagnosticSessionControl (0x10) service in 
ISO 14229-1 for details on how the timing parameters are reported to the client). 
8.3 Minimum time between client request messages 
The minimum time between request messages transmitted by the client is required in order to allow for a 
polling driven service data interpretation in the server. Based on normal functionality, a server might process 
diagnostic request messages with a design-specific scheduling rate (e.g. 10 ms). The time for the diagnostic 
service data interpretation scheduler shall be smaller than the performance requirement P2Server in order to 
meet the server requirements as specified in 8.1.1, 8.1.2 and 8.1.3.

<!-- page 43 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
The timing parameter for the minimum time between request messages is divided into the following two timing 
parameters. 
 P3Client_Func: this timing parameter applies to any functionally addressed request message, because it can 
be the case that a server is not required to respond to a functionally addressed request message if it does 
not support the requested data. 
 P3Client_Phys: this timing parameter applies to any physically addressed request message where there is no 
response required to be transmitted by the server (suppressPosRspMsgIndicationBit = TRUE). 
In the case of physical communication where a response is required by the server, the client can transmit the 
next request immediately after the complete reception of the last response message, because the server has 
responded completely to the request — which means that the request is completely handled by the server. 
Figure 17 graphically depicts an example of a problem that can occur during functional communication, when 
the client transmits the next request immediately after it has determined that all expected servers responded 
to a previous request message.  
This scenario does not only apply to functionally addressed requests but also to physically addressed 
requests where the client does not want to receive any response message (suppressPosRspMsgIndicationBit 
= TRUE). 
In order to handle the described scenarios, the minimum times P3Client_Phys and P3Client_Func, between the end of 
a physically or functionally addressed request message and the start of a new physically or functionally 
addressed request message, are defined for the client.  
a) The value of P3Client_Phys will be identical to P2Server_max for the physically addressed server. The timing 
applies to any physically addressed request message in any diagnostic session (default and non-default 
session) and in case no response is required by the server. 
The P3Client_Phys timer is started in the client each time a physically addressed request message with no 
response required is successfully transmitted onto the bus, which is indicated via T_Data.con in the client. 
When the client wants to transmit a new physically addressed request message following a previous 
request that was completely handled, then this is only allowed in case the P3Client_Phys timer is no longer 
active at the time the client wants to transmit the physically addressed request message. In case 
P3Client_Phys would still be active at the point in time the client would like to transmit a new physically 
addressed request message, then the transmission shall be postponed until P3Client_Phys is timed out. 
b) The value of P3Client_Func will be the maximum (worst-case) value of all functionally addressed server's 
P2Server_max for any functionally addressed request message in any diagnostic session (default and non-
default session). 
The P3Client_Func timer is started in the client each time a functionally addressed request message with 
response required or with no response required is successfully transmitted onto the bus, which is 
indicated via T_Data.con in the client. When the client wants to transmit a new functionally addressed 
request message following a previous request that was completely handled, then this is only allowed in 
case the P3Client_Func timer is no longer active at the time the client wants to transmit the functionally 
addressed request message. In case P3Client_Func would still be active at the point in time the client would 
like to transmit a new functionally addressed request message, then the transmission shall be postponed 
until P3Client_Func is timed out. 
NOTE 
“Completely handled” means that either no response is received in case no response is required, all expected 
responses to a functionally addressed request are received in case the responding servers are known and responses are 
required or a PClient timeout occurred in case the responding servers are not known and responses are required. 
The requirement for the server is that it shall start with its response message within P2Server. This means that 
the diagnostic data interpretation rate of the server shall be less than P2Server_max.

<!-- page 44 -->

|     |     |
| --- | --- |
| .r  | eq  |

|     |     |     |                            | functional request |                    |     |       |     |     |
| --- | --- | --- | -------------------------- | ------------------ | ------------------ | --- | ----- | --- | --- |
|     |     |     |                            |                    |                    |     |       | .in | d   |
|     |     |     |                            |                    |                    |     |       |     |     |
|     | d   |     |                            |                    | response message#1 |     | .r .c |     |     |
|     |     |     | functional request P2start |                    |                    |     | .in   |     |     |
| .r  | eq  |     |                            | functional request |                    |     |       |     |     |
|     |     |     |                            |                    |                    |     |       | .in | d   |
|     |     |     |                            |                    |                    |     |       |     |     |

| .c  | on  |
| --- | --- |
|     |     |

| .c  | on  |
| --- | --- |
|     |     |

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
functional
request
time
time
Client
T_Data
.req
.ind
.req
.ind
.con
Stop
Start
Restart
Start
response 
message#1
P6Client
P2start
functional
request
.req
.ind
.con
.ind
.ind
.con
Pclient
P2server#1
P2server#2
Server #1
T_Data
(fast server)
Server #2
T_Data
(slow server)
P2start
P2start
a
P2Client or P6Client
 
Key 
 
a 
diagnostic service data interpretation rate of server#2 
Client T_Data.req: diagnostic application issues a request message to transport/network layer. 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max. 
 
All Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. All 
servers start the P2Server timer using the default value of P2Server = P2Server_max. 
Server#1 T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network 
layer within P2Server. Server#1 stops the P2Server timer. For the request message, it is assumed that only server #1 supports the 
requested information, which means that there will be no response from server#2. Server#1 is a fast server and can immediately 
process the received request message and transmits its response within P2Server.  
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. The client 
only expected a response message from server #1, therefore it stops its timer PClient. 
 
Server#1 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. 
Client T_Data.req: diagnostic application issues a request message to transport/network layer. The client would send the next 
request right after the completion of all expected response messages. 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max (if T_DataSOM.ind is supported) or P6Client 
= P6Client_max). 
 
Server#1 T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Server#1 
starts the P2Server timer using the default value of P2Server = P2Server_max. 
 
Server#2 T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. The 
request message will only be processed by the fast server#1, because server#2 did not yet handle the previous request. Any 
request message that is received during the diagnostic service data interpretation rate of server#2 will be ignored by the server#2.  
Server#2: Server #2 is a slow server and interprets received requests on a periodic basis (diagnostic service data interpretation 
rate). In the worst-case, the last check for incoming request a message is prior to the transport/network layer reception of the 
functionally addressed request message. This would mean that the request would be stored in a buffer and processed at the 
earliest the next time the scheduler checks for an incoming request. When server#2 processes the request, then it determines 
that it does not need to answer, because it does not support the requested information (e.g. server sends no response message 
because the negative response code requestOutOfRange is always suppressed in case of a functionally addressed request 
message). As shown in the figure, this would be after the completion of the response message of server#1, and even after the 
completion of the next request message transmitted by the client.

<!-- page 45 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
Figure 17 — Example of critical issue when transmitting next request too early 
Figure 18 graphically depicts the P3Client_Func timing handling for the client (based on the communication 
scenario illustrated in Figure 16). In addition, Figure 18 shows the handling of a functionally addressed 
TesterPresent (0x3E) request message in the client in the case in which the P3Client_Func timer is still active 
when S3Client times out (request will be postponed until P3Client_Func times out).  
 
 
Key 
 
a 
diagnostic service data interpretation rate of server#2 
b 
functional TesterPresent delay 
Client T_Data.req: diagnostic application issues a request message to transport/network layer. 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max (if T_DataSOM.ind is supported) or P6Client = 
P6Client_max) and, furthermore, its P3Client_Func timer. 
 
All Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. All servers 
start the P2Server timer using the default value of P2Server = P2Server_max. All servers stop the S3Server timer. 
Server#1 T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network 
layer within P2Server. Server#1 stops the P2Server timer. For the request message, it is assumed that only server #1 supports the 
requested information, which means that there will be no response from server#2. Server#1 is a fast server and can immediately

<!-- page 46 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
process the received request message and transmits its response within P2Server.  
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. The client 
only expected a response message from server #1, therefore it stops its PClient timer. 
 
Server#1 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. Now the 
server#1 starts its S3Server timer.  
Server#2: Server #2 is a slow server and interprets received requests on a periodic basis (diagnostic service data interpretation 
rate). In the worst-case, the last check for incoming request a message is prior to the transport/network layer reception of the 
functionally addressed request message. This would mean that the request would be stored in a buffer and processed at the 
earliest the next time the scheduler checks for an incoming request. When server#2 processes the request, then it determines that 
it does not need to answer, because it does not support the requested information (e.g. server sends no response message 
because the negative response code requestOutOfRange is always suppressed in case of a functionally addressed request 
message). Now the server#2 stops the P2Server timer and starts its S3Server timer.  
Client: Even if the client has received all expected response messages to a functionally addressed request message, it shall wait 
until P3Client_Func times out before it is allowed to transmit the next request message. At the point in time P3Client_Func times out. 
Client T_Data.req: diagnostic application issues a request message to transport/network layer. The client would send the next 
request right after the completion of all expected response messages. 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its PClient timer using the default reload value P2Client = P2Client_max (if T_DataSOM.ind is supported) or P6Client = 
P6Client_max) and, furthermore, its timer P3Client_Func. 
 
All Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. All servers 
start the P2Server timer using the default value of P2Server = P2Server_max. All servers stop the S3Server timer.  
Server#1 T_Data.req: diagnostic application has prepared the response message and issues a T_Data.req to transport/network 
layer within P2Server_max. Server#1 stops the P2Server timer. For the request message, it is assumed that only server #1 supports the 
requested information, which means that there will be no response from server#2. Server#1 is a fast server and can immediately 
process the received request message and transmits its response within P2Server.  
Client T_Data.ind: transport/network layer issues to diagnostic application the completion of the response message. The client 
only expected a response message from server #1, therefore it stops its PClient timer. 
 
Server#1 T_Data.con: transport/network layer issues to diagnostic application the completion of the response message. Now the 
server#1 starts its S3Server timer.  
Client: The S3Client timer of the client times out, which forces the client to transmit a functionally addressed TesterPresent (0x3E) 
request message, not requiring a response message from the addressed server(s). Based on the situation in which the P3Client_Func 
timer is still active at this point in time, the transmission of the TesterPresent (0x3E) shall be postponed until the expiration of the 
P3Client_Func timer. 
Server#2: Server #2 is a slow server and interprets received requests on a periodic basis (diagnostic service data interpretation 
rate). In the worst-case, the last check for incoming request a message is prior to the transport/network layer reception of the 
functionally addressed request message. This would mean that the request would be stored in a buffer and processed at the 
earliest the next time the scheduler checks for an incoming request. When server#2 processes the request, then it determines that 
it does not need to answer, because it does not support the requested information (e.g. server sends no response message 
because the negative response code requestOutOfRange is always suppressed in case of a functionally addressed request 
message). Now the server#2 stops the P2Server timer and starts its S3Server timer.  
Client T_Data.req: When the P3Client_Func timer times out, the functionally addressed TesterPresent (0x3E) request can be 
transmitted by the client via T_Data.req. 
Client T_Data.con: upon the indication of the completed transmission of the TesterPresent (0x3E) request message via 
T_Data.con of its transport/network layer, the client once again starts its S3Client timer. This means that the functionally addressed 
TesterPresent (0x3E) request message is sent on a periodic basis every time S3Client times out. Client starts its PClient timer using the 
default reload value P2Client = P2Client_max (if T_DataSOM.ind is supported) or P6Client = P6Client_max) and, furthermore, its timer 
P3Client_Func.. 
 
All Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Any 
TesterPresent (0x3E) request message that is received during an activated S3Server timer will reload the S3Server timer.  
Figure 18 — Minimum time between functionally addressed request messages (P3Client_Func)

<!-- page 47 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
Figure 19 graphically depicts the P3Client_Phys timing handling for the client. The figure shows the handling of a 
physically addressed request that does not require a response and of the functionally addressed 
TesterPresent (0x3E) request message in the client when S3Client times out.  
 
 
Key 
 
a 
diagnostic service data interpretation rate  
b 
any testerPresent that is received during a disabled S3server timer can be ignored by the server 
Client T_Data.req: diagnostic application issues a request message to transport/network layer that does not require a response.  
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. Client starts its P3Client_Phys timer using the default reload value P3Client_Phys = P3Client_Phys_max. There is no response required 
to be transmitted, therefore the client does not need to start its PClient timer. 
 
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Server starts 
the P2Server timer using the default value of P2Server = P2Server_max and in any non-default session the S3Server timer is now stopped. 
Client T_Data.req: The S3Client timer of the client times out, which forces the client to transmit a functionally addressed 
TesterPresent (0x3E) request message, not requiring a response message from the addressed server(s). It is assumed that the 
P3Client_Func timer is no active at this point in time, which means that the request is transmitted immediately. 
Client T_Data.con: upon the indication of the completed transmission of the TesterPresent (0x3E) request message via 
T_Data.con of its transport/network layer, the client once again starts its S3Client timer. This means that the functionally addressed 
TesterPresent (0x3E) request message is sent on a periodic basis every time S3Client times out. 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---

<!-- page 48 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
 
Server T_Data.ind: any TesterPresent (0x3E) request message that is received during processing another request message can 
be ignored by the server, because it has already stopped its S3Server timer and will restart it once the service that is in progress is 
processed completely. 
Server: Server interprets received requests on a periodic basis (diagnostic service data interpretation rate). The request is 
processed the next time the scheduler checks for incoming requests. The completed execution of the service would restart the 
S3Server timer during any non-default session and stops the P2Server timer.  
Client T_Data.req: when the P3Client_Phys timer times out in the client, the client can transmit the next physically addressed request 
message by issuing T_Data.req to its transport/network layer. 
Client T_Data.con: transport/network layer issues to diagnostic application the confirmation of the completion of the request 
message. The client now starts its P3Client_Phys timer again. There is no response required to be transmitted, therefore the client does 
not need to start its PClient timer. 
 
Server T_Data.ind: transport/network layer issues to diagnostic application the completion of the request message. Server starts 
the P2Server timer using the default value of P2Server = P2Server_max and in any non-default session the S3Server timer is now stopped. 
Server: Server interprets received requests on a periodic basis (diagnostic service data interpretation rate). The request is 
processed the next time the scheduler checks for incoming requests. The completed execution of the service would restart the 
S3Server timer during any non-default session and stops the P2Server timer.  
Figure 19 — Minimum time between physically addressed request messages (P3Client_Phys)
