# Distributed transactions simulation

Source attachment: `wireless (43)-1.pdf`. Text transcription; images, capture files and private links are omitted.

2PC, Nested 2PC, and Deadlock Detection
Simulation Exercise

Before you start

1. Put  distributed_tx_sim.py  in  an empty  folder.   The  program  writes  its  log  files
(coordinator_state.json and participant_P1.json, participant_P2.json,  . . . )   into the
folder you run it from.

2. Open a terminal in that folder and run:  python3 distributed_tx_sim.py

3. A menu appears. Type the number of an option and press Enter. When an option finishes, the
menu appears again.

4. Do the questions in order.  Questions 3–6 build on each other, so do not reset or start a new
transaction between them.

5. Before Questions 1, 2 and 3, choose (8) Reset environment so that old log files do not mix with
new ones.

How to answer. Where a question says Record, copy the program’s output exactly as printed (or
the exact value from a log file). Where it says Answer, write one or two sentences in your own words.
Use (7) Show logs whenever you need to look at the log files.

Part A — Flat Two-Phase Commit (2PC)

Background

In flat 2PC, one coordinator talks directly to every participant.
Phase 1 (voting): the coordinator asks each participant canCommit?. A participant that votes
yes becomes prepared: it has promised to commit if asked and can no longer change its mind on
its own. A participant that votes no aborts immediately.
Phase 2 (decision): the coordinator decides and tells everyone (doCommit or doAbort).
Each side writes its state to a log file so that it can recover after a crash. In this program those
log files are the .json files in your folder.

Question 1: The normal commit case
Steps
1. Choose (8) to reset.
2. Choose (1) New transaction (all YES votes) and enter 3 participants.
3. Choose (7) to show the logs.
Record
The line that begins with Phase 2:  Decision.

Answer
What is the value of "status" in each participant’s log file after the transaction finishes?

1

Question 2: An abort caused by a NO vote
Steps
1. Choose (8) to reset.
2. Choose (2) New transaction (random YES/NO votes) with 3 participants.
3. Each participant votes yes or no at random.  If every participant voted yes, repeat step 2 until at
least one participant votes no.
Record
(a) One vote line where a participant voted no.   (b) The line that begins with Phase 2:  Decision.

Answer
What happens to a participant that voted yes in this transaction? What final status does it end up
with, and why?

Question 3: The coordinator crashes (blocking)

Background

Questions 3–6 follow one transaction through a crash and recovery. The coordinator collects all
the votes and then crashes before it writes its decision to its log and before it tells anyone the
outcome.

Steps
1. Choose (8) to reset.
2. Choose (4) New transaction and CRASH before broadcast with 3 participants.  (All participants
vote yes.)
3. Choose (7) to show the logs.
Record
(a) The line that begins with !!!.   (b) The sentence printed right after it.

Answer
What is the "status" of the participants in their log files right now? What is the coordinator’s
"decision"?

2

Question 4: Participants try to recover on their own
Steps
1. Do not reset. Choose (6) Recover ALL participants.
2. Each participant restarts and tries to ask the coordinator for the decision (getDecision).
Record
One of the indented lines printed under Recovering P1.

Answer
Why can’t a participant that voted yes simply commit or abort on its own at this point? What does
it have to wait for?

Question 5: The coordinator recovers
Steps
1. Do not reset. Choose (5) Recover coordinator.
2. The coordinator restarts, reads its own log, makes a decision if it has none, and sends that decision
to every participant.
Record
(a) The line printed right after Saved state:.    (b) One of the lines showing what happened to a
participant.

Answer
What did the coordinator decide, and why is that the safe choice when no decision was found in the
log?

Question 6: Check the logs
Steps
1. Do not reset. Choose (7) Show logs.
Record
(a) The value  of "decision" in coordinator_state.json.     (b) The value  of "status" in
participant_P1.json.

Answer
Do the coordinator’s log and the participants’ logs agree? Why does that matter?

3

Part B — Nested (Hierarchical) 2PC

Background

In nested 2PC, a top coordinator does not talk to every participant directly.  It talks to sub-
coordinators (here, A and B), and each subcoordinator manages its own group of participants
(A1, A2, . . . and B1, B2, . . . ). Votes travel up the tree and the decision travels back down.

Question 7: Subtrees disagree
Steps
1. Choose (10) Nested / Hierarchical 2PC.
2. Enter 3 participants per subcoordinator and type random for the vote mode.
3. Look at the lines SubCoordinator A →... and SubCoordinator B →.... Repeat steps 1–2
until one subcoordinator says YES and the other says NO. (This usually takes a few tries.)
Record
(a) The line that begins with Top Coordinator DECISION.   (b) The line printed right after it.

Answer
The subtree that voted YES did nothing wrong. Why does it still have to follow the top coordinator’s
decision?

Question 8: Every participant votes yes
Steps
1. Choose (10) again, enter 3 participants per subcoordinator, and type all-yes for the vote mode.
Record
The line that begins with Top Coordinator DECISION.

Answer
In one sentence, how is nested 2PC different from flat 2PC? In what way is it the same?

4

Part C — Distributed Deadlock Detection with PROBE

Background

A wait-for graph shows which transaction is waiting for a lock held by another. An edge U V
means “U is waiting for V.” A deadlock is a cycle in this graph: everyone in the cycle is waiting
for someone else in it, so no one can continue.
With edge chasing, a transaction sends a PROBE message along its wait-for edges. Each trans-
action that receives it passes it on to whoever it is waiting for. If the PROBE ever comes back to
the transaction that sent it, there is a cycle, so there is a deadlock.
How to enter edges: type one edge per line as two names separated by a space (for example U
V), and press Enter on an empty line when you are done.

Question 9: A chain of waits
Steps
1. Choose (11) Deadlock PROBE simulator.
2. Enter the edges U V and V W, then press Enter on an empty line.
3. When asked for the origin, type U.
Record
(a) Every line that begins with PROBE path.   (b) The last line the simulator prints.

Answer
Sketch the wait-for graph. Why is there no deadlock here?

Question 10: A cycle of waits
Steps
1. Choose (11) again.
2. Enter the edges U V, V W, and W U, then press Enter on an empty line.
3. When asked for the origin, type U.
Record
The line that begins and ends with ***.

Answer
Sketch the wait-for graph. What path did the PROBE take, and how does that path show a deadlock?
What would have to happen to break it?

When you are finished, choose (9) to exit.

5
