# CPTS 427 — Detailed learning guide

Original study guide from the course archive, converted to text. Screenshot analysis and the reproduced review section (original pages 89–92) are omitted. The original pagination and figure references in the remaining text may no longer align.

CPT S 427 - Detailed Learning Guide
CPT S 427: Detailed Learning Guide

Prepared for [student]. Study format: key points, plain-English summary, explanation, example, and a quick
check.
How to use this guide

This guide covers the 16 distinct decks (467 slides), both readings, the supplied review, and the four Wireshark
screenshots from 427.zip. Duplicate decks add no new material. Related slides are explained together; the coverage
checklist connects each deck to its lessons. Added examples and prerequisite explanations support learning and are
not extra assigned slide material or a guarantee about exam scope.

Follow the same five steps for each topic
1. Key points to write: Use these three bullets as the starting outline for your notes.
2. In plain English: Read the main idea before the details.
3. Explanation: Learn the mechanism, assumptions, comparisons, and formulas. Add details to your notes where
you need them.
4. Example: Follow a concrete scenario, calculation, or protocol trace.
5. Quick check: Close or cover the explanation and answer in your own words. Check section 22 after trying.
For a calculation, write the formula, define the variables and units, then work one example. For a protocol, draw the
participants and label each message with what it carries and why. You do not need to copy every explanation
sentence to take useful notes.
Read one numbered topic at a time, such as 2.6. Continue when you can explain its central idea and work through
its example. The contents page links to chapters, and PDF bookmarks include individual numbered topics.

Source limitations
Some Wi-Fi figure slides contain only a title, an empty figure placeholder, or a QR link. Three inspected short links
were inaccessible. Their underlying topics are explained, but unavailable external pictures are not reproduced.
Historical speed/statistics tables and cryptographic examples remain identified as historical material. The review's
ambiguous Diameter security question is explained rather than forced into one universal answer.

1

CPT S 427 - Detailed Learning Guide

Contents

1. Wireless communication and the course's overall structure   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 3

2. Signals, bandwidth, and channel capacity   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 6

3. Networks, switching, delay, and quality of service  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 11

4. Protocol layers and internetworking    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 15

5. Propagation, antennas, fading, and interference    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 20

6. OFDM, spread spectrum, and multiple access   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 24

7. Wi-Fi: architecture, access, frames, performance, and security    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 27

8. Bluetooth, IEEE 802.15, and ZigBee  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 34

9. GSM: identity, authentication, ciphering, and the SIM  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 40

10. Distributed systems: what makes them different    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 45

11. Distributed architectures and fundamental models   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 48

12. Remote invocation: request/reply, RPC, and RMI    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 52

13. Indirect communication: groups, pub/sub, queues, DSM, and tuples  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 56

14. Web services: SOAP, WSDL, UDDI, and composition  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 62

15. Cryptography and authentication protocols   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 66

16. Naming services: URLs, DNS, GNS, and X.500   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 73

17. Coordination, ordering, election, and consensus    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 76

18. Bitcoin reading: every substantive section explained   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 83

19. Reading your four Wireshark screenshots  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 89

20. The supplied 22-question review, with reasoning  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 91

21. Worked practice: apply the ideas    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 93

22. Answers to the topic checks  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 96

23. Slide coverage checklist   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 102

24. What to put in your notes .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 105

Verification references for clarifications  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 106

2

CPT S 427 - Detailed Learning Guide

1. Wireless communication and the course's overall structure

Sources: Ch1-1.pptx, all 17 slides; the review's range and technology questions.

1.1 What wireless communication actually does
Key points to write:
-  Data must be encoded into a physical signal.
- The receiver reconstructs information from an imperfect signal.
-  Connectivity alone does not establish trust or agreement.
In plain English: Wireless communication turns information into a wave that another device can decode.
Explanation:
Your application begins with information, such as a message, a voice recording, or a sensor measurement. The
transmitter encodes that information into a physical electromagnetic waveform. An antenna radiates the waveform.
Another antenna receives a weakened, distorted version, and the receiver attempts to recover the information.
A receiver does not receive floating computer characters. It measures a physical signal and makes decisions about
the symbols represented by that signal. That explains why noise, power, distance, and interference affect whether a
message can be decoded.
Wireless communication solves the connection problem. Distributed systems address a different but related
problem: how independently running computers cooperate over those connections. A working radio link does not
automatically solve identity, message loss, ordering, shared state, or agreement.
Example: You send a photo. Your phone encodes its bits into radio symbols. The AP receives those symbols and
recovers the bits before forwarding the data.
Quick check 1.1: Why can weak reception damage a message even when its original file is correct?

1.2 WPAN, WLAN, MAN, and WWAN
Key points to write:
- WPAN connects nearby personal devices.
- WLAN connects a local area; MAN spans a metropolitan area.
- WWAN supplies large-area mobile connectivity.
In plain English: Network range categories describe the area and type of connectivity a technology normally
serves.

3

CPT S 427 - Detailed Learning Guide

Explanation:

Category             Typical scope               Course example                 Main purpose

WPAN              Around a person, room, or      Bluetooth, IEEE 802.15 technologies   Connect accessories or small
small group of devices                                                 sensors

WLAN             Home, building, or local      IEEE 802.11 Wi-Fi                  Connect devices to a local network
campus area through multiple
cells

MAN                 Metropolitan area              Metropolitan networks, historical        Interconnect sites across a city
WiMAX examples

WWAN              Large geographic region        Cellular networks                     Provide wide-area mobile
connectivity

These are scope categories, not exact universal distance limits. A device's actual range depends on power, antenna
gain, receiver sensitivity, frequency, obstacles, and environmental conditions. Bluetooth is a WPAN technology
even if a particular implementation works much farther than ten meters.
For the review, home Wi-Fi streaming is WLAN, a watch talking to a phone is typically Bluetooth/WPAN, and
cellular coverage is WWAN. A wireless network can still depend heavily on wired infrastructure. A cell tower or
AP often forwards traffic through wired backhaul.
Example: Earbuds to phone: WPAN. Laptop to home AP: WLAN. A cellular connection while traveling between
cities: WWAN.
Quick check 1.2: Does unusually long Bluetooth range turn the technology into a cellular WWAN?

1.3 Cellular generations
Key points to write:
- 1G emphasized analog voice; 2G introduced digital voice.
- 3G/4G expanded mobile data and packet networking.
- IoT connects physical sensing and control to software.
In plain English: Cellular generations progressively expanded mobile communication from analog voice toward
broadband networked applications.

Explanation:
The slides organize the historical progression as 1G analog voice, 2G digital voice with limited data, 3G mobile
data, 4G broadband packet networking, and 5G improvements in capacity and supported applications. Learn the
progression in capabilities rather than treating the slides' deployment forecasts or user counts as current facts.
Mobility means a user can move while remaining connected or reconnecting conveniently. Ubiquity means
connectivity is available in many settings. Machine-to-machine communication means devices exchange
information to support sensing or automatic control. IoT adds physical objects, sensors, and actuators to networked
applications. An actuator changes the physical environment, such as opening a valve, while a sensor measures it.
Example: A smart thermostat measures temperature with a sensor, sends a reading, and uses an actuator to change
heating. Communication links the physical and software parts.
Quick check 1.3: Which component measures temperature, and which component changes the environment?

4

CPT S 427 - Detailed Learning Guide

1.4 Why wireless is difficult
Key points to write:
-  Signals weaken and follow multiple paths.
-  Shared radio resources create interference.
-  Robust transmission techniques address particular channel problems.
In plain English: A wireless receiver must recover a message despite interference and an unpredictable
propagation environment.

Explanation:
Radio resources are shared. Two devices can interfere if they transmit incompatible signals in overlapping
resources. A signal can weaken with distance, pass through objects, reflect from surfaces, bend around edges, and
scatter from small objects. Several copies can reach the same receiver at different times and phases. Motion also
changes the received signal.
Wireless systems respond using modulation, error control, adaptive coding, equalization, multiple antennas,
OFDM, and spread spectrum. Each addresses particular physical problems. They do not all provide security. For
example, frequency hopping can reduce interference without authenticating the sender.
Example: A laptop receives a direct signal and a delayed reflection. Moving it slightly changes their relative
phases and can improve or worsen reception.
Quick check 1.4: Does frequency hopping by itself authenticate the sender?

1.5 Standards, regulation, and protocol vocabulary
Key points to write:
- A standard supports interoperability; regulation controls permitted operation.
- SDU is payload supplied to a layer.
- PDU combines payload with that layer's protocol information.
In plain English: Standards define compatible behavior, regulation constrains permitted operation, and layers
exchange defined data units.

Explanation:
A standard specifies interoperable behavior. Regulation determines permitted use of spectrum and power in a
jurisdiction. Unlicensed operation means an individual user generally does not obtain an exclusive spectrum license
for that use; it does not mean the transmitter can ignore technical limits.
At a layer boundary, the service data unit (SDU) is the data received from the higher layer. Protocol control
information (PCI) is information that this layer adds for its peer. The resulting protocol data unit (PDU) combines
the payload with that control information. Conceptually, PDU = PCI + SDU. Some protocols also add trailers. An
interface data unit (IDU) includes data and information exchanged across an adjacent-layer interface; interface
control information (ICI) supports that local interface rather than necessarily traveling across the network.
Example: An application supplies bytes to TCP. Those bytes become TCP's payload, and TCP adds its own control
fields to form a segment.
Quick check 1.5: Does unlicensed spectrum mean there are no power or equipment rules?

5

CPT S 427 - Detailed Learning Guide

2. Signals, bandwidth, and channel capacity

Source: Ch2 (2).pptx, all 46 slides.

2.1 Data, signals, and transmission
Key points to write:
-  Data is meaning; a signal physically represents it.
- Analog and digital describe representations, not trustworthiness.
- A sine wave has amplitude, frequency, and phase.
In plain English: Information and its physical representation are different, so digital bits can travel on a
continuously varying carrier.

Explanation:
Data is information. A signal is its physical representation. Transmission propagates and processes the signal so
another device can recover the data. Keep the representation separate from the information: digital bits can travel
on a continuously varying modulated radio signal.
An analog signal varies continuously. An idealized digital waveform uses distinct levels for periods of time. A
periodic signal repeats, meaning s(t + T) = s(t), where T is the period. An aperiodic signal does not repeat in that
way.
The sine wave model is s(t) = A sin(2 pi f t + phi). A is peak amplitude, f is frequency in cycles per second (hertz), t
is time, and phi is phase. Amplitude changes the wave's height. Frequency changes how many oscillations occur
each second. Phase shifts the oscillation relative to a time reference.
Example: The text 1010 is digital data. A radio can represent those bits through changes in the phase of a
continuous electromagnetic carrier.
Quick check 2.1: Can an analog waveform carry digital information?

2.2 Period and wavelength
Key points to write:
-  Period T = 1/f.
- Wavelength = propagation speed divided by frequency.
-  Increasing frequency shortens both period and wavelength at fixed speed.
In plain English: Period measures a cycle in time; wavelength measures the same cycle in distance.
Explanation:

6

CPT S 427 - Detailed Learning Guide

Same amplitude; different frequency

1 Hz

0 s                                                                                         1 s

2 Hz

0 s                                                                                         1 s

Figure 1. One versus two oscillations per second. Period is the time for one cycle.

T = 1/f. If f = 2 Hz, a full cycle takes 0.5 seconds. If f = 1,000 Hz, a cycle takes 0.001 seconds. Frequency and
period are inverses, so doubling frequency halves period.
Wavelength is the spatial distance of a cycle: wavelength = propagation speed / frequency. With radio in free space,
use approximately 3 x 10^8 m/s. A 2.4 GHz signal has wavelength about 0.125 m, or 12.5 cm. At 5 GHz the
wavelength is about 0.06 m, or 6 cm. Wavelength affects the relationship between the signal, antennas, and objects
it encounters.
A plot against time observes a signal at a fixed location as time passes. A plot against distance observes its spatial
pattern at one instant. These are different views of the same physical phenomenon.
Example: At 2 Hz, T = 0.5 s. At 2.4 GHz in free space, wavelength is approximately 0.125 m, or 12.5 cm.
Quick check 2.2: If frequency doubles while propagation speed stays fixed, what happens to wavelength?

2.3 Time domain versus frequency domain
Key points to write:
- Time domain shows waveform amplitude over time.
-  Frequency domain shows constituent frequencies.
- Bandwidth is a frequency span, not the carrier frequency.
In plain English: The same signal can be studied as changes over time or as a collection of frequency components.
Explanation:
The time domain shows how amplitude changes over time. The frequency domain shows the signal's frequency
components. A complicated waveform can be analyzed as a combination of sinusoidal components with different
amplitudes, frequencies, and phases.
For harmonically related components, the fundamental frequency is the common basic frequency whose integer
multiples appear. An ideal square wave requires infinitely many harmonics to produce perfectly abrupt edges. Real
channels pass only a limited band, so the received waveform becomes rounded or distorted. This explains the
slides' infinite-bandwidth statement: it refers to ideal waveforms with instantaneous transitions, not to a claim that
every practical digital transmission consumes infinite spectrum.
Spectrum is the set or range of frequencies present. Absolute bandwidth is the full frequency span. Effective
bandwidth is the region containing most of the signal's energy. If a channel passes frequencies from 3 MHz to 4
MHz, bandwidth is 1 MHz, not 4 MHz. Carrier frequency and channel bandwidth are different quantities.

7

CPT S 427 - Detailed Learning Guide

Example: A channel passing 3-4 MHz has 1 MHz bandwidth. Filtering out a square wave's higher harmonics
rounds its sharp edges.
Quick check 2.3: What is the bandwidth of a channel extending from 8 to 10 MHz?

2.4 Bit rate, symbol rate, and signal levels
Key points to write:
-  Bit rate and symbol rate are different.
- An M-valued symbol represents log2(M) bits in the simple mapping.
- More levels require better discrimination in noise.
In plain English: Each transmitted symbol can represent several bits if the receiver can distinguish enough
possible symbol values.

Explanation:
Bit rate measures bits per second. Symbol rate measures symbols per second, or baud. A symbol chosen from M
distinguishable possibilities can carry log2(M) bits if all possibilities are used in a fixed-length mapping. Two
levels carry 1 bit per symbol; four carry 2; sixteen carry 4.
More levels can increase bit rate without increasing symbol rate, but the receiver must distinguish more closely
spaced possibilities. Noise makes that harder. You cannot obtain unlimited capacity merely by increasing M.
Example: At 1,000 symbols/s with 16 equally used symbol values, each symbol carries 4 bits, giving 4,000 bits/s
before other overhead.
Quick check 2.4: How many bits does a symbol with eight possible values represent?

2.5 Nyquist's ideal noiseless limit
Key points to write:
- C = 2B log2(M) for the stated ideal model.
- B is hertz; C is bits per second.
- The formula does not remove real-world noise constraints.
In plain English: Nyquist relates ideal noiseless capacity to channel bandwidth and the number of signaling levels.
Explanation:
For an ideal noiseless band-limited channel, C = 2B log2(M). C is bits/second, B is bandwidth in hertz, and M is
the number of signaling levels. Binary signaling gives C = 2B.
To solve for levels, rearrange: M = 2^(C/(2B)). If C = 8 Mbps and B = 1 MHz, M = 2^4 = 16. This is an ideal
signaling requirement, not proof that a real noisy channel can carry that exact rate reliably.
Example:
A 3,000 Hz noiseless channel with 4 signaling levels has C = 2 x 3,000 x log2(4) = 12,000 bps. With binary
signaling it has 6,000 bps. The factor of two is part of this ideal channel model; do not confuse it with two users or
two antennas.
Quick check 2.5: For B = 4 kHz and M = 8, what is C?

8

CPT S 427 - Detailed Learning Guide

2.6 Signal-to-noise ratio
Key points to write:
-  Linear SNR = signal power / noise power.
- SNR_dB = 10 log10(linear SNR).
-  Convert dB before using Shannon's formula.
In plain English: SNR measures desired signal power relative to noise; decibels express that ratio logarithmically.
Explanation:
SNR = signal power / noise power. SNR in decibels = 10 log10(SNR). Reverse the conversion with SNR =
10^(SNR_dB/10). Do not insert a decibel value directly into Shannon's logarithm.
For 20 dB, linear SNR is 100. For 30 dB, it is 1,000. For 24 dB, it is about 251.19. An increase of 10 dB multiplies
the power ratio by ten. A high SNR means the desired signal is strong relative to noise; it does not mean noise has
disappeared.
Example: An SNR of 20 dB means 10^(20/10) = 100. The desired signal has 100 times the noise power at the
measured point.
Quick check 2.6: What linear power ratio corresponds to 30 dB?

2.7 Shannon's noisy-channel limit
Key points to write:
- C = B log2(1 + linear SNR).
-  Channel bandwidth is upper frequency minus lower frequency.
- A theoretical bound is not measured application throughput.
In plain English: Shannon gives a noisy-channel capacity bound under stated assumptions about bandwidth and
noise.

Explanation:
For the standard additive white Gaussian noise model, C = B log2(1 + SNR), using linear SNR. The formula
describes an information-theoretic upper bound for reliable communication under that model. Practical
performance depends on coding, implementation, overhead, interference, and other channel effects.
Doubling bandwidth doubles this expression if SNR is held fixed. Increasing SNR yields logarithmic improvement.
In a physical system noise power can also change with bandwidth, so the phrase 'held fixed' matters.
Example:
Frequencies are 3-4 MHz, so B = 1,000,000 Hz. SNR is 24 dB, so SNR = 10^2.4 = 251.19. Therefore C =
1,000,000 log2(252.19), approximately 7.98 Mbps. The slide rounds this to 8 Mbps. Nyquist then gives
approximately 16 signaling levels for the rounded target. Because the two expressions use different assumptions,
treat this as the course's ideal design comparison.
Quick check 2.7: Why is substituting 24 directly into log2(1 + SNR) wrong here?

9

CPT S 427 - Detailed Learning Guide

2.8 Analog transmission and digital regeneration
Key points to write:
-  Amplification boosts noise along with the desired waveform.
-  Regeneration reconstructs symbols before retransmission.
- A wrong symbol decision remains an error.
In plain English: Amplifiers strengthen a waveform; regenerators decide which data was sent and create a fresh
signal.

Explanation:
An amplifier boosts the received waveform, including accumulated noise. A digital regenerator decides which
symbols were sent and produces a fresh representation. Correct decisions prevent earlier analog noise from simply
being amplified again; incorrect decisions reproduce incorrect data. Regeneration is beneficial, but it cannot
guarantee recovery after arbitrary corruption.
Analog information can be digitized before transmission. Digital data can modulate an analog carrier. The slides'
analog/digital combinations demonstrate that data type and signal representation are independent choices.
Example: A noisy voltage still clearly represents a 1. A regenerator outputs a clean 1. If noise pushes it across the
decision threshold, it may output a clean but wrong 0.
Quick check 2.8: Can a regenerator always correct a badly corrupted signal?

2.9 Transmission media and multiplexing
Key points to write:
- Guided media include wire and fiber; unguided media include radio.
- FDM divides frequency; TDM divides time.
-  Sharing improves utilization but can introduce overhead or waiting.
In plain English: Media carry signals, while multiplexing organizes several flows onto one shared transmission
facility.

Explanation:
Guided media include twisted pair, coaxial cable, and fiber. Unguided media include radio propagation through the
atmosphere or space. Directional antennas focus transmission toward particular regions. Omnidirectional antennas
distribute energy broadly in an intended plane; they do not radiate equally in every three-dimensional direction.
Terrestrial microwave uses directed links, often with elevated antennas and line of sight. A satellite relays uplink
signals to downlink signals. Broadcast radio supports broad distribution. Infrared is useful for some local links. The
specific frequency ranges and capacities in the slides are textbook categories and historical examples, not hard
boundaries for every application.
Multiplexing carries multiple flows through a shared facility. FDM allocates different frequency bands.
Synchronous TDM allocates repeating time slots, sometimes leaving a slot unused if its source has nothing to send.
Statistical sharing can exploit bursty traffic more efficiently but introduces contention and queueing.
Common mistakes: MHz is not Mbps; frequency is not bandwidth; baud is not always bits/second; 24 dB is not
linear SNR 24; and more signal levels do not eliminate noise limits.

10

CPT S 427 - Detailed Learning Guide

Example: Four sources share one link. FDM assigns each a frequency band. Synchronous TDM gives each a
recurring slot, even if one source has nothing to send.
Quick check 2.9: Which method can leave a scheduled source's slot idle?

3. Networks, switching, delay, and quality of service

Source: 03 - Communications Networks (1).pptx, all 34 slides.

3.1 Nodes, stations, LANs, and WANs
Key points to write:
- A station is an endpoint; a switching node forwards traffic.
- Networks need not connect every endpoint pair directly.
- LAN/MAN/WAN primarily describe scope and organization.
In plain English: Endpoints generate or consume information; intermediate nodes connect paths through the
network.

Explanation:
A station is an endpoint that wants to communicate. A switching node forwards traffic through a network. Some
switching nodes connect endpoints; others mainly interconnect other switching nodes. A network need not have a
direct physical link between every pair of endpoints.
LANs usually span smaller areas and are often controlled by one organization. WANs interconnect distant
locations and may use carrier infrastructure. MANs address metropolitan interconnection. Do not memorize the
older slide rates as the defining modern speeds of LANs or WANs; scope and organization are more durable
distinctions.
Example: Your laptop reaches a distant server through an AP and routers. It does not need a dedicated physical
cable to that server.
Quick check 3.1: Must a forwarding node understand the full application meaning of every packet?

3.2 Circuit switching
Key points to write:
-  Three phases: establish, transfer, disconnect.
-  Reserved capacity remains occupied during idle periods.
-  Setup and reservation support predictable service under the model.
In plain English: Circuit switching reserves resources before communication and releases them after the
connection ends.

Explanation:
Circuit switching first establishes a path with reserved resources, then transfers information, then disconnects and
frees the resources. A telephone call is the classic example. Once a circuit exists, the reserved capacity is available
even during silence, which can waste capacity.
The benefit is predictable service after setup under the model. The cost is setup delay and dedicated capacity.
'Dedicated path' can mean reserved channels on shared physical trunks; it does not require one continuous private
copper wire.

11

CPT S 427 - Detailed Learning Guide

The public telephone network terms are subscriber (the endpoint), subscriber line/local loop (access to the
network), exchange (switching center), and trunk (link between exchanges). Trunks commonly carry many
connections by multiplexing.
Example: A reserved 64 kbps voice channel remains allocated during a five-second silence. Other calls cannot
automatically use that reservation.
Quick check 3.2: Why can circuit switching waste capacity during silence?

3.3 Packet switching
Key points to write:
-  Packets contain payload and control information.
-  Store-and-forward nodes receive, queue, and forward.
-  Congestion raises delay and can cause drops.
In plain English: Packet switching lets different conversations take turns using capacity as packets become
available.

Explanation:
Packet switching divides a message into packets that contain payload and control information. A store-and-forward
node receives a packet, queues it if necessary, and transmits it onward. Different conversations share link capacity
over time.
This suits bursty data because idle senders do not permanently reserve capacity. It also supports endpoints with
different rates through buffering. Under load, queues grow and delay rises. Real systems have finite buffers, so
packets can be dropped; the slides' statement about continuing to accept traffic must not be interpreted as unlimited
buffering.
Example: Your browser sends a burst of packets, pauses, and sends another. Between bursts, other users can use
the same link.
Quick check 3.3: Why does packet sharing suit bursty application traffic?

3.4 Datagrams versus virtual circuits
Key points to write:
- Datagrams can take different paths or arrive out of order.
-  Virtual circuits maintain preestablished forwarding state.
- A virtual circuit is not automatically an error-free reserved circuit.
In plain English: Datagrams are forwarded independently; virtual circuits establish a logical forwarding path first.
Explanation:
A datagram network forwards each packet independently using its destination information. Packets can take
different paths and arrive out of order. IP is the key course example. Recovery or reordering, if needed, is handled
by an appropriate higher layer rather than guaranteed by bare IP.
A virtual circuit establishes forwarding state and a logical path before transferring packets. Packets share physical
links with other traffic. This differs from a circuit's resource reservation. Ordered forwarding on one established
path is useful, but a virtual circuit is not inherently immune to errors or loss. The slide phrase 'packets arrive
correctly' assumes whatever reliability mechanisms the service supplies.

12

CPT S 427 - Detailed Learning Guide

Example: Three datagrams take different routes and arrive 2, 1, 3. A virtual-circuit service ordinarily follows one
logical path, but still needs suitable error handling.
Quick check 3.4: Does a virtual circuit necessarily reserve a dedicated physical link?

3.5 Four sources of delay
Key points to write:
-  Transmission delay = bits / link rate.
-  Propagation delay = distance / signal speed.
-  Processing and queueing add separate delays.
In plain English: Delay can come from putting bits on a link, moving across distance, processing, or waiting.
Explanation:
Transmission delay = packet length in bits / link rate in bits per second. Propagation delay = distance / propagation
speed. Processing delay covers inspecting and handling the packet. Queueing delay covers waiting for an available
output link.
Latency is delay. Jitter is variation in delay. Throughput is achieved delivery rate. Goodput counts useful
application payload rather than all headers and retransmissions.
Example:
A 1,500-byte packet is 12,000 bits. At 10 Mbps it takes 1.2 ms to put its bits on a link. A 1,000 km fiber path at
about 2 x 10^8 m/s adds about 5 ms of propagation. A faster link decreases transmission time, but it does not
change the physical distance.
Quick check 3.5: Does doubling link rate halve the propagation delay over the same fiber path?

3.6 Why smaller packets can help, and when they hurt
Key points to write:
-  Packets can occupy different links simultaneously.
-  Completion time depends on pipeline fill and packet count.
-  Every extra packet adds another header.
In plain English: Smaller packets enable pipelining, but very small packets spend too much capacity on repeated
headers.

Explanation:
Packetization permits pipelining: the first packet can advance to a later link while the source transmits the next
packet. For P equal packets across H equal-rate store-and-forward links, ignoring other delays, completion time is
(P + H - 1)L/R, where L includes each packet's header.
The slide's 40-byte message and 3-byte header crosses three links. One packet takes 3 x 43 = 129 byte-times. Two
packets, each 20 + 3 bytes, take (2 + 3 - 1) x 23 = 92 byte-times. Five packets, each 8 + 3 bytes, take 7 x 11 = 77
byte-times. Forty one-byte payload packets would take 42 x 4 = 168 byte-times. Very small payloads create so
much repeated header overhead that the advantage disappears.
Example: Across three equal links, the slide's 40-byte message takes 129 byte-times as one packet, 92 as two, and
77 as five, with three-byte headers.
Quick check 3.6: Why not keep shrinking packets to one-byte payloads?

13

CPT S 427 - Detailed Learning Guide

3.7 Quality of service
Key points to write:
-  Interactive audio needs timely delivery.
-  File transfer usually needs complete, correct delivery.
-  Priority alone cannot create extra capacity.
In plain English: QoS allocates network service according to needs such as timeliness, consistency of delay, or
throughput.

Explanation:
Interactive audio/video needs useful deadlines: a perfectly delivered voice packet that arrives far too late can be
useless. Stored streaming can buffer to absorb some variation. File transfer usually prioritizes complete, correct
delivery and can tolerate some variable delay.
Overprovisioning supplies enough capacity to avoid congestion most of the time. Prioritization moves selected
traffic ahead of other traffic. Admission control limits which flows are accepted so resources are not
overcommitted. Guarantees require explicit resource and scheduling assumptions; simply labeling traffic high
priority does not create capacity.
Example: A voice packet arriving two seconds late may be useless, while a file block arriving two seconds late
may still be perfectly useful.
Quick check 3.7: Why can admission control be necessary for a latency guarantee?

14

CPT S 427 - Detailed Learning Guide

4. Protocol layers and internetworking

Sources: Ch 4.pptx, all 28 slides; 13 - Chapter 3 slides.ppt, all 26 slides.

4.1 What a protocol specifies
Key points to write:
-  Syntax is message format.
-  Semantics is meaning and required behavior.
- Timing covers sequencing, synchronization, and rate-related rules.
In plain English: A protocol specifies how messages are formed, what they mean, and when participants act.
Explanation:
A protocol defines the rules used by communicating peers. Syntax specifies message format. Semantics specifies
what fields and messages mean and what action they trigger. Timing specifies sequencing, synchronization, or
rate-related behavior.
For an acknowledgment, syntax might define a type field and sequence number, semantics means 'I received these
bytes,' and timing determines when it is sent and when retransmission becomes appropriate.
Layers divide responsibilities. A lower layer provides a service to the layer above. Peer protocols operate
conceptually between matching layers on different systems, while actual transmission moves down the sender's
stack and up the receiver's stack.
Example: An ACK has a defined field layout (syntax), acknowledges particular data (semantics), and must arrive
within a retransmission policy's timing context.
Quick check 4.1: Which protocol aspect explains what an ACK tells the sender?

4.2 OSI and the five-layer Internet teaching model
Key points to write:
- OSI has seven conceptual layers.
- The course's Internet teaching model has five.
-  Learn functions before memorizing layer counts.
In plain English: Layers divide communication into responsibilities, and different models group those
responsibilities differently.

15

CPT S 427 - Detailed Learning Guide

Explanation:

OSI layer               Main job                       Example or related idea

7 Application                  Application-specific exchanges       HTTP, SMTP, FTP, DNS

6 Presentation                Representation and transformation       Serialization, encoding; encryption in the model

5 Session                 Manage a continuing dialog            Session establishment and recovery concepts

4 Transport                   Process-to-process communication    TCP or UDP and port numbers

3 Network                    Internetwork addressing and            IP and routing
forwarding

2 Data link                 Frames over a local link                Ethernet/Wi-Fi MAC and FCS

1 Physical                   Carry symbols as signals               Radio, electrical, optical signaling

The five-layer model groups the upper application-related responsibilities together: application, transport,
Internet/network, link/network access, physical. Four-layer presentations combine link and physical. Learn the
functions so a different count does not confuse you. TLS does not fit neatly into one universal OSI box in real
stacks; calling encryption a presentation-layer function is a conceptual classification.
Example: HTTP defines a web exchange; TCP transports bytes between endpoints; IP routes packets; Wi-Fi
carries local frames; radio transmits symbols.
Quick check 4.2: Which layer uses transport ports in the OSI model?

4.3 Encapsulation from application to wire
Key points to write:
-  TCP/IP/link framing add different headers.
- A router rebuilds link framing for the next hop.
- TCP preserves a byte stream, not application message boundaries.
In plain English: Encapsulation wraps application data with the information each lower layer needs to deliver it.
Explanation:

Example frame carrying application data over TCP/IP

Link header         IP header       TCP header                 Application bytes            FCS

A router removes the incoming link framing and creates outgoing framing.
IP addresses and ports have different roles from next-hop link addresses.

Figure 2. Simplified encapsulation. Different layers add information for different delivery responsibilities.

Suppose a browser sends an HTTP request over a TCP connection. The application creates request bytes. TCP adds
its header, including ports and sequence information. IP adds source and destination network addresses. The
outgoing link adds a frame header and usually an error-checking trailer. The physical layer transmits symbols.

16

CPT S 427 - Detailed Learning Guide

At a router, the incoming link frame is processed and removed. The router examines the IP destination, chooses a
next hop, updates fields such as TTL/hop limit, and builds a new frame suitable for the outgoing link. The frame's
link addresses can change at each routed hop. Ordinary routing does not require the router to execute the web
request.
At the destination, the stack reverses the encapsulation. TCP presents an ordered byte stream to the application.
That does not mean one TCP segment always equals one HTTP request or one application read operation. TCP
preserves bytes, not application message boundaries.
Example: A router receives a Wi-Fi-carried IP packet and forwards it over Ethernet. Link framing changes;
ordinary forwarding still targets the destination IP address.
Quick check 4.3: Does one TCP segment necessarily equal one complete HTTP request?

4.4 MAC addresses, IP addresses, and ports
Key points to write:
- MAC: local-link interface/context.
-  IP: network-layer addressing and routing.
-  Port: transport endpoint for a service or socket.
In plain English: MAC addresses, IP addresses, and ports identify different destinations within the delivery
process.

Explanation:
A MAC address identifies a link-layer interface in the local networking context. An IP address identifies a
network-layer endpoint/interface for routing. A port identifies a transport endpoint associated with a service or
socket. Think 'local link delivery,' 'internetwork delivery,' and 'which process/service.'
If a destination is outside your subnet, an Ethernet/Wi-Fi frame is usually addressed toward the local next hop,
while its encapsulated IP packet is addressed toward the remote IP destination. The next hop's MAC address is not
the remote website's MAC address.
Example: For a remote website, your outgoing local frame can target the gateway's MAC while its IP packet
targets the website's IP and TCP targets the service port.
Quick check 4.4: Is the default gateway's MAC normally the remote website's MAC?

4.5 Bridges, switches, routers, gateways, and firewalls
Key points to write:
- A switch/bridge forwards link-layer frames.
- A router forwards packets between networks.
- A firewall enforces traffic policy at applicable layers.
In plain English: Network devices differ in which information they inspect and which connectivity or policy
function they provide.

Explanation:
A bridge forwards link-layer frames between segments, and an Ethernet switch is a multiport bridge. A router
forwards network-layer packets between IP networks. A gateway is a broader term for a system that connects
environments, sometimes translating application protocols. A firewall enforces policy on allowed traffic and can
operate at several layers.

17

CPT S 427 - Detailed Learning Guide

The campus network diagram illustrates multiple subnets and access networks joined by routers, with servers and
firewalls placed at boundaries. Subnetting divides an address space into network prefixes. A /29 IPv4 subnet leaves
3 address bits, hence 8 addresses total and traditionally 6 ordinary host addresses. That calculation is useful for the
campus diagram's /29 examples.
Example: A switch connects office machines within an Ethernet network. A router connects that network to
another. Firewall rules restrict selected traffic at a boundary.
Quick check 4.5: Does placing a vulnerable application behind a firewall automatically fix its bugs?

4.6 Routing tables and distance vector routing
Key points to write:
- A route names a destination, next hop/interface, and metric.
-  Candidate cost includes the cost of reaching the advertising neighbor.
-  Failure information must also update routes.
In plain English: Routers select a next hop using route information, and distance-vector updates learn costs
through neighbors.

Explanation:
A routing table maps a destination prefix to an outgoing interface/next hop and a metric. It does not normally list
every physical step of the complete route. A router repeatedly makes a local forwarding decision.
The RIP-style slide demonstrates distance vector reasoning. If your neighbor advertises a destination at cost 2 and
your link to that neighbor costs 1, the candidate route through it costs 3. Adopt a new destination or a better route.
If you already rely on that neighbor, an increased advertised cost also matters; ignoring bad news would leave stale
routes.
Distance vector protocols need mechanisms to handle loops and slow convergence. A failure can cause neighbors
to keep believing each other has a route, leading to count-to-infinity behavior. The slide's pseudocode is a
simplified algorithm, not a complete deployable router.
Example: Your neighbor reaches network X at cost 2. Your link to that neighbor costs 1, so the candidate route to
X costs 3.
Quick check 4.6: Why must you process an increased cost from the neighbor you already use?

4.7 IP, fragmentation, IPv6, and tunneling
Key points to write:
-  IP is best effort rather than guaranteed delivery.
-  IPv6 addresses are 128 bits; routers do not fragment in transit.
-  Tunneling wraps an inner packet in an outer packet.
In plain English: IP supports internetwork delivery; packet size limits and addressing differences require explicit
handling.

Explanation:
IP offers best-effort datagram delivery. An IPv4 header includes source/destination addresses, protocol, length,
TTL, and fields relevant to fragmentation. A small MTU can force fragmentation when allowed; reassembly occurs
at the destination. Fragment loss makes the larger original datagram unusable until recovered by an appropriate
mechanism.

18

CPT S 427 - Detailed Learning Guide

IPv6 uses 128-bit addresses. Its basic header includes version, traffic class, flow label, payload length, next header,
hop limit, and the two addresses. IPv6 routers do not fragment packets in transit. Tunneling wraps one network
packet inside another, such as carrying an IPv6 packet through an IPv4 network. The inner packet's addressing and
the outer tunnel endpoints serve different roles.
The class A/B/C table is historical classful addressing. Prefix lengths/CIDR are the general method for
understanding subnet sizes and route aggregation. Do not treat the old table as an exhaustive modern address
allocation rule.
Example: An IPv6 packet crosses an IPv4-only region inside an IPv4 tunnel. Inner addresses name the original
endpoints; outer addresses name tunnel endpoints.
Quick check 4.7: Do tunnel endpoint addresses replace the meaning of inner addresses?

4.8 NAT, Mobile IP, and firewall layouts
Key points to write:
- Home NAPT commonly translates addresses and ports.
- Mobile IP separates home identity from current care-of location.
- NAT is not encryption or authentication.
In plain English: Translation, mobility forwarding, and firewalls solve different addressing, location, and policy
problems.

Explanation:
NAT translates addresses; common home NAPT/PAT also translates ports so multiple private endpoints share a
public IPv4 address. It maintains mappings for return traffic. NAT is not encryption, authentication, or a full
security policy, although the mapping behavior can affect unsolicited inbound connectivity.
Mobile IP illustrates an identity/location separation. A mobile host has a home address, while a home agent
forwards traffic toward its current care-of location, historically with a foreign agent in the illustrated design.
Tunnels let the host move without changing the identity seen by correspondents. This is an architectural example,
not a claim that all ordinary smartphone traffic follows this exact mechanism.
A firewall can protect a private network, screen a router, or form a perimeter network/DMZ for public servers.
Determine which interfaces it connects and which traffic it permits. Putting a server behind a firewall does not
make its application automatically safe.
Example: Two home devices contact the same website. The gateway uses distinct translated port mappings so
returning packets reach the correct private endpoints.
Quick check 4.8: Does hiding a private address with NAT prove the peer's identity?

4.9 Application protocols and older link standards
Key points to write:
- HTTP exchanges web requests/responses; SMTP transfers mail.
- DNS publishes names and records; FTP separates control/data connections.
- IEEE 802.3 is Ethernet; 802.11 is Wi-Fi.
In plain English: Application protocols define service behavior, while link standards define local network
mechanisms.

19

CPT S 427 - Detailed Learning Guide

Explanation:
HTTP is request/response and stateless at the protocol level; applications add sessions through mechanisms such as
cookies. SMTP transfers mail between relevant mail systems. FTP separates control and data connections. DNS
resolves names and publishes other records.
The IEEE table associates 802.3 with Ethernet, 802.11 with Wi-Fi, 802.15.1 historically with Bluetooth, 802.15.4
with low-rate WPAN foundations, and 802.16 with WiMAX. Historical token bus/ring entries illustrate other MAC
approaches. Old Ethernet bus designs used collision detection; ordinary switched full-duplex Ethernet does not
contend in the same way. Interpret the old reach/speed table as historical teaching data, not a specification for
purchasing or deploying current hardware.
Example: A browser can use DNS to locate a host and HTTP to request a page while Wi-Fi handles the first local
link. One application interaction uses several protocols.
Quick check 4.9: Are the Internet and HTTP the same thing?

5. Propagation, antennas, fading, and interference

Source: Ch 5 (1).pptx, slides 1-25.

5.1 Three propagation modes
Key points to write:
- Ground waves follow the Earth's surface in suitable bands.
- Sky waves return through ionospheric propagation.
-  Line-of-sight geometry matters for many higher-frequency links.
In plain English: Different frequencies and environments support different paths between radio transmitters and
receivers.

Explanation:
Ground waves follow the Earth's surface and support some lower-frequency communication such as AM
broadcasting. Sky-wave propagation returns energy from the ionosphere toward Earth and supports some
longer-distance radio links. The 'reflection' is explained physically through refraction in the ionosphere.
Line-of-sight propagation is important for higher-frequency directed terrestrial links and satellites.
The radio line of sight can differ from a strictly optical line of sight because atmospheric refraction bends
propagation. Real environments also provide indirect paths. Wi-Fi working around a corner does not disprove the
importance of direct-path geometry.
Example: AM broadcasting illustrates ground-wave use. An amateur radio contact can exploit sky-wave
propagation. A directed microwave link needs suitable antenna geometry.
Quick check 5.1: Why can a radio line of sight differ from a perfectly straight optical line?

5.2 Five mechanisms to recognize
Key points to write:
-  Reflection involves comparatively large surfaces.
-  Diffraction spreads energy around edges; scattering redirects it widely.
-  Refraction changes direction when propagation speed changes.
In plain English: Radio energy can pass through materials, reflect, bend, or spread in several directions.

20

CPT S 427 - Detailed Learning Guide

Explanation:
Free-space propagation describes unobstructed spreading. Transmission carries some energy through a material.
Reflection returns energy from a comparatively large surface. Diffraction bends or redistributes energy around
edges into a shadowed region. Scattering sends energy in multiple directions from rough surfaces or small objects.
Refraction changes the propagation direction as wave speed changes with the medium.
Learn these by scenarios: a wall can attenuate transmission; a metal surface reflects; a building edge can produce
diffraction; foliage can cause scattering; atmospheric layers can cause refraction. A single scene can involve
several mechanisms at once.
Example: A metal wall reflects a signal; a building edge causes diffraction; foliage scatters energy; a material
boundary can refract the path.
Quick check 5.2: Which term best fits energy reaching a shadowed region around a sharp edge?

5.3 Antenna radiation patterns
Key points to write:
- Main lobe: strongest intended direction.
-  Sidelobes and nulls describe other directional behavior.
-  Passive antenna gain concentrates energy; it does not create energy.
In plain English: An antenna pattern shows where transmitted energy is concentrated and where reception is
sensitive.

Explanation:
The main lobe is the intended region of greatest radiation. Sidelobes are smaller lobes elsewhere. Nulls are
directions with low radiation. Half-power beamwidth measures the width of the main lobe between the half-power
points, commonly expressed as -3 dB relative to its maximum.
A narrow beam concentrates energy and can improve link budget in that direction, but alignment matters. Gain
describes directional concentration relative to a reference; a passive antenna does not create energy. Similar
directionality affects reception.
Example: A narrow-beam antenna improves a link when aligned with the receiver. Point it away, and the same
directionality can severely weaken reception.
Quick check 5.3: Why does a high-gain directional antenna require attention to alignment?

5.4 Attenuation, shadowing, and noise
Key points to write:
-  Attenuation weakens the signal; shadowing involves obstructions.
- Thermal noise is unavoidable.
-  Intermodulation involves nonlinearity; impulse noise produces short disturbances.
In plain English: A receiver needs enough useful signal relative to path losses, obstructions, and noise.
Explanation:
Attenuation reduces signal strength. Path loss increases as radio energy spreads and encounters the environment.
Shadowing is larger-scale weakening due to obstructions. The receiver needs enough signal relative to noise to
decode reliably.

21

CPT S 427 - Detailed Learning Guide

Thermal noise arises from random thermal activity and is unavoidable. Intermodulation interference arises when
nonlinear components create sum/difference products from signals. Sharing a medium alone is not enough;
nonlinearity is the key cause. Crosstalk is unwanted coupling between paths. Impulse noise consists of short,
high-amplitude disturbances. Atmospheric absorption involves energy loss to gases such as oxygen and water
vapor.
Example: A signal behind a concrete wall is weaker from obstruction. A motor switching on may add a brief
impulse disturbance. These are different impairments.
Quick check 5.4: Does intermodulation require more than two signals merely sharing space?

5.5 Multipath and intersymbol interference
Key points to write:
-  Multipath creates copies with different delays and phases.
-  Destructive addition can reduce received strength.
-  ISI occurs when delayed energy interferes with another symbol.
In plain English: Delayed copies of one signal can combine destructively or interfere with later symbols.
Explanation:
Imagine one transmitted pulse arrives directly and another arrives after reflecting off a building. The delayed copy
may overlap the next symbol. That overlap is intersymbol interference (ISI). Even when copies overlap the same
symbol, their phases can add constructively or destructively, causing large changes in received strength.
Rayleigh fading commonly models many scattered components without a dominant direct component. Rician
fading includes a dominant component. These are statistical channel models, not labels for particular wireless
brands.
Example: Bit A takes a direct path and a longer reflected path. The reflection arrives during bit B and makes the
receiver's decision about B harder.
Quick check 5.5: Is every multipath effect necessarily interference with a later symbol?

5.6 Fast/slow and flat/frequency-selective fading
Key points to write:
-  Fast/slow compares channel change with symbol time.
-  Flat/selective compares signal bandwidth with coherence bandwidth.
- The classifications are independent.
In plain English: One fading classification concerns change over time; another concerns variation across
frequency.

Explanation:
Coherence time describes how long the channel remains approximately similar. Motion and Doppler spread can
shorten it. If coherence time is much longer than the relevant symbol interval, the channel changes slowly relative
to those symbols. If the channel changes substantially during them, it is fast fading. The slides use bit duration as
their simple comparison; symbol duration is the general reference when a symbol carries multiple bits.
Coherence bandwidth describes the frequency range over which the channel response is approximately similar.
Large delay spread generally means smaller coherence bandwidth. A signal much narrower than coherence
bandwidth experiences approximately flat fading. A signal spanning substantially varying channel response

22

CPT S 427 - Detailed Learning Guide

experiences frequency-selective fading.
These are two separate classifications. Fast/slow concerns change over time. Flat/selective concerns change over
frequency. A channel can be slow and frequency-selective at the same time.
Example: A channel stable for milliseconds can still distort a wideband signal differently across frequencies: slow
fading and frequency-selective fading can coexist.
Quick check 5.6: Which classification uses coherence time rather than coherence bandwidth?

5.7 Matching correction mechanisms to problems
Key points to write:
- FEC corrects some errors using redundancy.
-  Equalization counters channel distortion; adaptation changes transmission choices.
- MIMO supports diversity, streams, beamforming, or multiuser transmission.
In plain English: Choose a correction technique according to the impairment and performance goal.
Explanation:
Forward error correction adds redundancy so a receiver can correct some errors without requesting a resend.
Equalization compensates for channel distortion and delayed mixing. Adaptive modulation/coding chooses a more
robust, lower-rate mode when conditions worsen. Diversity provides multiple observations or paths so one fade is
less likely to destroy all of them.
MIMO uses multiple transmit and receive antennas. Diversity improves robustness. Spatial multiplexing sends
multiple independent streams when channel conditions support separation. Beamforming weights antenna signals
to concentrate energy. Multiuser MIMO serves multiple receivers using spatial separation. A '4 x 4' configuration
identifies antenna dimensions, not a guarantee of four times the application throughput.
Example: When reception worsens, a link switches to a more robust lower-rate modulation/coding choice.
Multiple antennas can additionally provide alternative observations.
Quick check 5.7: Does a 4 x 4 antenna arrangement guarantee four times the application throughput?

23

CPT S 427 - Detailed Learning Guide

6. OFDM, spread spectrum, and multiple access

Source: Ch 5 (1).pptx, slides 26-41; transmission/multiplexing material from Chapter 2.

6.1 OFDM step by step
Key points to write:
-  Orthogonal subcarriers overlap efficiently in frequency.
- Longer symbols reduce relative sensitivity to a fixed delay.
- A cyclic prefix protects the useful symbol interval under its assumptions.
In plain English: OFDM sends parallel low-rate subcarrier streams so multipath is easier to manage.
Explanation:
Orthogonal frequency division multiplexing divides a high-rate stream into many lower-rate parallel streams on
subcarriers. If total uncoded stream rate is R and there are N comparable streams, each carries about R/N. Their
symbols last much longer than symbols of the original serial stream under the simple comparison.
Longer symbols make a fixed multipath delay smaller relative to symbol duration. A cyclic prefix copies the end of
an OFDM symbol to its beginning as a guard interval. If channel delay spread fits the designed guard interval and
synchronization assumptions hold, the receiver can largely prevent interference between adjacent useful symbol
intervals and simplify equalization.
Orthogonality means the subcarriers can overlap in frequency yet remain separable over the useful symbol interval.
Their spacing is chosen in relation to that interval. Ordinary FDM often separates channels with guard bands;
OFDM packs overlapping subcarriers efficiently. It still needs frequency/time synchronization, and it has overhead
and implementation challenges.
OFDM is the multicarrier waveform. OFDMA assigns different subsets of those subcarriers/resources to different
users. This distinction helps explain the Wi-Fi 6 review item without confusing all OFDM with multiple-user
scheduling.
Example:
Split 64 Mbps into 64 streams and each has about 1 Mbps before accounting for coding, pilot tones, guard time, and
other overhead. That does not manufacture 64 additional copies of the original capacity. It reorganizes transmission
to handle the channel more effectively.
Quick check 6.1: How does OFDMA extend the resource idea beyond a single OFDM user?

6.2 FHSS
Key points to write:
-  Transmitter and receiver coordinate the hopping sequence.
- A hop uses a selected frequency channel.
- Hopping provides no automatic confidentiality or authentication.
In plain English: FHSS changes channels in a synchronized sequence so one narrowband interferer affects fewer
transmissions.

24

CPT S 427 - Detailed Learning Guide

Explanation:
Frequency hopping spread spectrum changes the carrier among a sequence of channels. Transmitter and receiver
follow a synchronized hopping pattern. A narrowband interferer then affects only hops that land in its region, rather
than every transmission.
In the simple model the transmitter occupies one selected channel per hop. The sequence appears pseudorandom
but is coordinated. Bluetooth is the course's important example. Hopping does not make the data impossible to
intercept and does not replace encryption or identity verification.
Example: A link hops among channels A, D, B, C. An interferer occupying B damages some B transmissions,
while hops on other channels may still succeed.
Quick check 6.2: What happens if the receiver follows the wrong hopping schedule?

6.3 DSSS and chips
Key points to write:
- Chip rate = chips per bit x data rate.
- A spreading code distributes energy across a wider band.
-  Correlation distinguishes the desired coded component.
In plain English: DSSS replaces each bit with a faster known chip pattern that the receiver correlates to recover
data.

Explanation:
Direct sequence spread spectrum represents each data bit using a faster spreading sequence of chips. For k chips per
data bit and data rate D, chip rate is kD. If D = 100 kbps and k = 8, chip rate is 800 kchips/s.
The receiver correlates with the expected code to recover the data. In the bitwise XOR illustration, data XOR code
XOR the same code recovers the data, because a value XOR itself is zero. In the bipolar representation,
spreading/correlation is easier to reason about through multiplication and dot products.
For example, use code [+1, -1, +1, -1]. Encode data +1 as the code and -1 as its negation. Correlation with the code
gives +4 or -4, revealing the data sign. Interference that does not correlate strongly with that code is reduced
relative to the desired correlated component.
Example: At eight chips per bit and 100 kbps, chip rate is 800 kchips/s. Using the expected code lets the receiver
despread the intended signal.
Quick check 6.3: With 16 chips per bit and 25 kbps data, what is the chip rate?

6.4 FDMA, TDMA, and CDMA
Key points to write:
- FDMA separates frequency; TDMA separates time.
- CDMA separates users through suitable spreading codes.
-  Resource separation is not the same as cryptographic protection.
In plain English: Multiple-access techniques organize users by frequency, time, or code.

25

CPT S 427 - Detailed Learning Guide

Explanation:
FDMA divides access by frequency. TDMA divides access by time. CDMA separates users through spreading
codes while allowing overlapping time/frequency use. Multiple access allocates a shared medium among users;
multiplexing combines flows over a facility. The underlying division ideas are related but the terms emphasize
different roles.
TDM/TDMA time separation is scheduling. It does not by itself protect confidentiality. CDMA codes are also not
secret cryptographic keys. In practical CDMA, code cross-correlation, interference, and power control matter; a
nearby strong transmitter can overwhelm a weaker one, called the near-far problem.
Example: Three users can receive different frequency bands, take turns in slots, or overlap using codes that a
receiver can separate under the system's assumptions.
Quick check 6.4: Does giving a user a TDMA slot encrypt that user's data?

6.5 Quick comparison
Key points to write:
-  Time, frequency, code, and space are different resources.
- OFDM, hopping, and MIMO address different mechanisms.
-  Several mechanisms can be combined in one system.
In plain English: Identify the resource each mechanism uses before comparing its benefits.
Explanation:

Mechanism                Resource or feature used          Main lesson

FDM/FDMA                 Separate frequency bands              Users/flows get different spectral portions

TDM/TDMA                 Separate time intervals                 Users/flows take scheduled turns

CDMA/DSSS                Spreading codes                        Correlation helps separate signals

FHSS                     Changing carrier channel                Interference affects only some hops

OFDM                      Orthogonal subcarriers               Longer symbols and efficient multicarrier transmission

MIMO                       Multiple spatial channels/antennas      Robustness, streams, or directed transmission

Example: A radio link can use OFDM across frequency, multiple antennas across space, and time scheduling
among users. The labels need not be mutually exclusive.
Quick check 6.5: Why is asking whether a system uses OFDM or MIMO a false choice?

26

CPT S 427 - Detailed Learning Guide

7. Wi-Fi: architecture, access, frames, performance, and security

Source: 08 - CHAP11 (1).pptx, all 65 slides. Its second copy is byte-for-byte identical.

7.1 Infrastructure and ad hoc networks
Key points to write:
- BSS: one basic service set; ESS: connected BSSs.
- SSID is a network name; BSSID identifies a particular BSS.
- An AP can serve a local network without Internet access.
In plain English: An infrastructure Wi-Fi network connects stations through APs and a distribution system; ad hoc
devices communicate directly.

Explanation:
An access point connects wireless stations to a distribution system. One infrastructure basic service set (BSS)
includes an AP and its associated stations. Multiple BSSs connected through a distribution system form an
extended service set (ESS). The distribution system can use a wired backbone.
An independent/ad hoc BSS allows stations to communicate without an infrastructure AP. Ad hoc means a network
formed directly among devices for a purpose; it does not mean 'any network without the Internet.' A Wi-Fi AP can
provide a local infrastructure network while its Internet connection is down.
SSID is a network name. BSSID identifies a particular BSS, commonly through the AP radio's MAC address.
Several APs can advertise the same SSID. Sharing an SSID alone is insufficient evidence that they belong to one
trusted network.
Example: Two campus APs advertise the same network name in different rooms. Each serves its own BSS, and a
distribution system can connect them within an ESS.
Quick check 7.1: Does sharing an SSID prove two APs belong to one trusted network?

7.2 Requirements and the layer architecture
Key points to write:
- PHY handles signaling and synchronization.
- MAC manages frames and shared-medium access.
- LLC provides higher-layer service interfaces.
In plain English: Wi-Fi divides radio signaling, frame access, and the interface to higher layers into different
responsibilities.

Explanation:
Wireless LAN designs balance throughput, number of nodes, coverage, power use, robustness, security,
coexistence, roaming, and configuration. The Kiviat/radar figure compares several such dimensions; no single axis
measures overall quality.
At the physical layer, PMD handles medium-specific signaling, while PLCP maps MAC units into the physical
framing and synchronization structure. A preamble helps synchronize reception. At the link layer, MAC manages
frames and medium access. LLC supplies an interface to higher layers. Separating LLC from MAC lets different
medium access implementations support a similar upper interface.

27

CPT S 427 - Detailed Learning Guide

LLC service categories in the slides are unacknowledged connectionless, connection-oriented, and acknowledged
connectionless. Compare whether a setup phase exists and whether flow/error controls and acknowledgments are
supplied. Do not confuse those abstract LLC choices with every reliability behavior in the Wi-Fi MAC itself.
Example: Before decoding a Wi-Fi payload, a receiver synchronizes to its physical preamble. MAC then interprets
addresses and frame control rather than treating those as radio frequency settings.
Quick check 7.2: Which component decides how stations contend for airtime?

7.3 Discovery, authentication, association, and roaming
Key points to write:
-  Beacons/probes support discovery.
-  Association establishes an AP relationship; reassociation supports transition.
- Legacy open authentication is not strong cryptographic identity proof.
In plain English: Finding a network, establishing an AP relationship, and proving trust are separate stages.
Explanation:
An AP periodically sends beacons advertising BSS information. A station may discover APs passively by hearing
beacons, or actively by sending a probe request and receiving probe responses. These are management frames at
the data-link layer, even though radios physically transmit them.
Association establishes the station's relationship with an AP. Reassociation moves an existing association, such as
between APs in an ESS. Disassociation ends the association. Authentication/deauthentication are distinct
management operations. Legacy 'open system authentication' exchanges identity-related information but provides
no meaningful cryptographic proof by itself.
The course's three mobility cases are staying within one BSS, transitioning between BSSs in one ESS, and moving
between ESSs. The last can involve broader reconnection and addressing issues. For the review, recognize a
reassociation request as the management frame associated with moving between appropriate APs.
Example: Your laptop hears an AP beacon, selects the network, associates, and completes applicable security
setup. Each exchange serves a different purpose.
Quick check 7.3: Which management request is associated with an appropriate AP transition during roaming?

7.4 CSMA/CA and the distributed coordination function
Key points to write:
- DCF is distributed contention using CSMA/CA.
-  Backoff counts down while eligible and freezes when busy.
-  Missing an ACK does not uniquely identify a collision.
In plain English: Wi-Fi contention uses sensing and randomized waiting to reduce simultaneous transmissions.
Explanation:
Wi-Fi's contention mechanism listens before transmitting, waits appropriate idle intervals, and uses randomized
backoff. A station counts down its backoff while the channel is idle, freezes when it becomes busy, and resumes
when eligible. After certain failed attempts, it increases the contention window to reduce repeated collisions.
This is collision avoidance, not the classic Ethernet collision-detection model. A radio generally cannot reliably
detect all collisions while transmitting, and hidden stations may not hear one another. No ACK can indicate

28

CPT S 427 - Detailed Learning Guide

collision, channel corruption, or another loss; it does not identify a unique cause.
DCF is distributed contention. PCF is the historical centrally polled alternative in the slides. In PCF a coordinator
polls stations during a contention-free period, while the superframe also includes time for contention. Learn the
conceptual centralized/distributed distinction even though particular implementations differ.
Example: Two stations choose backoff values 3 and 7. The first reaches zero and transmits; the other freezes its
countdown while the channel is busy.
Quick check 7.4: Why might an unacknowledged frame have failed even without a collision?

7.5 IFS priorities and RTS/CTS
Key points to write:
- SIFS < PIFS < DIFS in the illustrated scheme.
- RTS, CTS, DATA, ACK form the four-frame exchange.
- Hidden senders can collide at a common receiver.
In plain English: Short response intervals preserve an exchange, while RTS/CTS can coordinate stations that
cannot hear each other.

Explanation:

Hidden-terminal scenario

reaches B

Station A                         AP B                                       Station C

reaches B

A and C cannot hear each other; both can interfere at B.

Figure 3. Carrier sensing by A alone cannot reveal every transmitter that affects B.

SIFS is shorter than PIFS, which is shorter than DIFS. SIFS is used for immediate responses such as CTS or ACK.
PIFS lets the point coordinator gain priority over ordinary contention. DIFS precedes ordinary DCF contention.
Shorter required idle time allows an expected response to precede newly contending traffic.
The four-frame exchange is RTS, CTS, DATA, ACK. A sender requests transmission; the destination grants it; the
sender sends data; the destination acknowledges. Other stations use duration information to defer. This can reduce
the cost of hidden-terminal collisions, but RTS/CTS adds overhead and is not required for every data frame.
The hidden-terminal example: stations A and C cannot hear each other but both reach AP B. Listening alone does
not tell A that C is transmitting to B. A CTS from B can be heard by neighbors that did not hear A's RTS, helping
reserve the exchange.
Example: A and C cannot hear each other but both reach B. A CTS from B can tell C to defer even if C missed A's
RTS.
Quick check 7.5: Why can an ACK follow SIFS before a fresh DCF contender transmits?

29

CPT S 427 - Detailed Learning Guide

7.6 Frame types and fields
Key points to write:
- Management, control, and data frames serve different purposes.
-  Sequence/retry fields help recognize fragments and retransmissions.
- FCS detects accidental errors; a keyed MIC addresses malicious modification.
In plain English: Frame type and control fields explain whether a Wi-Fi exchange manages the network,
coordinates access, or carries data.

Explanation:
Management frames include beacons, probe exchanges, association/reassociation, disassociation, authentication,
and deauthentication. Control frames include RTS, CTS, ACK, power-save polling, and historical contention-free
control. Data frames carry data and can also have control-related variants. A null data frame can communicate
control state without user payload.
Frame control identifies type, subtype, and flags. Duration supports reserving medium time. Address fields identify
relevant source, destination, transmitter, receiver, or distribution-system context. Sequence control supports
duplicate detection and fragmentation/reassembly. The frame body holds payload or management information. FCS
is a CRC for detecting accidental corruption.
To DS and From DS identify how the frame relates to the distribution system. Retry marks a retransmission. More
Fragments indicates additional fragments. Power Management indicates station power mode. The legacy field
named WEP is associated with protected traffic in the older presentation; it does not mean every protected modern
Wi-Fi frame uses WEP. Context and frame format matter.
A CRC is not a cryptographic integrity check. An adversary who changes a frame can generally recompute an
ordinary CRC. A keyed MIC/MAC is designed to detect unauthorized alteration by someone who lacks the key.
Example: A beacon is management; a CTS is control; a user payload normally appears in a data frame. All still
need physical transmission.
Quick check 7.6: Why can an attacker often defeat integrity based only on a CRC?

7.7 How later Wi-Fi variants improved performance
Key points to write:
-  a/b/g/n/ac/ad/ax describe different capabilities and generations.
- Wider channels, spatial streams, and denser modulation raise potential rates.
-  Advertised PHY rate exceeds typical application goodput.
In plain English: Higher Wi-Fi rates come from several physical and MAC improvements rather than one
universal speed switch.

Explanation:
802.11b uses 2.4 GHz and rates up to 11 Mbps in the course table, with DSSS/CCK-related techniques. 802.11a
uses 5 GHz OFDM up to 54 Mbps. 802.11g brings up to 54 Mbps to 2.4 GHz with OFDM while accommodating
earlier devices.
802.11n adds MIMO, 20/40 MHz channel options, shorter guard intervals in supported modes, improved coding,
and aggregation. The deck gives an ideal maximum of 600 Mbps for a suitable four-stream configuration. 802.11ac
expands operation in 5 GHz using wider channels, more spatial streams, higher-order modulation, and multiuser
MIMO. The deck contains differing maximum-rate examples because configurations and tables differ; recognize

30

CPT S 427 - Detailed Learning Guide

the mechanisms rather than assuming every ac device has one universal speed.
802.11ad operates around 60 GHz and targets high-rate short-range links, with directional techniques and poor
penetration through many obstacles. The review identifies Wi-Fi 6 as 802.11ax. OFDMA is an important
associated efficiency concept. These labels are included to understand the supplied course material, not to survey
every later standard.
Higher-order QAM encodes more bits per symbol but needs better signal quality. Channel bonding uses more
bandwidth but consumes more shared spectrum and can increase coexistence constraints. Spatial streams need
suitable antennas and propagation. A link's advertised physical rate exceeds application goodput because headers,
contention, guard intervals, ACKs, and retransmissions consume resources.
Example: 802.11n can combine wider channels and multiple spatial streams, but a busy channel still consumes
time on contention, ACKs, headers, and retries.
Quick check 7.7: Which IEEE amendment corresponds to Wi-Fi 6 in the review?

7.8 Aggregation and block acknowledgments
Key points to write:
- A-MSDU combines service data under shared MAC framing.
- A-MPDU retains separate MAC frame checks within an aggregate.
-  Block ACK covers several frames together.
In plain English: Aggregation and block acknowledgments reduce how often a transmission pays repeated
framing and exchange overhead.

Explanation:
A-MSDU combines multiple higher-layer service data units under a shared MAC framing structure. A-MPDU
combines multiple MAC frames under a shared physical transmission, retaining separate MAC frame checks. The
latter can permit selective retransmission of failed subframes. Block ACK acknowledges multiple frames together,
reducing repeated overhead.
The principle is amortization: transmit more useful data per expensive access event. Bigger aggregate units are not
always better if channel conditions or retransmission costs become unfavorable.
Example: If one MAC frame in an A-MPDU fails, retained per-frame checks and acknowledgment information
can support resending that frame instead of every successfully received frame.
Quick check 7.8: Why can larger aggregates become less attractive in a poor channel?

7.9 Security: WEP, WPA, WPA2, and 802.11i
Key points to write:
-  Client, AP, and wireless medium are distinct attack surfaces.
- WEP is weak; WPA and WPA2 are historically different stages.
-  Authentication, access control, confidentiality, and integrity have separate roles.
In plain English: Wi-Fi security must protect trust and traffic, and WEP's flawed construction does not meet that
need.

31

CPT S 427 - Detailed Learning Guide

Explanation:
The three attack surfaces in the slides are client, AP, and wireless medium. A fake AP, compromised client,
eavesdropper, or attacker injecting traffic affects different trust boundaries. WEP attempted link privacy using
RC4, a shared key, and a short IV. Reuse and design weaknesses make it unsuitable as a security model to copy.
WPA was an interim improvement historically associated with TKIP. WPA2 aligns with the finalized 802.11i
robust security architecture and commonly uses AES-CCMP. Keep WPA and WPA2 distinct when interpreting the
slides' compressed wording. Encryption protects confidentiality; the authenticated protection mechanism also
checks integrity.
In enterprise authentication, the station acts as supplicant, the AP as authenticator, and an authentication service
validates credentials. The AP controls access based on the result. In a personal pre-shared-key setup, the trust/key
establishment path differs. The resulting key hierarchy is then used to derive and install traffic keys.
Example: A fake AP copies a familiar SSID. The matching name does not authenticate it; a correctly configured
security exchange must establish the relevant trust.
Quick check 7.9: Is knowing a network's visible name equivalent to having its traffic-encryption key?

7.10 The four-way handshake, explained
Key points to write:
-  Participants start with suitable master-key material.
-  Fresh nonces and addresses contribute to pairwise derivation.
- Handshake integrity and key installation require correct protocol handling.
In plain English: The four-way handshake confirms shared key material and derives and installs appropriate traffic
keys.

Explanation:
The station and AP start with suitable shared master-key material. They exchange fresh nonces and use the nonces,
addresses, and master key to derive pairwise key material. Integrity-protected handshake messages demonstrate
possession of that material and coordinate key installation. Group-key information can also be conveyed under
protection.
The password and the finished traffic key are not simply broadcast as plaintext. A captured handshake can still
enable guessing attacks against weak passwords in applicable pre-shared-key settings. 'A handshake occurred' does
not mean the chosen password was strong or that every implementation was correct.
Conceptually the 802.11i phases are discovery, authentication where applicable, key generation/distribution,
protected data transfer, and termination. The review's answer for session-key establishment is the EAPOL four-way
handshake. Beacons and RTS/CTS have different purposes.
Example: A station and AP use the same master key but exchange new nonces for a session. They independently
derive matching pairwise material without broadcasting the password as plaintext.
Quick check 7.10: Does a captured handshake prove a weak pre-shared password cannot be guessed?

32

CPT S 427 - Detailed Learning Guide

7.11 Recognizing the standards table
Key points to write:
-  Recognize major amendment functions before memorizing dates.
-  802.11i relates to security; r to fast transition; s to mesh.
-  Historical tables are not a complete list of current products.
In plain English: The amendment table groups improvements to performance, security, mobility, management,
and specialized operation.

Explanation:
In addition to a/b/g/n/ac/ad/ax, the table lists functions: 802.11e QoS, h spectrum/power management, i security, k
radio measurement, r fast BSS transition, s mesh, u external-network interworking, v management, w protected
management frames, p vehicular communication, z direct-link setup extensions, aa audiovisual improvements, ah
sub-GHz, ai fast setup, and aq preassociation discovery. Entries c/d/f/j/m/t/y/ae/aj/ak reflect bridging,
regulatory-domain support, AP interoperability recommendations, Japanese operation, maintenance, a historical
abandoned performance effort, a historical contention-based protocol entry, management-frame prioritization,
regional millimeter-wave work, and transit links. These are recognition items in an old table, not a list of equal
practical importance. Prioritize what each feature changes over memorizing publication years.
Example: A question about fast BSS transition points toward 802.11r. A question about protected management
frames points toward 802.11w.
Quick check 7.11: Why should an old speed table not be treated as a guarantee for every device?

33

CPT S 427 - Detailed Learning Guide

8. Bluetooth, IEEE 802.15, and ZigBee

Source: 09 - CHAP12.pptx, all 53 slides; the networking deck's Bluetooth frame illustration.

8.1 Why use a WPAN instead of Wi-Fi?
Key points to write:
- Match technology to traffic, energy, range, and topology.
-  Small periodic messages can favor low-energy operation.
-  Separate classic Bluetooth, high-speed options, and LE.
In plain English: WPAN technologies often prioritize low power, low cost, or accessory connectivity over high
sustained throughput.

Explanation:
A keyboard, thermometer, and room sensor may need small periodic messages and long battery life more than
sustained video throughput. Short-range technologies can optimize energy, device cost, discovery, or specialized
profiles. No technology is best for every combination of range, power, throughput, and topology.
The Bluetooth deck primarily teaches historical BR/EDR Bluetooth plus Bluetooth 3.0 high speed and 4.0 low
energy. Keep those generations separate. Statements about ten-meter range, the number of active peripherals, or
supported data rates belong to the stated configuration, not every Bluetooth product.
Example: A temperature sensor sends a few bytes each minute. Keeping a high-throughput radio active
continuously may waste energy without improving its actual task.
Quick check 8.1: Why is maximum data rate alone a poor way to choose a sensor link?

8.2 Core Bluetooth layers and profiles
Key points to write:
-  Radio/baseband handle physical and link organization.
- LMP manages links; L2CAP adapts/multiplexes upper traffic.
-  Profiles define interoperable application uses.
In plain English: Bluetooth layers provide communication mechanisms; profiles specify how applications use
those mechanisms compatibly.

Explanation:
The radio layer handles the physical signal. Baseband organizes radio links, slots, and packets. Link Manager
Protocol manages link setup and related controls such as pairing, authentication, encryption, role changes, and
low-power modes. L2CAP adapts upper traffic, multiplexes protocols, and handles packet
segmentation/reassembly as applicable. SDP supports service discovery. RFCOMM emulates serial-port-style
communication. Adopted protocols such as IP or OBEX can support particular applications.
A profile specifies how a subset of protocols is used for a particular interoperable purpose. A speaker and a
keyboard do not need identical application behaviors merely because both use Bluetooth. The Generic Access
Profile establishes common basic procedures, while specialized profiles specify more of the application behavior.
Learn a stack diagram from bottom to top: physical signaling, link organization, link management/adaptation, and
application-specific use. The point is responsibility and dependency, not memorizing boxes without understanding
their function.

34

CPT S 427 - Detailed Learning Guide

Example: A keyboard and speaker both use Bluetooth but expose different application behaviors and profiles.
Sharing the radio family does not make every application feature compatible.
Quick check 8.2: What is the difference between a protocol layer and a Bluetooth profile?

8.3 Piconets and scatternets
Key points to write:
- A classic piconet has one coordinator and up to seven active peers.
- A scatternet connects participation across piconets.
- Nearby piconets still share the radio environment.
In plain English: Classic Bluetooth organizes communication into coordinated piconets that can overlap through
participating devices.

Explanation:
In the classic model, a piconet has one coordinating device and up to seven active subordinate devices. The original
slides call them master and slaves; central/peripheral is common later terminology. The coordinator determines the
piconet timing and hopping reference. A scatternet connects overlapping piconets through devices participating in
more than one.
Piconets nearby do not become one coordinated network just because they share the 2.4 GHz band. Their hopping
behavior and traffic can still interfere. Scatternet participation also requires managing time across different piconet
schedules.
Example: One device participates in piconet A and piconet B. It must coordinate time across their schedules
instead of assuming both use identical timing.
Quick check 8.3: Does being physically nearby automatically join two piconets into one?

8.4 Hopping, slots, TDD, and links
Key points to write:
-  Classic uses 79 x 1 MHz channels; LE uses 40 x 2 MHz.
- TDD separates transmit/receive times; TDMA organizes access.
- SCO, ACL, and eSCO have different traffic/timing roles.
In plain English: Bluetooth combines channel changes with timed communication opportunities, with link types
suited to different traffic.

Explanation:
Classic Bluetooth uses 79 channels at 1 MHz spacing. Bluetooth LE uses 40 channels at 2 MHz spacing. The
official Bluetooth overview confirms that distinction [V1]. Classic hopping plus time-slotted access separates
communication opportunities. TDD means transmitting and receiving use different times. TDMA allocates
different time opportunities among participating devices. A multislot packet occupies a longer scheduled
transmission opportunity instead of behaving like separate unrelated packets at every slot.
SCO reserves recurring resources for synchronous traffic such as voice in the classic presentation. ACL carries
asynchronous data. The deck expands ACL as asynchronous connectionless; later terminology often describes
asynchronous connection-oriented logical transport. Do not infer that ACL data can never involve a connection
merely from the older name. eSCO retains reserved timing while adding flexibility such as retransmissions.

35

CPT S 427 - Detailed Learning Guide

Transmitter classes illustrate different power budgets. The slides give Class 1 as 100 mW and Class 3 around 1
mW. The Class 2 entry says 2.4 mW; the Bluetooth radio specification defines the Class 2 upper limit as 2.5 mW (4
dBm), so use that correction [V7]. Power class alone does not determine actual range, which also depends on
sensitivity, antennas, and the environment.
Example: A classic voice link can reserve recurring SCO slots, while asynchronous data uses other appropriate
opportunities. Hopping changes the frequency used according to the coordinated schedule.
Quick check 8.4: Does changing carrier frequency mean all devices can transmit whenever they want?

8.5 Bluetooth packets and reliability
Key points to write:
-  Access code, header, and payload serve different functions.
- FEC adds correction redundancy; ARQ requests or triggers retransmission.
- Sequence/ACK information helps avoid duplicate delivery.
In plain English: Bluetooth packets carry synchronization, control, and payload information, with mechanisms for
errors and duplicates.

Explanation:
The access code supports synchronization and identifying the relevant context. CAC identifies a piconet/channel
context, DAC supports paging toward a device, and IAC supports inquiry. The packet header provides control
information. The payload carries user data/voice and related fields.
Header fields in the slides include AM_ADDR (active member address), Type (packet kind), Flow (flow control),
ARQN (acknowledgment indication), SEQN (sequence indication), and HEC (header error check). Payload fields
include logical-channel indication, flow, length, body, and CRC where applicable. Recognize which fields address
identity, ordering, flow, and accidental corruption.
FEC adds redundancy to permit correction. The 1/3-rate example repeats an 18-bit header into 54 transmitted bits.
The receiver can use redundancy to tolerate some errors. A 2/3-rate code carries two information bits per three
coded bits under its coding scheme. More redundancy consumes capacity.
ARQ detects corruption or missing acknowledgment and retransmits. A lost ACK can cause retransmission of data
that already arrived; sequence information lets the receiver avoid delivering a duplicate as new data. CRC/HEC
detect errors but are not substitutes for cryptographic integrity protection.
Example: A receiver gets a packet but its ACK disappears. The sender retransmits. Sequence information lets the
receiver recognize that the payload is a duplicate.
Quick check 8.5: Why is retransmitting after every missing ACK insufficient without duplicate handling?

8.6 L2CAP channels and traffic shaping
Key points to write:
- L2CAP supports logical channel functions above lower-link mechanisms.
- Tokens accumulate at rate r up to bucket capacity b.
-  Stored tokens permit a bounded burst.
In plain English: Logical channels separate uses of a link, while a token bucket limits sustained traffic without
eliminating bursts.

36

CPT S 427 - Detailed Learning Guide

Explanation:
The classic L2CAP discussion distinguishes connectionless channels, bidirectional connection-oriented channels,
and signaling channels. The main learning point is that one radio link can support multiple logical uses with
different control paths.
A token bucket limits average traffic while permitting controlled bursts. Tokens accrue at rate r up to a maximum
bucket size b. Sending consumes tokens. After idle time, stored tokens can permit a burst of up to b units; sustained
traffic is limited by token generation, along with any separate peak-rate limit. For r = 1,000 bytes/s and b = 4,000
bytes, a full bucket permits an initial 4,000-byte burst and then about 1,000 bytes/s over the long run. Token rate,
bucket size, peak bandwidth, latency, and delay variation characterize service requirements.
Example: With r = 1,000 bytes/s and b = 4,000 bytes, a full bucket allows a 4,000-byte burst, followed by
sustained transmission limited by token replenishment.
Quick check 8.6: If a full bucket stays idle, can it accumulate unlimited burst credit?

8.7 Bluetooth high speed and low energy
Key points to write:
-  3.0 + HS used an optional alternative 802.11 MAC/PHY.
- LE targets low-energy intermittent operation.
- BR/EDR-only and LE-only devices are not automatically compatible.
In plain English: High-speed Bluetooth and low-energy Bluetooth address different historical performance and
energy goals.

Explanation:
The historical Bluetooth 3.0 + HS option uses an alternative 802.11 MAC/PHY for the high-rate transfer while
Bluetooth supports discovery and setup. Its roughly 24 Mbps example is not a promise that classic Bluetooth's own
radio carries all data at that rate.
Bluetooth LE targets low-energy operation, especially intermittent communication. A sensor can spend most of its
time sleeping and wake briefly to exchange data. A BR/EDR-only device is not automatically compatible with an
LE-only device; a dual-mode implementation can support both radios/protocol families. The original slide's
generalized compatibility wording should be interpreted with that qualification.
Example: A sensor sleeps most of the time and wakes briefly to send a reading over LE. That is a different design
goal from sustained high-speed file transfer.
Quick check 8.7: What does dual-mode support add compared with LE-only support?

8.8 The IEEE 802.15 family
Key points to write:
-  802.15.3 targets higher-rate WPAN uses.
-  802.15.4 supplies low-rate, low-power PHY/MAC foundations.
- UWB and other amendments address specialized requirements.
In plain English: IEEE 802.15 contains several WPAN foundations optimized for different rates, energy budgets,
and application environments.

37

CPT S 427 - Detailed Learning Guide

Explanation:
802.15.3 targets higher-rate WPAN applications and uses a piconet coordinator, beacons, superframes, and
scheduled channel time. The 802.15.3c example uses 60 GHz. 802.15.4 targets low-rate, low-power,
low-complexity communication. The deck's common 2.4 GHz example is 250 kbps, with other historical PHY
options at sub-GHz bands.
UWB uses very short pulses spread over wide bandwidth and low power spectral density. Chirp spread spectrum
changes frequency over time within a chirp. Other table entries associate 802.15.2 with coexistence, .5 with mesh,
.6 with body-area networks, and .7 with visible-light communication. The .4 amendments illustrate active RFID,
utility/smart-grid, medical, critical-infrastructure, and train-control uses. Their lesson is how PHY/MAC
foundations are adapted to application constraints.
Example: A low-power sensor network can use 802.15.4 foundations, while a short-range high-rate design may
use a different WPAN PHY/MAC option.
Quick check 8.8: Does every standard beginning with 802.15 have the same throughput and topology?

8.9 ZigBee architecture and device roles
Key points to write:
-  Coordinator creates/manages the network.
-  Routers forward traffic; end devices do not relay others' traffic.
-  Sleeping end devices trade forwarding responsibility for energy savings.
In plain English: ZigBee adds networking and application functions above IEEE 802.15.4 and assigns different
responsibilities to device roles.

Explanation:
IEEE 802.15.4 supplies PHY/MAC foundations. ZigBee adds higher-layer networking and application support,
including routing, device management, joining, discovery, and security-related functions. They are related but not
synonymous standards.
A ZigBee coordinator creates and manages the network. A router forwards traffic for other nodes. An end device
communicates through a parent router/coordinator and does not relay other devices' traffic. Because an end device
can sleep for long periods, it can save power; routing devices normally need to remain available for their
forwarding role.
Star topology uses a central connection point. Tree topology uses a hierarchy. Mesh permits multiple paths between
participating routing nodes. A sleeping end device does not become a full mesh router simply because its network
uses mesh.
The ZDO manages device roles and related network functions. The application support sublayer supports upper
application operation. Manufacturer-defined application objects customize behavior, while shared application
profiles improve interoperability among vendors implementing the same use case. The listed profiles cover
lighting, energy, building automation, healthcare, input devices, retail, and other sectors.
Example: A battery sensor sends through a powered router and then sleeps. The router remains available to
forward messages for other devices.
Quick check 8.9: Can a ZigBee end device act as a normal relay just because its network uses mesh?

38

CPT S 427 - Detailed Learning Guide

8.10 Discovery, energy, and security distinctions
Key points to write:
-  802.15.4 active discovery can use beacon requests.
- Comparable 2.4 GHz links often have favorable indoor propagation.
-  Pairing/joining is distinct from encryption and integrity protection.
In plain English: Discovery locates candidates; joining establishes membership; security mechanisms separately
establish protected trust and communication.

Explanation:
In the review's active-discovery scenario, an IEEE 802.15.4/ZigBee device sends a beacon request and listens for
appropriate beacons. Association comes later when joining. Wi-Fi probe requests are a different technology's
discovery frames.
At otherwise comparable conditions, 2.4 GHz often provides more favorable propagation through an indoor space
than 5 GHz, which helps explain the review's range/penetration answer. It is not always less congested, and
frequency alone does not determine a complete link budget.
Authentication establishes identity/key possession. Encryption hides data. Integrity protection detects unauthorized
changes. Pairing or joining must establish trust safely. General attack examples include unsolicited messages,
unauthorized access through implementation flaws, eavesdropping, impersonation, and denial of service; the
classic labels bluejacking, bluesnarfing, and bluebugging describe different historical Bluetooth abuse patterns.
Those attack labels are explanatory background rather than a dedicated slide topic in this ZIP.
Example: A new sensor sends a beacon request, hears a candidate network, and then follows the appropriate
joining/security procedure. Discovery alone grants no authorization.
Quick check 8.10: Which comes first in this scenario: discovering a candidate or requesting to join it?

39

CPT S 427 - Detailed Learning Guide

9. GSM: identity, authentication, ciphering, and the SIM

Source: gsm-1.pdf, 17 pages, Klaus Vedder's historical GSM security reading; associated midterm review questions.

9.1 Components and identities
Key points to write:
- MS comprises mobile equipment plus SIM.
- HLR stores home records; VLR serves visited-area records.
- IMSI identifies a subscription; TMSI is temporary.
In plain English: GSM separates subscriber identity/security from handset hardware and maintains home and
visited-network information.

Explanation:
The mobile station comprises mobile equipment (ME), the radio/handset equipment, plus the SIM, the subscriber's
identity/security module. The SIM is a small computer with memory and cryptographic capabilities, not merely a
list of telephone contacts.
The base station system (BSS) handles the radio-side infrastructure. The mobile switching center (MSC)
coordinates relevant switching and mobility functions. The home location register (HLR) holds home subscription
and location-related records. The visitor location register (VLR) holds information about subscribers currently
served in its area. The authentication center (AuC) maintains the secrets and algorithms needed to generate
authentication data.
IMSI means International Mobile Subscriber Identity. It identifies the subscription; it is not the dialed telephone
number and not the handset's equipment identifier. TMSI means Temporary Mobile Subscriber Identity. It reduces
repeated exposure of IMSI over the radio interface. LAI identifies a location area and helps interpret a temporary
identity's scope.
Example: Moving a SIM to a compatible handset moves the subscription credentials. The visited network uses
appropriate subscriber records to provide service in its area.
Quick check 9.1: Is IMSI the same as a subscriber's dialed telephone number?

9.2 The three security services
Key points to write:
- Temporary identity reduces permanent-identity exposure.
-  Challenge-response authenticates the subscriber.
-  Ciphering protects applicable radio traffic confidentiality.
In plain English: GSM uses different services to hide permanent identity, check the subscriber, and protect radio
data.

Explanation:
The reading groups services into temporary identities for identity confidentiality, authentication to corroborate the
subscriber's identity, and ciphering for user/signaling confidentiality on the radio path. These have different roles.
Hiding permanent identity does not prove identity, and proving identity does not automatically encrypt traffic.
The threats include using service while billing someone else, impersonating a specific subscriber, intercepting
user/signaling data, and tracking locations. Radio is observable by outsiders in a way that a dedicated physical

40

CPT S 427 - Detailed Learning Guide

subscriber line is not.
Example: A subscriber can be correctly authenticated while some communication remains unencrypted. Identity
verification alone does not supply every other security property.
Quick check 9.2: Does proving subscriber identity automatically hide the content of every message?

9.3 Temporary identity allocation
Key points to write:
- Network records map TMSI to the subscriber.
-  Initial use or lost state can require IMSI disclosure.
- GSM TMSI is four octets; it does not guarantee anonymity.
In plain English: A temporary identity lets a network refer to a subscriber without repeatedly exposing the
permanent identity.

Explanation:
A station presents a suitable temporary identity when one exists. If the network cannot identify it from that
information, such as during initial use or after lost state, it can request IMSI. After authentication and cipher
activation in the described flow, a new TMSI is delivered under encryption and stored for later use. The network
maintains the mapping to the subscriber.
Rotating temporary identities makes passive long-term correlation harder. It does not guarantee anonymity: IMSI
can still be exposed in some procedures, and timing, location, or signaling can provide other linkage. The reading's
statement that TMSI has five digits is incorrect: the GSM numbering specification defines a four-octet (32-bit)
TMSI [V6]. The important ideas are a temporary identifier, limited allocation scope, and a maintained subscriber
mapping.
Example: After establishing the subscriber, a VLR allocates a temporary identity. Later exchanges can use that
identity while the network maintains its mapping.
Quick check 9.3: Why must a temporary identity have a defined scope and stored mapping?

9.4 Challenge-response authentication, step by step
Key points to write:
- SIM and AuC share subscriber secret Ki.
- A3 processes RAND and Ki to produce SRES.
-  Visited-side verification compares actual and expected responses.
In plain English: A fresh challenge lets the network test whether the SIM possesses the correct secret without
transmitting that secret over radio.

Explanation:
The SIM and home authentication infrastructure share the subscriber's long-term secret Ki. For the ordinary
authentication mechanism described, Ki is not sent over the air. The network generates a challenge RAND. Both
the SIM and AuC compute an expected response using RAND and Ki through A3.
The SIM sends SRES, the response, to the visited-side system. The VLR-side verification compares it to the
expected SRES received from the home network. A match supports the claim that the SIM possesses the
corresponding secret. A fresh unpredictable challenge makes an old recorded response unsuitable for a new
challenge under the protocol's assumptions.

41

CPT S 427 - Detailed Learning Guide

The reading's parameters are Ki = 128 bits, RAND = 128 bits, SRES = 32 bits. SRES stands for Signed Response,
but this is not a public-key digital signature. It is a shared-secret challenge response. The name alone should not
override the mechanism.
Example: The network issues RAND_1. Both sides compute the matching SRES using Ki. A response recorded
for RAND_1 is not automatically a valid response to a different RAND_2.
Quick check 9.4: Why does sending SRES not normally mean sending Ki?

9.5 A3, A8, A5, and the authentication triplet
Key points to write:
- A3 produces SRES; A8 derives Kc.
- A5 uses Kc to generate radio ciphering keystream.
-  Authentication triplet: RAND, SRES, Kc.
In plain English: Authentication, cipher-key derivation, and radio encryption are related steps with different
algorithms and locations.

Explanation:
A3 computes authentication response SRES. A8 derives the radio cipher key Kc from Ki and RAND. A5 uses Kc
in the mobile equipment and base station to generate keystream for ciphering radio data. A combined
implementation of A3/A8 is called A38 in the reading.
The authentication triplet is RAND, SRES, Kc. The VLR can receive triplets so the visited network can
authenticate a subscriber without receiving the subscriber's normal long-term Ki. The SIM independently derives
matching information from its secret and the challenge.
For the described historical system Kc is 64 bits. The cipher generates blocks of keystream that XOR with radio
data. XORing the same keystream again recovers the plaintext. This protects the radio segment, not necessarily the
full end-to-end route to a remote application. In the described architecture the SIM performs subscriber
authentication/key derivation, while the ME performs the bulk radio ciphering.
Example: The SIM derives Kc from Ki and RAND; the handset uses Kc for applicable A5 radio ciphering. The
SIM does not bulk-encrypt every radio bit itself.
Quick check 9.5: Which algorithm role derives the cipher key rather than encrypting the radio data?

9.6 The central GSM limitation: one-way network authentication
Key points to write:
-  Original GSM authentication is asymmetric in trust direction.
- A rogue base station exploits missing network-authentication guarantees.
-  Protected administration messages also need integrity and replay handling.
In plain English: Classic GSM's original authentication checks the subscriber without equally authenticating the
network to the SIM.

Explanation:
Classic GSM authenticates the subscriber to the network but does not, in its original mechanism, provide the SIM
with equivalent authentication of the network. This asymmetry permits a class of rogue-base-station threats. It is a
fundamental difference from a properly designed mutually authenticated exchange.

42

CPT S 427 - Detailed Learning Guide

The paper discusses possible MAC protection for SIM Application Toolkit messages. A keyed MAC can verify
that an authorized key holder created an unchanged command. Additional protection is needed against replay, and
split commands require careful assembly. A valid old administration command can still be harmful if accepted
again at the wrong time.
Example: A fake base station asks a handset to interact. The original subscriber-authentication mechanism alone
does not give the SIM a matching proof that the network is genuine.
Quick check 9.6: Does successful subscriber authentication imply mutual authentication?

9.7 SIM access, PINs, and key management
Key points to write:
- A PIN is not subscriber secret Ki.
-  Retry limits constrain local guessing.
-  Generation, provisioning, storage, backup, and recovery all affect key security.
In plain English: SIM access control and operator key management protect different secrets at different stages of
their lifecycle.

Explanation:
The SIM checks the PIN locally and limits repeated incorrect attempts. The historical reading describes blocking
after three wrong PIN attempts and use of an eight-digit PUK to unblock, with permanent blocking after repeated
wrong PUK entries. PIN2/PUK2 protect additional restricted operations. The main principle is enforced retry limits
inside the security module rather than allowing unlimited guesses on a copied verifier.
A PIN protects user access to SIM functions. It is not Ki. Replacing the handset can preserve a subscription because
the subscriber state travels with the SIM. Conversely, possession of a SIM matters if a PIN is disabled.
The key-management section compares deriving per-subscriber keys under a master key with generating random
subscriber keys and storing them securely. Derivation reduces the need to store every independent secret but
concentrates risk in a master key. Random keys require protected storage, backups, and secure provisioning.
Compromising an encryption key for the key database still generally requires obtaining the database ciphertext as
well.
Prepersonalization loads identity and security data into a SIM. Secure provisioning must ensure SIM and home
infrastructure agree on the secret while avoiding exposure during manufacture or transfer. Availability of the AuC
and protected backups are operational security concerns. The paper's DES-based construction examples are
historical discussion, not modern implementation recommendations.
Example: A master-key derivation design reduces independent key storage but increases the damage a master-key
compromise can cause. Random subscriber keys require protected storage and provisioning.
Quick check 9.7: Why is secure manufacture/provisioning relevant even when the radio authentication protocol is
sound?

43

CPT S 427 - Detailed Learning Guide

9.8 Air-interface sharing
Key points to write:
- FDMA separates carrier frequencies.
- TDMA divides access time on carriers.
-  Access allocation and cryptographic security are separate mechanisms.
In plain English: GSM organizes radio resources through both carrier frequencies and recurring time slots.
Explanation:
The review associates GSM with FDMA plus TDMA: carriers are separated in frequency and their time is divided
into slots. That resource arrangement organizes access; the A-series cryptographic mechanisms provide separate
security functions.
Example: User A and user B can use different time slots associated with allocated carrier resources. Ciphering is
still needed if their radio data must remain confidential.
Quick check 9.8: Does having a separate time slot make a subscriber's plaintext secret?

44

CPT S 427 - Detailed Learning Guide

10. Distributed systems: what makes them different

Source: Chapter 1 slides.ppt, all 9 slides; explanatory foundations for later decks.

10.1 Definition and three consequences
Key points to write:
- Components can progress concurrently.
-  There is no perfect shared global clock by default.
- One node/link can fail while others remain alive.
In plain English: Distributed systems coordinate independently executing components through messages while
facing concurrency and partial failure.

Explanation:
A distributed system has components on networked computers that coordinate by exchanging messages. Examples
include banking services, online shopping, multiplayer games, sensor networks, and cloud applications. Resources
and work are spread across independently operating components.
Concurrency means multiple activities progress at the same time. There is no perfectly shared global clock
available by default. Independent failures mean one machine or communication path can fail while others continue.
These properties create uncertainty that a single-process program does not face in the same way.
If a request gets no response, perhaps the server crashed, the request was lost, the response was lost, a queue is
long, or the network partitioned. A timeout gives grounds for suspicion and a recovery decision; without additional
assumptions it does not identify a unique physical cause.
Example: A shopping frontend is running while its inventory service is unreachable. The application experiences a
partial failure rather than every component stopping together.
Quick check 10.1: Why is no reply insufficient evidence that the remote process has stopped?

10.2 Resource sharing and heterogeneity
Key points to write:
-  Resources can include data, computation, services, and devices.
-  Heterogeneity means participants can differ in platform and representation.
- Middleware and shared interfaces bridge some differences.
In plain English: Resource sharing connects different machines, platforms, and applications into a cooperating
service.

Explanation:
Processes can share data, services, and hardware across machines. Heterogeneity means machines can differ in
operating system, processor representation, language, network, or administrative control. Open interfaces and
middleware help bridge those differences.
The financial trading figure connects information feeds, filtering/analysis, and trading strategies. It demonstrates
concurrent streams and time-sensitive processing. The handheld-device figure adds intermittent connectivity and
mobile context. The cloud figure shows resources delivered as services rather than a user manually managing every
physical server. These are examples of the same broader coordination problem.

45

CPT S 427 - Detailed Learning Guide

Example: A phone app calls a service running on Linux, which reads a remote database. The system works
through agreed interfaces rather than identical local platforms.
Quick check 10.2: Must cooperating machines use the same operating system?

10.3 Transparency: hiding selected distribution details
Key points to write:
-  Location, replication, concurrency, and failures can be partly hidden.
- Each transparency category hides a different detail.
-  Transparency has practical limits and recovery tradeoffs.
In plain English: Transparency hides selected details of distribution so users can work through simpler interfaces.
Explanation:

Transparency           What is hidden                   Example

Access                       Differences in how resources are     A common API for local/remote resources
accessed

Location                 Where a resource resides              Resolve a service name without knowing its machine

Concurrency                   Interference among simultaneous       Concurrent updates behave according to the service's rules
users

Replication                   Multiple copies              A service endpoint abstracts several replicas

Failure                 Some faults and recovery                Retry/failover completes a request

Mobility                 Movement of resources or clients       Continue using a service as a device moves

Performance                  Reconfiguration to improve              Shift work as load changes
performance

Scaling                     Expansion in system size           Add capacity without redesigning application behavior

Transparency is a design goal with limits. Hiding all latency or all failures is impossible. Excessive hiding can also
prevent an application from making the right recovery choice. For example, silently retrying a payment may
duplicate a charge unless its operation has safe semantics.
Example: A service name stays the same while requests move between replicas. Location and replication details
are hidden from an ordinary client.
Quick check 10.3: Which transparency hides where a resource physically or logically resides?

10.4 Scalability, openness, and QoS
Key points to write:
-  Scalability handles growth in size, distance, or administration.
- Openness uses defined interfaces; it does not mean unrestricted access.
-  Caching/replication can improve performance while complicating consistency.
In plain English: Scalability, openness, and service quality describe different goals that distributed designs must
balance.

46

CPT S 427 - Detailed Learning Guide

Explanation:
Scalability concerns growth in users/resources, geographic distance, and administrative domains. A single central
server can become a bottleneck. Caching, replication, partitioning, and decentralized coordination help, but
introduce consistency or complexity costs.
Openness concerns well-defined interfaces and interoperable components, not 'anyone may access all data.' QoS
concerns properties such as latency, availability, throughput, or timeliness. The historical Internet growth figure
illustrates demand growth; its old numerical counts are not current statistics.
The web-browser/server figure demonstrates URLs naming resources, HTTP exchanging representations, and
hyperlinks connecting information. The Internet is network infrastructure; the Web is one application environment
using it.
Example: A popular website adds cache servers to reduce origin load. Cached content still needs freshness rules so
users do not unknowingly receive unsuitable old data.
Quick check 10.4: Does an open protocol require making every user's data publicly readable?

47

CPT S 427 - Detailed Learning Guide

11. Distributed architectures and fundamental models

Source: Chapter 2 slides.ppt, all 21 slides.

11.1 Entities and communication choices
Key points to write:
-  Entities can be processes, objects, components, or services.
-  Direct messages, remote invocation, and indirect communication differ.
- An architecture diagram is not a proof of failure tolerance.
In plain English: Architecture identifies communicating roles and placement; a fundamental model states
assumptions used to analyze behavior.

Explanation:
At one level, nodes and processes communicate. At a programming level, the entities may be objects, components,
or services. The slides separate interprocess communication (messages, sockets, multicast), remote invocation
(request/reply, RPC, RMI), and indirect communication (groups, pub/sub, queues, tuple spaces, distributed shared
memory).
An architecture describes roles, placement, and relationships. It answers who communicates with whom and where
functionality resides. A fundamental model describes assumptions about timing, failures, or threats. Do not mix a
diagram of servers with a proof that those servers cannot fail.
Example: A client-server diagram identifies who calls whom. A separate asynchronous crash model explains what
timing and failures its algorithm must tolerate.
Quick check 11.1: Does drawing two servers prove that a service survives either server's crash?

11.2 Client-server and peer-to-peer
Key points to write:
- One process can be server in one exchange and client in another.
-  Replicas, partitions, and cooperating servers are different arrangements.
- A proxy can relay, cache, or enforce policy.
In plain English: Client-server assigns interaction roles, while peer-to-peer distributes providing and consuming
across participants.

Explanation:
In client-server organization, a client requests a service and a server provides it. Roles depend on an interaction: a
web server can act as a client of a database. A service can use multiple servers, including replicated state,
partitioned data, or cooperating components.
Peer-to-peer systems allow participants to provide and consume resources without a single fixed server role for all
interactions. This can distribute load and control but creates discovery, trust, churn, and consistency challenges.
Decentralized organization does not imply every peer is equally trusted or equally powerful.
A proxy acts on behalf of a requester, possibly caching or applying policy. A reverse proxy represents a service to
clients and may balance load across servers. Caching reduces delay and upstream load but can return stale data
unless freshness rules are enforced.

48

CPT S 427 - Detailed Learning Guide

Example: A web server responds to a browser, then acts as a client when it requests data from a database. Its role
changes with the interaction.
Quick check 11.2: Is a client/server role necessarily a permanent property of one physical machine?

11.3 Layers, tiers, and mobile code
Key points to write:
-  Three common tiers: presentation, application logic, data management.
- Middleware sits above platform support.
-  Thin clients and mobile code shift where computation happens.
In plain English: Layers organize responsibilities; tiers organize deployment, so the two are related without being
identical.

Explanation:
The platform consists of operating-system and hardware support. Middleware provides common higher-level
communication abstractions. Applications use those abstractions to deliver their own functionality.
A two-tier design places client/user-facing work in one tier and service/data work in another. A three-tier design
separates presentation, application logic, and data management. Tiers describe deployment/role separation; layers
describe functional structure. A system can have multiple software layers inside one deployed tier.
The applet slide illustrates downloaded code that runs near the user; it is a historical example. AJAX demonstrates
asynchronous browser requests that update part of a page after data arrives. A thin client leaves much application
computation on a remote compute server, trading simpler client requirements for network dependence.
Example: A browser presents a page, an application server computes business rules, and a database stores records.
Several software layers can exist within each deployed tier.
Quick check 11.3: Can one deployed server contain several software layers?

11.4 Service discovery and middleware categories
Key points to write:
-  Provider publishes; requester finds; invocation reaches the service.
- The broker need not relay every later application operation.
- RPC, pub/sub, queues, and objects provide different abstractions.
In plain English: Discovery locates service metadata, while middleware supplies reusable communication and
programming abstractions.

Explanation:
The service-oriented triangle has provider, requester, and broker/directory. A provider publishes a description. A
requester finds a suitable provider and then invokes it. Publishing/discovery and actual service execution are
separate interactions.
Middleware categories include distributed objects, components/application servers, publish-subscribe systems,
message queues, web services, and peer-to-peer overlays. Names such as CORBA, Java RMI, JMS, WebSphere
MQ, and Scribe are examples in the figures. Learn the abstraction each provides instead of treating each product
name as a new fundamental principle.

49

CPT S 427 - Detailed Learning Guide

Example: A registry returns an endpoint. The client then talks to the provider directly through an agreed interface
rather than sending every operation through the registry.
Quick check 11.4: Does finding an endpoint automatically authenticate it?

11.5 Interaction models and event diagrams
Key points to write:
-  Synchronous models provide relevant bounds.
- Asynchronous models do not assume those general finite bounds.
-  Send-before-receive and local order establish causal relationships.
In plain English: Timing assumptions determine what deadlines and failure suspicions an algorithm can justify.
Explanation:
In a synchronous model, stated bounds exist for relevant processing, delivery, and clock behavior. In an
asynchronous model, no such finite bounds can be assumed generally. A real system can use partial synchrony,
behaving predictably under some conditions without an unconditional bound at every moment.
In a process timeline, events along one line have local order. A message's send precedes its receive. Combining
these gives causal, or happened-before, relationships. Two events with no causal path between them can be
concurrent even if a physical observer could assign wall-clock timestamps.
The real-time ordering figure shows how different message paths and delays can produce different receive orders at
different processes. It motivates why message ordering must be a defined property rather than assumed from
intuition.
Example: A message arrives after a long delay. Under an asynchronous model, that delay alone need not prove a
failed sender or a violated delivery guarantee.
Quick check 11.5: Must two events have a causal relationship merely because their wall-clock times differ?

11.6 Failure models
Key points to write:
-  Crash stops execution; fail-stop additionally assumes reliable detection.
- Omission loses a send, receive, or channel delivery.
-  Byzantine behavior can be arbitrary or inconsistent.
In plain English: Different failure models permit different incorrect behaviors and therefore demand different
defenses.

Explanation:
A crash failure stops a process. A fail-stop model additionally assumes other relevant processes can reliably detect
that stop. A send omission means an intended outgoing message never enters its send buffer. A receive omission
means an incoming buffered message is not delivered to the receiving process. A channel omission means a sent
message never arrives through the channel.
Timing failures violate specified timing bounds. They are defined relative to a model that supplies bounds. An
arbitrary/Byzantine failure can send inconsistent or malformed data, take incorrect steps, omit messages, or behave
maliciously. Byzantine means arbitrary behavior, not simply 'a slow computer.'

50

CPT S 427 - Detailed Learning Guide

Failure detection, failure masking, and recovery are different tasks. A timeout detects a symptom. Replicas may
mask a crash. Restart/replay may recover state. The model determines which guarantees can be justified.
Example: A silent crashed node is different from a malicious node telling one peer yes and another no. The latter
requires reasoning about inconsistent claims.
Quick check 11.6: Why is a Byzantine failure more general than a crash?

11.7 Principals, attackers, and secure channels
Key points to write:
-  Processes act on behalf of principals.
-  Authentication identifies; authorization permits actions.
-  Secure channels do not make compromised endpoints trustworthy.
In plain English: A principal's identity and authority must remain distinct from the process, channel, and resource
involved.

Explanation:
A principal is an entity whose authority or identity matters, such as a user or service account. A process acts on
behalf of a principal. An object/resource is what the principal seeks to use. Authorization decides what actions that
principal may perform.
The enemy diagram shows interception, copying, and injected or altered messages. A secure channel aims to
protect the relevant confidentiality, integrity, and peer-authentication properties, with freshness/replay handling as
required. It does not prove that an authenticated endpoint will use data responsibly or remain uncompromised.
Example: A service authenticates a student account but rejects an attempt to edit an instructor-only grade record.
Authentication succeeds while authorization denies the action.
Quick check 11.7: Can a correctly encrypted channel protect data after its receiving endpoint is compromised?

51

CPT S 427 - Detailed Learning Guide

12. Remote invocation: request/reply, RPC, and RMI

Source: 14 - Chapter 5 slides (1).ppt, all 22 slides.

12.1 Request/reply as a protocol
Key points to write:
-  Request ID correlates an operation and its reply.
- Remote reference and operation ID select target and behavior.
-  Marshalling converts agreed values into transferable bytes.
In plain English: Request/reply messages identify what to execute and correlate the returned result with the
caller's request.

Explanation:
A client sends a request identifying an operation and its arguments. The server receives it, identifies the target
object/service, executes the operation, and replies. A blocking client waits until a result or error arrives, while an
asynchronous design lets other work continue.
doOperation sends the operation and returns reply bytes. getRequest retrieves an incoming request for the server.
sendReply transmits the response to the client endpoint. The message structure includes message type, request
identifier, remote reference, operation identifier, and argument bytes.
The request identifier matches replies and can support duplicate filtering. The remote reference locates/identifies
the target. The operation identifier selects behavior. Serialization or marshalling converts typed arguments into
transferable bytes; unmarshalling reverses the representation.
Example: Request 418 asks object R to run getVersion. A reply marked 418 can be matched to that operation even
if other requests are also outstanding.
Quick check 12.1: Why can request IDs matter when replies arrive out of order?

12.2 R, RR, and RRA
Key points to write:
- R sends a request; RR adds a reply.
- RRA additionally acknowledges the reply.
- A message pattern alone does not prove exactly-once effects.
In plain English: R, RR, and RRA describe increasingly explicit request, reply, and reply-acknowledgment
exchange patterns.

Explanation:
The R pattern sends a request without a returned result. RR adds a reply. RRA adds acknowledgment of that reply.
Such an acknowledgment can help the server determine that a stored reply is no longer needed, but it also adds
another message and failure case.
These diagrams show message exchange patterns. They do not by themselves establish exactly-once effects or
durable recovery. The transport, retransmission policy, and server state management still matter.
Example: A server retains a saved reply until a client acknowledges receiving it. That acknowledgment can help
reclaim reply state under the protocol's rules.
Quick check 12.2: Does adding an acknowledgment eliminate every possible failure ambiguity?

52

CPT S 427 - Detailed Learning Guide

12.3 The ambiguous-timeout problem
Key points to write:
- A request or its reply can disappear.
- A server can execute successfully before the response is lost.
-  Blind retry can duplicate a non-idempotent effect.
In plain English: A missing result leaves the client unsure whether a remote operation ran.
Explanation:
Suppose the client requests 'withdraw $50.' If the request is lost, retrying is desirable. If the server executes the
withdrawal and only the reply is lost, retrying without duplicate protection can withdraw another $50. From the
missing reply alone, the client cannot distinguish these cases.
This is why a remote call differs from a normal in-process function call. Networks add partial failure, delay,
serialization, authentication, and recovery concerns. A convenient API can hide some mechanics but cannot erase
those physical realities.
Example: The server withdraws $50, then the reply is lost. Retrying as a new withdrawal can remove another $50
even though the first action succeeded.
Quick check 12.3: What is the central ambiguity after a timeout?

12.4 Call semantics and idempotence
Key points to write:
-  At-least-once can repeat execution.
-  At-most-once can mean zero executions or one.
-  Idempotent repetition preserves the intended resulting effect.
In plain English: Invocation semantics specify retry and duplicate behavior; idempotence makes repeated intended
inputs safer.

Explanation:
Maybe semantics make no reliable promise whether the operation executed when no result is obtained.
At-least-once semantics use retries and can execute an operation repeatedly. At-most-once semantics suppress
duplicate execution, generally with request identity and retained state, but a client may still not learn whether the
operation completed after a failure.
Exactly-once business effects require stronger coordination around the operation and its durable outcome. An 'at
most once' label is not an unconditional promise that execution definitely occurred once. It permits zero executions.
An idempotent operation has the same resulting effect when repeated with the same intended input. 'Set alarm
threshold to 80' can be idempotent. 'Increase balance by 50' generally is not. A read can be safe to repeat with
respect to side effects, while still returning a changed value if underlying data changes.
Example:
Request 418 arrives, the server records it, performs the action, and stores its reply. The reply is lost. The client
retries request 418. The server recognizes the ID and resends the saved reply instead of reexecuting. If the server
crashes and loses both request history and effect bookkeeping, stronger storage/recovery is needed to preserve that
property.
Quick check 12.4: Does at-most-once mean the client is guaranteed to receive one successful result?

53

CPT S 427 - Detailed Learning Guide

12.5 RPC stubs and interface descriptions
Key points to write:
-  Client stub marshals; server dispatch/stub unmarshals and invokes.
- IDL defines operations and transferable types.
- A local memory pointer is not automatically meaningful remotely.
In plain English: Stubs and interface descriptions translate local-looking calls into interoperable remote messages.
Explanation:
A client stub accepts a local-looking call, marshals arguments, and sends a request. A server-side dispatcher/stub
unmarshals the request and invokes the implementation. The result returns through corresponding machinery.
An interface definition language (IDL) specifies operations and transferable types independently of a particular
implementation language. In the Person example, a structured value has name, place, and year, and PersonList
defines operations. Sun XDR's file example shows constants, structures, arguments, program/version identifiers,
and numbered procedures.
The essential reasoning is interoperability: both sides need the same agreed interpretation of bytes, types, and
operation identifiers. An in-memory pointer cannot simply be copied to another machine and retain its local
meaning.
Example: The client serializes a Person record's name, place, and year using agreed representations. The server
reconstructs those values rather than dereferencing the client's original address.
Quick check 12.5: Why do both endpoints need an agreed data representation?

12.6 RMI, proxies, skeletons, and remote objects
Key points to write:
- A proxy forwards calls through the remote interface.
- A skeleton/dispatcher selects the servant implementation.
- A remote reference differs from a copied value.
In plain English: RMI uses remote object references and proxies to invoke operations on an object located
elsewhere.

Explanation:
RMI applies remote invocation to objects and their interfaces. A remote object reference identifies a remote
instance. A client-side proxy forwards method calls. A server-side skeleton/dispatcher routes requests to a servant,
the implementation instance. Only methods exposed through the remote interface are remotely callable in that
model.
In the ShapeList example, the remote interface defines actions such as newShape, allShapes, and getVersion. The
servant holds a collection and changes version as shapes are added. The server creates/registers the servant. The
client looks up its reference and invokes the advertised methods.
Remote references and ordinary copied values are different: passing a remote reference retains interaction with an
object elsewhere, while passing serialized object state creates a value at the recipient. Know which meaning an
interface chooses.

54

CPT S 427 - Detailed Learning Guide

Example: The client obtains a ShapeList reference and calls newShape. The servant updates its remote collection;
the client did not directly edit server memory.
Quick check 12.6: Does passing a remote reference necessarily copy the object's entire current state?

12.7 Registry and Java code interpretation
Key points to write:
-  bind adds a binding; rebind creates or replaces it.
-  lookup retrieves a reference; unbind removes a binding.
-  Historical framework code still needs deployment and security reasoning.
In plain English: An RMI registry maps names to remote references, allowing clients to locate exported objects.
Explanation:
bind adds a named binding and complains if it already exists. rebind replaces or creates the binding. lookup returns
the remote reference for a name. unbind removes a binding, and list enumerates names. The deck's code includes
old Java security-manager setup and some imprecise signatures; learn the registry concept rather than copying
those old lines as current runnable setup.
UnicastRemoteObject is an example base class that supports exporting a remotely accessible object. The class
hierarchy diagram separates the framework's remote-reference support from the application servant class. An
implementation is not exposed securely merely because it inherits a framework class; credentials, authorization,
serialization boundaries, and deployment still matter.
The HTTP request/reply slides are another application of the interaction pattern: method/path/version and headers
in a request; status/version, headers, and optional body in a reply. A 200 status is an application-protocol success
indication, not proof of cryptographic peer identity.
Example: A server rebinds Shape List to its exported servant. A client looks up that name and receives a
proxy/reference through which to invoke the remote interface.
Quick check 12.7: What extra information does a registry lookup provide beyond a human-readable name?

55

CPT S 427 - Detailed Learning Guide

13. Indirect communication: groups, pub/sub, queues, DSM, and tuples

Source: 15 - Chapter 6 slides.ppt, all 29 slides.

13.1 Space coupling and time coupling
Key points to write:
-  Space coupling concerns identifying the receiver.
- Time coupling concerns overlapping availability/lifetimes.
- Asynchronous sending alone does not provide durable offline delivery.
In plain English: Coupling describes whether participants must know each other and be present together to
communicate.

Explanation:
Space coupling means the sender must identify the relevant receiver directly. Time coupling means sender and
receiver must exist/be available together for that communication to work as defined. Space uncoupling lets the
sender use an intermediary abstraction without knowing each receiver. Time uncoupling permits different
participant lifetimes because some mechanism retains the information or state.
Ordinary direct remote invocation is typically space/time coupled. IP multicast can hide individual receiver
identities but still generally requires receivers to participate when traffic is sent. A durable queue can retain a
message until a later consumer runs. Nonblocking calls alone do not establish time uncoupling: a sender can avoid
waiting while the absent receiver's message is still lost.
Example: A durable job queue lets a producer submit work today and an identified-by-queue worker retrieve it
later without knowing which specific worker will run.
Quick check 13.1: Which kind of uncoupling allows a receiver to process retained information after the sender exits?

13.2 Group communication and membership
Key points to write:
- Open groups permit outsider sends; closed groups restrict sends.
- Membership handles join, leave, and failure.
-  Delivery guarantees depend on the relevant group view.
In plain English: Group communication sends to a membership abstraction whose current view must be managed
explicitly.

Explanation:
A group is a named collection of processes receiving group-directed traffic. In an open group, an outside process
can send to the group without becoming a member. In a closed group, sending is restricted to members in the
model. Membership management handles join, leave, failures, and the current membership view.
Membership and message delivery interact. If a member leaves during a broadcast, what does 'everyone received it'
mean? A protocol must specify the view and failure assumptions under which its delivery guarantee applies.
Merely sending packets to a multicast address does not answer that question.
The JGroups alarm example opens a channel, joins an alarm group, and sends a message. Its consumer joins and
receives. Learn the sequence of actions. The short code omits or compresses important production behaviors such
as cleanup, failure handling, and lifecycle management.

56

CPT S 427 - Detailed Learning Guide

Example: An alarm group has five members. One leaves during a broadcast. The protocol must define whether its
delivery guarantee includes the old view, the new view, or a coordinated transition.
Quick check 13.2: Why is a multicast address alone insufficient to define reliable group membership?

13.3 Publish-subscribe
Key points to write:
-  Publishers emit; subscribers express interest; brokers match/deliver.
-  Topic subscriptions select named categories.
-  Content subscriptions select predicates over event data.
In plain English: Publish-subscribe connects events with registered interests instead of requiring publishers to
name every consumer.

Explanation:
A publisher emits an event. Subscribers register interests. A broker or event infrastructure matches events to
subscriptions and notifies the relevant subscribers. Publishers need not name those subscribers.
Topic-based subscription uses named categories such as sensors/lab1/temperature. Content-based subscription uses
predicates such as room = 'lab1' and temperature > 80. A type-based design can use event types. Pub/sub normally
supports one-to-many distribution; many subscribers can independently receive an event.
The dealing-room diagram shows information providers notifying interested dealers. This is useful when updates
should reach multiple changing consumers without each provider maintaining application-specific knowledge of
every dealer.
Example: A sensor publishes temperature = 85. One subscriber wants all lab events; another wants only
temperatures above 80. Matching can notify each appropriate consumer.
Quick check 13.3: Must the publisher know every subscriber's network address?

13.4 Broker networks and routing algorithms
Key points to write:
-  Filtering routes according to subscription information.
- Rendezvous maps matching publications/subscriptions to compatible locations.
-  Distributed routing must control unnecessary forwarding and duplicates.
In plain English: Broker networks route events either toward known interests or toward rendezvous nodes where
events and subscriptions meet.

Explanation:
In filtering-based routing, brokers retain local subscriptions and forwarding information. An event is delivered to
matching local consumers and forwarded toward brokers with matching interest. A newly received subscription
updates routing knowledge and is propagated appropriately. The example avoids immediately forwarding traffic
back to its incoming neighbor, but real topologies also need duplicate/loop control.
In rendezvous-based routing, events and subscriptions map to responsible rendezvous nodes using compatible
rules. Publishers send toward the responsible nodes, and subscribers register there. A crucial invariant is that a
matching event and subscription must meet at a compatible responsible location; otherwise correct matches are
missed.

57

CPT S 427 - Detailed Learning Guide

The named systems table illustrates centralized, distributed, and peer-to-peer brokers, filtering, rendezvous,
flooding, and gossip. These choices trade routing state, traffic overhead, scalability, and resilience. You do not need
a different definition of pub/sub for every product in that table.
Example: A temperature subscription and relevant temperature events map to the same responsible rendezvous
node. A mismatched mapping would silently miss an intended notification.
Quick check 13.4: What basic property must compatible rendezvous mappings preserve?

13.5 Time uncoupling is conditional
Key points to write:
-  Live-only subscriptions can miss disconnected periods.
-  Durable subscriptions or retained logs can enable catch-up.
-  Exact configuration determines time-uncoupling behavior.
In plain English: Offline delivery is an explicit service capability, not a guarantee implied by the word pub/sub.
Explanation:
Some pub/sub implementations deliver only to current subscribers. Others provide durable subscriptions, retained
messages, or logs so disconnected subscribers can catch up. Therefore pub/sub can provide time uncoupling, but
'pub/sub always stores every message for every future subscriber' is false.
The same care applies to groups. A communication paradigm describes possible organization; exact delivery
guarantees depend on implementation and configuration.
Example: A consumer disconnects before an alarm. A live-only service loses that notification for it; an
appropriately durable subscription can retain work for later delivery.
Quick check 13.5: Does every newly created subscriber automatically receive all past events?

13.6 Message queues and acknowledgments
Key points to write:
- Competing consumers normally divide work rather than all receive it.
- Acknowledgment meaning must be explicit.
-  Redelivery after failure can repeat an external effect.
In plain English: Queues retain work for consumers, but acknowledgment and crash timing determine loss and
duplication behavior.

Explanation:
A producer places work into a queue. A consumer retrieves and processes it. With competing consumers, each
queued work item is normally intended for one consumer at a time, which distributes work rather than broadcasting
the same item to every consumer.
If a worker receives a task and crashes before acknowledging completion, the system may redeliver it. This protects
against losing work but can create duplicate effects if the worker performed an external action before crashing. Use
idempotent handling or suitable transactional state for safe processing.
An acknowledgment's exact meaning matters. 'Broker accepted the message' differs from 'consumer completed the
business operation.' Persistence and replication also determine what survives a broker failure. The WebSphere MQ
diagram illustrates connected queue managers rather than a magic global inbox without failures.

58

CPT S 427 - Detailed Learning Guide

Example: A worker sends an email and crashes before acknowledging its task. Redelivery may send a duplicate
unless the business effect is tracked safely.
Quick check 13.6: Is broker acceptance necessarily proof that a consumer finished the task?

13.7 JMS programming model
Key points to write:
-  Connection factory creates communication access.
- A session supplies a producing/consuming context.
-  Destinations distinguish queues from topics.
In plain English: JMS organizes messaging through connections, sessions, producers, consumers, and
destinations.

Explanation:
The JMS figure organizes connection factory, connection, session, producer, consumer, destination, and message.
A destination can be a queue or topic. A producer sends to it; a consumer receives from it. The session provides the
context for producing/consuming and related acknowledgment/transaction choices.
In the fire-alarm topic example, the producer looks up factory/topic, creates connection/session/publisher, makes a
text message, and publishes. The receiver creates corresponding subscription machinery and waits for a message.
The slide code contains naming/syntax inconsistencies and historical APIs; interpret the flow instead of assuming
the excerpt compiles unchanged.
Example: An alarm producer looks up a topic, creates a session and text message, and publishes. A corresponding
consumer subscribes and receives under that topic's rules.
Quick check 13.7: Which JMS concept names where a producer sends or a consumer receives?

13.8 Distributed shared memory
Key points to write:
-  Shared-state access hides some explicit message passing.
-  Consistency rules determine which writes readers observe.
- Remote latency and failures do not disappear.
In plain English: DSM makes remote state look memory-like while the implementation still communicates across
machines.

Explanation:
DSM provides a shared-memory-like abstraction across separate machines. Reading/writing shared state triggers
communication behind the abstraction. This is state-based communication instead of explicit event delivery.
The difficult questions are consistency and synchronization: when does one machine observe another machine's
write, in what order, and how are concurrent updates controlled? Different consistency models answer differently.
Hiding message passing does not remove message cost, failures, or conflicting writes.
Example: Machine A writes a shared variable. Whether machine B immediately sees the new value depends on the
DSM consistency/synchronization model, not on a local-memory assumption.
Quick check 13.8: Why is a shared-variable API insufficient to establish update visibility guarantees?

59

CPT S 427 - Detailed Learning Guide

13.9 Tuple spaces and associative access
Key points to write:
-  write inserts; read copies; take removes a matching entry.
-  Templates support associative matching.
-  Leases, timeouts, and transactions add lifecycle/coordination controls.
In plain English: A tuple space stores structured entries that participants access through matching rather than
direct recipient identity.

Explanation:
A tuple space is a shared collection of structured values. write inserts a tuple. read finds a matching tuple and
returns a copy without removing it. take finds a matching tuple and removes it atomically according to the service's
semantics. Templates can match by content/type rather than an explicit recipient's address; this is associative
access.
Example: write ('job', 17, 'scan-file'). A worker takes a tuple matching ('job', any integer, any string). Another
process can read ('result', 17, any result) later. The producer need not know the worker, and the worker need not run
when the job is inserted if the tuple survives until then.
JavaSpaces adds leases, timeouts, optional transaction context, and notifications. A lease limits how long an
entry/registration remains valid. readIfExists/takeIfExists differ from waiting variants. A read can return a copy to
multiple readers; take represents consuming/removing the selected entry.
Example: A producer writes (job, 17, scan-file). A worker takes a matching job and removes it. A monitor can read
a matching result without consuming it.
Quick check 13.9: Which operation should a worker use when it must consume a matching entry?

13.10 Replication and partitioning of tuples
Key points to write:
-  Replicated writes need the required replica acknowledgments.
- A take must coordinate selection and removal.
-  Partitioning reduces broadcast work but requires locating matches.
In plain English: Replicated tuple removal must agree on the same entry across replicas, while partitioning
changes where matches are found.

Explanation:
The replicated write algorithm sends to all members of a view and retries until required acknowledgments arrive.
Replicated read can return the first suitable reply under the described protocol. Replicated take is harder because
every replica must consistently remove the same selected tuple.
The slide's take uses a selection phase with locks and matching-set intersection, followed by a removal phase.
Selecting from an intersection ensures the selected tuple exists across accepting replicas. Lock coordination and
retries try to stop concurrent operations from choosing incompatible states. Without careful assumptions, such
schemes can block or deadlock; they are not generic proof that replicated removal is easy.
Partitioning, illustrated by the York Linda Kernel, distributes tuple content/work among locations to reduce the cost
of broadcasting every operation everywhere. It creates a routing problem: the system must locate the partition
containing possible matches.

60

CPT S 427 - Detailed Learning Guide

Example: Replica A matches job 1 and job 2, while replica B matches only job 2. Selecting from the matching-set
intersection avoids choosing job 1 as though both replicas held it.
Quick check 13.10: Why is returning one matching tuple easier than consistently removing it everywhere?

13.11 Compare the styles by what you need
Key points to write:
-  Pub/sub disseminates to interested consumers.
- Queues distribute tasks; groups coordinate members.
- DSM and tuples expose state-oriented abstractions.
In plain English: Choose an indirect-communication abstraction by its intended delivery and shared-state
behavior.

Explanation:

Need                      Natural abstraction              Main caution

Send one event to many       Pub/sub                                Offline delivery depends on durability
interested consumers

Assign each task to one      Queue                   A retry can repeat an effect
worker

Coordinate a known process   Group communication               Membership and failure assumptions matter
group

Read/write memory-like    DSM                                Consistency and remote latency still exist
shared state

Match structured shared       Tuple space                        Atomic removal and replication are challenging
entries by content

Example: Use a topic to notify all subscribed dashboards, a queue to divide scan jobs among workers, and a tuple
space when content-matching shared entries fit the problem.
Quick check 13.11: Which abstraction naturally sends the same event to several interested dashboards?

61

CPT S 427 - Detailed Learning Guide

14. Web services: SOAP, WSDL, UDDI, and composition

Source: 17 - Chapter 9 slides.ppt, all 20 slides. Its second copy is identical.

14.1 The web-service stack
Key points to write:
- XML represents structure; SOAP frames a message.
- WSDL describes a service; a directory supports discovery.
- HTTP can transport SOAP without being identical to SOAP.
In plain English: The SOAP web-service stack separates identifiers, transport, messages, descriptions, discovery,
and cross-cutting security.

Explanation:
A web service exposes machine-usable operations through agreed messages and interfaces. The deck focuses on
the historical SOAP/XML ecosystem. URIs identify resources/services, transport carries messages, SOAP
structures messages, WSDL describes the interface/binding, and a directory can support discovery. Security and
composition apply across those functions.
HTTP is a common transport for SOAP messages, but SOAP is not identical to HTTP and is not conceptually
restricted to it. XML is a structured representation language; it is not encryption and not a transport protocol. A
document's namespaces distinguish element vocabularies, such as service-specific elements from SOAP envelope
elements.
Example: A client discovers a service, reads its contract, sends a SOAP XML envelope in an HTTP POST, and
receives an application response through those layers.
Quick check 14.1: Does XML itself transport or encrypt the message?

14.2 SOAP envelope, header, body, and faults
Key points to write:
-  Envelope contains the SOAP structure.
- Header carries optional extensible metadata.
- Body carries main content or faults.
In plain English: SOAP places application data or fault information inside an envelope, optionally accompanied
by SOAP headers.

Explanation:
The envelope encloses a SOAP message. The optional header contains extensible information such as routing or
security-related data. The body contains the main application payload or fault information. An HTTP request can
carry that XML as its body, so an HTTP header and SOAP header are different structures at different levels.
In the exchange example, the request identifies an exchange operation with two arguments, 'Hello' and 'World.' The
response contains corresponding returned values. Follow namespace, operation name, argument positions/types,
and result elements to understand how the receiver knows what the message means.
The HTTP POST example sends a SOAP envelope to an endpoint with content-type/action-related metadata.
SOAP itself does not make the message encrypted, authenticated, or successfully processed. Those are separate
protocol and application properties.

62

CPT S 427 - Detailed Learning Guide

Example: An HTTP POST contains a SOAP envelope whose body calls exchange with Hello and World. The
HTTP headers and SOAP headers occupy different layers of that exchange.
Quick check 14.2: Is an HTTP header the same structure as a SOAP header?

14.3 WSDL: what, how, and where
Key points to write:
-  Abstract contract describes types, messages, and operations.
-  Binding supplies concrete protocol/encoding choices.
-  Endpoint supplies the service address.
In plain English: WSDL tells a client what a service accepts, how exchanges are bound, and where the service is
reached.

Explanation:
WSDL is a service contract. Its abstract part describes types, messages, operations, and an interface. Its concrete
part describes bindings and service endpoints. In plain language, it tells a client what operations exist, how to
encode/carry the exchange, and where to send it.
For newShape, an input can contain a GraphicalObject and a response can contain an integer result. An operation
links the relevant input/output descriptions. A binding connects the abstract operation to SOAP/transport details,
while a service/endpoint supplies the concrete address.
Different WSDL versions use somewhat different vocabulary, and the teaching deck mixes some familiar terms.
Preserve the conceptual split rather than assuming every shown XML fragment belongs to one fully validated
standalone document. WSDL does not execute the operation, store all business data, or discover providers by itself.
Example: A newShape contract names a GraphicalObject input and integer result, a SOAP binding specifies
carriage, and an endpoint gives the URI to contact.
Quick check 14.3: Does the contract itself execute newShape or store every shape?

14.4 Message exchange patterns
Key points to write:
-  In-Out describes an input followed by output.
-  In-Only has no normal response; robust variants can permit faults.
- Exchange shape is distinct from delivery or transactional guarantees.
In plain English: Message exchange patterns specify which direction starts and which normal or fault responses
may follow.

Explanation:
In-Out is request/reply. In-Only sends input without a normal response. Robust In-Only permits a fault response.
Out-In and related output-first patterns reverse the initial direction. These patterns specify expected message flows;
they do not automatically guarantee network delivery, business success, or transactional effects.
A fault is an error-related message in the interaction. It differs from never receiving a reply. A caller can receive an
explicit 'invalid argument' fault or receive nothing because connectivity failed; recovery choices should differ.

63

CPT S 427 - Detailed Learning Guide

Example: A client sends a one-way notification. A robust input-only pattern may permit an error fault, even
though a normal success reply is not expected.
Quick check 14.4: Is an explicit invalid-argument fault the same as silence after a timeout?

14.5 UDDI and service discovery
Key points to write:
-  businessEntity describes the publisher.
-  businessService groups offerings; bindingTemplate provides binding information.
- tModel represents a technical model/specification.
In plain English: UDDI organizes discovery metadata about publishers, services, bindings, and technical
descriptions.

Explanation:
UDDI organizes registry information about businesses and services. businessEntity identifies a publisher/business.
businessService groups a service offering. bindingTemplate gives binding/endpoint-related information. tModel
represents a technical model/specification used to describe compatible service interfaces or categories.
The provider publishes metadata, the requester searches/discovers it, and actual invocation goes to a selected
service endpoint. The registry is not necessarily relaying every application request. Discovering a name or endpoint
is also not proof of trust; authentication and authorization remain necessary.
Example: A requester finds a provider's service entry, obtains compatible binding/endpoint information, and
invokes the selected endpoint rather than asking the registry to perform the business operation.
Quick check 14.5: What is UDDI's role compared with SOAP?

14.6 Java examples in the slides
Key points to write:
-  Interface specifies callable operations.
-  Implementation maintains service state and executes behavior.
-  Proxy translates local-looking calls into remote exchanges.
In plain English: The Java service examples connect an interface, its implementation, and a generated client
proxy.

Explanation:
ShapeList defines the service operations. ShapeListImpl maintains the shape collection and versions. The client
creates a generated proxy/stub, configures an endpoint address, and calls a method through that proxy. Underneath,
marshalling and transport implement the remote interaction.
This mirrors RPC/RMI structure: interface, implementation, proxy, endpoint, serialization. The Java/XML APIs
are historical. Learn the mapping from local call to wire exchange, rather than memorizing a particular old
generated class name.
Example: The client configures a ShapeList proxy with an endpoint and requests shape state. Server-side
implementation code retrieves that state and returns a representation.
Quick check 14.6: Where does the actual remote collection live in the ShapeList example?

64

CPT S 427 - Detailed Learning Guide

14.7 XML signatures and encryption
Key points to write:
-  Canonicalization agrees on bytes to authenticate.
-  Signatures/MACs and encryption provide different security properties.
- Base64 is encoding, not secrecy.
In plain English: XML signatures authenticate protected content; encryption hides it; canonicalization and
encoding support representation.

Explanation:
An XML signature can authenticate selected referenced content and detect unauthorized modifications to that
content. Canonicalization converts equivalent XML representations into an agreed byte representation before
cryptographic checking. Without an agreed representation, harmless formatting or namespace differences can
disrupt validation.
XML encryption hides selected content from parties lacking the decryption key. A service can sign a message
without hiding it, encrypt without proving the original author, or combine mechanisms. Base64 only represents
binary data as text; anyone can decode it.
The algorithm tables include SHA-1, DSA/RSA examples, HMAC, AES, Triple DES, key transport, key wrap, and
Diffie-Hellman. They reflect historical specifications and must not be treated as a current recommendation list. Key
wrapping protects key material; it is not automatically a digital signature despite loose wording in one table. The
roles matter: digest, signature/MAC, encoding, cipher, key transport/agreement, canonicalization.
Example: A signed order remains readable but modifications to protected content invalidate its signature.
Encrypting the order additionally restricts who can read the encrypted portions.
Quick check 14.7: Can someone recover a base64-encoded message without an encryption key?

14.8 Composition and the travel-agent scenario
Key points to write:
- A workflow combines several remote operations.
- One successful step does not establish whole-workflow success.
-  Compensation, alternatives, or coordinated decisions handle partial outcomes.
In plain English: Composed services must handle partial success, changing availability, and retries across
independently operating providers.

Explanation:
A travel service combines flight, hotel, and car services. It collects offers, lets the client refine choices, checks
availability, makes reservations, takes payment/deposit, and returns confirmation. Independent services can change
between lookup and reservation.
Suppose flight succeeds but hotel fails. A single success response from the flight service does not make the entire
trip successful. The composition needs a policy for alternatives, cancellation, compensation, or coordinated
commit. A network retry can also duplicate a reservation unless requests and effects are managed safely.
Orchestration describes one controller directing the workflow. Choreography describes interaction rules among
participating services. The final AWS example demonstrates services exposed through network interfaces; its
historical service inventory is context, not a complete current cloud catalog.

65

CPT S 427 - Detailed Learning Guide

Example: A flight reservation succeeds but the hotel is unavailable. The travel service must offer alternatives or
cancel/compensate; it cannot truthfully report a complete trip solely from the flight response.
Quick check 14.8: Why can a repeated reservation request create a problem after a lost reply?

15. Cryptography and authentication protocols

Source: 18 - Chapter 11 slides.ppt, all 23 slides; security-related web services and GSM material.

15.1 Security goals and notation
Key points to write:
-  Confidentiality, integrity, authentication, authorization, and freshness differ.
- K_AB denotes an Alice-Bob session key in the examples.
- A claimed identity is not evidence of that identity.
In plain English: Security claims must say which property is protected, which participant acts, and which key the
protocol uses.

Explanation:
Confidentiality keeps data secret from unauthorized parties. Integrity detects unauthorized modification.
Authentication verifies an identity or message origin in a defined context. Authorization decides whether an
authenticated principal may perform an action. Availability concerns access to functioning service.
Freshness/replay protection distinguishes a current valid exchange from a reused old one.
Alice and Bob are the two communicating participants. Eve is an eavesdropper; Mallory is an active attacker. Sara
or S is a trusted server in relevant diagrams. These names label roles rather than algorithms.
K_A can denote Alice's long-term shared secret with a trusted server. K_AB is a session key shared between Alice
and Bob. K_Apriv and K_Apub are a private/public key pair. {M}_K denotes encryption in the slides; [M]_K
denotes signing. Interpret the key and operation rather than assuming every use of braces means the same security
goal.
Example: A message says From Alice but has no trusted authentication evidence. The label names a claimant; it
does not establish that Alice created the message.
Quick check 15.1: Which property distinguishes a current authorized message from a replayed old one?

15.2 Symmetric and asymmetric cryptography
Key points to write:
- Symmetric encryption uses shared secret material.
-  Public-key encryption targets a recipient; signatures identify a signer.
- A public key needs a trusted identity binding.
In plain English: Shared-secret cryptography and public-key cryptography use different key relationships and
often work together.

Explanation:
Symmetric encryption uses a shared secret for encryption/decryption and is efficient for bulk data. Its
key-distribution problem is making the same secret available to authorized parties without exposing it.

66

CPT S 427 - Detailed Learning Guide

Public-key cryptography uses paired keys. For confidentiality, encrypt using the recipient's public key within a
secure scheme so the intended private key holder can decrypt. For signatures, the sender signs with a private
signing key and others verify with the matching public key. A public key must be bound to the intended identity;
otherwise an attacker can substitute its own key.
Sending a certificate authenticates a claimed key only if validation succeeds. An attacker can freely send arbitrary
bytes labeled 'certificate.' Trust comes from validating the chain, identity, validity constraints, and proof that the
peer possesses the relevant private key.
Example: A protocol authenticates a server using a certified public key, establishes session secrets, and then uses
symmetric cryptography for the large data transfer.
Quick check 15.2: Why is an unverified replacement public key dangerous?

15.3 Hash, MAC, signature, and encryption compared
Key points to write:
- Unkeyed hashes do not alone authenticate an author.
- A MAC authenticates among holders of a shared secret.
- A signature supports public verification; encryption supplies confidentiality.
In plain English: A hash, MAC, signature, and cipher provide different evidence and must not be treated as
interchangeable.

Explanation:

Mechanism           Secret/key use             Main purpose                     Does it hide the message?

Ordinary          No secret                  Compact fingerprint with relevant     No
cryptographic hash                                       resistance properties

MAC/HMAC         Shared secret                     Integrity and authentication among    No
key holders

Digital signature        Private sign/public verify       Publicly verifiable origin/integrity     No

Encryption             Suitable                         Confidentiality                       Yes, under its assumptions
encryption/decryption keys

Authenticated         Shared secret plus nonce        Confidentiality and                 Yes
encryption               rules                              integrity/authenticity

An unkeyed hash alone does not stop an attacker who can replace both data and hash. A shared-secret MAC cannot
generally prove to an outside judge which key holder created it, since every verifier with the key can also create
one. A digital signature can support third-party evidence under appropriate identity/key-management assumptions.
The slide titled low-cost signatures with a shared secret illustrates the MAC idea. Its simplified H(M + K) drawing
is conceptual; use a designed MAC such as HMAC rather than inventing a raw concatenation construction.
Integrity from a MAC does not automatically prevent replay of a valid old message.
Example: An attacker changes a file and recomputes its plain hash. A trusted MAC or signature check would
require protected key material the attacker should lack.
Quick check 15.3: Does a digital signature normally make the signed document unreadable?

67

CPT S 427 - Detailed Learning Guide

15.4 Block ciphers, CBC, and stream ciphers
Key points to write:
- CBC chains a plaintext block with earlier ciphertext.
- A stream cipher XORs plaintext with a keystream.
-  Encryption alone does not necessarily detect tampering.
In plain English: A cipher's mode and nonce rules determine how a primitive protects a longer message.
Explanation:
A block cipher transforms a fixed-size block under a key. A mode of operation specifies how to protect a longer
message. In CBC, C_i = E_K(P_i XOR C_(i-1)), with C_0 = IV. Decryption uses P_i = D_K(C_i) XOR C_(i-1).
Chaining ensures a block depends on earlier ciphertext, while IV requirements prevent predictable repeated
beginnings under the intended model.
CBC encryption alone does not authenticate data. Altering ciphertext can alter decrypted plaintext. Padding rules
and error behavior also matter. Do not infer 'encrypted' means 'safe from tampering.'
A stream cipher generates a keystream Z and computes C = P XOR Z. Decryption is C XOR Z = P. If two
plaintexts use the same keystream, C1 XOR C2 = P1 XOR P2, which can reveal information. Correct nonce/IV
management is therefore essential. A nonce need not always be secret; the precise uniqueness/unpredictability
requirement depends on the scheme.
Example: If C1 = P1 XOR Z and C2 = P2 XOR Z reuse the same keystream, C1 XOR C2 = P1 XOR P2. The
keystream cancels and leaks a relation between plaintexts.
Quick check 15.4: Why does publicly transmitting an IV not automatically reveal the secret key?

15.5 TEA code: what each operation contributes
Key points to write:
- TEA updates two 32-bit halves with shifts, XOR, and modular addition.
-  Decryption reverses the update order with inverse operations.
- Word width, padding, and authentication affect correct use.
In plain English: TEA illustrates reversible fixed-width mixing rounds, while its classroom file wrapper omits
essential secure-format features.

Explanation:
The TEA example splits a 64-bit block into two 32-bit halves y and z and uses a 128-bit key represented as four
words. A loop updates a running sum and mixes shifts, XOR, and modular additions between the halves. Repeated
rounds spread input/key influence across output bits. Decryption runs the inverse updates in reverse order,
replacing additions with subtractions modulo 2^32.
The important invariant is fixed-width unsigned arithmetic. The C excerpt uses unsigned long, whose width
depends on platform. A literal port without fixed widths can change the algorithm. Its file wrapper reads eight-byte
blocks and pads with spaces; that loses the distinction between genuine trailing spaces and padding. It also lacks
authentication and is not a complete secure file format. Study the round/inverse structure, not this wrapper as
recommended application encryption.

68

CPT S 427 - Detailed Learning Guide

Example: A platform where unsigned long is 64 bits does not automatically implement the intended 32-bit TEA
arithmetic. Space-padding also makes original trailing spaces ambiguous.
Quick check 15.5: Why is copying an encryption-round function insufficient to build a secure file-encryption tool?

15.6 RSA with the exact small-number slide example
Key points to write:
-  For p = 13 and q = 17, n = 221 and phi = 192.
-  e = 77 and d = 5 satisfy ed = 1 modulo 192.
- Textbook arithmetic requires secure scheme encoding in actual use.
In plain English: RSA's teaching arithmetic uses modular exponentiation and exponents related through the
modulus's totient.

Explanation:
Choose primes p = 13 and q = 17. Then n = pq = 221 and phi(n) = (p - 1)(q - 1) = 192. The slides choose d = 5 and
find e = 77 because 5 x 77 = 385 = 2 x 192 + 1. Thus ed is congruent to 1 modulo 192.
The public key is (e, n); the private key includes d. Textbook encryption computes c = m^e mod n, and decryption
computes m = c^d mod n, with the message representative in 0 <= m < n. To encode fixed k-bit blocks, require 2^k
< n under the slide's convention; k = 7 works because 128 < 221.
Textbook RSA is not a secure full encryption/signature format. Standardized schemes separately define encryption
encoding such as OAEP and signature encoding such as PSS [V2]. A digital signature is not generally defined as
'encrypt the whole message with the private key,' even though introductory RSA diagrams motivate it with related
arithmetic.
Example:
For m = 2, 2^77 mod 221 = 32. Decrypting gives 32^5 mod 221 = 2. Compute modular powers by repeated
squaring rather than constructing an enormous integer first. These small primes are for arithmetic teaching only.
Quick check 15.6: What number-theory relationship links e = 77 and d = 5 here?

15.7 Certificates and trust chains
Key points to write:
-  Issuer signatures support a chain to a trusted anchor.
-  Identity, time, permitted use, and constraints require validation.
- A certificate alone does not prove current private-key possession.
In plain English: A certificate binds information to a signed assertion, and a verifier must validate the relevant
chain and identity.

Explanation:
The bank-account certificate binds Alice to an account using a bank's signature. The public-key certificate binds the
bank's identity to its public key using another authority's signature. Trust can follow a chain until it reaches a trust
anchor accepted by the verifier.
X.509 includes identity/key information, issuer, validity interval, serial/version-related data, signatures, and
extensions. Verification checks the issuer signature, permitted use, relevant name, dates, chain constraints, and
other applicable policy. A self-consistent signature does not establish that the verifier should trust its signer.

69

CPT S 427 - Detailed Learning Guide

Symmetric encryption is typically much faster for large payloads than public-key operations. The old performance
figure illustrates that division of labor; exact historical rates are not promises for a modern CPU. Hybrid protocols
use public-key techniques to authenticate/establish secrets and symmetric cryptography to protect bulk traffic.
Example: A bank key certificate is signed by an authority you trust. You still check it names the intended bank and
that the connecting peer proves possession of the matching private key.
Quick check 15.7: Is any correctly self-signed certificate automatically trusted by every client?

15.8 Needham-Schroeder secret-key protocol
Key points to write:
- N_A matches the server reply to Alice's request.
-  Bob's protected ticket carries K_AB and Alice's identity.
- N_B tests key possession; original ticket freshness remains a limitation.
In plain English: A trusted server distributes a shared session key, after which challenges test participation and
key possession.

Explanation:

Alice A                                  Server S                            Bob B

1. A, B, N_A

2. key + ticket + N_A

3. ticket protected for Bob

4. N_B protected with session key

5. N_B - 1 protected with session key

Figure 4. Message order in the shared-secret protocol. The lesson provides the exact protected fields.

This is the shared-secret version with a trusted server, not the different public-key protocol sharing the same name.
Initially Alice shares K_A with server S, and Bob shares K_B with S. S can create session key K_AB. Assume
these long-term keys remain secret and cryptographic protection behaves as intended.
1. A -> S: A, B, N_A. Alice asks for a session with Bob and includes a new nonce.
2. S -> A: {N_A, B, K_AB, {K_AB, A}_K_B}_K_A. The outer message is protected for Alice and contains the
nonce, Bob's identity, the new key, and a ticket protected for Bob.
3. A -> B: {K_AB, A}_K_B. Alice forwards the ticket. She cannot alter its protected content simply because she
can carry it.
4. B -> A: {N_B}_K_AB. Bob extracts the session key and challenges Alice with a new nonce.
5. A -> B: {N_B - 1}_K_AB. Alice returns the agreed transformation, showing she can use the session key.

70

CPT S 427 - Detailed Learning Guide

N_A lets Alice match the server response to her current request. Bob's challenge N_B tests whether the current peer
possesses K_AB. The transformation N_B - 1 distinguishes the response role from merely echoing a ciphertext
unchanged. In the intended model, the exchange establishes a session key and mutual authentication through the
trusted server and key-possession checks.
The original protocol has a historical replay limitation: if an old session key is compromised, an attacker can replay
the old ticket to Bob and answer Bob's fresh challenge with that old key. Bob has not independently verified the
ticket's freshness. Thus fresh N_B proves current possession of the presented key, not that the key was newly
issued. Timestamp/lifetime or additional freshness mechanisms address this class of problem [V3]. Do not claim
the original protocol prevents every replay attack.
Example: Alice forwards Bob's ticket, Bob challenges with N_B under K_AB, and Alice returns N_B - 1 under
K_AB. Someone replaying an old ticket with a compromised old key can still answer that challenge.
Quick check 15.8: Why does a fresh N_B fail to prove the ticket's key was just issued?

15.9 Kerberos
Key points to write:
-  Authentication service issues the initial ticket context.
- TGT is used with the ticket-granting service.
-  Service tickets/authenticators support access to a particular service.
In plain English: Kerberos uses a central ticket service so a login context can obtain credentials for multiple target
services.

Explanation:
Kerberos organizes authentication through a key distribution center with an authentication service and
ticket-granting service. A client first obtains a ticket-granting ticket, then presents suitable protected proof to
request a ticket for a particular service, then uses that service ticket and an authenticator to access the service.
The benefit is reusing a login-derived security context without sending a password to every application server.
Tickets are protected for their intended recipient and contain bounded validity information. Session keys let the
client prove possession in later exchanges. Replay caches, authenticators, and time assumptions matter; a stolen
valid credential can still be dangerous.
Keep the roles clear: the TGT is for talking to the ticket-granting service, while a service ticket is for a target
service. A ticket is not simply a plaintext claim from the client that the server must believe.
Example: After login, a client uses its TGT to request a file-service ticket, then presents appropriate ticket/proof to
that service without sending its password to every application server.
Quick check 15.9: Is a TGT itself the same credential as every target service ticket?

15.10 SSL/TLS handshake and record protection
Key points to write:
- Handshake negotiates, authenticates, establishes secrets, and confirms state.
- Record protection secures later application data.
- Old SSL/TLS diagrams do not describe every modern TLS version.
In plain English: TLS establishes an authenticated protected channel and then applies record protection to
application traffic.

71

CPT S 427 - Detailed Learning Guide

Explanation:
The historical slide depicts hello negotiation, certificates, possible client authentication, change-cipher signaling,
and finished messages. The purposes are agreement on supported parameters, authentication of the server and
optionally client, establishment of secrets, and confirmation of the protected handshake.
The record layer then protects application data in units over the transport. The older diagram shows fragmentation,
optional compression, MAC, encryption, and transmission. This is a historical flow, not a universal current TLS
sequence. TLS 1.3 uses authenticated encryption for protected records and removes older options such as static
RSA key exchange and record compression [V4].
The server certificate by itself is not the complete handshake. The peer must demonstrate the appropriate
private-key knowledge, and the client must validate identity and trust. Mutual TLS adds client certificate
authentication, but ordinary web TLS does not automatically identify the human user. Website account login is a
separate application step.
Example: A browser validates a server's certificate and handshake evidence, establishes traffic secrets, and sends
protected HTTP data. Website user-account login remains a separate application interaction.
Quick check 15.10: Does ordinary server-authenticated TLS automatically authenticate the human website user?

15.11 WEP's RC4 illustration
Key points to write:
- WEP uses IV/key-derived RC4 keystream.
- Reuse and construction weaknesses undermine protection.
- A primitive's reputation does not establish protocol security.
In plain English: WEP illustrates how weak IV handling and integrity design can undermine a protocol using a
known cipher.

Explanation:
WEP combines a shared key and transmitted IV to initialize RC4, then XORs its keystream with plaintext. The
receiver uses the same information to regenerate the keystream. The IV can be public; secrecy is intended to
depend on the key. The real design's IV reuse, weak key/IV interaction, and noncryptographic integrity check
undermine security.
Learn the general lesson: a respected primitive's name cannot rescue a flawed protocol construction. Security
depends on composition, key handling, nonces, replay rules, and implementation.
Example: When different packets reuse related key/IV material, attackers can exploit the resulting structure. A
recomputable CRC does not provide a secure keyed tamper check.
Quick check 15.11: Why is replacing a protocol name with a cipher name an incomplete security explanation?

72

CPT S 427 - Detailed Learning Guide

16. Naming services: URLs, DNS, GNS, and X.500

Source: 19 - Chapter 13 slides.ppt, all 13 slides.

16.1 Names, identifiers, addresses, and bindings
Key points to write:
-  Bindings associate names with useful resolution information.
- URL host, port, and path belong to different naming contexts.
- DNS does not resolve the entire URL path into a disk file.
In plain English: A resource's name, its stable identity, and its current contact address serve different purposes.
Explanation:
A name refers to a resource/entity. An identifier aims to distinguish an entity. An address gives information about
where/how to contact it. A binding associates a name with information such as an address or object reference.
Resolution follows bindings to obtain useful information.
The URL example combines naming domains: the scheme selects a protocol, the host name is resolved through
DNS, a port selects a service endpoint, and a path identifies a resource interpreted by that service. DNS does not
resolve the entire URL path into a physical file. The web server may generate a response dynamically rather than
reading a correspondingly named disk file.
Example: For [online resource — see original Canvas] DNS resolves the host; port 8888 selects an endpoint; the server
interprets /orders/17 as a resource path.
Quick check 16.1: Does knowing a host's IP reveal which server-side file or operation a path will use?

16.2 Iterative and recursive navigation
Key points to write:
-  Iterative resolution returns referrals to the resolver/client.
-  Recursive resolution continues on the requester's behalf.
- One real lookup can combine both approaches.
In plain English: Navigation differs according to which participant follows referrals and completes the resolution
work.

Explanation:
In iterative resolution, a resolver/client contacts one naming server, receives a referral, and contacts the next itself.
In recursive resolution, the server takes responsibility for resolving further on the requester's behalf and returns the
eventual answer or error.
The additional server-controlled nonrecursive diagram shows the first server coordinating contacts on behalf of a
client without requiring every onward contacted server to recurse. Track which entity follows each referral and
where the final reply returns; that is the distinction represented by the arrows.
In ordinary DNS use, a user's stub resolver often asks a recursive resolver, which can then use iterative queries to
authoritative infrastructure. Thus both styles can appear within one overall lookup.
Example: Your stub asks a recursive resolver. That resolver queries root, top-level, and authoritative servers
iteratively before returning the eventual answer.
Quick check 16.2: Who follows the next referral in a simple client-controlled iterative lookup?

73

CPT S 427 - Detailed Learning Guide

16.3 Hierarchy, delegation, and zones
Key points to write:
- Domains form a tree; zones define delegated administrative authority.
-  Authoritative servers answer for their zones.
- TTL limits allowed reuse of cached records.
In plain English: DNS distributes authority through a hierarchy and uses caching to reduce repeated work.
Explanation:
DNS names form a hierarchy. Root servers refer toward top-level domains; delegated authoritative servers provide
information for zones below them. A zone is an administrative portion of the namespace, not necessarily the entire
subtree under a domain if subdomains are delegated further.
Caching avoids repeatedly starting from the root. TTL limits how long a cached record can be reused according to
the DNS cache rules. If a service moves, existing caches may retain old information until their allowed lifetime
expires. Replicated authoritative servers improve availability, while caching improves load and latency.
Example: An address changes at an authoritative server while a resolver has an unexpired cached answer. Some
clients can continue receiving that cached address for its remaining lifetime.
Quick check 16.3: Does updating an authoritative record instantly replace every cached copy?

16.4 Resource records
Key points to write:
- A/AAAA give addresses; CNAME gives an alias target.
- NS/SOA concern authority and zones.
- MX, PTR, and TXT have different service/naming purposes.
In plain English: DNS record types tell resolvers what kind of binding or service information a record contains.
Explanation:

Record                           Purpose

A                                  IPv4 address for a name

AAAA                             IPv6 address; useful background beyond the old table

NS                                     Authoritative name server for a domain/zone delegation

CNAME                               Alias pointing to a canonical name

SOA                            Zone authority and administrative/timing parameters

PTR                                    Pointer used especially for reverse naming

MX                                Mail exchanger with preference values

TXT                                Text data interpreted according to the relevant application

HINFO / WKS                           Historical host/service description records in the slides

74

CPT S 427 - Detailed Learning Guide

The zone-record example has fields for owner name, TTL, class, type, and value. IN is the Internet class. An MX
preference is a ranking among candidate mail exchangers, not a TCP port. The www CNAME points to a canonical
host name, whose A record supplies an IPv4 address.
An NS delegation and suitable address records let a resolver find the next authoritative server. Some address
information is supplied as glue to avoid circular dependencies. This is why a naming system must consider how its
own naming servers are reachable.
Example: www is a CNAME for webhost, and webhost has an A record. Resolution follows the alias to obtain the
relevant IPv4 address.
Quick check 16.4: Is an MX preference number a TCP port?

16.5 GNS: directory identity and restructuring
Key points to write:
- A pathname can change without changing the underlying entity.
- GNS distinguishes directory identity from human-readable structure.
- Merging roots requires preserving earlier reference context.
In plain English: Stable directory identities help names retain meaning when a hierarchy is merged or reorganized.
Explanation:
The GNS figures distinguish a human-readable directory tree from stable directory identities and associated values.
A name such as Peter.Smith has a position in a hierarchy and attributes such as mailboxes. Directory identifiers let
references retain meaning while higher-level naming structure changes.
When two trees merge under a new root, old assumptions about the root can break. GNS retains mappings for
well-known directories so earlier names anchored at known directory identities can still resolve. Restructuring the
tree raises the same issue: stable identity and current pathname should not be confused.
The lesson is broader than one historical naming service. Renaming a resource need not mean creating a new
resource, and a durable reference should be designed around the stability the application needs.
Example: A directory formerly under UK moves beneath a larger WORLD hierarchy. Its stable directory identity
helps existing anchored references survive the new pathname.
Quick check 16.5: Why can storing only an old absolute pathname make restructuring difficult?

16.6 X.500 directories
Key points to write:
- DUAs access DSAs in the directory architecture.
-  Entries have distinguished names and attributes.
-  Attributes can describe people, organizations, and services.
In plain English: X.500 is an attribute-rich directory hierarchy rather than only a name-to-address lookup table.
Explanation:
X.500 organizes directory information as a directory information tree. A directory user agent (DUA) accesses
directory service agents (DSAs). Entries have distinguished names and attributes. A path can include country,
organization, organizational unit, and common name.

75

CPT S 427 - Detailed Learning Guide

The Alice Flintstone entry has multiple names plus surname, telephone, UID, mail, room, and user-class
information. This illustrates an attribute-rich directory rather than a simple name-to-IP table. DNS emphasizes
resolving structured network names/records; a directory service supports richer records and attribute-based
access/search.
Example: An entry for Alice includes common names, mail addresses, UID, telephone, and room. A directory
client can use more than a host address to locate relevant information.
Quick check 16.6: What makes the illustrated Alice entry richer than a basic DNS A record?

17. Coordination, ordering, election, and consensus

Source: 20 - Chapter 15 slides.ppt, all 20 slides. Logical-clock background is supplied here to explain the ordering algorithms.

17.1 Safety, liveness, and partitions
Key points to write:
-  Safety prevents prohibited outcomes.
-  Liveness promises progress under the model.
-  Partitions can separate live nodes that cannot communicate.
In plain English: Coordination must preserve the required correctness rules while making progress under specified
failure and timing assumptions.

Explanation:
Safety means something prohibited never happens, such as two processes simultaneously holding an exclusive
resource. Liveness means desired progress eventually occurs, such as an eligible request eventually being served
under the stated assumptions.
A network partition divides nodes into groups that cannot communicate across the break, even though processes on
both sides may be alive. If both sides independently appoint a coordinator and grant the same exclusive resource,
safety can fail. If they wait for unavailable peers, progress can stop. Any algorithm claim must be interpreted with
its membership, connectivity, timing, and failure assumptions.
Example: Two disconnected groups both grant the same exclusive resource. They may each make local progress
while violating the system's global exclusivity rule.
Quick check 17.1: Can a system preserve safety by waiting forever?

17.2 Distributed mutual exclusion
Key points to write:
- A coordinator queues and grants requests.
- A token ring allows entry only to the token holder.
-  Lost or duplicated authority threatens progress or safety.
In plain English: Distributed mutual exclusion uses messages or a unique token to control who may enter a critical
section.

76

CPT S 427 - Detailed Learning Guide

Explanation:
A critical section is work that must be exclusive with respect to the protected resource. Distributed mutual
exclusion must enforce that rule using messages because independent processes do not share a single local lock
variable.
A centralized coordinator queues requests, grants one token/permission, and receives its release. Under the simple
healthy model, an entry uses request, grant, and release: three messages. The coordinator is a bottleneck/failure
point, and replacing it safely requires knowing what permissions remain outstanding.
A token ring passes a unique token around a logical ring. Only its holder enters. Waiting can be bounded under
stable fair circulation, but idle circulation still costs messages, a lost token stops progress, and an accidentally
duplicated token threatens safety. The logical ring need not match physical cabling.
Example: With one valid circulating token, only its holder enters. If recovery creates a second token while the first
still exists, two processes may enter together.
Quick check 17.2: What is the difference between a lost token and a duplicated token?

17.3 Logical time and deterministic tie breaking
Key points to write:
- Advance local logical time and include it in messages.
-  Receive time advances beyond local and received values.
-  Timestamp/process-ID pairs supply deterministic tie breaking.
In plain English: Logical clocks create ordering compatible with causality without requiring perfectly
synchronized physical clocks.

Explanation:
Lamport logical clocks give an order compatible with causality. Increment locally for events; include a clock on
sends; on receive advance to greater than both the local clock and received value. If a happened before b, then L(a)
< L(b). The reverse is not guaranteed: smaller logical time does not prove a causal relationship.
To get a deterministic total priority order, compare (timestamp, process ID) lexicographically. A smaller timestamp
wins; equal timestamps use process ID. This is an ordering rule, not synchronized physical time.
Example: Two processes both request at logical time 34. Comparing (34,1) and (34,2) consistently gives process 1
priority under ascending lexicographic order.
Quick check 17.3: Does L(a) < L(b) alone prove that a caused b?

17.4 Ricart-Agrawala step by step
Key points to write:
-  States: RELEASED, WANTED, HELD.
- HELD or higher-priority WANTED requests defer lower-priority contenders.
-  Healthy entry costs 2(N - 1) request/reply messages.
In plain English: Ricart-Agrawala grants entry after every peer replies, using consistent timestamp priority to
defer competing requests.

77

CPT S 427 - Detailed Learning Guide

Explanation:
A process is RELEASED, WANTED, or HELD. To enter it becomes WANTED, multicasts its timestamped
request to all other members, and waits for N - 1 replies. A process already HELD defers incoming competing
requests. A WANTED process also defers a request that has lower priority than its own request. Otherwise it
replies immediately.
On exit, it becomes RELEASED and replies to deferred requests. Priority comes from the same agreed
timestamp/ID ordering everywhere. This prevents circular competition under the algorithm's assumptions and gives
a consistent winner among simultaneous requests.
The healthy-message cost is 2(N - 1) per entry: one request to each peer and one reply back. There is no separate
release broadcast; deferred replies are sent on exit. A crashed or unreachable peer can prevent a process collecting
all replies, which exposes the liveness/failure-model limitation.
Example:
P2 requests at time 34; P1 requests at time 41. P1 sees P2's higher-priority request and replies, even while wanting
entry itself. P2 defers its reply to P1 until P2 exits. P3 replies to both in the simple example. P2 can collect all
replies first, enter, exit, and then allow P1 to proceed.
Quick check 17.4: Why can one crashed peer stop a requester from entering?

17.5 Maekawa's voting sets
Key points to write:
- Any two requesters' voting sets intersect.
- A shared voter prevents both collecting complete permission simultaneously.
-  Intersection supports safety but basic voting can deadlock.
In plain English: Maekawa reduces permission requests through intersecting voting sets, while each voter grants
only one outstanding vote.

Explanation:
Maekawa reduces the number of peers consulted by assigning each process a voting set V_i. Any two such sets
intersect. A voter grants at most one outstanding vote. Because competing requesters share at least one voter, both
cannot obtain complete permissions simultaneously if the protocol's voting invariant holds.
With well-designed sets around square-root size, communication can be O(sqrt(N)) per entry rather than O(N). The
slide's actions are request, collect votes, enter, release, and let voters grant queued requests. Basic voting can
deadlock when different requesters each hold some required votes. Intersection establishes a safety property; it
does not by itself prove liveness.
Example: P1 needs voters {A,B}, and P2 needs {B,C}. Because B grants only one outstanding vote, both cannot
hold a complete permission set at once.
Quick check 17.5: Why does intersection alone fail to prove eventual progress?

78

CPT S 427 - Detailed Learning Guide

17.6 Leader election: ring and bully algorithms
Key points to write:
- Ring election propagates candidates around a logical ring.
-  Bully election gives higher-ID live processes priority.
- A textbook election is not automatically partition-safe consensus.
In plain English: Election algorithms select a coordinator according to membership, identifier, communication,
and failure-detection assumptions.

Explanation:
An election chooses which active process coordinates a task. In the ring example, identifiers circulate and the
largest eligible identifier wins under the algorithm's assumptions. Each participant forwards the appropriate
candidate; the eventual winner circulates a coordinator announcement. Follow identifiers through the ring instead
of assuming the initiator always wins.
In the bully algorithm, a process suspecting coordinator failure contacts processes with higher IDs. If a higher
process responds, that process continues the election. If no higher process answers within the assumed bound, the
process declares itself coordinator and announces the result. The highest functioning eligible process eventually
wins under the model.
Failure detection assumptions matter. Delays or partitions can make two sides suspect each other. These textbook
elections are not, by themselves, complete partition-safe consensus protocols with durable leadership terms.
Electing a replacement does not automatically revoke every authority held by a previously elected node.
Example: In a bully election, P2 contacts higher IDs. If P4 is failed and P3 remains live, P3 can take over the
election and become coordinator under the timing assumptions.
Quick check 17.6: Does the node that initiates an election always win?

17.7 Reliable multicast and the hold-back queue
Key points to write:
-  Seen-message tracking suppresses duplicates.
-  Forwarding can disseminate a message after a sender stops.
-  Arrival and delivery are distinct events.
In plain English: Reliable multicast coordinates eventual group delivery, while a hold-back queue waits until
messages are eligible for application delivery.

Explanation:
Basic multicast sends to a group. Reliable multicast adds properties such as no unjustified delivery, no duplicate
delivery, eventual delivery for relevant correct members, and agreement that delivery by one correct member leads
to delivery by others under the stated definitions.
The slide's simple algorithm records messages already seen, retransmits a newly received message to other group
members, and then delivers it. Forwarding helps propagate a message when the original sender stops partway
through. Its guarantees depend on the underlying channels and failure model; it is not a solution to all possible
Byzantine loss/injection behavior.
A message may arrive before it is eligible for application delivery. The hold-back queue stores it until its
ordering/dependency conditions are satisfied. Arrival order is a physical network outcome; delivery order is the
protocol's chosen interface behavior.

79

CPT S 427 - Detailed Learning Guide

Example: A process receives a message with a missing dependency. It keeps the message in its hold-back queue
instead of exposing it immediately to the application.
Quick check 17.7: Does receipt at the network interface require immediate application delivery?

17.8 FIFO, causal, and total ordering
Key points to write:
- FIFO preserves each sender's own order.
-  Causal order preserves dependencies across participants.
-  Total order gives recipients a common relative order.
In plain English: FIFO, causal, and total ordering constrain different relationships among delivered messages.
Explanation:

P1                         P2                         P3

X

Y: response to X
X arrives later

P3 must hold Y until it can deliver X first under causal ordering.
Figure 5. Physical arrival can conflict with causal order. The hold-back queue delays application delivery.

FIFO ordering preserves each sender's own send order at recipients. Messages from different senders may be
interleaved differently. Causal ordering preserves happened-before dependencies: a reply must not be delivered
before the message that caused it. Independent messages can still appear in different orders.
Total ordering ensures recipients deliver a common set of messages in the same relative order. Total order alone
need not match causal or per-sender ordering unless the service combines those properties. The bulletin-board
example motivates causal order because readers should see a discussion item before its response.
Example:
Alice posts X, then Bob sees X and posts Y in response. Causal order requires X before Y. Carol independently
posts Z. Causal ordering alone permits different placements of Z. Total ordering selects one consistent relative
order for X, Y, Z across recipients; a causal-total service also preserves X before Y.
Quick check 17.8: Why does FIFO alone fail to order Alice's post before Bob's dependent reply?

80

CPT S 427 - Detailed Learning Guide

17.9 A sequencer and the ISIS total-order algorithm
Key points to write:
- A sequencer assigns a global sequence.
-  ISIS collects proposals, agrees a priority, and updates hold-back queues.
-  Tentative lower-priority items can block premature delivery.
In plain English: Total-order mechanisms establish an agreed priority so recipients can deliver consistently despite
different arrival times.

Explanation:
A sequencer assigns global message sequence numbers. Recipients buffer messages and deliver them only when
they have the next expected sequence and its content. This gives a common order under the protocol's assumptions
but introduces a coordination bottleneck and sequencer-recovery problem.
The ISIS algorithm shown uses a proposal/agreement process. First, the sender multicasts the message. Each
recipient proposes a priority. The sender chooses an agreed priority, commonly the maximum proposal with
suitable deterministic tie breaking, and multicasts it. Recipients update their hold-back queue entry and deliver only
when the smallest eligible agreed item can safely be released.
Do not deliver a newly agreed message simply because its own agreement arrived; a lower-priority tentative
message ahead of it can still affect order. The queue rules enforce consistency across different arrival patterns. The
ISIS algorithm name here refers to distributed message ordering.
Example: A message has proposals 5, 7, and 6, so its agreed priority can be 7 under the specified rule. A recipient
still checks queue eligibility before delivering it.
Quick check 17.9: Why not deliver every message as soon as its agreement arrives?

17.10 Vector clocks and causal delivery
Key points to write:
-  Sender component must equal the receiver's delivered count plus one.
-  Other components must not exceed delivered dependency counts.
-  Unsatisfied dependencies keep the message in the hold-back queue.
In plain English: Vector-based causal delivery checks that a message is next from its sender and that all its
dependencies are already delivered.

Explanation:
A vector has one component per group member. In the multicast-counter algorithm shown, a sender increments its
own component when sending. A receiver tracks how many messages from each sender it has delivered.
For a message from sender j with timestamp T at receiver i, deliver when T[j] = V_i[j] + 1 and T[k] <= V_i[k] for
every k other than j. The first condition means this is the next message from j. The others mean its dependencies
from other senders have already been delivered. After delivery, update the receiver's count for j.
This multicast-counter version differs from a general vector clock that increments on every local event. For general
causal comparison, vector A precedes B when all A components are <= corresponding B components and at least
one is smaller. Incomparable vectors represent concurrency in the model.

81

CPT S 427 - Detailed Learning Guide

Example:
A receiver has V = [1,0,0]. A message from process 2 arrives with T = [2,1,0]. The second component is the next
message from sender 2, but T[1] = 2 exceeds the receiver's first component 1. Hold it until the missing process-1
message is delivered and V becomes [2,0,0]. Then delivery is allowed and V becomes [2,1,0].
Quick check 17.10: For local [3,1,2], can a sender-2 message [3,2,2] be delivered?

17.11 Consensus
Key points to write:
-  Agreement: correct processes do not decide differently.
-  Validity constrains the permitted decision.
-  Termination depends on failure and timing assumptions.
In plain English: Consensus requires an allowed common decision and termination under the stated model, not
merely a chosen leader.

Explanation:
Consensus requires correct participants to decide a common value while satisfying a validity condition and
eventually terminating under the model. Agreement means no two correct processes decide differently. Validity
constrains which value may be decided. Termination is the liveness requirement.
The three-process figure shows one participant crashing and the remaining correct processes agreeing. The
synchronous algorithm distributes known values for f + 1 rounds under its crash-failure assumptions, merging
learned sets, then uses a deterministic decision rule such as the minimum. Bounded rounds make sense because the
model supplies timing assumptions and a failure bound.
In a purely asynchronous system, deterministic consensus cannot be guaranteed to terminate in every possible
execution even with one crash (the classic impossibility result). This does not say practical consensus is useless:
systems use extra assumptions, eventual timing behavior, failure detectors, or randomization. This is background
for understanding why timing assumptions appear in the slides.
Example: Replicas propose different values but must decide one allowed value. Under a synchronous crash model,
bounded rounds can propagate learned values before a deterministic decision rule is applied.
Quick check 17.11: Does leader election alone prove replicas agree on every later state update?

17.12 Byzantine agreement and the generals figures
Key points to write:
-  Arbitrary failures can create inconsistent claims.
-  Classic oral-message reasoning requires N >= 3f + 1.
-  Signatures and other model changes can change applicable bounds.
In plain English: Byzantine agreement must handle participants that tell different lies to different recipients.
Explanation:
A Byzantine participant can lie differently to different peers. With three participants and one liar in the classic
unauthenticated oral-message setting, a recipient may be unable to distinguish a dishonest commander from a
dishonest messenger. That indistinguishability is why simply taking a local majority does not solve every case.
With four participants and at most one Byzantine failure, the classic protocol can cross-check forwarded claims so
correct participants agree under its assumptions. The familiar condition is N >= 3f + 1 for that model, so f = 1

82

CPT S 427 - Detailed Learning Guide

requires at least four. Signatures and different communication assumptions change the applicable bounds; do not
apply 3f + 1 to every imaginable protocol without checking its model.
Consensus, election, mutual exclusion, and ordered multicast solve related but different problems: agree on a value,
choose a coordinator, grant exclusive access, and deliver a common message order. They can support each other,
but one label does not automatically imply all the other guarantees.
Example: For one Byzantine participant, the classic oral-message threshold requires four total participants. Three
cannot always distinguish the relevant dishonest-commander/messenger cases.
Quick check 17.12: How many participants does that model require for f = 2?

18. Bitcoin reading: every substantive section explained

Source: ssrn-3440802.pdf, the nine-page copy of Bitcoin: A Peer-to-Peer Electronic Cash System. This is a distributed-systems/security
lesson, not financial advice or a claim about investment value.

18.1 Introduction and the double-spending problem
Key points to write:
-  Digital information can be copied.
-  Signatures prove authorization rather than one unique global spend.
-  Bitcoin combines validation, propagation, work, and history selection.
In plain English: A payment system needs agreement on accepted spending history because valid signatures alone
cannot prevent conflicting spends.

Explanation:
Digital information can be copied. A digital signature can prove someone authorized a transfer, but the same owner
could sign two conflicting transfers of the same value. The problem is agreeing which spend belongs to the
accepted history without depending on one central mint.
Bitcoin combines ownership authorization, transaction validation, public propagation, proof of work, and a
chain-selection rule. These functions must be distinguished. A hash alone does not decide who owns money, and a
signature alone does not establish a unique global transaction order.
Example: Alice signs one transfer of the same value to Bob and another to Carol. Both signatures can verify; the
system still needs rules selecting a valid nonconflicting accepted history.
Quick check 18.1: Why does a valid signature alone not solve double spending?

18.2 Transactions and timestamp chains
Key points to write:
- A signature and a hash commitment serve different purposes.
- A later block commits to the earlier block's hash.
- Changing earlier data changes dependent commitments.
In plain English: Signatures authorize transfers, while linked commitments bind records to earlier accepted data.
Explanation:
The paper explains ownership through a chain of signatures authorizing transfers to later public keys. A recipient
can verify authorization, but still needs a way to detect conflicting spends.

83

CPT S 427 - Detailed Learning Guide

Hash linking binds a block to the previous block. Changing earlier data changes its digest and invalidates later
references unless those are rebuilt. A published timestamp commitment gives evidence that committed data existed
before the relevant later commitment. It is not an oracle proving an exact wall-clock creation instant.
Example: Change a transaction in block A, and A's commitment changes. Block B's old previous-hash reference
no longer matches the altered A.
Quick check 18.2: Does a timestamp commitment prove the exact wall-clock instant when an item was first created?

18.3 Proof of work and the meaning of majority
Key points to write:
-  Finding a target-satisfying header is costly on average.
- Checking a candidate is comparatively cheap.
-  Relevant majority concerns hash power/work, not account count.
In plain English: Proof of work makes accepted-history competition depend on computational work rather than
easily invented identities.

Explanation:
Miners vary candidate block-header data to find a hash satisfying a difficulty target. Finding such a hash is
computationally expensive on average, while checking a candidate is cheap. Rewriting history requires rebuilding
sufficient work on that history and competing with the continuing honest chain.
The relevant majority is hash power/work, not head count, account count, or IP addresses. Counting identities
would invite a Sybil attack in which an adversary invents many apparent participants. The paper says 'longest
chain' while explaining it as greatest proof-of-work effort; reason in terms of the valid chain with greatest
accumulated work rather than raw number of blocks under arbitrary difficulties.
The block nonce is a search field. It is not an authentication challenge like N_A or RAND and is not a secret
password. The same word nonce is used for different protocol roles; identify the role in context.
Example: Creating 10,000 extra peer identities does not create 10,000 votes of equivalent work. A miner must still
supply target-satisfying proof of work for candidate history.
Quick check 18.3: Is a block nonce the same kind of challenge as Needham-Schroeder's N_B?

18.4 Network operation and forks
Key points to write:
- Nodes validate transactions and work before accepting blocks.
-  Nearly simultaneous blocks can create a temporary fork.
-  Accepted-history changes do not authorize invalid signatures or arbitrary issuance.
In plain English: Nodes can temporarily observe different valid tips and later converge as a valid branch
accumulates more work.

Explanation:
Transactions are broadcast, nodes collect candidates, miners search for proof of work, and found blocks are
broadcast. Nodes verify transactions and proof of work before accepting a block. Building on a block expresses the
miner's selection of that history, while full nodes independently enforce validity rules.

84

CPT S 427 - Detailed Learning Guide

Two valid blocks can be found around the same time. Different nodes initially see different tips. They retain
alternatives and later converge as one valid branch accumulates greater work. Temporary forks demonstrate why
receipt of one block is not absolute finality.
An attacker with substantial work cannot simply make honest full nodes accept an invalid signature or arbitrary
extra issuance. Reorganizing valid history and violating the validation rules are different claims.
Example: Two miners announce valid next blocks almost together. Different peers initially extend different tips,
then follow the valid branch that accumulates greater work under the selection rule.
Quick check 18.4: Can greater work force an honest full node to accept a transaction violating its validation rules?

18.5 Incentives
Key points to write:
- A special block transaction supplies permitted issuance.
-  Input/output differences can fund transaction fees.
-  Incentive arguments depend on economic and protocol assumptions.
In plain English: Issuance rewards and fees compensate block production, with incentives intended to support the
accepted system.

Explanation:
The block's special issuance transaction rewards the block creator under the rules, and transaction fees add
incentives. The paper argues that incentives can encourage work supporting the accepted system. It does not prove
every participant will always find honesty preferable under all external circumstances.
For transaction value accounting, inputs supply value, outputs assign value, and the difference can be a fee. This is
distinct from the proof-of-work hash target, which controls expected mining work.
Example: Inputs total 1.00, outputs total 0.99, and the remaining 0.01 is a transaction fee under the rules. That fee
is different from the mining difficulty target.
Quick check 18.5: Does an economic incentive prove every participant will behave honestly in every circumstance?

18.6 Merkle trees and reclaiming disk space
Key points to write:
- Hash leaves and combine hashes toward a root.
- Changing a committed leaf changes its path to the root.
- An inclusion proof supplies sibling hashes, not every full transaction.
In plain English: A Merkle root commits to many items and allows compact proofs that selected items are
included.

Explanation:

85

CPT S 427 - Detailed Learning Guide

Root

H01                                         H23

H(T0)                    H(T1)                    H(T2)                    H(T3)

To prove T3 inclusion: combine H(T2), then H01, to reproduce Root.

Figure 6. A Merkle inclusion proof supplies the sibling hashes needed to recompute the committed root.

A Merkle tree hashes transactions into pairwise combinations until a root hash commits to the set/structure.
Changing a leaf changes the path to the root. A block header can commit to many transactions with one root.
To prove inclusion of one leaf among many, supply the sibling hashes along its path and the ordering needed to
recompute the root. For a balanced tree of eight leaves, a simple inclusion proof needs three sibling hashes, rather
than every other full transaction. This is an O(log N) proof-size idea.
The pruning discussion explains how commitments can remain even if some old detailed data is discarded.
Deleting data does not magically make a full historical auditor able to revalidate it without obtaining that data
again. The paper's storage estimates reflect its time and assumptions.
Example: For eight leaves in a balanced tree, a simple proof for one leaf uses three sibling hashes to reconstruct
the root.
Quick check 18.6: What does a Merkle proof directly establish?

18.7 Simplified payment verification
Key points to write:
-  Headers establish work-chain context.
- A Merkle branch links the transaction to a committed block.
-  Inclusion evidence is weaker than full independent validity checking.
In plain English: SPV checks payment-inclusion evidence using headers and a Merkle branch without
independently repeating full-node validation.

Explanation:
SPV keeps block headers and uses a Merkle branch to connect a transaction to a block in the accepted work chain.
This checks evidence of inclusion under its trust/network assumptions. It is not equivalent to fully validating every
transaction and every rule independently.
An inclusion proof answers 'is this item committed here?' It does not, by itself, answer every question about
spending validity, conflicting history, or isolation by malicious peers. The paper explicitly distinguishes the
stronger independence of a full node.

86

CPT S 427 - Detailed Learning Guide

Example: A lightweight client obtains a transaction proof and block headers. It checks the path and work context
but has not thereby revalidated every transaction and every spending rule itself.
Quick check 18.7: Is a valid inclusion proof equivalent to fully validating all rules of the containing history?

18.8 Combining and splitting value
Key points to write:
-  Inputs supply earlier spendable value.
-  Outputs assign value to new spending conditions.
- Change is an explicit output rather than an invisible leftover input balance.
In plain English: Multiple inputs and outputs let one transaction combine value and create payment, change, and
fees.

Explanation:
Transactions can have multiple inputs and outputs. If inputs total 1.00 units, one output can pay 0.60, another return
0.39 as change, and the remaining 0.01 act as a fee. A change output is a normal output whose recipient is
controlled by the sender, not a leftover implicit balance stored in the same input.
The paper's common two-output explanation is an illustration, not an absolute maximum number of outputs
allowed by the model. Combining earlier outputs in one transaction does not require bundling complete standalone
copies of every ancestor transaction inside it.
Example: From inputs totaling 1.00, send 0.60 to a recipient, 0.39 back as change, and leave 0.01 as a fee.
Quick check 18.8: If the sender needs change, where does that value go in this model?

18.9 Privacy
Key points to write:
-  Pseudonymity is not guaranteed anonymity.
-  Address/key reuse and outside information can link activity.
-  Multi-input transactions can reveal ownership relationships.
In plain English: A public ledger can hide immediate real-world identity while still exposing linkable transaction
relationships.

Explanation:
The ledger is public, while public keys/addresses do not inherently spell out a human identity. That is
pseudonymity, not guaranteed anonymity. Reusing identifiers, combining inputs, and connecting activity to outside
information can link transactions to people.
Using fresh keys can reduce some linkage, but it does not eliminate transaction-graph analysis. Transparency of
transaction history and privacy of real-world identity are separate properties.
Example: A publicly known address receives funds and later participates in a transaction with other inputs.
Observers may use that link to infer more activity associated with the owner.
Quick check 18.9: Does generating a new address make every transaction impossible to connect to earlier activity?

87

CPT S 427 - Detailed Learning Guide

18.10 Attacker catch-up calculations
Key points to write:
-  For a fixed deficit and q < p, catch-up chance is (q/p)^z.
- The paper's waiting calculation models hidden progress with a Poisson approximation.
-  Results depend on stated assumptions, not a universal guarantee.
In plain English: Confirmation confidence is probabilistic under a work-share model, and hidden attacker progress
changes the calculation.

Explanation:
Let p be honest hash-power share, q attacker share, and z the current block deficit in the simplified random-walk
model. If q < p, the chance of eventually catching up from that fixed deficit is (q/p)^z. If q >= p, that model gives
eventual catch-up probability 1 given unbounded opportunity.
For q = 0.1 and p = 0.9, a fixed deficit of 3 gives (1/9)^3, about 0.00137 or 0.137%. This is not the same as the
paper's fuller confirmation-wait calculation. During the recipient's wait, the attacker also mines privately and may
not be z blocks behind when the wait ends.
The paper approximates that hidden progress by a Poisson distribution with mean lambda = zq/p. It weights each
possible attacker progress by the chance of catching up from the remaining deficit. For q < p the rearranged
expression is:
P = 1 - sum(k = 0 to z) [ exp(-lambda) lambda^k / k! x (1 - (q/p)^(z-k)) ].
Its q = 0.1, z = 6 table entry is about 0.0002428, or 0.02428%, under that model. Do not call that a universal
real-world risk estimate. It rests on assumptions about work shares, propagation, attack behavior, and timing.
Example: With q = 0.1 and p = 0.9, a fixed deficit of three gives (1/9)^3, about 0.137%. The fuller waiting model
is different because the attacker also mines during the wait.
Quick check 18.10: Why is the fixed-deficit expression not identical to the full confirmation-wait expression?

18.11 Conclusion and the connection to coordination
Key points to write:
- Tampering is detectable and costly to sustain under the model.
-  Validation and chain selection remain separate.
- Unknown membership and work competition differ from fixed-membership classical agreement.
In plain English: Bitcoin links cryptographic authorization with work-based history selection, yielding growing
rather than absolute confirmation confidence.

Explanation:
The paper's design connects cryptographic authorization, public ordering, work-based resistance to invented
identities, and economic incentives. It provides probabilistic confidence that grows with subsequent work under its
assumptions. It is tamper-resistant because history changes are detectable and expensive to sustain, not because a
file is physically impossible to edit.
This differs from fixed-membership classical agreement protocols. The system admits unknown participants and
uses work as a resource. Its tradeoffs include energy/work cost, delayed confidence, temporary forks, and a public
transaction graph.

88

CPT S 427 - Detailed Learning Guide

21. Worked practice: apply the ideas

Try each problem before reading its solution. The goal is to explain your steps, including units and assumptions.

Problem 1: frequency, period, wavelength
A carrier is 900 MHz. What is its period and approximate free-space wavelength?
Solution: f = 9 x 10^8 Hz. T = 1/f = 1.11 x 10^-9 s, about 1.11 ns. Wavelength = (3 x 10^8)/(9 x 10^8) = 0.333 m.
Period is a time; wavelength is a distance.

Problem 2: Nyquist
A noiseless 4 kHz channel uses 8 levels. Find its ideal maximum rate.
Solution: log2(8) = 3 bits per symbol. C = 2 x 4,000 x 3 = 24,000 bps. This uses a noiseless model and is not a
real-world guarantee.

Problem 3: Shannon
A 2 MHz channel has 30 dB SNR. Find the capacity expression and approximate answer.
Solution: SNR = 10^(30/10) = 1,000. C = 2,000,000 log2(1,001), about 19.93 Mbps. Using 30 directly would be
the principal error.

Problem 4: symbol levels
You want 48 kbps on an ideal noiseless 4 kHz channel. How many levels does Nyquist require?
Solution: log2(M) = 48,000/(2 x 4,000) = 6. Thus M = 64. A noisy implementation would need a separate
feasibility check.

Problem 5: pipeline completion
Twelve equal packets of 1,000 bits cross four equal 1 Mbps store-and-forward links with no propagation/queueing
time. Find completion time.
Solution: (12 + 4 - 1) x 1,000/1,000,000 = 0.015 s = 15 ms. The first packet fills the four-link path, while later
packets follow in a pipeline.

Problem 6: packet overhead
A packet has a 900-byte payload and 100-byte header. What fraction is payload?
Solution: 900/(900 + 100) = 90%. This is payload efficiency for that packet, before considering ACKs,
retransmission, and other-layer overhead.

Problem 7: chips
A DSSS system sends 16 chips per bit at 25 kbps. What is the chip rate?
Solution: 16 x 25,000 = 400,000 chips/s. The data rate is still 25,000 bits/s before other coding/overhead
assumptions.

93

CPT S 427 - Detailed Learning Guide

Problem 8: fading classification
Channel response stays similar for 20 ms, symbols last 10 microseconds, signal bandwidth is 10 MHz, and
coherence bandwidth is 1 MHz. Classify it.
Solution: Slow relative to symbol time because 20 ms is much longer than 10 microseconds. Frequency-selective
because the signal spans a much wider range than the coherence bandwidth. The time and frequency classifications
are independent.

Problem 9: Wi-Fi priorities
Why does an ACK sent after SIFS take precedence over a fresh contender using DIFS?
Solution: SIFS is shorter, so the expected response can begin before the new contender completes its required idle
interval. This keeps a frame exchange together under the MAC rules.

Problem 10: lost reply
A server increments a counter and its reply is lost. What goes wrong with blind retry, and what state helps?
Solution: A retry can increment twice. A stable request ID and retained outcome allow the server to recognize the
retry and resend the original outcome. Crash recovery must keep the operation's effect and duplicate state
consistent.

Problem 11: choose a communication abstraction
A hundred workers process file-scan tasks. Every task should normally go to one worker, and producers should
continue while workers are offline.
Solution: A durable message queue with competing consumers is a natural fit. Durable storage supports different
lifetimes. Acknowledgments/redelivery protect against worker failure, while idempotent processing or durable
task-effect tracking handles retries.

Problem 12: separate security properties
Someone appends an ordinary SHA digest to a plaintext message. An attacker can replace both. Is origin
authenticated?
Solution: No. Anyone can compute a digest of a replacement. A keyed MAC or signature can provide the
appropriate origin/integrity property under its key/trust assumptions. Encryption is additionally needed if secrecy is
required.

Problem 13: nonce meaning
In Needham-Schroeder, what does N_A establish and what does N_B establish?
Solution: N_A binds the server's response to Alice's current request. Bob's N_B challenge checks current
possession of the session key. Neither by itself proves the ticket is newly issued to Bob in the original
compromised-old-key attack.

Problem 14: RSA arithmetic
For p = 13, q = 17, e = 77, d = 5, verify the relationship and decrypt c = 32.

94

CPT S 427 - Detailed Learning Guide

Solution: n = 221, phi = 192, and ed = 385 = 1 mod 192. 32^2 mod 221 = 140; 32^4 mod 221 = 152; 32^5 mod 221
= 152 x 32 mod 221 = 2.

Problem 15: DNS cache effects
A DNS record changes while a resolver has 300 seconds remaining on an allowed cached copy. Must every client
immediately get the new address?
Solution: No. An unexpired cache can continue using the old answer according to its cache rules. DNS naming
changes do not instantly rewrite every cache.

Problem 16: Ricart-Agrawala cost
There are six healthy members. How many request/reply messages support one entry under the simple algorithm?
Solution: 2 x (6 - 1) = 10. Five requests and five replies. This is not counting unrelated traffic or recovery work.

Problem 17: ordering
One user posts 'meeting at 2'; another reads it and replies 'I can attend.' Why is FIFO alone insufficient if they are
different senders?
Solution: FIFO preserves each sender's own sequence, but does not require the first sender's post to precede the
second sender's dependent reply. Causal ordering captures that cross-sender dependency.

Problem 18: vector delivery
A receiver has [3,1,2]. A message from sender 2 has timestamp [3,2,2]. Is it deliverable? What if it has [4,2,2]?
Solution: [3,2,2] is deliverable: sender 2 is next (2 = 1 + 1), and other dependencies are satisfied. [4,2,2] must wait
for the receiver's sender-1 count to reach at least 4.

Problem 19: Byzantine threshold
How many participants are needed to tolerate two Byzantine processes in the classic oral-message model
described?
Solution: N >= 3f + 1 = 7. State the model; signatures or other assumptions can change the threshold.

Problem 20: Bitcoin inclusion versus validity
Does a Merkle proof alone establish that a transaction's spender was authorized and that no conflicting spend exists
in the relevant accepted history?
Solution: No. It demonstrates inclusion relative to a committed root. Full validity and accepted-history reasoning
require additional validation and consensus/chain context.

95

CPT S 427 - Detailed Learning Guide

22. Answers to the topic checks

Try the question before reading its answer. These answers are concise checks; use the full numbered topic if you
need the reasoning.

1. Wireless communication and the course's overall structure
1.1: The receiver must infer bits from a weakened or corrupted physical signal.
1.2: No. A range example does not change the technology's architectural category.
1.3: A sensor measures; an actuator changes the physical environment.
1.4: No. Interference resistance and sender authentication are separate properties.
1.5: No. Unlicensed use still has applicable technical and regulatory limits.

2. Signals, bandwidth, and channel capacity
2.1: Yes. Modulation maps digital symbols onto properties of the waveform.
2.2: It halves because wavelength and frequency are inversely related.
2.3: 2 MHz: subtract the lower edge from the upper edge.
2.4: Three, because log2(8) = 3.
2.5: 24,000 bps: 2 x 4,000 x log2(8).
2.6: 1,000, obtained from 10^(30/10).
2.7: 24 is the decibel value; the formula requires its linear ratio.
2.8: No. It must still make sufficiently accurate symbol decisions.
2.9: Synchronous TDM, when that source has no data for its slot.

3. Networks, switching, delay, and quality of service
3.1: Not ordinarily. Its forwarding role can use lower-layer control information.
3.2: The resource stays reserved even when the connection sends no useful data.
3.3: Idle senders do not continuously reserve all the capacity they might later need.
3.4: No. It establishes a logical path while packets may share physical resources.
3.5: No. It shortens transmission time, not physical travel time.
3.6: Fixed headers become a large fraction of traffic and can outweigh pipelining gains.
3.7: It prevents accepting more guaranteed traffic than the system can support.

4. Protocol layers and internetworking
4.1: Semantics: the agreed meaning of the acknowledgment.
4.2: Transport, layer 4.
4.3: No. Application data can be split across segments or combined within transport processing.
4.4: No. It identifies the next local-link hop, not the distant service interface.

96

CPT S 427 - Detailed Learning Guide

4.5: No. Reachability controls do not repair the application's unsafe behavior.
4.6: That neighbor's route is authoritative for your existing path; ignoring bad news leaves stale state.
4.7: No. They serve different routing roles at different encapsulation levels.
4.8: No. Address translation supplies no such authentication proof.
4.9: No. HTTP is an application protocol using network infrastructure.

5. Propagation, antennas, fading, and interference
5.1: Atmospheric refraction can bend the propagation path.
5.2: Diffraction.
5.3: Its strongest transmission/reception is concentrated in a narrower angular region.
5.4: Yes. Nonlinear interaction generates additional frequency components.
5.5: No. Copies can also combine within one symbol and change its apparent strength.
5.6: Fast versus slow fading.
5.7: No. Useful streams and throughput depend on channel conditions and system overhead.

6. OFDM, spread spectrum, and multiple access
6.1: It allocates different time/frequency resources or subcarrier subsets to different users.
6.2: It may listen on the wrong channel and fail to recover the transmission.
6.3: 400 kchips/s.
6.4: No. Scheduling and confidentiality are separate functions.
6.5: A system can use both multicarrier signaling and multiple antennas.

7. Wi-Fi: architecture, access, frames, performance, and security
7.1: No. Names can be copied; trust needs appropriate authentication.
7.2: The MAC mechanism, with support from physical carrier sensing.
7.3: A reassociation request.
7.4: Noise, fading, interference, or a lost ACK can produce the same symptom.
7.5: The expected response finishes its shorter required idle interval first.
7.6: A CRC is unkeyed, so an attacker can recompute it after changing the content.
7.7: 802.11ax.
7.8: Error and retransmission costs can outweigh some saved overhead.
7.9: No. A network name is not secret key material.
7.10: No. Applicable password-guessing attacks can still test weak candidates.
7.11: Actual configurations, supported features, and operating conditions differ.

97

CPT S 427 - Detailed Learning Guide

8. Bluetooth, IEEE 802.15, and ZigBee
8.1: Battery use, sleep behavior, range, cost, and message frequency also determine fitness.
8.2: A layer provides mechanisms; a profile specifies their use for an interoperable purpose.
8.3: No. Shared location alone does not create common coordination or membership.
8.4: No. Timing, roles, and access scheduling still govern communication.
8.5: A missing ACK does not prove the original data was never received.
8.6: No. Bucket capacity b caps stored tokens.
8.7: Support for both the relevant LE and BR/EDR protocol/radio families.
8.8: No. The family contains distinct standards and application tradeoffs.
8.9: No. Its end-device role does not include routing other devices' traffic.
8.10: Discovering a candidate network.

9. GSM: identity, authentication, ciphering, and the SIM
9.1: No. IMSI identifies the subscription; the telephone number serves a different naming purpose.
9.2: No. Confidentiality requires applicable ciphering or other encryption.
9.3: The network must know which subscriber that temporary value represents in its allocation context.
9.4: SRES is a computed response; the protocol does not simply transmit the long-term secret.
9.5: A8.
9.6: No. The network and subscriber must each receive the required evidence for mutual authentication.
9.7: An exposed or incorrectly installed key defeats the protocol's assumption that only authorized parties know it.
9.8: No. Time separation alone is not encryption.

10. Distributed systems: what makes them different
10.1: Loss, delay, and network disconnection can also prevent a reply.
10.2: No. Compatible communication/interfaces can bridge heterogeneous systems.
10.3: Location transparency.
10.4: No. Interoperable interfaces and access permissions are different concerns.

11. Distributed architectures and fundamental models
11.1: No. State, routing, recovery, and failure-handling rules must support that behavior.
11.2: No. The role is defined by the particular interaction.
11.3: Yes. Layering does not require a separate machine for each layer.
11.4: No. Naming and discovery do not substitute for appropriate identity verification.
11.5: No. A causal relationship requires an appropriate ordering path in the model.
11.6: The faulty participant can keep acting and send arbitrary or contradictory messages.
11.7: It cannot by itself prevent that endpoint from misusing data it legitimately decrypts.

98

CPT S 427 - Detailed Learning Guide

12. Remote invocation: request/reply, RPC, and RMI
12.1: They associate each reply with its correct original invocation.
12.2: No. The acknowledgment itself can be lost, and durable effect/state handling still matters.
12.3: Whether the operation failed to execute or executed without its result reaching the client.
12.4: No. It limits execution duplication; it does not guarantee completion or result delivery.
12.5: The same transmitted bytes otherwise might be interpreted as different values or structures.
12.6: No. It supplies a reference for further remote interactions.
12.7: The relevant remote object reference/binding used for communication.

13. Indirect communication: groups, pub/sub, queues, DSM, and tuples
13.1: Time uncoupling, supported by appropriate retention/durability.
13.2: It does not specify who counts as a member through joins, failures, and view changes.
13.3: Not in the pub/sub abstraction; the event infrastructure handles matching and delivery.
13.4: A matching event and subscription must reach a common suitable matching location.
13.5: No. Replay/retention behavior depends on the defined service and configuration.
13.6: No. Acceptance, delivery, processing, and acknowledgment can be different milestones.
13.7: The destination, such as a topic or queue.
13.8: The consistency model must define ordering, propagation, and synchronization behavior.
13.9: take, according to the tuple service's atomic-removal semantics.
13.10: Removal changes shared state and must prevent incompatible concurrent selections across replicas.
13.11: Publish-subscribe with the relevant subscriptions and delivery guarantees.

14. Web services: SOAP, WSDL, UDDI, and composition
14.1: No. Representation, transmission, and cryptographic protection are separate functions.
14.2: No. HTTP framing/metadata and the SOAP envelope have distinct header structures.
14.3: No. It describes the interface and related binding/location information.
14.4: No. A fault communicates an error; silence leaves failure and execution uncertain.
14.5: UDDI supports discovery/registry metadata; SOAP structures service messages.
14.6: In the service implementation, rather than inside the client proxy.
14.7: Yes. Base64 decoding is a representation conversion, not decryption.
14.8: It can create a second booking unless request/effect handling suppresses unintended duplicates.

15. Cryptography and authentication protocols
15.1: Freshness or replay protection, supplied by appropriate protocol rules.
15.2: It may belong to an attacker rather than the intended identity.
15.3: No. Confidentiality requires applicable encryption.

99

CPT S 427 - Detailed Learning Guide

15.4: IV secrecy is not generally the key assumption; correct scheme-specific IV/nonce requirements matter.
15.5: Mode, nonce handling, encoding/padding, integrity, key handling, and implementation details remain necessary.
15.6: 77 x 5 = 385 = 2 x 192 + 1, so ed is congruent to 1 modulo 192.
15.7: No. Signature consistency does not establish that the verifier trusts the signer.
15.8: It proves possession of that key now, not the key's age or issuance freshness.
15.9: No. They address different recipients and stages of the exchange.
15.10: No. Server channel authentication and application user login are distinct.
15.11: Security also depends on composition, nonces, authentication, replay rules, and implementation.

16. Naming services: URLs, DNS, GNS, and X.500
16.1: No. The application interprets the path and can generate a dynamic response.
16.2: The querying client/resolver, rather than asking the first server to recurse.
16.3: No. Allowed cached information may remain in use until expiration or appropriate refresh.
16.4: No. It ranks candidate mail exchangers.
16.5: The path encodes the old hierarchy and may stop naming the intended entity after reorganization.
16.6: It contains multiple descriptive identity/contact attributes rather than just an IPv4 address binding.

17. Coordination, ordering, election, and consensus
17.1: It can avoid prohibited actions while failing liveness; both properties need separate analysis.
17.2: Loss can stop progress; duplication can break exclusive access.
17.3: No. Happened-before implies increasing Lamport time, but the converse does not hold.
17.4: The requester may never collect the required N - 1 replies.
17.5: Requesters can each hold partial votes and wait on one another without a deadlock-resolution mechanism.
17.6: No. Candidate priority and the eligible live processes determine the outcome.
17.7: No. Ordering/dependency conditions can require buffering first.
17.8: They have different senders; per-sender order alone does not capture the cross-sender dependency.
17.9: An earlier-priority message may remain ahead of it, so premature delivery could create inconsistent order.
17.10: Yes. It is next from sender 2, and all other dependency counts are already satisfied.
17.11: No. A chosen coordinator and a consistently decided value are different guarantees.
17.12: At least seven, from 3 x 2 + 1.

18. Bitcoin reading: every substantive section explained
18.1: The owner can sign conflicting transfers; verification alone does not establish their accepted order.
18.2: No. It supports an existence/order commitment in its protocol context, not an exact creation-time oracle.
18.3: No. Here it is a search field varied to find a valid proof-of-work hash.
18.4: No. Work-based selection operates among histories satisfying the enforced validity rules.

100

CPT S 427 - Detailed Learning Guide

18.5: No. Incentive reasoning has assumptions and does not eliminate every external motivation.
18.6: Inclusion relative to a particular committed root, assuming the hash construction's security properties.
18.7: No. Inclusion and full validity are different claims.
18.8: Into a new output controlled by the sender under the transaction's rules.
18.9: No. Graph structure, combined inputs, timing, and outside information can preserve linkage.
18.10: The attacker may already have made hidden progress while honest confirmations accumulated.
18.11: Files can be edited; verification and history competition determine whether those edits are accepted.

19. Reading your four Wireshark screenshots
19.1: No. The capture interface can expose a logical networking representation.
19.2: No. Validation settings, capture location, and offload can affect that status.
19.3: No. ICMP is carried directly in IP; UDP port 53 belongs to the displayed DNS example.
19.4: No. TCP flags and HTTP status codes describe different protocol behavior.

101

CPT S 427 - Detailed Learning Guide

23. Slide coverage checklist

Ranges below refer to the slide position inside the uploaded deck, including title slides. Every slide in each distinct
deck is assigned. Title/copyright slides introduce the associated lesson rather than requiring separate technical
memorization.

Ch1-1.pptx: 17 slides
1-9: introduction, history, generations, impact, mobile devices, and IoT (1.1-1.3). 10-13: channel difficulties,
countermeasures, and standards/regulation (1.4-1.5). 14-17: reference models, layers, protocol-unit vocabulary, and
takeaways (1.5, 4.1-4.3).

Ch2 (2).pptx: 46 slides
1-10: electromagnetic signals, analog/digital/periodic waveforms, amplitude/frequency/phase/period/wavelength,
and time/distance views (2.1-2.2). 11-17: spectrum, harmonics, bandwidth, waveform distortion, and rate
implications (2.3-2.4). 18-25: data/signal combinations, transmission, amplification, and regeneration (2.1, 2.8).
26-33: capacity, SNR, Nyquist, Shannon, and worked example (2.5-2.7). 34-40: guided/unguided media,
microwave, satellites, broadcast radio, spectrum categories (2.9). 41-46: multiplexing, FDM, TDM, synchronous
TDM (2.9, 6.4).

03 - Communications Networks (1).pptx: 34 slides
1-11: LAN/MAN/WAN, stations, switching nodes, and network structure (3.1). 12-17: circuits,
setup/transfer/teardown, telephone-network components (3.2). 18-24: packets, datagrams, advantages, jitter, and
limitations (3.3-3.4). 25-27: virtual circuits (3.4). 28-30: packet-size/pipeline example (3.5-3.6). 31-34: QoS
requirements, provisioning, and switching event timing (3.5, 3.7).

Ch 4.pptx: 28 slides
1-6: protocol architectures, syntax/semantics/timing, TCP/IP, encapsulation (4.1-4.3). 7-10: host/router figures and
PDUs (4.3-4.4). 11-15: OSI comparison and application protocols (4.2, 4.9). 16-21: internetworking, heterogeneous
networks, routers versus bridges (4.5, 4.7). 22-28: sender/router/receiver traces and recap (4.3-4.5).

Ch 5 (1).pptx: 41 slides
1-4: spectrum regulation and access schemes (1.5, 6.4). 5-10: ground, sky, line-of-sight, and propagation
mechanisms (5.1-5.2). 11-13: antennas and patterns (5.3). 14-18: attenuation/noise/other impairments (5.4). 19-22:
multipath, ISI, fading classifications (5.5-5.6). 23-25: correction and MIMO (5.7). 26-31: OFDM and orthogonality
(6.1). 32-40: spread-spectrum models, FHSS, and DSSS (6.2-6.3). 41: CDMA (6.4).

102

CPT S 427 - Detailed Learning Guide

08 - CHAP11 (1).pptx: 65 slides
1-10: single/multiple-cell WLANs, ad hoc networking, uses, requirements, Kiviat figure (7.1-7.2). 11-17:
PHY/MAC/LLC architecture and responsibilities (7.2). 18-22: framing and LLC services (7.2, 7.6). 23-25:
standards and interoperability, including old amendment table (7.7, 7.11). 26-30: BSS/ESS/DS,
distribution/integration, mobility, association (7.1, 7.3). 31-40: reliability, DCF/PCF, backoff, IFS, timing
(7.4-7.5). 41-48: frame format, flags, control/data/management subtypes (7.6). 49: legacy authentication (7.3, 7.9).
50-55: PHY standards a/b/g/n and physical framing/channel diagrams (7.2, 7.7). 56-57: aggregation (7.8). 58-62:
ac/ad, channels, enhanced RTS/CTS, performance mechanisms (7.5, 7.7). 63-65: WLAN security, 802.11i
elements/phases (7.9-7.10). The second CHAP11 copy contains the same 65 slides and is not extra content.

09 - CHAP12.pptx: 53 slides
1-7: WPAN/IoT, Bluetooth applications, core/profile specifications (8.1-8.2). 8-11: protocol stack and profiles
(8.2). 12-14: piconet/scatternet/network configurations (8.3). 15-20: power classes, hopping, TDD/TDMA,
multislot traffic (8.4). 21: SCO/ACL/eSCO (8.4). 22-29: packets, codes, header/payload fields, FEC,
ARQ/retransmission (8.5). 30-33: logical channels, link manager, L2CAP (8.2, 8.6). 34-35: flow
specification/token bucket (8.6). 36-38: high-speed and low-energy Bluetooth (8.7). 39-46: IEEE 802.15
architecture, high/low rate options, UWB, amendments (8.8). 47-53: ZigBee architecture, roles, network structures,
alliance/profiles (8.9-8.10).

Chapter 1 slides.ppt: 9 slides
1-2: characterization and application domains (10.1-10.2). 3: financial trading figure (10.2). 4-6: Internet, mobile
devices, and cloud (10.2). 7: historical growth and scaling motivation (10.4). 8: transparency definitions (10.3). 9:
web browsers, servers, and URLs (10.4, 16.1).

Chapter 2 slides.ppt: 21 slides
1-3: architectural generations, entities, paradigms (11.1, 11.4). 4-8: client/server, peers, multiple servers, proxies,
historical applets (11.2-11.3). 9-12: software layers, two/three-tier, AJAX, thin clients (11.3). 13-14: web services
and middleware categories (11.4). 15-16: event timelines, processes, channels/buffers (11.5). 17-18: failure classes
and timing failures (11.6). 19-21: principals, threat model, secure channels (11.7).

13 - Chapter 3 slides.ppt: 26 slides
1-7: networking, performance, layers, encapsulation, OSI, internetworking (3.5, 4.1-4.3). 8-10: routes, routing
tables, RIP pseudocode (4.6). 11-14: campus subnets, tunneling, TCP/IP, Ethernet encapsulation (4.3-4.5, 4.7).
15-17: programmer's view, addressing, historical address classes (4.4, 4.7). 18-20: IPv4/NAT/IPv6 headers
(4.7-4.8). 21: Mobile IP (4.8). 22: firewall configurations (4.8). 23-25: IEEE standards, historical Ethernet
speeds/ranges, WLAN configuration (4.9, 7.1). 26: Bluetooth frame structure (8.5).

14 - Chapter 5 slides (1).ppt: 22 slides
1-5: middleware/request-reply and message fields (12.1). 6: R/RR/RRA exchanges (12.2). 7-8: HTTP request/reply
(12.7). 9: CORBA IDL (12.5). 10: call semantics (12.3-12.4). 11-12: stubs and XDR file interface (12.5). 13-16:
remote/local invocation, objects, instantiation, proxy/skeleton (12.6). 17-22: Shape interfaces, naming,
server/servant/client, RMI classes (12.6-12.7).

103

CPT S 427 - Detailed Learning Guide

15 - Chapter 6 slides.ppt: 29 slides
1-2: indirect communication and coupling (13.1). 3-7: groups, membership, JGroups/alarm code (13.2). 8-11:
dealing-room example, pub/sub, broker architectures (13.3). 12-14: filtering/rendezvous and example-system table
(13.4-13.5). 15-19: queues, queue-manager network, JMS model and alarm code (13.6-13.7). 20: DSM (13.8). 21:
tuple abstraction (13.9). 22-24: replicated operations and partitioning (13.10). 25-28: JavaSpaces API and alarm
tuples/producer/consumer (13.9). 29: comparative summary (13.11).

17 - Chapter 9 slides.ppt: 20 slides
1-3: infrastructure and service composition (14.1, 14.8). 4-7: SOAP envelope, exchange request/reply, HTTP
POST (14.2). 8-10: Java interface, implementation, client (14.6). 11-15: WSDL descriptions, input/output, patterns,
binding/endpoint (14.3-14.4). 16: UDDI structures (14.5). 17-18: XML signature/encryption algorithm roles (14.7).
19-20: travel-agent workflow and historical AWS examples (14.8). The second Chapter 9 copy contains the same
20 slides.

18 - Chapter 11 slides.ppt: 23 slides
1-3: security roles/notation (15.1). 4-5: certificates and trust chain (15.7). 6-7: CBC and stream cipher (15.4). 8-10:
TEA encryption/decryption/file wrapper (15.5). 11-12: RSA example (15.6). 13-14: signatures and shared-secret
authentication (15.2-15.3). 15-16: X.509 and historical performance comparison (15.7). 17: Needham-Schroeder
(15.8). 18: Kerberos (15.9). 19-22: SSL stack, historical TLS handshake/options/record process (15.10). 23: RC4 in
WEP (15.11).

19 - Chapter 13 slides.ppt: 13 slides
1-2: names and URL naming domains (16.1). 3-4: iterative/recursive/server-controlled navigation (16.2). 5-7: DNS
hierarchy, resource records, zone data (16.3-16.4). 8-10: GNS identity/value tree, merging, restructuring (16.5).
11-13: X.500 architecture, directory tree, attribute entry (16.6).

20 - Chapter 15 slides.ppt: 20 slides
1-2: coordination and partition (17.1). 3-4: central/token-ring exclusion (17.2). 5-6: Ricart-Agrawala
algorithm/trace (17.3-17.4). 7: Maekawa voting (17.5). 8-9: ring/bully elections (17.6). 10-11: reliable multicast
and hold-back queues (17.7). 12-13: FIFO/causal/total order and bulletin board (17.8). 14-15: sequencer/ISIS
ordering (17.9). 16: vector timestamp causal delivery (17.10). 17-18: consensus and synchronous rounds (17.11).
19-20: three/four Byzantine generals (17.12).

Additional files
gsm-1.pdf: pages 1-3 motivation, architecture, threats (9.1-9.2); 4-7 temporary
identities/authentication/network-authentication limitation (9.3-9.6); 8-9 ciphering/SIM (9.5, 9.7); 10-12 SIM
properties, PIN/PUK, AuC (9.7); 13-15 generation/provisioning/key-management tradeoffs (9.7); 15-17
glossary/references (9.1-9.8). ssrn-3440802.pdf: all 12 substantive paper sections plus reference page are accounted
for in lesson 18; references are supporting sources, not an additional algorithm. Midterm review: all 22 items are
explained in lesson 20. All four packet screenshots are explained in lesson 19.

104

CPT S 427 - Detailed Learning Guide

24. What to put in your notes

Start with each topic's three key points. Add its short definition and the example or diagram that makes it
understandable to you. Keep essential assumptions next to a formula or algorithm so you do not apply it in the
wrong setting.
For formulas: variables, units, assumptions, substituted values, answer, and reasonableness check. For protocols:
participants, messages, keys, and the purpose of each step. For algorithms: state, message types, decision rule,
safety argument, and the failure that can block progress.
When two ideas seem similar, write the distinction explicitly. The most reusable pairs here are
frequency/bandwidth, discovery/authentication, encryption/integrity, possession/freshness, arrival/delivery,
name/address, and safety/liveness.
Use the quick check after the topic, then return to the example if your explanation is incomplete. For broader
practice, work section 21 without looking at each solution first. The source coverage checklist remains in section
23.

105

CPT S 427 - Detailed Learning Guide

Verification references for clarifications

The uploaded slides and readings are the primary course sources, indexed above. These additional sources verify
specific distinctions. They are not extra assigned readings unless your instructor says so.

[V1] Bluetooth SIG, Bluetooth technology overview. Confirms BR/EDR 79 x 1 MHz channels and LE 40 x 2 MHz channels.
[online resource — see original Canvas]

[V2] RFC 8017, PKCS #1: RSA Cryptography Specifications Version 2.2. Separates encryption schemes such as RSAES-OAEP from
signature schemes such as RSASSA-PSS. [online resource — see original Canvas]

[V3] ENS Paris-Saclay LSV, Security Protocols Open Repository: Denning-Sacco shared key, with a link to the Needham-Schroeder
symmetric protocol and its freshness problem. [online resource — see original Canvas]

[V4] RFC 8446, TLS 1.3, especially section 1.2 for the changes relative to older TLS behavior. Used here to verify the contrast with the
historical slide diagram, not to claim this RFC is the latest revision of every TLS specification.
[online resource — see original Canvas]

[V5] RFC 6733, Diameter Base Protocol, sections 2.2 and 13. TLS/TCP and DTLS/SCTP are specified security transports and IPsec is
also permitted. [online resource — see original Canvas]

[V6] ETSI TS 123 003 V4.1.0, section 2.4, Structure of TMSI. Specifies four octets.
[online resource — see original Canvas]

[V7] Bluetooth SIG, Core Specification 5.4, BR/EDR controller, Radio Specification, table 3.1. Defines transmitter power classes.
[online resource — see original Canvas]

106
