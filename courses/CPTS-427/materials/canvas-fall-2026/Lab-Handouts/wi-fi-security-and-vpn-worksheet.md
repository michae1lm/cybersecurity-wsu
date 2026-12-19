# Wi-Fi security and VPN worksheet

Source attachment: `wireless (9)-1.pdf`. Text transcription; images, capture files and private links are omitted.

Wi-Fi Security and VPN Demonstration

Student Lab Worksheet

September 17, 2026

Name:                                            Date:

1  Wi-Fi Attacks: Discussion

Before starting the hands-on labs, answer the following on your own (research any terms
you’re unsure of):

1. What are the basic mechanisms used to secure a Wi-Fi network?

2. In general terms, how might an attacker try to bypass those mechanisms?

For each attack type below, write a 1–2 sentence description in your own words:

• Eavesdropping / Sniffing:

• Evil Twin (Rogue AP):

• Deauthentication Attack:

• Handshake Capture + Cracking:

• Man-in-the-Middle (MitM):

1

• KRACK Attack:

2  Mini Lab 1: WiGLE WiFi and Google Earth

1. Install the WiGLE WiFi Wardriving app on your phone to scan nearby wireless
networks.

2. Export the scan data as a KML file.

3. Open the KML file in Google Earth to visualize access point locations on the map.

iPhone users: WiGLE WiFi Wardriving is Android-only. This isn’t just a missing
app — Apple’s iOS does not allow apps to scan and list nearby Wi-Fi networks the way
Android does, so no direct iPhone equivalent exists. If you have an iPhone, use one of
these alternatives instead:

• Pair up with a classmate who has an Android device for this mini-lab.
• Use a Mac laptop instead: hold Option and click the Wi-Fi icon in the menu
bar, choose Open Wireless Diagnostics, then Window →Scan to list nearby SSIDs,
BSSIDs, channels, and signal strength. Record the results manually and add points
to Google Earth by hand.
• Use a Windows laptop instead: install Vistumbler (free, open source), which
scans nearby Wi-Fi networks and can export directly to a KML file, the same way
WiGLE WiFi does on Android.
• No  laptop  or  Android  device  at   all?     Use  the  sample   file
sample wifi survey.kml provided with this lab instead — see the note below
before you do.

About the sample KML file: sample wifi survey.kml contains fictional, made-up
access point data — it was not collected from a real scan.  It exists only so you can
still practice opening a KML file in Google Earth and reading placemark details (SSID,
BSSID, channel, signal strength) if you have no way to run any of the methods above.
Any student is welcome to open this file just to see how it looks in Google Earth. But
if you want to see and record real access points at your actual location — which is the
actual point of this mini-lab — complete one of the real methods above (WiGLE, the
Mac scan, or Vistumbler) instead of relying on the sample file.

3  Mini Lab 2: Wireshark Traffic Analysis

Part A: Without VPN

1. Connect your device to a Wi-Fi network.

2

2. Run Wireshark to capture packets.

3. Observe visible unencrypted traffic such as DNS queries or HTTP requests.

Part B: Analyzing 802.11 Management Frames

In this part, you will learn how Wi-Fi devices communicate at the management layer by
analyzing two types of 802.11 frames:

• Beacon Frames – how Access Points (APs) announce their presence.
• Association/Reassociation Requests – how client devices join or roam between
APs.

Background, before you start: Beacon frames are always sent to broadcast, since an
AP is advertising itself to every nearby device, not to one specific client. An Association
Request is sent the first time a client connects to an AP; a Reassociation Request is
sent when a client roams to a new AP while staying on the same network (ESS). Keep
these ideas in mind as you work through the questions below — you’ll be identifying
the specific SSIDs, MAC addresses, and frame types in the capture yourself.

B.1 — Beacon Frames (AP Advertisements)

1. Open the provided capture file (MRK-WiFi7-Roaming-2.pcap) in Wireshark.

2. Apply the filter:

wlan.fc.type_subtype == 0x08

This filter shows only beacon frames.

3. Observe the columns Addr2, SSID, and CH.

Q1. Which SSIDs are being advertised in the capture?

Q2. How many different MAC addresses (APs) are broadcasting?

3

Q3. What is the difference between Addr1 (Receiver) and Addr2 (Transmitter)?

Q4. Why are beacon frames always sent to broadcast?

B.2 — Association and Reassociation (Client Joins)

1. Change the Wireshark filter to:

wlan.fc.type_subtype == 0x0000 || wlan.fc.type_subtype == 0x0002

This filter shows only Association Requests and Reassociation Requests.

2. Observe the columns Addr2, Addr1, and SSID.

Q5. Identify one client device (STA) trying to connect. What is its MAC address?

Q6. To which AP MAC address is the client trying to associate?

Q7. Which SSID(s) are clients joining in this trace?

Q8. What is the difference between Association and Reassociation? When does a device
send a Reassociation Request?

4

Part C: With VPN (Tailscale) — On Your Own Devices

You’ll set up your own private, 2-device VPN network using a free Tailscale account. This
needs only devices you already own — no instructor setup or invite link required.

Only have one device? Pair up with a classmate — one of you signs into your own
Tailscale account on both your laptop and their phone temporarily, then signs back out
of their phone once you’re done. Either way, this stays entirely between students; no
instructor account is involved.

1. Go to [online resource — see original Canvas] and sign up for a free Personal account (sign in with
Google, Microsoft, GitHub, or a passkey). This automatically creates your own private
tailnet.

2. Install Tailscale on your laptop (the device you’re running Wireshark on) and sign in.

3. Install Tailscale on a second device you own — your phone is easiest — and sign
in with the same account. Both devices now appear together on your own tailnet
automatically; nothing needs to be shared or invited.

4. Open the Tailscale app on your laptop and find your phone’s Tailscale IP address (it
will look like 100.x.x.x).

5. From a terminal on your laptop, ping that address:

ping 100.x.x.x

(use your phone’s actual Tailscale IP in place of 100.x.x.x)

6. In Wireshark, filter for Tailscale’s traffic:

udp.port == 41641 || tcp.port == 443

(Tailscale prefers a direct connection over UDP port 41641;  if your network blocks
that, it falls back to a relay over port 443 instead — either way, try to read the packet
contents.)

7. Compare this to Part A: even though you can see that packets are being exchanged,
the contents are unreadable ciphertext, unlike the plaintext DNS/HTTP requests you
saw earlier.

5

Q9. Compare what you saw in Part A versus Part C. What specifically changed about the
traffic you could read in Wireshark?

4  Optional Extension: Exit Node — Tunnel All Your
Traffic

Using the same two devices from Part C, you can go further and route all of your laptop’s
internet traffic through your phone, not just traffic between the two devices directly.

1. On your phone, open the Tailscale app’s settings and enable “Use as Exit Node”
(sometimes listed under advanced settings).

2. On your laptop, open the Tailscale app, go to Exit Node, and select your phone from
the list.

3. All of your laptop’s internet traffic now flows out through your phone’s connection
instead of directly over the Wi-Fi you’re on.

4. Repeat the Part A capture (regular browsing, no special filter needed) on your laptop’s
Wi-Fi interface. This time, even ordinary web traffic leaving your laptop is wrapped
in WireGuard — notice there’s no more readable DNS or HTTP, just encrypted traffic
to your phone’s Tailscale address.

5. Turn exit-node mode back off when you’re done, so your laptop returns to browsing
normally.

This demonstrates how a VPN tunnel can protect all of your device’s traffic even when the
Wi-Fi network itself is untrusted or compromised.

5  Wrap-Up

Q10. Of the six attack types you described in Section 1, which one would the VPN in Part
C not fully protect you against, and why?

6

Q11. In one or two sentences, summarize the main lesson of this lab.

7
