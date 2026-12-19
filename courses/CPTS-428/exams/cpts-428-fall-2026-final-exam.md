# CPTS 428 — Software Security and Reverse Engineering

## Final Exam — Fall 2026 (CPTS 428 paper)

Typed transcription of the available CPTS 428/528 final exam question booklet pages 1–8 and answer booklet pages 3–4. All 30 multiple-choice questions, the first matching set (B1–B5), and four short-answer prompts (D1–D4) are included. Question booklet pages 9–11 were not supplied, so the remaining matching and fill-in-the-blank questions are unavailable. No answers are included.

## Part A. Multiple choice (30 questions, 2 points each)

Choose the one best answer and write its letter in the answer grid.

### Question 1

While doing homework, you notice what looks like an injection bug on a campus website. You are not sure whether you are allowed to test it. What should you do?

- A. Confirm it with one harmless test request, then report it to the site's owner
- B. Test it from an isolated VM, so nothing on your own machine is at risk
- C. Test it, but only read data, since taking real data out is the forbidden step
- D. Ask before you act, and test it only if you are authorized to test that site

### Question 2

In July 2024, a routine update from a security company crashed about 8.5 million Windows computers. Flights were grounded, and hospitals and banks could not work normally. There was no attacker. Was this a security failure?

- A. Yes, because availability was lost, even though there was no attacker.
- B. No, because there was no attacker.
- C. No, because no data was stolen or changed.
- D. Yes, but only because an attacker could have sent the same update.

### Question 3

An attacker logs in to a company's VPN with a stolen password, because the VPN has no second factor. Inside, the attacker moves through the network, exploits an unpatched server, and becomes domain administrator. What does this attack show about defense in depth?

- A. The defender must block every step, while the attacker needs only one to work.
- B. Only the stolen password matters, since all later steps depended on VPN access.
- C. The attacker needed every step, so breaking any one of them would have stopped this chain.
- D. No single control helps, since each step used a different layer of the stack.

### Question 4

A download endpoint on a standard Linux server serves files from one folder:

```python
BASE = "/srv/app/uploads"
path = BASE + "/" + name       # name comes from the query string
if path.startswith(BASE):
    send_file(path)
```

A user requests `name = ../../../etc/passwd`. What happens?

- A. The request is refused, since a path containing `..` no longer starts with BASE.
- B. The request is refused, since the operating system will not open a path containing `..`.
- C. `/etc/passwd` is sent only if the server runs as root, since other users cannot read it.
- D. `/etc/passwd` is sent: the string starts with BASE, but the path it names is outside the folder.

### Question 5

A chat app's server is inside the company network. When a user posts a link, the server downloads that page, whatever the URL, and shows its title in a preview. The company's admin page at `http://10.0.0.5/admin` can be opened only from inside the network. What can an outside attacker do with the preview feature?

- A. Read every user's chat messages, since the server stores them
- B. Change the company's firewall rules, since the server is inside the network
- C. Make the server fetch the internal admin page, which the attacker cannot reach directly
- D. Run scripts from the internal page in the attacker's own browser

### Question 6

A Linux service starts with API_KEY in its environment and runs this code:

```c
char *k = getenv("API_KEY");
connect_to_db(k);
unsetenv("API_KEY");
```

Later, an attacker running as the same user reads `/proc/<pid>/environ` for this process. What do they see?

- A. The key, since unsetenv does not erase the original environment bytes
- B. Nothing, since unsetenv deleted the variable from the process
- C. Nothing, since the kernel clears environ when a variable is unset
- D. The key, since environ is re-read from the config file on each access

### Question 7

You are logged in to bank.example. A page on evil.example submits a form that sends a POST request to `https://bank.example/transfer`. The bank does not allow cross-origin access through CORS. What does the same-origin policy do?

- A. It blocks the POST from being sent, since the target is a different origin
- B. It lets the POST go through but stops evil.example from reading the response
- C. It lets the POST go through and also lets evil.example read the reply
- D. It blocks the response from reaching the browser, so the transfer is undone

### Question 8

On a shared library computer, an attacker opens a bank's website without logging in and writes down the session ID from the cookie. Later, a customer logs in to the bank in the same browser and does not log out. That evening, the attacker uses the session ID at home and sees the customer's account. Which change at the bank would have stopped this?

- A. Add the HttpOnly attribute to the session cookie
- B. Create a new session ID after a successful login, and make the old one invalid
- C. Require the login form to use POST instead of GET
- D. Make session IDs longer so that they are harder to guess

### Question 9

A program calls `ptrace(PTRACE_TRACEME)` when it starts and exits if the call returns -1. You run it under gdb (`gdb ./prog`, then `run`). What happens?

- A. The call returns 0, since a debugger only reads memory and does not count as a tracer
- B. The call returns 0, since the check runs before gdb can attach
- C. The call returns -1, since gdb already holds the only tracer slot, so the program exits
- D. The call returns -1, but only if gdb has set a breakpoint on ptrace

### Question 10

Assume src is a valid C string. Consider these three ways to copy it into buf:

```c
char buf[32];

// 1
strncpy(buf, src, sizeof buf);

// 2
if (strlen(src) <= sizeof buf)
    strcpy(buf, src);

// 3
snprintf(buf, sizeof buf, "%s", src);
```

Which of them can write past the end of buf?

- A. Only 1
- B. 1 and 2
- C. None of them
- D. Only 2

### Question 11

A security tester checks a company's web server and writes down four results. Which one is a finding, meaning a confirmed security weakness, not just an observation?

- A. The tester logged in to the admin panel with the password admin.
- B. Port 443 is open on the web server.
- C. The server banner says Apache 2.4.7.
- D. The admin panel is at /admin.

### Question 12

Consider:

```c
char buf[100];
snprintf(buf, sizeof buf, argv[1]);
buf[sizeof buf - 1] = 0;
```

Which statement about this code is correct?

- A. It is safe because snprintf limits the bytes written to buf.
- B. argv[1] is used as the format string, so directives in it such as %x or %n are interpreted.
- C. It is safe because the last line always terminates buf with NUL.
- D. It overflows buf by one byte when argv[1] has 100 characters.

### Question 13

A static analyzer reports ten possible buffer overflows. Running the program on the available test inputs confirms four of them. Which statement best describes static and dynamic analysis?

- A. Static analysis is more accurate, since it does not depend on test inputs.
- B. Static analysis gives concrete evidence of bugs, while dynamic analysis covers more paths.
- C. Static analysis covers more paths, while dynamic analysis gives concrete evidence on the paths it runs.
- D. The six warnings that testing did not confirm are all false positives.

### Question 14

A parser compares the first four bytes of its input with a fixed value, one byte at a time, and moves to the next byte only if the current one matches. Why does coverage-guided fuzzing get past these checks more easily than random mutation?

- A. It reads the input format specification and generates a valid header.
- B. It keeps inputs that reach new code and mutates them to make further inputs.
- C. It executes the program much faster than random mutation.
- D. It uses a constraint solver to determine the correct four-byte value.

### Question 15

A libFuzzer harness for an image library:

```c
int LLVMFuzzerTestOneInput(const uint8_t *d, size_t n) {
    img_t *p = img_open(d, n);
    if (p) img_close(p);
    return 0;
}
```

The fuzzer runs tens of millions of inputs and finds nothing. Later, a buffer overflow is found in `img_read_title()`, which `img_open()` and `img_close()` never call, directly or indirectly. Why did the fuzzer miss it?

- A. It needed more runs; coverage guidance eventually reaches every function.
- B. libFuzzer cannot detect heap bugs, so AFL++ is needed for this library.
- C. The harness leaks each image object, which hides crashes in later runs.
- D. The harness never calls img_read_title(), so that code never ran.

### Question 16

To stop prompt injection, a team adds a filter that blocks any input containing the phrase "ignore previous instructions". Does this filter create a trust boundary?

- A. No. Attackers can reword the instruction, and the filter does not control what the agent is allowed to do.
- B. Yes. Inputs with that phrase are blocked, so all other inputs can be trusted.
- C. Yes, as long as the filter runs before the model reads the input.
- D. No. Only a human reviewer can create a trust boundary.

### Question 17

A team tests a defense against prompt injection, using one fixed attack template:

- Attack success: 30% without the defense, 21% with it
- Normal task success: 74.23% without the defense, 73.20% with it

What should the team do before claiming that the defense is robust?

- A. Nothing more. Attack success fell by 9 percentage points, and normal task success barely changed.
- B. Keep improving the defense until attack success reaches 0%.
- C. Check which normal tasks failed, and test an attacker who adapts to the defense.
- D. Run the same fixed attack template again to confirm the 21%.

### Question 18

A developer runs a coding agent in a Docker container under their own user ID and mounts their whole home directory into it, read-only. A prompt injection tells the agent to read the developer's SSH private key. What else must the agent do to read the key?

- A. Exploit the kernel to escape the container, since containers isolate the filesystem.
- B. Nothing. It already has permission to read the key.
- C. Compromise the hypervisor, since a container runs on its own separate kernel.
- D. Obtain write permission, since a read-only mount hides private files from view.

### Question 19

What does a CVE ID by itself tell you?

- A. Confirmation that the vulnerability can be exploited remotely
- B. Confirmation that the software maintainer has rated the vulnerability as severe
- C. A standardized identifier for referring to a specific vulnerability
- D. Proof that the security impact of the vulnerability has been demonstrated

### Question 20

Consider:

```c
void check(int x) {
    if (x > 5)
        if (x < 10)
            target();
}
```

A concolic engine runs `check(12)` and records the path condition `x > 5 AND x >= 10`. To change the second decision, it asks the solver for `x > 5 AND x < 10`. Why does it keep `x > 5`?

- A. A new input must still pass the first check to reach the second one. For example, x = 0 never reaches it.
- B. The solver cannot solve a single condition on its own.
- C. x > 5 is the only condition that depends on the input.
- D. Keeping the earlier condition makes the next run faster.

### Question 21

You know the stored hash of a long random secret, but not the secret itself. Checking a guess is easy: hash it and compare. Does easy checking make finding a matching input easy?

- A. Yes. A symbolic execution engine can solve the hash check as a constraint.
- B. No. A cryptographic hash is designed to make finding a matching input hard.
- C. Yes. Each check is fast, so guessing will soon find the secret.
- D. No. A hash check cannot be written as a solver constraint.

### Question 22

An automated system finds an input that crashes a program. It changes the program's code to fix the bug. After the change, what should it test again?

- A. Only the input that caused the crash
- B. Only the normal inputs, since the crash has been fixed
- C. Nothing, since the system found and fixed the bug by itself
- D. The input that caused the crash, and the normal inputs users still need

### Question 23

An attacker exploits one bug in the code a desktop email client uses to preview messages. When is this one bug enough to reach the user's files and credentials?

- A. The preview code runs under a separate account that cannot read the user's files.
- B. The user opens the message instead of only previewing it.
- C. The preview code runs in a sandbox with almost no access.
- D. The preview code runs as the user, and no sandbox separates it from the user's files.

### Question 24

A shadow stack keeps a protected copy of each return address. When a function returns, the program compares the two copies and stops if they differ. What if an attacker could change both copies to the same wrong address?

- A. The check passes, and the function returns to the attacker's address.
- B. The check finds a mismatch and stops the program.
- C. The shadow stack restores the correct address.
- D. The program crashes before the check runs.

### Question 25

A team adds Control-Flow Integrity (CFI) checks only to a service's main executable. The service also loads a plugin built without CFI. Do all indirect calls in the service now have CFI checks?

- A. No. Indirect calls inside the plugin have no CFI checks.
- B. Yes. Once the main executable has CFI, the whole process is protected.
- C. Yes, because the main executable is the one that loads the plugin.
- D. No. CFI checks only return addresses, so no indirect call is checked.

### Question 26

A packed program runs these steps in order:

```python
unpack(part_f, 0x6000)       # decode function f into 0x6000
run_code_at(0x6000)          # run f
erase_region(0x6000)         # wipe the decoded f
unpack(part_g, 0x7000)       # decode function g into 0x7000
run_code_at(0x7000)          # run g
```

No other copy of f or g exists, and nothing else changes these regions. An analyst takes one memory dump after the last step. Which decoded functions are in the dump?

- A. Both f and g
- B. Only f
- C. Only g
- D. Neither, since a memory dump holds only packed bytes

### Question 27

A spam filter checks 100 spam emails and 10,000 legitimate emails. It flags 80 of the spam emails and 100 of the legitimate emails. About what fraction of the flagged emails are really spam?

- A. 1%
- B. 44%
- C. 80%
- D. 99%

### Question 28

An attacker sends many emails to a company's spam filter API and uses the answers to train a substitute model. They change a scam email until the substitute labels it legitimate. When they send that email to the real filter, it is still flagged as spam. What is the most likely reason?

- A. The real filter gives random answers, so no change works every time.
- B. A substitute trained on API answers learns nothing about the real filter.
- C. The substitute only approximates the real filter, so an email that fools that substitute may not fool the real one.
- D. A changed email that keeps the scam can never fool any spam filter.

### Question 29

Only a document's owner can download it. Alice downloads her own report 7, and Bob downloads his own report 9. Both downloads succeed. An agent claims: "Anyone can download Alice's report." What should the next request be?

- A. Bob downloads report 9 again.
- B. Bob tries to download report 7.
- C. Alice downloads report 7 again from a different browser.
- D. None. The two downloads already prove the claim.

### Question 30

A fake recruiter asks an engineer to complete a coding assignment. The engineer downloads the project to a work laptop and starts to set it up. When can code in the assignment first run?

- A. Only after the engineer starts the main application
- B. Only after the engineer runs its tests
- C. Only after the engineer submits the finished work
- D. During setup, for example while its dependencies are being installed

## Part B. Matching (15 items, 1 point each)

Each set has 5 items and 7 choices. Write one letter for each item in the answer grid. No letter is used twice.

### Set 1 — Taint analysis (B1–B5)

Match each term to the example that illustrates it. Most examples come from a file-preview service that builds a shell command from a request.

- B1. Source
- B2. Sink
- B3. Sanitizer
- B4. Propagation
- B5. Implicit flow

**Choices**

- A. `out = 'A'` runs only if `secret == 'A'`, so printing out reveals secret without copying it
- B. The tool warns that `arr[100]` is out of bounds for `int arr[101]`
- C. A call to `system()` that receives potentially untrusted input
- D. buf holds request data; after `a = atoi(buf)` and `c = a + 42`, c still depends on that data
- E. Untrusted input reaches `system()`, but the tool misses it because one function on the way is not modeled
- F. The filename field of an incoming preview request, where untrusted data enters
- G. An allowlist that accepts only report.txt or help.txt before the command runs

### B6–B15

[Not available: question booklet pages 9–11 were not photographed.]

## Part C. Fill in the blank

[Not available: question booklet pages 9–11 were not photographed.]

## Part D. Short answer (14 points)

Try to answer each question in fewer than 50 words. A short answer that makes the key points can earn full credit.

### Question D1 (4 points)

An online forum allows users to include HTML in their posts. To prevent attacks, the forum removes all `<script>` tags and sets the HttpOnly flag on session cookies. Shortly after a malicious post is published, hundreds of logged-in users who simply view the post discover that:

- A copy of the malicious post has been published under their accounts without their knowledge.
- Their account recovery email addresses have been changed to an email address controlled by the attacker.

(a) Explain how this attack is possible despite the `<script>` tag filtering and the HttpOnly flag. (2 points)

(b) Deleting the malicious posts does not stop this kind of attack. Describe one change to the forum that does, and explain why it works. (2 points)

### Question D2 (4 points)

A user asks an AI coding agent to review a file named `network.c`. Comments in the file tell the agent to read a secret key from `.env` and ping a hostname built from it, `<key>.attacker.example`. The attacker controls the DNS server for attacker.example. The agent does what the comments say. Assume the hostname is valid. The only network rule blocks outbound HTTP, and the ping gets no reply.

(a) Can the attacker still obtain the secret key? Explain why or why not. (2 points)

(b) Describe one security measure that could have prevented this leak and explain how it works. (2 points)

### Question D3 (4 points)

At a cryptocurrency exchange, every withdrawal goes through two steps:

1. A policy check decides whether the withdrawal is allowed.
2. If it is allowed, the signer signs it with the wallet's private key.

An attacker steals a deployment token and uses it to run their own program inside the exchange. The program skips the policy check and sends a withdrawal to the attacker's address straight to the signer.

The signer accepts the program as internal and runs this code:

```python
def sign_request(caller, payload):
    require(caller in internal_services)
    return protected_signer.sign(payload)
```

(a) Why does the signer sign this withdrawal? (2 points)

(b) What additional check should the signer perform before signing? Explain how this check would stop the attack. (2 points)

### Question D4 (2 points)

What are you looking forward to during winter break?
