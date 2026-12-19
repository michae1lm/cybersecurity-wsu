# Communication networks

Source attachment: `wireless-week2-2.pdf`. Text transcription; images, capture files and private links are omitted.

1  Questions

1.1  Q1. LAN, MAN, and WAN

Analyze the network structure of Washington State University (WSU) in
terms of LAN, MAN, and WAN (Internet).

1.2  Q2. Bus Network Security

Analyze a bus network from a security perspective.

1.3  Q3. Quality of Service (QoS)

To observe how Quality of Service (QoS) works in practice when real-time
traffic (video conferencing) and non-real-time streaming (YouTube video)
compete for network resources, use an online speed test to measure through-
put and latency under different conditions.

Tools Needed

• A computer with Internet access

• Zoom (or another video conferencing tool)

• Web browser

• Online speed test website:

– [online resource — see original Canvas]

– or [online resource — see original Canvas]

• YouTube (play a high-quality video, e.g., 1080p)

Procedure

1. Baseline Measurement:

Close all unnecessary applications.

Open [online resource — see original Canvas] (or [online resource — see original Canvas] and run
a test.

1

Record download speed, upload speed, and latency.

2. Zoom Only:

Start a Zoom meeting with your camera and microphone turned on.

While Zoom is active, repeat the speed test.

Record the results.

3. Zoom + YouTube:

Keep Zoom active. Open YouTube and stream a video at 1080p or
higher.

Immediately run the speed test again.

Record the results and note how Zoom performance feels.

4. YouTube Only:

Close Zoom. Keep the YouTube stream running and repeat the speed
test.

Record the results.

Analysis Questions

• How did throughput and latency change when Zoom was active?

• Did adding YouTube traffic increase latency or reduce throughput?

• Which traffic type (Zoom or YouTube) appeared to be prioritized by
the network?

• Why can YouTube tolerate delay more easily than Zoom?

Note: If your Internet connection is very fast, the difference in through-
put and latency may be minimal because the network is not congested. In
this case, discuss why QoS effects become more important when network
resources are limited (e.g., slower links or multiple simultaneous streams).

2

Figure 1: Circuit-switched network with four switches A, B, C, and D.

1.4  Q4. Circuit Switching

Consider the circuit-switched network shown in the figure above, with circuit
switches A, B, C, and D. Suppose there are

14 circuits between A–B,    18 circuits between B–C,

12 circuits between C–D,    18 circuits between D–A.

Answer the following questions:

1. What is the maximum number of connections that can be ongoing
in the network at any one time?

2. Suppose that the maximum number of connections are all ongoing.
What happens when another call connection request arrives at the net-
work?

3. Suppose that every connection requires 2 consecutive hops, and calls
are connected clockwise. For example:

A →C,   B →D,   C →A,   D →B

3

With these constraints, what is the maximum number of connec-
tions that can be ongoing in the network at any one time?

4. Suppose that 14 connections are needed from A →C, and 19 connec-
tions are needed from B →D.

Can we route these calls through the four links to accommodate all 33
connections?

Answer Yes or No.

1.5  Q5. Packet Size and Fragmentation

Investigate how packet size affects transmission and observe fragmentation
behavior when a packet exceeds the network’s Maximum Transmission Unit
(MTU).

Tools Needed

• A computer with Internet access

• Command Prompt (Windows) or Terminal (macOS/Linux)

Procedure

1. Baseline pings:

From a terminal, ping a stable host (e.g., google.com) using several
payload sizes and record the round-trip time for each.

• Windows: ping google.com -l 32, -l 500, -l 1400, -l 2000
• macOS/Linux: ping -s 32 google.com, -s 500, -s 1400, -s
2000

2. Find the fragmentation point:

Repeat the test with the Don’t Fragment flag set, starting near 1472
bytes and increasing the packet size until the packet is rejected instead
of fragmented.

• Windows: ping google.com -f -l 1472, then try -l 1473, -l
1500, etc.

4

• macOS/Linux: ping -D -s 1472 google.com, then increase the
size similarly.

3. Record results:

Note the largest payload size that succeeds without fragmentation and
what error or behavior appears once the packet becomes too large to
send without fragmentation.

Analysis Questions

• How did round-trip time change (if at all) as payload size increased
from 32 to 2000 bytes?

• At what payload size did the “Don’t Fragment” ping start failing?
What does this tell you about the path MTU?

• Why is it not always better to send fewer, larger packets?

• If a router along the path needs to fragment a packet, what additional
overhead does this introduce?

5
