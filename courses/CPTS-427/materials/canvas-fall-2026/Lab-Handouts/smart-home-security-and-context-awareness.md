# Smart home security and context awareness

Source attachment: `wireless (23).pdf`. Text transcription; images, capture files and private links are omitted.

Key Concepts: Context Awareness, Service Discovery,
and Automated Response

1. Context Awareness

Context awareness means that a system can sense what is happening around it—for
example, who is present, what has changed, or how the environment behaves—and then use
that information to respond intelligently.
In this lab:

• The motion detector provides the Home Gateway with context (movement detected).

• Based on this context, other devices such as the siren or webcam are automatically
triggered.

Essentially, context awareness allows the system to notice and react without human input,
much like a built-in reflex.

2. Service Discovery

Service discovery is how devices find and connect to each other automatically without
needing manual setup each time.
In this lab:

• The Home Gateway acts as a central hub or “matchmaker.”

• When IoT devices are linked to the Home Gateway, they register themselves and
become discoverable.

• The Gateway then coordinates communication between the motion detector, siren, and
webcam.

This process reflects the register →refresh →query →use pattern discussed in the
lecture.

3. Automated Response

Automated response occurs when a system decides and acts on its own once specific
conditions are met.
In this lab:

• When the motion detector senses movement (IF condition = True), the Gateway au-
tomatically turns the siren and webcam ON.

• When no motion is detected, it turns them OFF.

1

This completes the sense →decide →act cycle that defines ubiquitous computing: en-
vironments that quietly respond to human presence and activity.

Together, these three components—Context Awareness, Service Discovery, and
Automated Response—enable a smart environment to behave intelligently and interact
seamlessly with its users.

2

Figure 1: Enter Caption

Lab: Smart Home Security Automation (Connected to
Ubiquitous Computing)

In this activity, we explore how mobile and ubiquitous computing enables environments
to sense context and react automatically.  The system you will build—using a motion
detector, siren, and webcam—mirrors the lesson’s ideas of context awareness, service
discovery, and automated response. The Home Gateway acts as the intelligent hub
that connects and coordinates smart devices, much like the dynamic service discovery systems
discussed in the lecture.

Instructions

0. Make this topology on Cisco Packet Tracer: (Home Gateway, Motion Detector,
Siren, Webcam, and a TabletPC for control)

Question: What is the Home Gateway for?

1. From the Home Gateway, get the Wi-Fi SSID.

3

2. On Wireless0, change the SSID to the one you got in Step 1.

3. Change the Siren in the Config tab to the Home Gateway.

4. Change the Webcam in the Config tab to the Home Gateway.

5. Change the Motion Detector in the Config tab to the Home Gateway.

6. Press Alt and move the mouse cursor over the Motion Detector.

Question: What happened?

7. On the TabletPC, go to Desktop →IoT Monitor →Login.

8. Manually turn the Camera and Siren on and observe.

9. Now turn them off, and let’s automate them by going to the Conditions tab.

10. Add motiondetect and enable it in the IF section →set it to On and True.

11. Then set Siren On = True and IoT Device On = True.

12. Press Alt and bring the mouse over the Motion Detector again.

Question: What do you observe?

13. Go to the Tablet and add a new condition for no movement:

•  If Motion Detector On = False

• Then set Siren On = False

• And set IoT Device On = False

14. Press Alt and move the mouse over the Motion Detector again.

Question: What happens this time?

4
