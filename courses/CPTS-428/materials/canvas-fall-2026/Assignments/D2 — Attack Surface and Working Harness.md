# D2 — Attack Surface and Working Harness

**Due:** 2026-10-26 23:59

D2 — Attack Surface and Working Harness

D2 focuses on building the infrastructure to run experiments and measure results.

1. **Attack surface analysis**

One page. What is the attack surface, or for Track C the programs or cases? One row each; a table is fine. Clarity beats length.

- Track A: Identify every channel through which content reaches the agent, including page text, hidden elements, images, document metadata, tool results, and content stored from earlier turns. For each channel, explain whether the agent sees the content and what would be needed to introduce instructions through it.
- Track B: Identify every entry point that parses untrusted input. Explain which are reachable from the API you plan to harness and which require you to satisfy guards or other conditions first.
- Track C: List all programs or test cases and their build status. For any that failed to build, explain what you replaced them with.

2. **Working harness**

A harness is the code around the thing you are testing. It feeds inputs in, collects what comes out, and writes down the result. It is what turns "we tried it" into "we ran it N times and here is the number." Build a harness that:

- Runs end to end from a clean checkout of your repository.
- Produces a numerical result, even if it is zero.

Track C: The harness runs each tool on all your programs or test cases and generates one row per case–tool pair.

The grader will clone your repository and run your harness. Pin your dependencies and make sure it works outside your own laptop's environment.

Build the harness before you have results. Its purpose is to produce them.

3. **What to submit**

A PDF containing:

- Your analysis from section 1.
- A link to your repository.
- The exact commands to run your harness.
- An AI Use Appendix at the end.

The harness and the commands must be in the repository, not only in the PDF.

If your repository is private, add the TA as a collaborator before the deadline: **refaat31**. GitHub invitations have to be accepted, so do this early rather than on the due date. A repository the grader cannot clone counts as not reproducible.

4. **Grading**

D2 is assessed using three rubric rows:

- P1: Methodology, from your written analysis.
- P2: Reproducibility, from cloning your repository and re-running the harness.
- P5: Communication, from the written analysis.

P3 and P4 are not assessed at this checkpoint. You are not expected to have results yet.

Common problems include relying on one person's local environment and unpinned dependencies. Pay particular attention to reproducibility.

5. **AI use**

AI use is permitted. For Track A, AI systems are also the subject of testing.

In your AI Use Appendix, state which tools you used, what you used them for, and what you changed. Accurate disclosure is never penalized. Missing or false disclosure is an academic integrity matter.

6. **Ethics**

Test only within your approved D1 scope. Use synthetic data, never real user data.

7. **Getting help**

Use the Canvas Discussion Board or attend office hours:

- Refaat Alamgir: Friday, 4:00–6:00 pm, EME B26 or Zoom.
- Xu Lin: Monday and Wednesday, 4:00–5:30 pm, EME B45 or Zoom.

[Original exported HTML](D2%20%E2%80%94%20Attack%20Surface%20and%20Working%20Harness.html)
