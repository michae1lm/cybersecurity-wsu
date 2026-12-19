# MQTT publish-subscribe

Source attachment: `wireless (12).pdf`. Text transcription; images, capture files and private links are omitted.

Lab: Publish–Subscribe Messaging with Eclipse
Mosquitto

Course: Distributed Systems

Objective

This lab introduces the MQTT protocol using Eclipse Mosquitto. Students will learn the
roles of broker, publisher, and subscriber, and observe space/time coupling properties
of indirect communication.

Before You Start

• Each step that starts a broker or subscriber keeps running. Open a new terminal win-
dow or tab for every step; do not close earlier ones.

• Type the commands or copy them from this handout exactly. Use straight quotes ("), not
curly quotes.

• Windows: use PowerShell. Mac: use Terminal.

Steps

1. Install Mosquitto

Windows

• Download the Windows installer (64-bit) from [online resource — see original Canvas]
and run it with the default options.

• In every new PowerShell window, first move to the install folder:

cd "C:\Program Files\mosquitto"

• The installer may start Mosquitto as a background service, which blocks Step 2 with
an “address already in use” error. Stop it from a PowerShell window opened with
Run as administrator:

net stop mosquitto

1

Mac

• Install Homebrew if you do not already have it (see [online resource — see original Canvas] then run:

brew install mosquitto

• Do not run brew services start mosquitto.  If you already did, stop it so Step
2 can use the port:

brew services stop mosquitto

Linux (Ubuntu/Debian)

sudo apt install mosquitto mosquitto-clients
sudo systemctl stop mosquitto

Then use the Mac commands below, replacing $(brew --prefix)/sbin/mosquitto with
mosquitto.

2. Start the broker

Windows

.\mosquitto.exe -v

Mac

$(brew --prefix)/sbin/mosquitto -v

Leave this window open.  It acts as the broker, and -v prints a log line for every client
that connects, subscribes, or publishes.

3. Open a subscriber (world)                                     (new window)

Windows

.\mosquitto_sub.exe -t "world" -v

Mac

mosquitto_sub -t "world" -v

4. Open another subscriber (school)                              (new window)

Windows

.\mosquitto_sub.exe -t "school" -v

Mac

2

mosquitto_sub -t "school" -v

5. Publish to the world topic                                     (new window)

Windows

.\mosquitto_pub.exe -t "world" -m "Breaking news: Earth is round"

Mac

mosquitto_pub -t "world" -m "Breaking news: Earth is round"

Only the world subscriber should receive this message.

6. Publish to the school topic                           (same window as Step 5)

Windows

.\mosquitto_pub.exe -t "school" -m "Homework due tomorrow"

Mac

mosquitto_pub -t "school" -m "Homework due tomorrow"

Only the school subscriber should receive this message.

7. Wildcard subscription (optional)                               (new window)

Windows

.\mosquitto_sub.exe -t "#" -v

Mac

mosquitto_sub -t "#" -v

Repeat Steps 5 and 6. This subscriber should receive both messages.

8. Retained messages (time coupling)

First, publish a message with the retain flag (-r):

Windows

.\mosquitto_pub.exe -t "world" -m "This message was retained" -r

Mac

mosquitto_pub -t "world" -m "This message was retained" -r

After that, start a brand-new subscriber in a new window:

Windows

3

.\mosquitto_sub.exe -t "world" -v

Mac

mosquitto_sub -t "world" -v

The new subscriber receives the retained message immediately, even though it was not
running when the message was published. Compare this with Steps 3–6, where a sub-
scriber only sees messages published while it is connected.

Troubleshooting

• “Address already in use” / “Only one usage of each socket address”: another
broker is already running on port 1883. Stop the background service (Step 1) and try Step
2 again.

• Windows: “not recognized as the name of a cmdlet”: you are not in C:\Program
Files\mosquitto. Run the cd command from Step 1.

• Mac: “command not found: mosquitto”: use the full broker command from Step 2,
$(brew --prefix)/sbin/mosquitto -v.

• “Connection refused”: the broker window from Step 2 is closed or not running.

• Firewall pop-up: everything runs on your own machine, so either Allow or Cancel works.

• To stop any running command, press Ctrl+C in its window.

Analysis Questions

0. Real-World Systems: What  is a real-life example of a system that uses publish–
subscribe messaging?

1. Space vs. Time Coupling

(a) In the basic pub/sub experiment (without retained messages),  is MQTT space-
coupled or space-uncoupled? Is it time-coupled or time-uncoupled? Why?

(b) How does enabling retained messages (Step 8) or persistent sessions change the time
coupling?

2. Open vs. Closed Groups

(a) When multiple subscribers listen to the same topic (e.g., world), would you classify
this as an open group or a closed group?

(b) Explain how group membership is managed in MQTT compared to JGroups or other
systems.

4

3. Event Routing

(a) What kind of routing did you observe when using plain topics (e.g., world, school)?

(b) When you subscribed with wildcards (#, +), what routing paradigm from the slides
does this most resemble: filtering-based, rendezvous-based, or flooding?

(c) Explain your reasoning with reference to the messages you observed.

5
