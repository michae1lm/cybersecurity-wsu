# Wireshark packet encapsulation

Source attachment: `wireless_week3.1.pdf`. Text transcription; images, capture files and private links are omitted.

Packet Encapsulation & Decapsulation with Wireshark
(Chapter 4: Protocol Architectures & Internetworking)

Overview & Objectives

In this lab you will capture and analyze real network packets to see how data is encapsulated
at each layer (Application →Transport →Internet →Link/Physical) and then decapsulated at
the receiver, as introduced in Chapter 4. By the end, you should be able to:

• Identify and explain each header in a frame/packet/segment (Ethernet, IP, TCP/UDP, and an
application protocol).

• Describe how the Internet layer (IP) enables internetworking across heterogeneous links.

• Use Wireshark display filters to isolate and study specific protocols (HTTP, DNS, ICMP, TCP
handshakes).

Academic Integrity & Ethics

Capture only your own machine’s traffic. Do not intercept others’ data. Use a plain-HTTP
local server provided in this lab, or benign public sites, for application-layer demonstrations.

Prerequisites

• Wireshark (latest stable) installed: [online resource — see original Canvas]

• A browser and terminal (Command Prompt/PowerShell on Windows; Terminal on macOS/Linux).

• (Optional) Python 3 for a quick local HTTP server: python -m http.server 8000

Part A — Choose an Interface & Verify Link Layer

Goal: Verify you are capturing on the active interface and recognize the link-layer type.

A1. Open Wireshark →Home. Note your active interface (typically the one with increasing packet
counters).

A2. Start a short capture (10–15 seconds). Stop.

A3. In the packet list, click a frame and expand the topmost header. Confirm the link type (e.g.,
Ethernet II ). Take a screenshot with the Frame and Ethernet sections expanded.

A4. Note the Source and Destination MAC addresses. Briefly describe the role of the link layer
in local delivery vs. the role of IP for internetwork routing (Chapter 4).

1

Part B — Observe DNS (UDP) & ICMP to Warm Up

Goal: See common non-TCP protocols and practice filters.

B1. Start a new capture.

B2. In a terminal, run a few name lookups (any OS):

• nslookup wsu.edu   or   nslookup example.com

B3. In Wireshark, set the display filter to dns and press Enter. Click a DNS Standard query. Expand
UDP and DNS. Screenshot.

B4. Clear the filter. In a terminal, send 4 pings:

• Windows: ping -n 4 wsu.edu    macOS/Linux: ping -c 4 wsu.edu

B5. Filter by icmp. Click an Echo (request) and Echo (reply); expand IP and ICMP. Screenshot.

B6. In 2–3 sentences: Why does DNS typically use UDP? What does ICMP do? (Relate to transport
vs. network layer responsibilities from Chapter 4):contentReference[oaicite:6]index=6.

Part C — Create Plain HTTP Traffic (Local or Safe Remote)

Goal: Capture clear application-layer headers to match the layering diagrams

C1. Option 1 (Recommended, Local HTTP): In a folder with a few files, run:

python -m http.server 8000

Then browse to [online resource — see original Canvas] Click around a couple files.

C2. Option 2 (Remote HTTP): Visit a plain-HTTP site (one that does not auto-redirect to
HTTPS). If everything redirects to HTTPS, use Option 1.

C3. In Wireshark, use filter tcp.port == 8000 (for Option 1) or http if visible.

C4. Select a single HTTP request packet. In the middle pane, expand (top to bottom): Hypertext
Transfer Protocol →Transmission Control Protocol →Internet Protocol Version 4 →Ethernet
II.

C5. Take a screenshot with all four layers expanded so the header stack is visible.

C6. Do the same for the corresponding HTTP response packet.

Part D — Find the TCP 3-Way Handshake

Goal: Identify how reliable transport is established (SYN, SYN+ACK, ACK).

D1. In Wireshark, add the filter tcp.flags.syn == 1 && tcp.flags.ack == 0 to find initial SYNs.

D2. Right-click a SYN →Follow →TCP Stream. In the stream, locate the three handshake packets
(SYN →SYN/ACK →ACK).

D3. Screenshot one of these packets with the TCP header expanded. Describe the purpose of the
handshake and how it relates to reliable delivery at the Transport layer (Chapter 4):contentRe-
ference[oaicite:8]index=8.

2

Part E — Encapsulation & Decapsulation Diagram

Goal: Synthesize what you observed into a clear layered view (cf. Figures 4.1 & 4.2).:contentRef-
erence[oaicite:9]index=9

E1. Choose one complete HTTP exchange (one request and its response).

E2. Draw (by hand or software) a diagram showing:

• Application data (HTTP) encapsulated inside TCP segment; TCP encapsulated inside IP
datagram; IP encapsulated inside Ethernet frame.

• Label key fields you can see in Wireshark (e.g., TCP ports, IP src/dst, MAC src/dst).

E3. Save as PDF or image and include in your report. In 3–5 sentences, relate your diagram to the
chapter’s depiction of encapsulation/decapsulation:contentReference[oaicite:10]index=10.

Part F — Internetworking Reflection

Goal: Connect captures to the idea that IP enables communication across heterogeneous networks
via routers (cf. Figs. 4.5–4.8).:contentReference[oaicite:11]index=11

F1. Briefly explain why your HTTP traffic could traverse different network types (Wi-Fi/LAN,
ISP, etc.) without the application needing to know link details. Reference the Internet layer’s
role:contentReference[oaicite:12]index=12.

F2. Optional: Run a traceroute to the remote host you used (or any domain) and paste the first
8–12 hops. In one paragraph, connect the idea of routers making per-hop forwarding decisions
at IP to Chapter 4’s treatment of internetworking:contentReference[oaicite:13]index=13.

Analysis Questions (Answer Concisely)

Q1. In your HTTP request packet, list the Layer 2/3/4 source/destination addresses and ports.
For each layer, state the unit name (Frame, Datagram/Packet, Segment) as used in Chapter 4.

Q2. Compute the header overhead for that packet: Ethernet (assume 14 B) + IPv4 (typ. 20 B if no
options) + TCP (typ. 20 B if no options). What fraction of the total frame size is overhead vs.
payload?

Q3. Compare one DNS query to your HTTP request: How does UDP differ from TCP in headers
and behavior? Tie to transport-layer responsibilities.

Q4. From your traceroute (if performed), where do you think LAN ends and WAN/ISP begins? Why
are routers required for that boundary, while bridges would not suffice?

3
