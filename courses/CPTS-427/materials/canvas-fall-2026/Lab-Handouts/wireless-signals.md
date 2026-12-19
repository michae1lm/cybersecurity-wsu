# Wireless signals

Source attachment: `wireless_9_9.pdf`. Text transcription; images, capture files and private links are omitted.

Chapter 5 In-Class Activity: Wireless Signals in the Real World

Part 1

1. Distance and Signal Strength

You move farther away from a Wi-Fi access point. What do you expect to happen to
the received signal strength? Why?

2. Obstacles

Two students are the same distance from the access point, but one is behind a wall.
Would you necessarily expect them to receive the same signal strength? Why or why
not?

3. Wireless Propagation

Your Wi-Fi signal suddenly becomes weaker even though you have not moved very far.
Give two wireless propagation effects from the slides that could explain this.

4. Multipath Propagation

A wireless signal can reach a receiver using more than one path.

For example:

Direct: AP →→→Laptop

Reflected: AP →Wall →Laptop

What could happen when these copies arrive at the laptop at different phases?

5. Challenge Question

The slides mention that multipath can cause rapid signal fluctuations over only a few
centimeters.

Why might moving your laptop only 10–20 cm sometimes improve the received signal?

1

Part 2: Wi-Fi Network Analysis

Goal: Examine real wireless networks around you and connect what you observe to the
wireless concepts discussed in Chapter 5.

Step 1: Scan Nearby Wi-Fi Networks

Windows:
Open Command Prompt and run:

netsh wlan show networks mode=bssid

macOS:
Hold the Option () key and click the Wi-Fi icon in the menu bar to view wireless
network information.

Step 2: Choose Three Nearby Access Points

Choose three nearby wireless access points and record their information.

Access Point  Channel  Signal  Radio Type
1
2
3

Step 3: Analyze the Spectrum

6. Are any of the access points using the same or nearby channels? What problem could
this cause?

7. Which access point has the strongest signal? Does having the strongest signal neces-
sarily mean it will provide the best connection? Why or why not?

Step 4: Investigate Your Own Wi-Fi Connection

Windows:
In Command Prompt, run:

netsh wlan show interfaces

Find and record the following information:

2

Property     Your Result
Channel
Signal Strength
Receive Rate
Transmit Rate

8. Challenge: Based on Chapter 5, name two factors other than distance that could
cause your actual wireless performance to be worse than expected.

3
