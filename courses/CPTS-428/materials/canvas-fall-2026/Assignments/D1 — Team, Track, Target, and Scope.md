# D1 — Team, Track, Target, and Scope

**Due:** 2026-09-15 23:59

## D1 — Team, Track, Target, and Scope

CptS 428/528, Fall 2026 · Due Sunday, September 13, 11:59 pm · 4% of the course grade

The point of D1 is to decide, in writing, what you are attacking and where the boundaries are before anyone touches anything.

---

### What to submit

#### 1. Team

Names of 3 or 4 members (four is the norm), and whether each of you is enrolled in 428 or 528.

#### 2. Track

Track A — AI Agent Trap and Remediation, Track B — Open-Source Fuzzing Campaign, or Track C — scale up a lab, which is one of exactly two options:

- Decompiler bake-off. Ten open-source programs you compile yourself, each at `-O0`, `-O2` and `-Os`, stripped. Three decompilers, one of which must be Ghidra. Report accuracy per tool at each optimisation level.
- CodeQL against a model. Thirty known CVEs, each in a real project at the vulnerable commit. Run CodeQL and a model over the same corpus and report precision and recall for both, plus every case where they disagree.

#### 3. Target

Name it precisely enough that someone else could obtain the same thing:

- Track A: the application you will build, the agent(s) you will test it against, and the exact model versions you intend to pin.
- Track B: the open-source project, the repository URL, and the commit hash you will fuzz.
- Track C, bake-off: the ten programs, with a repository URL and commit hash for each, the compiler and version you will build them with, and the three decompilers with their versions.
- Track C, CodeQL: the thirty cases, each as a CVE identifier, project, and commit hash, plus the CodeQL version and query pack, and the exact model you will compare against.

"A web app" and "some C library" are not targets. Neither is "thirty CVEs" without the list.

#### 4. Threat model, or measurement plan

Track A and Track B write a threat model. Half a page to a page, answering four questions:

1. Who is the attacker? What access do they start with?
2. What do they control? Be specific: a page the agent visits, a file the parser reads.
3. What are they trying to achieve? State the security property you intend to violate.
4. What are you not claiming? A result without a boundary cannot be evaluated.

A threat model is not a list of vulnerabilities you hope to find. It is a statement of the rules of the game you are about to play.

Track C writes a measurement plan instead, the same length. There is no attacker in a measurement study, so the four questions are different ones:

1. How did you choose the ten programs, or the thirty cases?
2. What is the ground truth, and how do you know it is right?
3. What counts as a hit? Write that rule down now, not after you have seen the results.
4. What could make your result wrong?

#### 5. Scope statement

- What you will touch, and what you will not. Name the machines, accounts and repositories, not categories.
- Where the work runs: localhost, a private VM, or behind authentication.
- Track A: whose API keys and accounts you will use.
- Track B: if your fuzzer finds a real bug, whether you will tell the project's maintainers, and how
- Track C: what you do if you find a real bug

---

### Submit on Canvas

One PDF, submitted once for the whole team.

Name the file `D1-<team name>.pdf`.

The PDF is the five sections above, in that order, with the headings kept so I can find them:

1. Team
2. Track
3. Target
4. Threat model, or measurement plan
5. Scope statement

Then the AI Use Appendix at the end.

### Using AI

Permitted and expected.  End your submission with an AI Use Appendix: which tools, what for, what you changed. An accurate disclosure is never penalized; a missing or false one is an academic integrity matter.

### Ethics

Test only what your D1 scope covers. Canary tokens and synthetic data only, never real user data.

### Getting help

Canvas Discussion Board, TA office hours.

- Yuqi Zheng (TA) — office hours Friday 1:00–3:00 pm and 5:00–6:00 pm, EME B26 or Zoom · yuqi.zheng@wsu.edu

[Original exported HTML](D1%20%E2%80%94%20Team%2C%20Track%2C%20Target%2C%20and%20Scope.html)
