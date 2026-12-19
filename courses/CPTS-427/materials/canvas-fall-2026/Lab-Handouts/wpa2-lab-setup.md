# WPA2 lab setup

Source attachment: `wpa2_setup_guide-1.pdf`. Text transcription; images, capture files and private links are omitted.

WPA2 Handshake Cracking
Step-by-Step Setup Guide — Windows, Linux & Mac | TryHackMe: WiFi Hacking 101

Start here
1. Open the TryHackMe room and read through Task 1 and Task 2 — try answering the questions as you
go, using what's explained there:
[online resource — see original Canvas]

2. Download the practice capture file (used in the steps below) from:
[online resource — see original Canvas]

3. Then come back here and follow the section for your operating system to actually crack the capture
and confirm your answers.

Target capture file
BSSID: [MAC omitted]     ESSID: 'James Honor 8'

Everyone completes the same two things before picking their OS-specific path below: (1) download the capture
archive to your own computer using the link above, and (2) at the end, run the same two commands — verify the
capture, then crack it with the rockyou wordlist. Pick the section below that matches your computer.

Note: this exercise only needs the pre-captured handshake file — no monitor-mode Wi-Fi adapter or live capture is
required for any platform below.

WINDOWS

TryHackMe's browser-based AttackBox needs a paid subscription for regular use (one free launch only), and it can be
unreliable on Windows. The steps below instead use WSL (Windows Subsystem for Linux) so you crack the file directly
on your own PC, with no AttackBox required.

Part 1 — Install WSL and Ubuntu
1. Open PowerShell as Administrator (search "PowerShell", right-click, Run as Administrator).

wsl --install

Restart your computer when prompted — this step is required.
2. After restarting, open PowerShell again and install Ubuntu specifically:

wsl --install -d Ubuntu

3. When Ubuntu launches, create a Linux username and password when prompted (separate from your Windows
login). You'll land at a prompt like:

asmaj@YOUR-PC:~$

Part 2 — Install aircrack-ng and the wordlist
4. Update package lists:

sudo apt update

5. Install aircrack-ng:

sudo apt install aircrack-ng -y

6. Download and extract the rockyou wordlist:

mkdir -p ~/wordlists && cd ~/wordlists
wget "[online resource — see original Canvas] \
"master/Passwords/Leaked-Databases/rockyou.txt.tar.gz"
tar -xzvf rockyou.txt.tar.gz

Part 3 — Get the capture file onto your PC
7. Download the capture archive (.tar.gz) using the link on the first page, into your normal Windows Downloads
folder.
8. In PowerShell (not Ubuntu), extract it — Windows 10/11 has tar built in:

mkdir C:\Users\<you>\Downloads\extracted
tar -xzvf C:\Users\<you>\Downloads\Captures_xxxxxxxx.tar.gz `
-C C:\Users\<you>\Downloads\extracted

Replace <you> and the archive name with your actual username and filename.

Part 4 — Crack it
9. Back in the Ubuntu/WSL terminal, navigate to the extracted folder (your Windows C: drive is auto-mounted at
/mnt/c):

cd "/mnt/c/Users/<you>/Downloads/extracted"
ls

10. Confirm the capture file is valid:

aircrack-ng <capture-file>.cap

11. Run the crack:

aircrack-ng -w ~/wordlists/rockyou.txt -b [MAC omitted] <capture-file>.cap

This should finish in well under 3 minutes and print the cracked password when done.

LINUX

aircrack-ng installs as a normal package on Linux, so you can run everything natively — no AttackBox needed at all.

Part 1 — Install aircrack-ng
1. Open a terminal and install aircrack-ng using your distro's package manager:

# Debian / Ubuntu
sudo apt update && sudo apt install aircrack-ng -y

# Fedora
sudo dnf install aircrack-ng -y

# Arch
sudo pacman -S aircrack-ng

Part 2 — Get the rockyou wordlist
2. If it's not already on your system, download and extract it:

mkdir -p ~/wordlists && cd ~/wordlists
wget "[online resource — see original Canvas] \
"master/Passwords/Leaked-Databases/rockyou.txt.tar.gz"
tar -xzvf rockyou.txt.tar.gz

Part 3 — Download and extract the capture file
3. Download the capture archive using the link on the first page, then extract it:

cd ~/Downloads
tar -xzvf Captures_xxxxxxxx.tar.gz
ls

Note the exact .cap filename that comes out (e.g. NinjaJc01-01.cap).

Part 4 — Crack it
4. Verify the capture is valid:

aircrack-ng <capture-file>.cap

5. Run the crack:

aircrack-ng -w ~/wordlists/rockyou.txt -b [MAC omitted] <capture-file>.cap

This should finish in well under 3 minutes and print the cracked password when done.

MAC

aircrack-ng installs via Homebrew, so this also runs entirely natively — no AttackBox needed.

Part 1 — Install Homebrew (skip if already installed)
1. Open Terminal and run:

/bin/bash -c "$(curl -fsSL [online resource — see original Canvas]

Part 2 — Install aircrack-ng
2. Once Homebrew is ready:

brew install aircrack-ng

Part 3 — Get the rockyou wordlist
3. Download and extract it:

mkdir -p ~/wordlists && cd ~/wordlists
curl -LO "[online resource — see original Canvas] \
"master/Passwords/Leaked-Databases/rockyou.txt.tar.gz"
tar -xzvf rockyou.txt.tar.gz

Part 4 — Download and extract the capture file
4. Download the capture archive using the link on the first page, then extract it:

cd ~/Downloads
tar -xzvf Captures_xxxxxxxx.tar.gz
ls

Note the exact .cap filename that comes out (e.g. NinjaJc01-01.cap).

Part 5 — Crack it
5. Verify the capture is valid:

aircrack-ng <capture-file>.cap

6. Run the crack:

aircrack-ng -w ~/wordlists/rockyou.txt -b [MAC omitted] <capture-file>.cap

This should finish in well under 3 minutes and print the cracked password when done.

Reminder: only ever run these techniques against a provided practice capture, your own equipment, or a network you're
explicitly authorized to test.
