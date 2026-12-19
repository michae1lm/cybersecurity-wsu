# Distributed systems and TCP echo

Source attachment: `wireless (13).pdf`. Text transcription; images, capture files and private links are omitted.

Lecture 10

Your Name

September 12, 2025

Q1. Definition (short answer).  In one or two sentences, define a dis-
tributed system. Your answer should capture both the idea of indepen-
dent computers and the single coherent system view to users.

Q2. Centralized vs. Distributed (comparison).  List two key differ-
ences between a centralized system and a distributed system.

Q3. Middleware (short answer). What is the role of middleware services
in a distributed system? Name two capabilities middleware commonly
provides.

Q4. Characteristics (term →definition). Match each characteristic to
a concise definition or effect in one sentence:

a) Resource sharing

b) Openness

c) Concurrency

d) Scalability

e) Fault tolerance

f) Transparency

Look into the Four Categories

A. Blockchain (Distributed Ledgers)

B. Storage (Object/File/KV Stores)

1

C. Cloud Computing (Compute/Orchestration/Serverless)

D. Payments (e.g., PayPal/Stripe and card networks)

1)what can you tell me about them?

1  Setup (Windows PowerShell)

Open two Windows PowerShell windows on the same machine. In Window A
run the server; in Window B run the client. If port 5000 is busy, replace 5000
with 5050 in both places.

Server (Window A)

# TCP echo server on port 5000
$port = 5000
$l = [Net.Sockets.TcpListener]::new([Net.IPAddress]::Any, $port)
$l.Start(); "Listening on $port ..."
$c = $l.AcceptTcpClient()              # waits for a client
$s = $c.GetStream()
$r = New-Object IO.StreamReader($s)
$w = New-Object IO.StreamWriter($s); $w.AutoFlush = $true
while (($line = $r.ReadLine()) -ne $null) {
$ts = (Get-Date).ToString("HH:mm:ss.fff")
"[$ts] recv: $line"
$w.WriteLine("echo:$line")
}
$c.Close(); $l.Stop()

Client (Window B)

# interactive TCP client
$client = New-Object Net.Sockets.TcpClient(’[IP omitted]’,5000)
$s = $client.GetStream()
$w = New-Object IO.StreamWriter($s); $w.AutoFlush = $true
$r = New-Object IO.StreamReader($s)

while ($true) {

2

$msg = Read-Host "type message (or ’quit’)"
if ($msg -eq ’quit’) { break }
try {
$w.WriteLine($msg)
$reply = $r.ReadLine()
"reply: $reply"
} catch {
Write-Warning $_.Exception.Message
break
}
}
$client.Close()

2

Q1.  Classify the server failure (single choice) Using Fig.  2.15 chapter 2
definitions, what class fits the server’s behavior you observed? A) Crash
(others may not detect it) B) Fail-stop (others may detect it) C) Omission
(channel) D) Arbitrary (Byzantine)
Q2. Classify the client’s symptom (single choice) From the client’s per-
spective, the 3rd request resulted in: A) Send-omission (client never placed
it in its outgoing buffer) B) Response-omission (no reply delivered to the
caller) C) Receive-omission at the server D) Byzantine behavior

3  Transparency

Scenario A — The Vanishing Server Room  Maya is a university stu-
dent who uses CloudBox to store her design projects. She uploads huge files
from her dorm, edits them later from the campus lab, and reviews them on
her phone during her commute.
One evening, a data center in another country catches fire. Maya doesn’t
even notice—her files still open instantly, as if nothing happened. Unknown
to her, the system silently redirects requests to replicas on other continents.

a) Which transparency properties make Maya’s experience seamless? Choose
from: Access, Location, Replication, Failure. For each one you pick, add
a one-sentence justification.

3

b)  If those properties failed, what concrete user-visible symptoms would
Maya observe? List 2–3.

Scenario B — Battle Across Time Zones  Alex in Canada, Priya in
India, and Tom in Brazil play a real-time multiplayer game (RealmRaiders).
They coordinate attacks, build together, and switch between phones and
PCs.
Even across continents, their shared world stays synchronized and re-
sponsive.  Behind the scenes, servers scale up during weekend spikes and
scale down overnight—players do not notice.

a) Which transparencies keep the game smooth and fair across locations
and devices? Choose from: Concurrency, Performance, Mobility, Scal-
ing. Justify each in one sentence.

b) If one of those transparencies failed during a spike, what would a player
experience? Give 2–3 specific symptoms.

Scenario C — Midnight Sale Frenzy  At midnight on Black Friday,
millions swarm to ShopSphere for flash deals. Pages load fast, carts update
correctly under heavy load, and users never see which server handled them.
In reality, hundreds of servers spin up worldwide and later wind down—yet
to users it looks like one site.

a) Which transparencies prevent scale-related chaos from leaking into the
experience? Choose from: Performance, Scaling, Replication. Explain
each briefly.

b) If any failed, what would shoppers see during checkout? Provide 2–3
concrete symptoms.

Scenario D — The Invisible Lifeline  Dr. Chen monitors heart-surgery
patients via VitalLink, streaming live vitals from wearables. As a patient
walks, the system switches between Wi-Fi, 4G, and satellite with no gaps.
If a sensor or link drops, backups and cached data keep the dashboard
continuous. The doctor does not know which hospital server or region serves
her session.

4

a) Which transparencies hide complexity and fragility here? Choose from:
Location, Access, Failure, Mobility. Give a one-sentence rationale for
each.

b) If one transparency failed mid-walk, what would appear on Dr. Chen’s
dashboard? List 2–3 symptoms.

Questions

Q1. Disadvantages (risks). Choose three disadvantages from the list and
describe the concrete risk for each in one line: Limited software ma-
turity, Security challenges, Network saturation, Database/management
complexity, Congestion from many senders.

Q2. P2P vs. Client–Server (trade-off). Name one strength and one
weakness of P2P relative to Client–Server for large-scale file distribu-
tion.

5
