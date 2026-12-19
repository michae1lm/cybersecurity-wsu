#!/usr/bin/env python3
"""
Interactive Distributed Transactions Simulator (Extended)
--------------------------------------------------------
Includes:
  ✓ Flat Two-Phase Commit (2PC): votes, commit/abort, crash & recovery, logs
  ✓ Nested/Hierarchical 2PC: parent coordinator, subcoordinators, leaf participants
  ✓ Deadlock PROBE simulator on a wait-for graph

How to run:
  python distributed_tx_sim_extended.py

Author: ChatGPT (for classroom demos)
"""

import json, os, random, time
from dataclasses import dataclass, asdict
from collections import defaultdict, deque

# ======================== Flat 2PC (with logs) ========================

COORD_FILE = "coordinator_state.json"

def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def load_json(path, default=None):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return default

@dataclass
class ParticipantState:
    pid: str
    status: str = "initial"   # initial | prepared | committed | aborted | uncertain
    vote: str = None          # yes | no | None
    tx: str = None
    coordinator_addr: str = "local"

    @property
    def file(self):
        return f"participant_{self.pid}.json"

    def save(self):
        save_json(self.file, asdict(self))

    @classmethod
    def load(cls, pid):
        path = f"participant_{pid}.json"
        data = load_json(path, None)
        if not data:
            return cls(pid=pid)
        return cls(**data)

@dataclass
class CoordinatorState:
    tx: str = None
    participants: list = None
    decision: str = None     # commit | abort | None
    phase: str = "idle"      # idle | prepare | decide | done

    def save(self):
        save_json(COORD_FILE, asdict(self))

    @classmethod
    def load(cls):
        data = load_json(COORD_FILE, None)
        if not data:
            return cls(tx=None, participants=[], decision=None, phase="idle")
        return cls(**data)

def can_commit(coordinator: CoordinatorState, pid: str, vote_source: str):
    """Simulate participant receiving canCommit? and replying Yes/No."""
    p = ParticipantState.load(pid)
    p.tx = coordinator.tx
    p.coordinator_addr = "local"

    # Decide vote
    if vote_source == "manual":
        while True:
            ans = input(f"  - {pid} vote (yes/no): ").strip().lower()
            if ans in ("yes","no"):
                p.vote = ans
                break
            print("    Please type yes or no.")
    elif vote_source == "random":
        p.vote = "yes" if random.random() >= 0.3 else "no"
        print(f"  - {pid} vote (random): {p.vote}")
    else:  # all-yes
        p.vote = "yes"
        print(f"  - {pid} vote: yes")

    # Prepare if yes; otherwise abort immediately
    if p.vote == "yes":
        p.status = "prepared"    # prepared/uncertain until decision arrives
    else:
        p.status = "aborted"
    p.save()
    return p.vote

def do_commit(pid: str):
    p = ParticipantState.load(pid)
    # Only those that voted yes need to finish commit
    if p.status in ("prepared","uncertain"):
        p.status = "committed"
        p.save()
        print(f"  - {pid} committed (haveCommitted sent)")
    else:
        print(f"  - {pid} ignored commit (status={p.status})")

def do_abort(pid: str):
    p = ParticipantState.load(pid)
    # Those that prepared should roll back
    if p.status in ("prepared","uncertain"):
        p.status = "aborted"
        p.save()
        print(f"  - {pid} aborted")
    else:
        print(f"  - {pid} already {p.status}")

def participant_recover(pid: str):
    """Simulate participant restart. If uncertain, ask coordinator for decision (getDecision)."""
    p = ParticipantState.load(pid)
    print(f"  - Recovering {pid}: prior status={p.status}, vote={p.vote}")
    if p.status in ("prepared","uncertain"):
        # Ask coordinator for decision (read the coord log)
        coord = CoordinatorState.load()
        if coord.decision in ("commit","abort") and coord.tx == p.tx:
            if coord.decision == "commit":
                p.status = "committed"
                print(f"    getDecision→commit; {pid} commits")
            else:
                p.status = "aborted"
                print(f"    getDecision→abort;  {pid} aborts")
        else:
            # Coordinator undecided → safest is abort per standard recovery tables
            p.status = "aborted"
            print(f"    Coordinator undecided/unavailable → {pid} aborts")
        p.save()
    else:
        print(f"    No action needed (status={p.status}).")

def coordinator_new_transaction(n, mode_votes):
    coord = CoordinatorState.load()
    coord.tx = f"T{int(time.time())%100000}"
    coord.participants = [f"P{i+1}" for i in range(n)]
    coord.decision = None
    coord.phase = "prepare"
    coord.save()

    print(f"\n=== NEW TRANSACTION {coord.tx} (Flat) ===")
    print(f"Participants: {', '.join(coord.participants)}")
    print("Phase 1: canCommit?\n")

    votes = {}
    for pid in coord.participants:
        v = can_commit(coord, pid, mode_votes)
        votes[pid] = v

    print("\nVotes:", votes)
    return coord, votes

def coordinator_decide_and_broadcast(coord: CoordinatorState, votes: dict, crash_before_broadcast=False):
    coord.phase = "decide"
    # Decision rule
    if all(v == "yes" for v in votes.values()):
        coord.decision = "commit"
    else:
        coord.decision = "abort"
    coord.save()

    # Optional crash before broadcasting decision
    if crash_before_broadcast:
        print("\n!!! Coordinator CRASHED before broadcasting decision !!!")
        print("Participants that voted yes are now prepared/uncertain. Use 'Recover Coordinator' later.\n")
        return  # no broadcast

    # Broadcast decision
    print(f"\nPhase 2: Decision = {coord.decision.upper()} → broadcasting...")
    if coord.decision == "commit":
        for pid in votes:
            do_commit(pid)
    else:
        for pid, v in votes.items():
            if v == "yes":
                do_abort(pid)
            else:
                print(f"  - {pid} already aborted (voted no)")
    coord.phase = "done"
    coord.save()
    print("\nTransaction complete.")

def coordinator_recover():
    coord = CoordinatorState.load()
    print(f"\n=== COORDINATOR RECOVERY ===")
    print(f"Saved state: tx={coord.tx}, phase={coord.phase}, decision={coord.decision}")
    if not coord.tx or not coord.participants:
        print("No transaction to recover.")
        return

    # If undecided (no decision logged) → abort per recovery rules
    if coord.decision not in ("commit","abort"):
        print("No decision in log → choosing ABORT (safest).")
        coord.decision = "abort"
        coord.save()

    # Re-broadcast decision to help prepared participants finish
    print(f"Re-broadcasting decision={coord.decision} to participants...")
    if coord.decision == "commit":
        for pid in coord.participants:
            do_commit(pid)
    else:
        for pid in coord.participants:
            do_abort(pid)
    coord.phase = "done"
    coord.save()
    print("Recovery broadcast complete.\n")

def show_logs():
    print("\n--- COORDINATOR LOG ---")
    print(json.dumps(load_json(COORD_FILE, {}), indent=2))
    print("\n--- PARTICIPANT LOGS ---")
    for fname in sorted([f for f in os.listdir(".") if f.startswith("participant_") and f.endswith(".json")]):
        print(f"\n{fname}:")
        print(json.dumps(load_json(fname, {}), indent=2))
    print()

def reset_env():
    if os.path.exists(COORD_FILE):
        os.remove(COORD_FILE)
    for f in os.listdir("."):
        if f.startswith("participant_") and f.endswith(".json"):
            os.remove(f)
    print("Environment reset. (Deleted coordinator/participant logs.)")

# ======================== Nested / Hierarchical 2PC ========================

def nested_2pc_demo():
    """
    Simulate hierarchical 2PC:
      Top Coordinator (TC)
        ├─ SubCoord A: participants A1..Ak
        └─ SubCoord B: participants B1..Bk
    Voting is random or all-yes per user choice.
    The TC commits only if ALL subcoordinators vote yes (which happens only if ALL their children vote yes).
    """
    print("\n=== Nested / Hierarchical 2PC ===")
    while True:
        try:
            k = int(input("How many participants per subcoordinator? (e.g., 2-5): ").strip())
            if 1 <= k <= 10: break
        except:
            pass
        print("Enter a number between 1 and 10.")

    mode = input("Vote mode [all-yes/random]: ").strip().lower()
    if mode not in ("all-yes","random"):
        mode = "random"

    def vote_child(label):
        if mode == "all-yes":
            return "yes"
        return "yes" if random.random() >= 0.3 else "no"

    # SubCoordinator A votes yes only if all A1..Ak say yes
    A_children = [f"A{i+1}" for i in range(k)]
    B_children = [f"B{i+1}" for i in range(k)]
    print("\nSubCoordinator A collecting votes:")
    A_votes = {c: vote_child(c) for c in A_children}
    for c,v in A_votes.items(): print(f"  - {c} vote: {v}")
    subA_vote = "yes" if all(v=="yes" for v in A_votes.values()) else "no"
    print(f"SubCoordinator A → {subA_vote.upper()}")

    print("\nSubCoordinator B collecting votes:")
    B_votes = {c: vote_child(c) for c in B_children}
    for c,v in B_votes.items(): print(f"  - {c} vote: {v}")
    subB_vote = "yes" if all(v=="yes" for v in B_votes.values()) else "no"
    print(f"SubCoordinator B → {subB_vote.upper()}")

    print("\nTop Coordinator collecting sub-votes:")
    print(f"  - A says {subA_vote} ; B says {subB_vote}")
    if subA_vote == "yes" and subB_vote == "yes":
        print("Top Coordinator DECISION: doCommit (ALL subtrees yes)")
        print("Commit cascades DOWN: A children commit; B children commit.")
    else:
        print("Top Coordinator DECISION: doAbort (some subtree said no)")
        print("Abort cascades DOWN: any prepared children abort.")

    print("\nObservation: Nested 2PC = same unanimity rule, but votes/decisions propagate up/down a tree.\n")

# ======================== Deadlock PROBE Simulator ========================

def probe_deadlock_demo():
    """
    Interactive PROBE demo on a wait-for graph.
    Users enter edges like 'U V' meaning U waits for V.
    Then choose an origin (e.g., U) to send a PROBE.
    If the PROBE returns to origin, a deadlock is detected.
    """
    print("\n=== Deadlock PROBE Simulator ===")
    print("Enter wait-for edges (format: U V) meaning 'U waits for V'. Empty line to stop.")
    graph = defaultdict(list)
    nodes = set()
    while True:
        line = input("edge (or Enter to stop): ").strip()
        if not line:
            break
        parts = line.split()
        if len(parts) != 2:
            print("  Please enter exactly two tokens, e.g., U V")
            continue
        u, v = parts
        graph[u].append(v)
        nodes.add(u); nodes.add(v)

    if not nodes:
        print("No edges provided. Example: U V, V W, W U creates a deadlock cycle.")
        return

    origin = input(f"Origin to start PROBE from (choose one of {sorted(nodes)}): ").strip()
    if origin not in nodes:
        print("Origin not in graph.")
        return

    # BFS-like propagation of PROBE paths; track paths to show route
    print(f"\nSending PROBE from {origin}...")
    q = deque([(origin, [origin])])
    visited = set([(origin, origin)])  # (current, origin) pairs

    deadlocked = False
    while q:
        cur, path = q.popleft()
        for nxt in graph[cur]:
            new_path = path + [nxt]
            print(f"  PROBE path: {' → '.join(new_path)}")
            if nxt == origin:
                print("\n*** PROBE returned to origin! Deadlock detected: " +
                      " → ".join(new_path) + " ***\n")
                deadlocked = True
                break
            if (nxt, origin) not in visited:
                visited.add((nxt, origin))
                q.append((nxt, new_path))
        if deadlocked:
            break

    if not deadlocked:
        print("\nNo cycle involving the origin was found. No deadlock (for this origin).")
    print()

# ======================== Menu ========================

def main_menu():
    while True:
        print("""
==============================================================
Interactive Distributed Transactions Simulator (Extended)
Flat 2PC + Nested 2PC + Deadlock PROBE
--------------------------------------------------------------
(1) Flat 2PC: New transaction (all YES votes)
(2) Flat 2PC: New transaction (random YES/NO votes)
(3) Flat 2PC: New transaction (manual votes)
(4) Flat 2PC: New transaction and CRASH before broadcast
(5) Flat 2PC: Recover coordinator
(6) Flat 2PC: Recover ALL participants
(7) Flat 2PC: Show logs
(8) Flat 2PC: Reset environment (delete logs)
--------------------------------------------------------------
(9)  Exit
(10) Nested / Hierarchical 2PC (random or all-yes)
(11) Deadlock PROBE simulator (wait-for graph)
==============================================================
""")
        choice = input("Choose: ").strip()

        if choice == "1" or choice == "2" or choice == "3" or choice == "4":
            # number of participants
            while True:
                try:
                    n = int(input("How many participants (e.g., 3)? ").strip())
                    if 1 <= n <= 10: break
                    print("Enter a number between 1 and 10.")
                except: print("Enter a valid integer.")
            if choice == "1":
                mode = "all-yes"
            elif choice == "2":
                mode = "random"
            else:
                mode = "manual"

            coord, votes = coordinator_new_transaction(n, mode)
            if choice == "4":
                # simulate crash before broadcasting decision
                coordinator_decide_and_broadcast(coord, votes, crash_before_broadcast=True)
                print("Hint: Now try (5) Recover coordinator or (6) Recover ALL participants.\n")
            else:
                coordinator_decide_and_broadcast(coord, votes, crash_before_broadcast=False)

        elif choice == "5":
            coordinator_recover()

        elif choice == "6":
            # Recover all participants (mimics each asking getDecision)
            coord = CoordinatorState.load()
            if not coord.participants:
                print("No participants found.")
            else:
                for pid in coord.participants:
                    participant_recover(pid)

        elif choice == "7":
            show_logs()

        elif choice == "8":
            reset_env()

        elif choice == "9":
            print("Bye.")
            break

        elif choice == "10":
            nested_2pc_demo()

        elif choice == "11":
            probe_deadlock_demo()

        else:
            print("Please choose a valid option.")

if __name__ == "__main__":
    main_menu()
