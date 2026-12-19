# Multimedia Wireshark lab

Source attachment: `wireless (25).pdf`. Text transcription; images, capture files and private links are omitted.

Wireshark Multimedia Traces Lab
SIP/RTP, MP4 Segments, and Peer-to-Peer Analysis

Objective:
Learn how multimedia protocols appear in packet captures. Identify patterns that distinguish
real-time, adaptive, and peer-to-peer systems.
Preparation:

1. Visit [online resource — see original Canvas] and read the short protocol
descriptions for:

• SIP – Session Initiation Protocol

• RTP – Real-time Transport Protocol

• MP4 / ALC / LCT – Adaptive media delivery

• BitTorrent – Peer-to-peer file sharing

2. Write a few sentences about each of the protocols

3. Then go to [online resource — see original Canvas] and download:

• sip-rtp-g711.pcap

• mp4

• bittorrent.pcap (optional)

A. SIP/RTP Capture

Goal: Observe how a real-time call is set up, carried, and ended.

1. Briefly describe what happens in this capture: how is the call established and termi-
nated?

2. What messages appear before the audio packets begin?

3. How can you tell when the conversation starts and ends?

4. What information about codec or ports can you find in the packets?

Where to find it in Wireshark:

• Filter sip to view the signaling messages.

1

• Filter rtp to see the media packets.

• Use Telephony →VoIP Calls →Flow Sequence for a complete timeline.

B. MP4 Streaming Captures

Goal: Explore how multimedia streaming systems deliver video using MP4 segments, as
seen in different ATSC 3.0 or adaptive streaming captures.
Background:
The Wireshark Sample Captures library includes several MP4-related traces such as mp4-ftyp-styp-sidx.p
styp.pcap, and sidx-trunc.pcap. Each shows a small part of how modern streaming ser-
vices transmit fragments of an MP4 file using encapsulation layers such as ALP →IP →UDP
→ALC →LCT →MP4. These fragments (called boxes) define initialization, type, and index
information that video players use to reconstruct and play media.

1. Choose at least one MP4 capture file from the Wireshark website.

2. Open it in Wireshark and identify what type of MP4 box appears in the payload:

• ftyp – file type or initialization segment

• styp – segment type

• sidx – segment index with timing information

3. Describe what these packets represent: are they initialization data, timing indexes, or
part of the actual video stream?

4. Compare this method of sending video in small segments to the continuous stream you
saw in the RTP capture.

Where to find it in Wireshark:

• Filter using udp or alc.

• Right-click a packet →Follow →UDP Stream.

• Look for ASCII strings such as “ftyp”, “styp”, or “sidx” in the data pane.

Discussion Prompt: How does sending MP4 video in short fragments make it easier
for networks to adapt to bandwidth changes or broadcast the same content to many users
simultaneously?

2

C. BitTorrent (Optional)

Goal: Notice how peers share data in a distributed way.

1. What pattern do you see in the connections between peers?

2. How does data move differently here compared with the other two captures?

Where to find it in Wireshark:

• Filter tcp.port == 6881 or bittorrent.

• Use Statistics →Endpoints to view all peer IPs.

• Follow any TCP stream to see the request/response pattern.

3
