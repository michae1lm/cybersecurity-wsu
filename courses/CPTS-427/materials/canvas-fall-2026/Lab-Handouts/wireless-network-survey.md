# Wireless network survey

Source attachment: `wireless.pdf`. Text transcription; images, capture files and private links are omitted.

Wireless Technologies by Scenario

Student Exercise

Q1: For each scenario below, identify the most likely wireless technology being used (e.g.,
Bluetooth, Wi-Fi, LTE/5G) and classify it into the correct range category (WPAN, WLAN,
or WWAN).

Scenario                         Wireless Technology  Range Category
1. AirDropping memes during class
2. Streaming Netflix
3. Tracking steps on your smartwatch
4. Scrolling TikTok in an Uber

Table 1: Scenarios with blanks for students to fill in.

1

Q2:

What Happened Between 2020 and 2026?

Your textbook’s coverage of wireless technology is thorough on fundamentals, but the ”cur-
rent state of the industry” content reflects roughly 2016–2020.  In groups, research what
has actually changed since then within your assigned category. Use the WPAN / WLAN /
WWAN framework from Chapter 1 to organize what you find.

Group A – WLAN

• What is Wi-Fi 7? What does it actually improve over the Wi-Fi standards your
textbook covers?

• Has a ”Wi-Fi 8” been announced or is it still in development? What’s different about
its design goals compared to past generations?

Group B – WWAN

• What has changed with 5G since your textbook was written? Is it a new generation,
or something else?

• Is there anything genuinely new about how a phone can connect to a network now that
didn’t exist before? (Hint: it involves something orbiting the Earth.)

Group C – WPAN & IoT

• Has anything changed in short-range wireless tech (Bluetooth, ZigBee, NFC) since the
textbook was written?

• How has the Internet of Things (IoT) grown since 2020? Is there a version of cellular
technology now built specifically for low-power IoT devices?

Each group should be ready to report back: What’s the name of the new technology,
which category (WPAN/WLAN/WWAN) does it belong to, and why does it matter?

2

Q3: A hurricane has just knocked out traditional internet and power. Responders and
survivors still need communication. Which type of wireless technology (short-range like Wi-
Fi/Bluetooth, or wide-area like cellular networks) would be most useful in this situation,
and why?

• What wireless range is most useful (WWAN vs WLAN)? Why?

• How do latency and device density come into play in this situation?

• How could IoT help here?

3

Q4:

Explore the Wireless Networks Around You

Use the commands below to discover nearby Wi-Fi networks and answer the questions that
follow. Pick whichever option matches your device and setup.

Windows

• netsh wlan show networks mode=bssid

Linux

• nmcli dev wifi list  (recommended – works on nearly all modern distros)

• iw dev wlan0 scan    (if nmcli isn’t available; replace wlan0 with your interface name
from iw dev)

macOS

• system profiler SPAirPortDataType -detailLevel basic

• Note: the old airport -s command was removed starting in macOS Monterey (12+)
and will not work on current systems.

• GUI alternative: hold Option and click the Wi-Fi icon in the menu bar, then choose
Open Wireless Diagnostics →Window →Scan.

No terminal access? (locked-down or work laptop)

If your device blocks command-line scanning, just open your phone or laptop’s normal Wi-Fi
settings and list the visible networks and signal bars there – you can still answer most of the
questions below with that view.

GUI Wi-Fi Scanner Tools

If you’d like a visual view of channels and signal strength instead of (or in addition to) the
command line, you can install a free scanner app:

• Windows/Mac: inSSIDer or NetSpot (free tier)

• Windows: WiFi Analyzer (Microsoft Store)

• Android: WiFi Analyzer (Google Play)

4

These tools show the same information as the terminal commands above (SSID, channel,
band, signal strength) in a graphical, color-coded view, which can make it easier to spot
channel overlap and congestion visually.

Questions (based on your scan output)

1. How many networks do you see?

2. Which network has the strongest signal?

3. Why do you think this network has such a strong signal?

4. Which networks are operating on the 2.4 GHz band? Which ones are on 5 GHz?

5. Can you find a network that uses 802.11ac or 802.11ax (Wi-Fi 5 or 6)?

6. How many data rates are listed for your selected SSID? What’s the highest one?

7. Are there two or more networks on the same channel? What might that cause?

8. Did you see any SSID labeled as <hidden>? What does that mean?

9. Based on the BSSID and signal, which network might be a honeypot or suspicious?

10. Imagine you’re setting up an IoT device. Which network would be best for it and why?

11. Pick a network. If you’re a streaming video app, would it provide good QoS (Quality
of Service)? Why or why not?

12. Add a new (imaginary or real) network to your list. What SSID, BSSID, band,
and signal would it have?

13. How could you weaken the signal strength of a network inside a university
environment? Consider physical, architectural, or device-based reasons.

Bonus Challenge: Try scanning in two different locations (e.g., indoors vs.  outdoors).
How does the list of available networks or signal strength change?

5
