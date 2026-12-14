# Lab 1: Static Reverse Engineering

**Due:** 2026-09-06 23:59

## Lab 1 — Static Reverse Engineering

Your first look inside a binary you did not write and have no source for.

---

### Before you start

Work through Environment Setup, posted with this lab, then run `setup-check.sh`. Ghidra must open and the check must pass with no failures. If you are on Apple Silicon or Windows, start early: the guide sets up a Linux VM, and that part is a download, not a five-minute job.

### Your target

Download `crackme` from Canvas. It asks for a password and tells you whether it is right:

```
$ ./crackme
Password: hunter2
Denied.
```

### What to do

1. Run it, then look at it from the outside. `file`, `strings`, `ltrace`.
2. Load it into Ghidra and let auto-analysis finish. Find `main`, then find the function that decides accept or deny. You do not need to understand every instruction Ghidra shows you. Most of what you are looking at is startup and library code that has nothing to do with the check.
3. Read the check. The program transforms your input and compares the result against something. Work out what the transformation is. Rename functions and variables in Ghidra as you go. A listing with meaningful names is enormously easier to reason about than one full of `FUN_00101a30`.
4. Recover a password that is accepted. Do it by understanding the check, not by brute force.
5. Confirm it. Running the binary with your password prints the flag, in the form `COUG{...}`. That flag is what row L1 verifies.

You are not expected to patch the binary. Recovering the password by reasoning about the code is the exercise.

### Write-up

Answer the three questions. Two to three pages is plenty; clarity beats length.

1. **What exactly happens at the machine level? Trace the path from your input to the accept/deny decision. Where is the comparison, and what is being compared? Include the relevant decompiled snippet with your names applied, not raw Ghidra output.**
2. **What is the root cause? The defect here is not a memory error. Name the design error precisely, and say what it costs an attacker to defeat it.**
3. **What is the correct fix, and what would an attacker try next? Describe how this check *should* be built: say what changes, where each part ends up running, and what the program still has to trust once you are done. Then assume your fix has shipped, and say what the attacker does about it.**

### If you are in 528

Also do the hardened variant, `crackme-hard`, on Canvas. It carries one anti-analysis measure: it resists being run under a debugger.

Defeat it and recover its flag as well. Add a section to your write-up:

**what the measure was, how you identified it,  and what it would cost an attacker who had not seen it before.**

### Submit on Canvas

A single PDF containing:

- both flags (528) or your flag (428), on the first page
- the write-up
- the AI Use Appendix

### How this lab is graded

| Row | What we are looking for |
| --- | --- |
| L1 · Artifact works | Your flag is checked automatically. |
| L2 · Mechanism | What happened at the machine level, in correct terminology, at the right level of abstraction. |
| L3 · Root cause | The specific programming or design error. Name the defect, not the symptom. |
| L4 · The fix, and what an attacker tries next | A correct mitigation *and* at least one way it could still be bypassed, or one thing it does not cover. |

### Using AI

End your write-up with a short AI Use Appendix: which tools you used, what for, and what you changed. A few sentences is enough. An accurate disclosure is never penalized; a missing or false one is an academic integrity matter.

You are responsible for everything you submit and must be able to explain any part of it on request.

---

### Environment Setup

#### What you are building

A Linux environment where you can disassemble and inspect binaries. You will use it every week for the rest of the semester, so it is worth getting right once.

This guide covers what Lab 1 needs. Later labs bring their own tools, and their own instructions, when the time comes.  
  
### A note on hardware This course analyzes x86-64 binaries. If your laptop is an Apple Silicon Mac (M1–M4), read Part 1C carefully. The straightforward path does not work and the workaround matters. You need roughly 60 GB of free disk and 8 GB of RAM to dedicate to a VM (16 GB total is comfortable).

---

#### Part 1 — A Linux environment

Pick the path that matches your machine. The goal in all three cases is the same: a shell on x86-64 Ubuntu 24.04 LTS (or Debian 12).

##### 1A · Windows

Two options. WSL2 is easier; a VM is more faithful.

WSL2 (recommended to start):

```
wsl --install -d Ubuntu-24.04
```

Then open Ubuntu from the Start menu. WSL2 is fine for Ghidra and gdb. It is *not* suitable for the malware analysis unit in November. You will need a real, isolated VM by then, so consider setting one up now.

VirtualBox or VMware Workstation (free for personal use): download the Ubuntu 24.04 desktop ISO, create a VM with 4 CPUs, 8 GB RAM, 60 GB disk, and install normally.

##### 1B · Intel Mac or Linux desktop

Install VirtualBox or VMware Fusion (free for personal use), then Ubuntu 24.04 as above. If you already run Linux natively, you are done, but still use a VM for the November malware unit.

##### 1C · Apple Silicon Mac (M1–M4)

Your CPU is ARM; most of the binaries in this course are x86-64. This is manageable, but you need to understand one distinction or you will waste a week on it.

Virtualization is fast, emulation is slow. A VM on your Mac runs ARM64 Linux at near-native speed. Running x86-64 requires emulation, which is slower. The trick is that you rarely need whole-system emulation. You need to emulate one binary at a time, which is cheap.

Set up an ARM64 Linux VM. Install [UTM](https://mac.getutm.app/), choose Virtualize (not Emulate), and install the ARM64 Ubuntu 24.04 ISO. This runs fast. Then add user-mode emulation:

```
sudo apt install -y qemu-user qemu-user-static gdb-multiarch libc6-amd64-cross
```

That gives you everything:

- Ghidra runs natively. It is a Java application and disassembles x86-64 perfectly well on ARM. All of the static analysis in this course is unaffected.
- To run an x86-64 binary: `qemu-x86_64 -L /usr/x86_64-linux-gnu ./binary`. The `-L` points the emulator at the x86-64 libraries you just installed. Without it you get `Could not open '/lib64/ld-linux-x86-64.so.2'`, which looks like a broken download and is not one.
- To debug one: `qemu-x86_64 -L /usr/x86_64-linux-gnu -g 1234 ./binary` in one terminal, then in another: `` `gdb-multiarch ./binary -ex 'set architecture i386:x86-64' -ex 'target remote :1234'` `` Note that some pwndbg conveniences do not work over a gdbstub. Plain gdb-multiarch always does.
- Where a lab ships source (Lab 3, fuzzing), just compile it for ARM64 and work natively at full speed. Memory-safety bugs in C are not architecture-specific.

Whole-system emulation, UTM in *Emulate* mode with an x86-64 ISO, also works and gives you a completely ordinary x86-64 Linux. It is roughly 5–10× slower. Use it if the above feels like too much moving parts; you will not be at a disadvantage in this course.

Do not try to make ARM-native Ghidra *debug* x86-64 binaries directly. That is not a configuration problem you can solve, and it is the usual way a week disappears.

---

#### Part 2 — Core tools

Run these inside your Linux environment.

##### 2.1 Base packages

```
sudo apt update && sudo apt install -y \
    build-essential gdb git python3 python3-pip python3-venv \
    file binutils xxd ltrace curl unzip openjdk-21-jdk
```

##### 2.2 Ghidra

The decompiler you will live in for the first half of the semester.

```
cd ~ && curl -L -o ghidra.zip \
  https://github.com/NationalSecurityAgency/ghidra/releases/download/Ghidra_12.1.3_build/ghidra_12.1.3_PUBLIC_20260817.zip
unzip -q ghidra.zip && rm ghidra.zip
```

Ghidra releases often, and the file name carries the version and build date. If that URL 404s, take the newest `ghidra_*_PUBLIC_*.zip` from the [releases page](https://github.com/NationalSecurityAgency/ghidra/releases) instead. Any 12.x is fine.

Then add it to your PATH. This finds whatever version you unzipped, so you do not have to type it:

```
echo "export GHIDRA_INSTALL_DIR=$(ls -d ~/ghidra_*_PUBLIC | head -1)" >> ~/.bashrc
echo 'export PATH="$PATH:$GHIDRA_INSTALL_DIR:$GHIDRA_INSTALL_DIR/support"' >> ~/.bashrc
source ~/.bashrc
ghidraRun
```

Ghidra needs a graphical display. On WSL2 this works out of the box on Windows 11; on a VM, use the desktop. If `ghidraRun` opens a window, you are done.

##### 2.3 pwndbg

Optional for 428: Lab 1 is static analysis and you can finish it without ever running a debugger. Install it if you are in 528. The hardened variant notices when it is being watched, and you will want a comfortable debugger when it does. Plain gdb is usable. pwndbg makes it pleasant.

```
git clone https://github.com/pwndbg/pwndbg ~/pwndbg
cd ~/pwndbg && ./setup.sh
```

---

#### Part 3 — Check your work

Put `setup-check.sh`, posted with this lab, into your Linux environment and run it:

```
bash setup-check.sh
```

It prints a table of every tool with PASS or FAIL and tells you when your environment is ready. It installs nothing and changes nothing on your system.

When you ask for help, run it and paste the output:

```
bash setup-check.sh > setup-result.txt 2>&1
```

That file answers the first five questions we would otherwise have to ask you, and it is the fastest route to an answer in office hours.

---

---

### Getting help

In order:

1. Re-read the error. Setup errors are usually literal: a missing package, a wrong path, no space left on the device.
2. Run the check script and read which line failed.
3. Post on the Canvas Discussion Board with the script output and the exact command you ran. Somebody else has hit the same thing, and answering there helps them too.
4. Come to office hours. Yuqi Zheng, MWF 9:00–10:00 am, EME B26 or Zoom. Bring the exact command you ran and its exact output, or the `setup-result.txt` from the check script.

[crackme](../Extracted_Files/crackme "crackme-2")  
[crackme-hard](../Extracted_Files/crackme-hard "crackme-hard")  
[setup-check.sh](../Extracted_Files/setup-check.sh "setup-check.sh")

### Rubric

| Criterion | Points | Rating tiers |
| --- | --- | --- |
| **Flag** The COUG{...} flag from the binary, on the first page of your PDF. | 20 | **20**: Correct — Correct COUG{...} flag.  **0**: Missing or wrong — Incorrect or missing flag. |
| **What the program does** 1. Where the input is read. 2. The transformation it applies. 3. What it is compared against, and by which function. 4. A decompiled snippet with your own names, narrated. | 20 | **20**: Complete — All four, correct and clearly explained.  **14**: One gap — One of the four missing or vague, or the snippet is unnarrated.  **7**: Attempted — Several missing, or raw decompiler output with no analysis.  **0**: Absent — No relevant answer. |
| **Root cause** 1. Names the design error, not a symptom. 2. Why the value being checked is recoverable. 3. Why a stronger transformation does not change that. 4. Specific to this program, not generic. | 20 | **20**: Complete — All four, correct and clearly explained.  **14**: One gap — Names the defect but misses one of the four.  **7**: Attempted — Names a symptom, not the design error.  **0**: Absent — No relevant answer. |
| **Fix and the next attack** 1. A fix that is actually a fix. 2. Where each part runs. 3. What is still trusted afterwards. 4. What the attacker does once the fix ships. | 20 | **20**: Complete — All four, correct and clearly explained.  **14**: One gap — A fix with no adaptive step, or one that does not say where things run.  **7**: Attempted — A fix that does not change what the program has to trust.  **0**: Absent — No relevant answer. |
| **Hardened variant (528 only)** 528 only. 428 students receive full marks for this row. 1. The second flag. 2. What the measure was. 3. How you found it. 4. How you dealt with it, and what it would cost somebody who had not seen it. | 20 | **20**: Complete — All four, correct and clearly explained.  **14**: One gap — Has the flag but is thin on how you found it or what it costs.  **7**: Attempted — Flag only, or a description that does not match the binary.  **0**: Absent — No second flag. |

[Original exported HTML](Lab%201-%20Static%20Reverse%20Engineering.html)
