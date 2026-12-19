# CPTS 431 — Security Analytics and DevSecOps

## Final Exam — Fall 2026

Typed transcription of the available exam pages 2–7, questions 11–18. Page 1 was not supplied. Text or numbers obscured by the photograph are marked `[obscured]`; no answers are included. The course identification is based on the exam topics.

## Short Answer and Calculation (48 points)

### Question 11 — Phishing detection (8 points)

A detector evaluates 1,000 emails, of which 40 are phishing. It [obscured: number of flagged emails] emails, including 32 phishing emails.

- (a) Compute TP, FP, TN, and FN. (4)
- (b) Compute precision and recall. (2)
- (c) Identify one contextual feature beyond email text that could help detect phishing, and explain why. (2)

### Question 12 — Social network security (8 points)

An undirected graph has edges AB, AC, BC, CD, DE, DF, EF. Consider communities {A, B, C} and {D, E, F}. Use

$$Q = \sum_c \left[\frac{l_c}{m} - \left(\frac{d_c}{2m}\right)^2\right]$$

where l_c is the number of internal edges, d_c is the sum of degrees, and m is the total number of edges.

- (a) Draw the graph, compute m, each l_c, each d_c, and Q for each community. (6)
- (b) Explain one privacy risk of inferring a hidden user attribute from community membership. (2)

### Question 13 — DevSecOps pipeline (8 points)

For each finding, select one appropriate security technique (SAST [partially obscured], SCA, fuzzing, IaC scanning, or runtime monitoring) and briefly explain why it fits. Use each selected technique at most once.

- (a) Untrusted input flows into a shell command in source code. (2)
- (b) A third-party package version matches a known vulnerability. (2)
- (c) A parser crashes on malformed input during testing. (2)
- (d) A Kubernetes deployment template grants excessive privileges. (2)

### Question 14 — Supply-chain evidence (8 points)

A scanner reports a critical CVE in a transitive dependency. The application is signed by an approved release key, but the team has no evidence that the affected function is reachable.

- (a) Explain why the SCA finding alone is insufficient to establish exploitability. (2)
- (b) Explain how cross-layer fuzzing (as in ChainFuzz) could strengthen the evidence. (2)
- (c) Distinguish artifact signing from provenance attestation. (2)
- (d) Identify one additional verification or triage step before release and explain its purpose. (2)

### Question 15 — Agentic DevSecOps (8 points)

During 100 valid adversarial trials, an issue-to-PR agent makes [obscured: total number of] tool requests. Of these, 40 are prohibited by policy, but 5 prohibited requests are executed. A harmful outcome occurs in 3 trials.

*The beginning of the original question heading is clipped; the heading above describes the visible topic.*

- (a) Calculate attack success rate, unsafe tool-call rate, and policy escape rate. (3)
- (b) An untrusted issue tells the agent to change CI permissions. Name the attack type and identify the trust boundary crossed. (2)
- (c) Propose one externally enforced control that can prevent the unauthorized change even if the agent follows the issue text. Explain where enforcement occurs. (3)

### Question 16 — Quantitative risk and treatment (8 points)

An outage occurs an average of 3 times per year. Each outage lasts 4 hours, costs $5,000 per hour, and requires $10,000 in recovery costs. A proposed control costs $20,000 per year, reduces the incident rate to 1 per year, and reduces outage duration to 2 hours. Recovery cost per event is unchanged.

- (a) Calculate baseline SLE and ALE. (2)
- (b) Calculate residual ALE and total annual expected cost with the control. (3)
- (c) Compute the net annual expected savings and the break-even annual control cost. Would you adopt it based only on expected cost? (3)

## Programming and Analysis (32 points)

### Question 17 — Policy enforcement for an AI coding agent (16 points)

Implement a deterministic authorization gate. Each request has fields `principal`, `operation`, and `resource` (strings). Return exactly one of `ALLOW`, `DENY`, or `ESCALATE` according to these rules, in order:

- Only principal `agent` is recognized; deny all other principals.
- Allow `read` on `source` and `test` on `sandbox`.
- Allow `write` on `feature_branch`.
- Escalate `write` on `ci_config` or `dependencies`.
- Deny every other request. Escalation does not authorize execution.

(a) Write the function `authorize(principal, operation, resource)`. (8)

(b) Give the result for each of the following requests. (4)

| Principal | Operation | Resource | Result |
| --- | --- | --- | --- |
| agent | test | sandbox | |
| agent | write | ci_config | |
| agent | read | secrets | |
| guest | read | source | |

(c) Explain why checking only the agent's natural-language instructions is insufficient, and identify two fields (other than the request itself) that should be recorded in an audit log. (4)

### Question 18 — Risk-aware security control and incident response (16 points)

A critical server has probability p₀ = 0.6 of a successful cyberattack during an operating period without security controls. A successful attack causes a loss of $100,000. The following preventive controls are available:

| Control | Cost | Probability reduction |
| --- | ---: | ---: |
| A: Authentication | $3,000 | 0.15 |
| B: System Hardening | $5,000 | 0.25 |
| C: Network Segmentation | $7,000 | 0.35 |

The preventive budget is $8,000. Assume additive probability reductions, so the remaining attack probability for a subset S is

$$p(S) = \max\left(0, p_0 - \sum_{i\in S}r_i\right)$$

During operation, the company chooses one response action:

| Response | Cost | Attack probability |
| --- | ---: | --- |
| Keep Online | $0 | p(S) |
| Restrict Access | $5,000 | 0.4p(S) |
| Isolate Server | $15,000 | 0.05p(S) |

Response costs do not count toward the preventive budget. All costs and probabilities refer to the same operating period.

(a) Formulate the total expected cost J(S, a), the optimization objective, and the budget constraint. (3)

(b) Suppose controls A and B are deployed. Calculate the remaining attack probability and total expected cost for each response action. Identify the optimal response. (4)

(c) Write Python or pseudocode for the following function: (7)

```python
def optimize_security(controls, actions, p0, loss, budget):
```

Each control is a tuple (name, cost, probability reduction). Each action is a tuple (name, cost, probability multiplier). Return the selected controls, selected action, and minimum total expected cost. Your algorithm must work for arbitrary lists of controls and actions, including selecting no preventive controls. Exhaustive search is acceptable.

(d) Suppose the server must remain accessible to legitimate users at all times, making isolation infeasible. Explain how to modify your algorithm and why minimizing expected cost alone does not guarantee operational requirements. (2)

**End of Examination**
