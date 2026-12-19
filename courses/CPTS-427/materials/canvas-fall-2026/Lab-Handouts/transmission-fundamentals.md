# Transmission fundamentals

Source attachment: `wireless (3)-1.pdf`. Text transcription; images, capture files and private links are omitted.

Chapter 2: Transmission Fundamentals

Question Set

Question 1: Decode the Chaos – Signal Tradeoff Game

Scenario: You are designing a network for a new smart home system in a very noisy
environment with electromagnetic interference. You must choose between:

(a) Increasing bandwidth to support higher data rates.

(b) Increasing the number of signal levels to pack more data into the same bandwidth.

Task: Which option would you choose and why?  Pitch it to the company’s CTO with
justification.

Question 2: Match the Signal – Data Pair Puzzle

Task: Match each communication method with the correct signal/data combination:

A. Landline telephone

B. Voice over IP

C. Email over dial-up

D. USB flash drive

Options:

1. Analog Data, Analog Signal

2. Analog Data, Digital Signal

3. Digital Data, Analog Signal

4. Digital Data, Digital Signal

Question 3: Can Too Many Signal Levels Be a Cybersecurity Risk?

Prompt: In high-security environments, why might increasing the number of signal levels
(M) in digital transmission, per Nyquist’s formula C = 2B log2 M, introduce security or
reliability concerns?

1

Question 5: Safer

Prompt: Compare analog vs. digital signal transmission. Which is more secure for trans-
mitting login credentials? Why?

Question 6

A communication channel has:

B = 3 MHz,   SNR = 30 dB.

1) Using Nyquist’s formula CN = 2B log2 M, compute the maximum data rate if:

a) M = 2 (binary signaling),

b) M = 16.

2) Using Shannon’s formula CS = B log2(1+SNR), compute the theoretical maximum
data rate of this channel. (Convert 30 dB to linear SNR.)

3) Compare your answers. If a Nyquist result is higher than Shannon’s result, what does
that mean in practice?

2

Mini-Lab: Wi-Fi Scan and Transmission Fundamentals Computer Networks

Instructions

Run the following command in Windows PowerShell:

netsh wlan show networks mode=bssid

Use the output to answer the questions below. Then, compare with the sample solutions
provided.

Questions

1. Identify the edge. Pick one SSID you can see. List:

• SSID name

• One BSSID (MAC address)

• Channel number

• Signal percentage

2. Attenuation & SNR. If you move farther away and the signal drops from 70% to
40%:

• What happens to the SNR? (increase/decrease)

• What happens to the data rate according to Shannon’s Law?

3. Bandwidth & interference. List all APs you see on 2.4 GHz channel 6. If multiple
APs share that channel, what happens to:

• Effective throughput

• Delay/retries

4. Non-overlapping channels. On 2.4 GHz, which channels are non-overlapping?  If
your SSID sits on channel 6 and there is congestion, which other channels would you
choose?

5. Shannon check. You observe two APs:

• AP-A: 80% signal, 5 GHz, low congestion

• AP-B: 55% signal, 2.4 GHz, many neighbors

Which one should yield higher capacity and why?

6. SSID vs BSSID. Why can one SSID list multiple BSSIDs? Give two reasons.

3
