# macOS TCP echo lab

Source attachment: `Lecture10_Mac_TCP_Echo_Lab.pdf`. Text transcription; images, capture files and private links are omitted.

Lecture 10 Lab: TCP Echo Server and Client
(macOS)
Mac version of the Windows PowerShell lab. Same behavior, same questions. Time: about 15 minutes.
Step 0 — Check Python
Open Terminal (Applications → Utilities → Terminal) and run:

python3 --version
If you see a version number (e.g., Python 3.9 or later), continue. If macOS asks to install the Command
Line Tools, click Install, wait for it to finish, and run the command again.

Step 1 — Make a lab folder

mkdir ~/echo-lab
cd ~/echo-lab

Step 2 — Create server.py
Run nano server.py, paste the code below, then press Ctrl+O, Return, Ctrl+X to save and exit.

# TCP echo server on port 5050
import socket, datetime
PORT = 5050
srv = socket.socket()
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind(("[IP omitted]", PORT)); srv.listen(1)
print(f"Listening on {PORT} ...")
conn, addr = srv.accept()                 # waits for a client
f = conn.makefile("rw", newline="\n")
for line in f:                            # ends when client closes
line = line.rstrip("\n")
ts = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
print(f"[{ts}] recv: {line}")
f.write(f"echo:{line}\n"); f.flush()
conn.close(); srv.close()

Lecture 10 · Distributed Systems · macOS TCP Echo Lab                                                   Page 1

Step 3 — Create client.py
Run nano client.py, paste the code below, and save the same way.

# interactive TCP client
import socket
s = socket.create_connection(("[IP omitted]", 5050))
f = s.makefile("rw", newline="\n")
while True:
msg = input("type message (or 'quit'): ")
if msg == "quit":
break
try:
f.write(msg + "\n"); f.flush()
reply = f.readline().rstrip("\n")
print(f"reply: {reply}")
except OSError as e:
print(f"WARNING: {e}")
break
s.close()
Tip: do not write the code in TextEdit — it can insert curly quotes, which Python will reject.

Step 4 — Open two Terminal windows
Press Cmd+N for a second window. In both windows run cd ~/echo-lab.
Window A (server):

python3 server.py
You should see Listening on 5050 ...
Window B (client):

python3 client.py

Step 5 — Normal operation
In Window B, type hello and press Return, then test. Watch both windows: the client prints the echo,
and the server prints a timestamped recv line for each message.

Step 6 — Break the server
Click on Window A and press Ctrl+C (or close the window). The server process is now dead.

Step 7 — Send more messages and record
In Window B, send a third message, then a fourth. Write down exactly what appears for each one,
including empty replies and any WARNING text.

Lecture 10 · Distributed Systems · macOS TCP Echo Lab                                                   Page 2

Step 8 — Answer the questions (use Fig. 2.15)
Q1. Classify the server failure. A) Crash (others may not detect it)  B) Fail-stop (others may detect it)
C) Omission (channel)  D) Arbitrary (Byzantine)
Q2. From the client's perspective, the 3rd request resulted in: A) Send-omission  B)
Response-omission  C) Receive-omission at the server  D) Byzantine behavior
Justify each choice in one sentence using what you observed: could the client tell the server was gone,
and did the request leave the client?

Troubleshooting

Problem                      Fix
Address already in use       Wait 30 seconds, or change 5050 to 5051 in both files.
Connection refused            Start the server first; check both files use the same port.
Firewall pop-up                Click Allow (or Deny — localhost still works).
Why not port 5000?       On recent macOS, AirPlay Receiver already uses port 5000.

Lecture 10 · Distributed Systems · macOS TCP Echo Lab                                                   Page 3
