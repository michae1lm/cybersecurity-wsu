# D4 - Final Report and Presentation

**Due:** 2026-12-11 23:59

## D4: Final Report and Presentation

D4 is the final deliverable. Try to break your D3 mitigation, write a final report covering the whole project, record a demo video, and present your work in class. Stay within your D1 scope, and use canary tokens and synthetic data, never real user data.

### Attack your own mitigation

Try to get past your D3 mitigation, using everything you know about how it works.

- Track A: build new attacks aimed at your defense. For example, reword an injection so it slips past the defense, or use a vector the defense does not check.
- Track B: fuzz the patched or hardened build, and look for other ways to reach the same bug.
- Track C: run your improvement on cases you did not use to build it, and look for cases it makes worse.

If you got past it, show how, and say what a stronger version would look like. If you did not, list what you tried and why each attempt failed. “We could not break it” earns no credit for this section unless you show what you tried. Measure these attempts the same way as in D3.

### Repository

Your project must run from a clean checkout. Add a README that a stranger can follow: what to install, how to build, and how to reproduce each number in your report. As in D3, every number needs its raw results in the repository.

Your commit history is part of the grade, and it is the main evidence of who did what. Commit as you go, not all at once before the deadline.

### Demo video

Three minutes or less. Show your work running: the attack or measurement, the mitigation, and the numbers. A recording of slides is not a demo. Put the link in your PDF, and check that the grader can open it without requesting access.

### What to submit

One PDF per team on Canvas, named `D4-<team name>.pdf`. This is your final report: one document that someone outside the course can follow without having read D1 to D3. Rewrite it; do not paste the earlier deliverables together. Code and raw results stay in your repository.

The PDF has these sections, in order:

1. Links: repository, final commit hash, and demo video.
2. Target and threat model: what you targeted and why, and your threat model. Track C gives its measurement plan instead.
3. Method: what you built and how you measured it.
4. Results: what you found, with numbers.
5. Mitigation: what you built, with before and after.
6. Attacking your mitigation: what you tried and what happened. Explain which attackers your mitigation can stop and which it cannot, including an attacker who has read your code. Track C describes the new cases it tested instead: which ones the improvement helps, leaves unchanged, or makes worse.
7. Lessons: what you would do differently with another month.
8. Related work (528 only): at least three papers from top security venues, such as IEEE S&P, USENIX Security, ACM CCS and NDSS. Say what is already known, and what your result adds, confirms or contradicts.
9. Generalization (528 only): what else your result applies to beyond your own targets, and how you would test that at scale.
10. AI Use Appendix: which AI tools you used, what for, and what you changed. Accurate disclosure never costs marks. Missing or false disclosure is an academic integrity matter.

### Presentation

Every team presents in class on December 2, 4, 7, 9 or 11. Each team gets 10 minutes: 8 to present and 2 for questions. One person signs up for the whole team at [ctf.xlin.online/present](https://ctf.xlin.online/present), first come, first served. Bring any adapters needed to connect it to the projector. At 8 minutes the talk ends, finished or not.

Pick the most interesting thing you found and build the talk around it. Do not play the full demo video during your talk. You may show an excerpt of up to one minute.

528 teams must also discuss related work and generalization within the same 8 minutes.

[Original exported HTML](D4%20-%20Final%20Report%20and%20Presentation.html)
