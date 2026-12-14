# CptS 428/528 CTF — techniques and study notes

[Course home](../README.md) · [Materials](README.md) · [Course CTF](https://ctf.xlin.online/challenges)

This reference summarizes the 19 course CTF challenge descriptions supplied by Michael Morris. It is a study aid, not a flag list or a verified solution set. Use the designated course lab for exercises.

| Challenge | Technique | Main lesson |
| --- | --- | --- |
| A Note to Self | ROT13 / Caesar substitution | Encoding and simple substitution do not protect secrets. |
| Look Closer | HTML source inspection | Hidden content sent to the browser is not secret. |
| You Told Me Where | robots.txt discovery | Crawler instructions do not enforce access control. |
| A Talkative Server | HTTP response inspection | Headers can expose information absent from the rendered page. |
| Who Do You Think I Am | Cookie tampering | Client-controlled identity claims must not be trusted. |
| Somebody Else's Receipt | IDOR | Authorize each object access independently. |
| Staff Discount | Client-side validation | Security-critical checks must be enforced on the server. |
| Backwards | Static binary analysis | Embedded strings can disclose transformed secrets. |
| Off By Position | Algorithm reverse engineering | Inspect position-dependent transformations rather than guessing. |
| Fetch It For Me | SSRF and attack chaining | Restrict server-side destinations and privileges. |
| Ask It Nicely | Dynamic analysis | Observe runtime comparisons and values. |
| Not While You're Watching | Anti-debugging | A program can change behavior when monitored. |
| Nothing Found Here | HTML inspection and decoding | Invisible or encoded content remains accessible to the recipient. |
| Return to Sender | Stack overflow / ret2win | Out-of-bounds writes can corrupt control flow. |
| It Believed You | Format string vulnerability | Separate user data from format instructions. |
| The Confused Deputy | Indirect prompt injection | A privileged agent can misuse tools on untrusted input. |
| A Tag Is Not A Fence | Information-flow policy bypass | Sensitive labels must propagate correctly across tools. |
| Peekaboo | SSRF and incomplete filtering | Denylists are not a complete destination policy. |
| Peekaboo, Patched | Redirect-based SSRF | Apply destination policy to subsequent requests, not just the first URL. |

## Exam review

- Static analysis examines a program without executing it. Dynamic analysis observes execution.
- Authentication establishes identity; authorization establishes permission for a specific action or object.
- A server-side request may reach internal resources that the user cannot reach directly. Validate destinations and redirects, and restrict network access.
- Memory safety and fixed format strings prevent distinct classes of bugs. Stack canaries, ASLR, NX, CFI and shadow stacks provide different mitigation layers.
- A confused deputy is a privileged component induced to misuse its permissions. Enforce permissions independently of model behavior.
- Agent Rule of Two: untrusted input, sensitive data and external actions form a high-risk combination.
- Security labels and provenance must survive data transformations; changing a label does not make private data public.
- Common theme: separate instructions from data; enforce trust boundaries at the component that performs the action.

## TicketTrap connection

[TicketTrap repository](https://github.com/amanverma-wsu/ticket-trap) (course team repository; access may be restricted).

The project evaluates a simulated help-desk agent using baseline, prompt-only and application-enforced configurations. It distinguishes unauthorized attempts, successful reads, confirmed leakage and legitimate task completion.
