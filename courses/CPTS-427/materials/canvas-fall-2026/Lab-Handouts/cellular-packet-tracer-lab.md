# Cellular Packet Tracer lab

Source attachment: `packet_tracer_lab.pdf`. Text transcription; images, capture files and private links are omitted.

CPT S 427 – Wireless Security                            Packet Tracer Lab: LAN + Cellular Network

Lab: Building a Wired LAN and a Cellular Network
in Cisco Packet Tracer

CPT S 427 – Wireless Security     ·  Washington State University Tri-Cities

Name(s):                                                  Date:

Overview

In this lab you will build, from scratch, the network shown in Figures 1 and 2. It has two parts:

Part 1: A small wired LAN: one router, one switch, four PCs, one server, and a Meraki security
appliance.

Part 2: A cellular network: a Central Office Server, several cell towers, and smartphones that
connect to the towers over the air.

An optional Part 3 connects the two networks so a smartphone can reach a PC.
No prior Packet Tracer experience is assumed. Read Part 0 carefully before you start; it
explains every click you will need later.
Learning objectives. After this lab you should be able to:
      place, name, and cable devices in Packet Tracer;
      assign IP addresses to routers and hosts and bring router interfaces up;
      build a simulated cellular network and explain how phones attach to towers;
      verify connectivity with ping and troubleshoot common problems.

Figure 1: Target – Logical view. Left: the wired LAN. Right: cell towers and smartphones. A
blue dashed line means a phone is attached to that tower. (Smartphone3 has no line because it is
out of range – you will fix that.)

1

CPT S 427 – Wireless Security                            Packet Tracer Lab: LAN + Cellular Network

Figure 2: Target – Physical view (Home City). The Central Office Server sits in the middle
with a coaxial cable running to each cell tower. Phones are placed near towers.

Part 0: Getting Started with Packet Tracer

0.1 Install and open Packet Tracer

1. Go to [online resource — see original Canvas] create a free Cisco Networking Academy account (or log
in), and download Cisco Packet Tracer 8.2 for your operating system.

2. Install it and open it. Log in with your NetAcad account when asked.

3. Immediately save an empty file: File →Save As, name it Lastname CPTS427 Lab.pkt. Save
often (Ctrl+S / Cmd+S); Packet Tracer can crash.

0.2 The parts of the window you will use
    Workspace (the big white area): where you place devices.
     Logical / Physical tabs (top-left, just above the workspace): Logical shows how devices
are connected; Physical shows where they are on a city map. Distance matters for wireless,
so you will use Physical in Part 2.
    Realtime / Simulation (bottom-right): stay in Realtime for this whole lab.
     Fast-forward button (bottom-left, next to the clock, ▶▶): speeds up time so links come
up faster.
    Device panel (bottom-left, Figure 3): where you pick devices and cables.

0.3 Five skills you will repeat all lab

(a) Place a device.  Click a category in the device panel (e.g. Network Devices), then a sub-
category in the row below it (e.g. Routers). The right-hand box fills with models. Click the model
you want, then click once in the workspace to drop it. Hover over any icon to see its name.

2

CPT S 427 – Wireless Security                            Packet Tracer Lab: LAN + Cellular Network

1. Pick a category (top row),            Automatic         Copper           3. Pick the exact
2. a sub-category (row below)                (avoid)          Cross-Over      device or cable here

Network   End  Connections                      Copper
Coaxial
Devices  Devices   (cables)                      Straight-Through

Figure 3: The device panel (bottom-left of the window). The top-left row of icons are categories;
the right-hand box shows the devices or cables in the selected category.

(b) Rename a device.  Click the device to open its window →Config tab →Settings (under
GLOBAL) →change Display Name. Close the window.

(c) Connect a cable.

1. Click the Connections category (lightning bolt), then click the cable type you need (Figure 3).

2. Click the first device. A pop-up list of its ports appears. Click the port (e.g. FastEthernet0/0).

3. Click the second device and choose its port the same way.

Do not use the “Automatic” cable.  Choosing the cable yourself is part of what you are
learning.

(d) Read the link lights.  Each end of a cable shows a small triangle:

green    link is up and working
orange   link is starting up (switch ports take ∼30 s; press fast-forward)
red       link is down – usually a router port that is still turned off, or the wrong cable

(e) Open a device’s tools.  Click a device. The tabs you will use are Config (settings with
a graphical form), CLI (command line, routers only), and Desktop (PCs, servers, phones: IP
Configuration and Command Prompt).

Tip

Delete something you placed by mistake: select it and press Delete, or use the Delete tool
(the eraser icon with an X on the top toolbar). Undo with Ctrl+Z / Cmd+Z.

3

CPT S 427 – Wireless Security                            Packet Tracer Lab: LAN + Cellular Network

Addressing Plan

Use these addresses exactly. Write any address Packet Tracer assigns automatically in the blank
cells. (Fa is short for FastEthernet.)

Device      Port              IP address    Subnet mask  Default gateway

Router3       Fa0/0 (to Switch0)     [IP omitted]     [IP omitted]    –
Router3       Fa1/0 (to Server0)      [IP omitted]     [IP omitted]    –
Router3       Fa4/0 (to Meraki)      [IP omitted]     [IP omitted]    –
PC1          Fa0                    [IP omitted]    [IP omitted]    [IP omitted]
PC2          Fa0                    [IP omitted]    [IP omitted]    [IP omitted]
PC3          Fa0                    [IP omitted]    [IP omitted]    [IP omitted]
PC4          Fa0                    [IP omitted]    [IP omitted]    [IP omitted]
Server0       Fa0                    [IP omitted]    [IP omitted]    [IP omitted]

Part 2 – assigned automatically by the Central Office Server:
Smartphone3  3G/4G Cell1
Smartphone4  3G/4G Cell1
Smartphone5  3G/4G Cell1

Part 3 (optional):
Router3       Fa5/0 (to CO Server)   [IP omitted]         [IP omitted]    –
CO Server     Backbone                [IP omitted]         [IP omitted]    [IP omitted]

Watch out

Port names on your devices may differ slightly from the table (for example if you picked a
different router model). Use exactly the models named in this handout (Router-PT,
Switch-PT, PC-PT, Server-PT) so the port names match.

Part 1: Build the Wired LAN

Make sure you are in the Logical view (top-left tab).

Step 1 – Place the devices

Using skill (a) from Part 0, place the following. Arrange them roughly like the left side of Figure 1.

Category       Sub-category  Model (how many)

Network Devices  Routers        Router-PT (1)
Network Devices  Switches       Switch-PT (1)
Network Devices  Security        Meraki-MX65W (1)
End Devices     End Devices    PC-PT (4)
End Devices     End Devices    Server-PT (1)

Rename them (skill (b)) to Router3, Switch0, PC1, PC2, PC3, PC4, Server0, Security
Appliance0 so they match the figures and the addressing plan.

4

CPT S 427 – Wireless Security                            Packet Tracer Lab: LAN + Cellular Network

Step 2 – Cable the devices

Use skill (c). Which cable? Rule of thumb: different kinds of devices (switch↔PC, switch↔router)
use straight-through; similar kinds (router↔PC/server, router↔router) use cross-over.

Cable              From (port)    To (port)                       Line in figure

Copper Straight-Through  Router3 (Fa0/0)  Switch0 (Fa0/1)                          solid
Copper Straight-Through  Switch0 (Fa1/1)  PC1 (Fa0)                                solid
Copper Straight-Through  Switch0 (Fa2/1)  PC2 (Fa0)                                solid
Copper Straight-Through  Switch0 (Fa3/1)  PC3 (Fa0)                                solid
Copper Straight-Through  Switch0 (Fa4/1)  PC4 (Fa0)                                solid
Copper Cross-Over        Router3 (Fa1/0)   Server0 (Fa0)                       dashed
Copper Cross-Over        Router3 (Fa4/0)   Security Appliance0 (WAN/Internet)  dashed

(Fa is short for FastEthernet in the port pop-up.)

Checkpoint 1

Switch-to-PC links should turn green (press fast-forward a few times if they are orange). The
router ends will be red. That is expected – router ports are turned off by default. You fix
this in Step 3.

Step 3 – Turn on and address the router ports

You can do this with the graphical form or the command line. Beginners: use Option A.

Option A – Config tab (graphical).

1. Click Router3 →Config tab.

2. In the left list under INTERFACE, click FastEthernet0/0.

3. Tick the On box next to Port Status.

4. Type [IP omitted] in IPv4 Address and [IP omitted] in Subnet Mask. Press Enter/Tab
so it is saved.

5. Repeat for FastEthernet1/0 ([IP omitted]) and FastEthernet4/0 ([IP omitted]).

Option B – CLI tab (command line).  Click Router3 →CLI. If asked “Would you like to
enter the initial configuration dialog?”, type no and press Enter. Then type:

5

CPT S 427 – Wireless Security                            Packet Tracer Lab: LAN + Cellular Network

Router> enable
Router# configure terminal
Router(config)# interface FastEthernet0/0
Router(config-if)# ip address [IP omitted] [IP omitted]
Router(config-if)# no shutdown
Router(config-if)# interface FastEthernet1/0
Router(config-if)# ip address [IP omitted] [IP omitted]
Router(config-if)# no shutdown
Router(config-if)# interface FastEthernet4/0
Router(config-if)# ip address [IP omitted] [IP omitted]
Router(config-if)# no shutdown
Router(config-if)# end
Router# copy running-config startup-config

(Type only the part after the prompt, e.g. enable.)

Step 4 – Address the PCs and the server

For each PC and for Server0:

1. Click the device →Desktop tab →IP Configuration.

2. Make sure Static is selected.

3. Fill in IPv4 Address, Subnet Mask, and Default Gateway from the addressing plan. Close
the window (it saves automatically).

Checkpoint 2

All link lights in the wired LAN should now be green. Then test:

1. Click PC1 →Desktop →Command Prompt.

2. Type ping [IP omitted] (PC2). You should see Reply from ....

3. Type ping [IP omitted] (Server0, on a different network, through the router).

The first ping often shows one “Request timed out” while the devices learn each other’s
addresses (ARP). Run it again – it should then succeed 4/4. Take a screenshot of the
successful pings.

6

CPT S 427 – Wireless Security                            Packet Tracer Lab: LAN + Cellular Network

Part 2: Build the Cellular Network

Step 5 – Place the cellular devices

Still in the Logical view, place:

Category       Sub-category   Model (how many)

Network Devices WAN Emulation  Central Office Server (1)
Network Devices WAN Emulation  Cell-Tower (4)
End Devices     End Devices      SMARTPHONE-PT (3)

Rename the towers Cell Tower0–Cell Tower3 and the phones Smartphone3, Smartphone4,
Smartphone5.

Step 6 – Connect each tower to the Central Office Server

The towers talk to the phones over the air, but each tower needs a wired connection back to the
Central Office Server (the “core” of the cell provider).

1. In Connections, choose the Coaxial cable (Figure 3).

2. Click Cell Tower0 →choose Coaxial0. Click the Central Office Server →choose any
free Coaxial port.

3. Repeat for Cell Tower1, 2, and 3, each to a different Coaxial port on the server.

Do not connect the phones with any cable. They connect wirelessly on their own.

Step 7 – Arrange everything on the city map

Cellular signals have a limited range, so where devices are matters. That is what the Physical view
is for.

1. Click the Physical tab (top-left). You should see a green city map labelled Home City
(Figure 2).

2. If your towers and phones are not visible on the map, they are inside the building at
the top-left of the map. Use the Move Object tool in the blue Physical toolbar (hover the
icons to find it), click a device, and choose to move it to Home City. Repeat for each tower,
phone, and the Central Office Server.

3. Drag the Central Office Server to the middle of the map.

4. Drag the four towers out toward the edges, far apart from each other (top, left, right, bottom
– like Figure 2).

5. Drag each phone close to a tower. Put Smartphone4 and Smartphone5 near the same tower,
and Smartphone3 far away from all towers for now.

Step 8 – Watch the phones attach

1. Click the Logical tab again and press fast-forward a few times.

2. A blue dashed line appears between each phone and the tower it joined (Figure 1).

7

CPT S 427 – Wireless Security                            Packet Tracer Lab: LAN + Cellular Network

3. Smartphone3 should have no line. Question 1: Why? Answer below.

4. Go back to Physical, drag Smartphone3 next to a different tower, return to Logical, and
confirm its line appears.

Step 9 – Check the phones’ addresses

For each phone: click it →Config tab →3G/4G Cell1 (under INTERFACE). The phone received
its IP address automatically from the Central Office Server (DHCP). Copy the IP address, mask,
and gateway into the addressing plan table.

Checkpoint 3

1. Click Smartphone5 →Desktop →Command Prompt.

2. Ping Smartphone4 (same tower): ping <Smartphone4’s IP>.

3. Ping Smartphone3 (different tower).

Run each ping twice if the first one times out. Take a screenshot of both successful pings
and of your Physical view.

Part 3 (Optional / Challenge): Connect the Cellular Network to
the LAN

Right now a phone can reach other phones but not the PCs. To fix that, you connect the cell
provider’s core to your router and tell each side how to reach the other.

1. Cable it. Copper Cross-Over from Router3 (FastEthernet5/0) to the Central Office Server
(Backbone port).

2. Router side. On Router3, turn on FastEthernet5/0 with IP [IP omitted] / [IP omitted]
(same method as Step 3).

3. Server side. Click the Central Office Server →Config →select the Backbone interface
and set IP [IP omitted] / [IP omitted]. If Settings (under GLOBAL) has a Gateway field,
set it to [IP omitted].

4. Route to the phones. The router does not know where the phones’ network is. Look at
the phone IPs you recorded in Step 9 and work out their network address (e.g. if a phone is
[IP omitted] with mask [IP omitted], the network is [IP omitted]). On Router3: Config
→ROUTING →Static, enter that Network, the Mask, Next Hop [IP omitted], and click
Add.
CLI equivalent: ip route <phone network> <mask> [IP omitted]

5. Test. From Smartphone5’s Command Prompt, ping [IP omitted] (PC1).

If it fails, trace the path hop by hop: can the phone ping [IP omitted]? Can PC1 ping [IP omitted]?
The first hop that fails tells you which side is missing a route or address.

8

CPT S 427 – Wireless Security                            Packet Tracer Lab: LAN + Cellular Network

Troubleshooting

Symptom                   Likely cause and fix

Red triangle on a router port    Port is off. Router →Config →interface →tick On (or no
shutdown).

Red on both ends after        Wrong cable type. Delete it and use the other copper cable (see
turning the port on             the rule in Step 2).

Orange triangles that stay       Press fast-forward several times; switch ports take about 30 sec-
orange                          onds.

Ping says “Request timed out”  Normal: ARP on the first packet.
once, then works

Ping always fails between PCs   Missing or wrong Default Gateway on the PC, or wrong router
on different networks             IP. Check the addressing plan.

Phone has no blue dashed line  Phone is out of range. Move it closer to a tower in the Physical
view.

Phone has no IP address          Its tower is not cabled to the Central Office Server, or the phone
is not attached. Check Steps 6–8.

I can’t find a device model      Hover over icons to read names; check you picked the right cate-
gory and sub-category.

Questions

1. Why did Smartphone3 not attach to any tower in Step 8? What does this tell you about
cellular coverage?

2. The towers connect to the Central Office Server with cables. What real-world part of a cellular
network does this represent?

3. Why did the router ports start as red while the switch ports did not?

4. From a security point of view, name one way an attacker could target the wireless link between
a phone and a tower, and one way they could target the wired link between a tower and the
core.

9

CPT S 427 – Wireless Security                            Packet Tracer Lab: LAN + Cellular Network

What to Submit

     Your saved .pkt file.
     Screenshots from Checkpoints 2 and 3 (and Part 3 if you completed it), plus your Physical
view.
     Your completed addressing plan table and answers to the questions.

10
