---
source: 183-ISO 14229-2 2013 Road vehicles -- Unified diagnostic services (UDS) -- Part 2 Session layer services.pdf
doc_short: UDS 14229-2
category: protocol
chapter: 6
title: 6 Session layer services
pages: 10-14
generated: 2026-06-12
---

# 6 Session layer services

[Original PDF pages 10-14]


<!-- page 10 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
Session layer services 
6.1 General 
The service interface defines a set of services that are needed to access the functions offered by the session 
layer, i.e. transmission/reception of data and setting of protocol parameters. 
All session layer services have the same general structure. The service primitives define how a service user 
(e.g. diagnostic application) cooperates with a service provider (e.g. session layer). To define the services, 
three types of service primitives are specified: 
 a service request primitive S_Data.request, used by the higher application layer to pass control 
information or data required to be transmitted to the session layer (i.e. the service provider is being 
requested by the service user to process control information or to transmit data); 
 a service indication primitive S_Data.indication, used by the session layer to pass status information and 
received data to the higher application layer (i.e. the service user is being informed by the service 
provider about an internal event of the session layer or the service request of a peer protocol layer entity 
service user);  
 a service confirmation primitive S_Data.confirm used by the session layer to pass status information to 
the application layer (i.e. the service user is being informed by service provider about the result of a 
preceding service request of the service user); 
All session layer services have the same general format. Service primitives are written in the form: 
service_name.type 
( 
 parameter A,  
 parameter B,  
 parameter C 
[, parameter X, ...] 
) 
Where: 
 "service_name" is the name of the service (e.g. S_Data),  
 "type" indicates the type of the service primitive (e.g. request, indication, confirm), 
 "parameter A, ..." is the S_PDU (Session layer Protocol Data Unit) as a list of values passed by the 
service primitive (e.g. addressing information, Data, Length, Result), 
 "parameter A, parameter B, parameter C" are mandatory parameters that shall be included in all service 
calls, 
 "[parameter X]" is an optional parameter that is included if specific conditions are fulfilled. 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---
应用层向会话成传递控制信息
会话层向应用层传递状态信息或者接受到的数据

<!-- page 11 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
Figure 2 shows the session layer service primitives for a single frame message. 
 
 
Figure 2 — Session layer service primitives – Single frame message  
 
Figure 3 shows the session layer service primitives for a multiple frame message, if the transport/network 
layer supports the T_DataSOM.ind interfaces.  
 
T_DataSOM.ind
S_Data.ind
S_Data.req
S_Data.con
T_Data.ind
T_Data.req
T_Data.con
Session Layer
Session Layer
Sender
Receiver
time
Application Layer
Receiver
Application Layer
Sender
Message
 
Key 
 
optional, i.e. the transport/network layer supports the T_DataSOM.ind interfaces 
Figure 3 — Session layer service primitives – Multiple frame message 
 
The following communication scenarios shall be distinguished: 
a) 
physical communication during 
1) 
default session, and 
2) 
non-default session — session handling required; 
b) 
functional communication during 
1) 
default session, and 
2) 
non-default session — session handling required. 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---
client
server
由传输层或网络层指示
要区分物理和功能寻址通信场景

<!-- page 12 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
For all cases, the possibility of requesting an enhanced response-timing window by the server via a negative 
response message, including a negative response code 0x78, shall be considered. The transport/network 
layer services as defined in different ISO standards (e.g. ISO 15765-2 DoCAN or ISO 10681-2 CoFR) are 
used to perform the diagnostic session management timing in the client and the server. 
6.2 Specification of session layer service primitives 
6.2.1 
General 
In order to describe the function of the session layer, services provided to higher layers and the internal 
operations of the session layer have to be considered. 
6.2.2 
S_Data.request 
The service primitive requests transmission of S_Data with S_Length number of bytes from the sender to the 
receiver peer entities identified by the address information in S_SA, S_TA, S_TAtype, and S_AE. Each time 
the S_Data.request service is called, the session layer shall signal the completion (or failure) of the message 
transmission to the service user by means of the issuing of an S_Data.confirm service call. 
S_Data.request 
( 
 S_Mtype, 
 S_SA, 
 S_TA, 
 S_TAtype, 
 [S_AE], 
 S_Data [Data#1, Data#2, …, Data#n ], 
 S_Length 
) 
6.2.3 
S_Data.confirm 
The S_Data.confirm service is issued by the session layer. The service primitive confirms the completion of an 
S_Data.request service identified by the address information in S_SA, S_TA, S_TAtype, and S_AE. The 
parameter S_Result provides the status of the service request. 
S_Data.confirm 
( 
 S_Mtype, 
 S_SA, 
 S_TA, 
 S_TAtype, 
 [S_AE], 
 S_Result 
) 
6.2.4 
S_Data.indication 
The S_Data.indication service is issued by the session layer. The service primitive indicates S_Result events 
and delivers S_Data with S_Length bytes received from a peer protocol entity identified by the address 
information in S_SA, S_TA, S_TAtype to the adjacent upper layer. 
服务器通过0x78请求增强型响应时间的情况：
意味着用户需要回响应
如：收发CAN ID
如：寻址类型

<!-- page 13 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved 
 
The parameters S_Data and S_Length are only valid if S_Result equals S_OK. 
S_Data.indication 
( 
 S_Mtype,  
 S_SA, 
 S_TA, 
 S_TAtype, 
 [S_AE], 
  S_Data [Data#1, Data#2, …, Data#n], 
 S_Length, 
 S_Result 
) 
6.3 Session data unit specification 
6.3.1 
S_Mtype, Session layer message type 
Type:  
enumeration 
Range:  diagnostics, remote diagnostics 
Description:  
The parameter Mtype shall be used to identify the type and range of address information parameters included 
in a service call. This part of ISO 14229 specifies a range of two values for this parameter. The intention is 
that users of the document can extend the range of values by specifying other types and combinations of 
address information parameters to be used with the transport/network layer protocol specified in this 
document. For each such new range of address information, a new value for the Mtype parameter shall be 
specified to identify the new address information. 
 If S_Mtype = diagnostics, then the address information shall consist of the parameters S_SA, S_TA, and 
S_TAtype. 
 If S_Mtype = remote diagnostics, then the address information shall consist of the parameters S_SA, 
S_TA, S_TAtype, and S_AE.  
6.3.2 
S_SA, Session layer source address 
Type: 
2 byte unsigned integer value 
Range: 0x0000 – 0xFFFF 
Description:   
S_SA parameter shall be used to encode the sending session layer protocol entity. The parameter S_SA shall 
be used to encode client and server identifiers. 
6.3.3 
S_TA, Session layer target address 
Type: 
2 byte unsigned integer value 
Range: 0x0000 – 0xFFFF 
Description:  
S_TA parameter shall be used to encode the receiving session layer protocol entity. The parameter S_TA 
shall be used to encode client and server identifiers. 
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---
11位CAN ID情况
29位CAN ID情况

<!-- page 14 -->

ISO 14229-2:2013(E) 
© ISO 2013 – All rights reserved
 
6.3.4 
S_TAtype, Session layer target address type 
Type: 
enumeration 
Range: physical, functional 
Description: 
The parameter S_TAtype is a configuration attribute to the S_TA parameter. It shall be used to encode the 
communication model used by the communicating peer entities of the communication layer. Two 
communication models are specified: '1 to 1' communication, called physical addressing, and '1 to n' 
communication, called functional addressing. 
 Physical addressing (1-to-1 communication) shall be supported for all types of session layer messages. 
 Functional addressing (1-to-n communication) shall be supported. The transport/network layer 
requirements may restrict the usage of functional addressing (e.g. SingleFrame on CAN data link layer). 
6.3.5 
S_AE, Session layer Address Extension (optional parameter) 
Type: 
2 byte unsigned integer value 
Range: 0x0000 - 0xFFFF 
Description: 
The S_AE parameter is used to extend the available address range for large networks, and to encode both 
sending and receiving transport/network layer entities of subnets other than the local network where the 
communication takes place. S_AE is only part of the addressing information if Mtype is set to remote 
diagnostics. 
6.3.6 
S_Length 
Type:  
 
4 Byte  
Range:   
0x0000 0000 – 0xFFFF FFFF 
Description:  This parameter includes the length of data to be transmitted/received. 
6.3.7 
S_Data 
Type:  
 
string of bytes 
Range:   
not applicable 
Description:  This parameter includes all data to be exchanged by the higher layer entities. 
6.3.8 
S_Result 
Type:  
 
enumeration 
Range:   
S_OK, S_NOK  
Description:  This parameter contains the status related to the outcome of a service execution.  
--`,,,,,,,``,,```,,`,,``,,,,``-`-`,,`,,`,`,,`---
