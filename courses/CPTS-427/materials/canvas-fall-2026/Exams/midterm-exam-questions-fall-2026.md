# Midterm — Wireless Communication Networks & Security

25 questions from the exported assessment. No grades, selected responses or answer key. Matching choices may be incomplete because the export did not retain both columns.

Q1.

Which range category does **Bluetooth** typically fall under?

- WLAN

- MAN

- WPAN

- WWAN

Q2.

Match each communication method to its data/signal combination.

- Landline telephone

- Voice over IP

- Email over dial-up

- USB flash drive

Q3. For transmitting login credentials, which is more secure — analog or digital transmission — and why?

- Analog, because continuous waveforms are harder to copy

- Digital, because it supports CRC, parity, encryption, and message authentication

- Analog, because it needs no repeaters

- They are equally secure; only the medium matters

Q4. In a very noisy environment you can raise the data rate by adding bandwidth OR by packing more signal levels into the same bandwidth. Which is the safer engineering choice, and why?

- Either one; noise does not affect signal levels

- Add more levels, because errors help mask the signal from attackers

- Add bandwidth — more signal levels are harder to tell apart in noise, causing bit errors

- Add more signal levels — it needs no extra spectrum

Q5.

At WSU, match each scope to the right network classification.

- Computers and printers inside one Tri-Cities lab

- Fiber links among buildings on the Tri-Cities campus

- The link from Tri-Cities to Pullman and out to the Internet

Q6.

SIM cards improve security primarily by:

a) Storing temporary IMSI b) Holding cryptographic keys
c) Boosting radio power d) Encrypting baseband firmware

- Boosting radio power

- Holding cryptographic keys

- Storing temporary IMSI

- Encrypting baseband firmware

Q7.

Quality of Service: match each observation from the Zoom-vs-YouTube lab to its reason.

- Zoom stays smooth even while YouTube plays

- YouTube tolerates delay far better than Zoom

- QoS effects only show up when the link is congested

Q8. In the packet-size / MTU ping lab, why isn't it always better to send fewer, larger packets?

- Larger packets cannot be encrypted

- Smaller packets are illegal on the Internet

- A packet above the path MTU must be fragmented (or fails with the 'don't fragment' bit), adding overhead and risk

- Larger packets are always dropped by firewalls

Q9. On the 2.4 GHz band, which set of channels is non-overlapping — the ones you'd spread APs across to avoid interference?

- 2, 5, 8

- 1, 2, 3

- All channels overlap equally

- 1, 6, 11

Q10. Why can a single SSID (network name) show up with multiple BSSIDs (AP MAC addresses)?

- Each BSSID is a different password

- Multiple APs extend coverage and allow roaming / load balancing across them

- It's a configuration bug

- The SSID is being spoofed by an attacker every time

Q11.

Match each 802.11 management-frame fact from the Wireshark lab.

- Beacon frame

- Association Request

- Reassociation Request

- Addr1 vs Addr2 in a beacon

Q12. Two APs are visible: AP-A at 80% signal on 5 GHz with low congestion, and AP-B at 55% signal on 2.4 GHz with many neighbors. Which should give higher capacity, and why?

- AP-A, because higher signal (better SNR) and wider, less-crowded 5 GHz spectrum

- AP-B, because more neighbors means more shared bandwidth

- AP-B, because 2.4 GHz travels farther

- Neither — capacity depends only on the password

Q13.

Match each Wi-Fi attack to its one-line description.

- Eavesdropping / Sniffing

- Evil Twin (Rogue AP)

- Deauthentication attack

- Man-in-the-Middle

Q14. A WPA2 handshake-capture-and-crack attack works because the captured file contains which messages, usable to test passwords offline?

- The EAPOL messages of the 4-way handshake

- The DNS queries of every client

- The DHCP lease

- The plaintext password in the beacon

Q15.

Order the WPA2 4-way handshake: match each step to its message.

- Step 1

- Step 2

- Step 3

- Step 4

Q16.

In the Wireshark VPN lab, what specifically changed between the no-VPN capture (Part A) and the VPN capture (Part C)?

- Latency dropped to zero

- The Wi-Fi password appeared in plaintext

- You could still see packets, but their contents became unreadable ciphertext

- Packets stopped being sent entirely

Q17. Which attack from the lab would a VPN NOT fully protect you against, and why?

- Man-in-the-middle on HTTP

- DNS sniffing

- Eavesdropping on your web traffic

- A deauthentication attack, because it targets unprotected 802.11 management frames, not your data payload

Q18. For a Wi-Fi network, which is the safer configuration for confidentiality?

- MAC address filtering alone

- WPA2-PSK or WPA3 with AES, because Open networks encrypt nothing and can be sniffed

- An Open network, because anyone can connect

- Hiding the SSID alone

Q19.

In the Wireshark lab, which display filter shows ONLY 802.11 beacon frames?

- http.request

- wlan.fc.type_subtype == 0x0000 || wlan.fc.type_subtype == 0x0002

- udp.port == 41641

- wlan.fc.type_subtype == 0x08

Q20.

In the VPN lab's optional extension, enabling an 'exit node' in Tailscale does what?

- Broadcasts the laptop's traffic to every device on the LAN

- Disables the VPN so traffic is readable again

- Speeds up the Wi-Fi by skipping encryption

- Routes ALL of the laptop's internet traffic through the other device, so even ordinary web traffic is encrypted

Q21. True or False: 802.11 management frames such as beacons and deauthentication frames are visible in cleartext even on WPA2/WPA3 networks.

- True

- False

Q22.

A Wi-Fi access point sending beacons every 100 ms is operating at which OSI
layer?

- Network

- Physical

- Data Link

- Transport

Q23. In the WPA2 cracking lab, which wordlist is used with aircrack-ng to guess the passphrase offline?

- common-ssids.lst

- shadow.txt

- passwords.csv

- rockyou.txt

Q24. In Bluetooth, how many active slave devices can a single master coordinate in one piconet?

- 255

- 7

- 16

- 1

Q25.

Select ALL measures that actually provide confidentiality or real protection on Wi-Fi (not just security theater).

- Using a VPN on an untrusted network

- WPA2-PSK or WPA3 with AES encryption

- MAC address filtering by itself

- Hiding (not broadcasting) the SSID by itself

- Leaving the network Open
