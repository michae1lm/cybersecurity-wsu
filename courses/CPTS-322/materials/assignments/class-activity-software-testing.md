# Class Activity: Software Testing 

**Due:** 2026-11-13 23:59

<div>

**Time:** 20 minutes · **Total:** 10 points

Work individually and submit your own answers. Complete the activity on paper using the requirements and decision rules below.

## Scenario — Campus Equipment Checkout

The campus equipment desk lends laptops and cameras. Each request is for one item.

<div>

<div>

<div>

| ID  | Requirement                                                                                                                                                        |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1  | Approve a checkout only when the student’s account is active, the item is available, and the student has fewer than three active loans. Reject all other requests. |
| R2  | On approval, add one loan to the student’s account and mark the item unavailable. On rejection, leave the loan count and item availability unchanged.              |
| R3  | At least 9 out of 10 first-time student users must be able to complete an eligible checkout within two minutes without staff assistance.                           |

</div>

</div>

</div>

### Part A — Black-box testing · 7 minutes · 4 points

Complete this part using only the requirements above. Then move to Part B.

1.  Classify R1, R2, and R3 as **functional** or **non-functional**. Briefly explain your classification of R3. **(1 point)**
2.  For each case, write the **expected decision**, **final loan count**, and **final item availability**. **(1 point per case)**

<div>

<div>

<div>

| Case | Account  | Starting loans | Item initially available? | Expected decision | Final loan count | Item available at the end? |
|------|----------|----------------|---------------------------|-------------------|------------------|----------------------------|
| A    | Active   | 2              | Yes                       |                   |                  |                            |
| B    | Active   | 3              | Yes                       |                   |                  |                            |
| C    | Inactive | 0              | Yes                       |                   |                  |                            |

</div>

</div>

</div>

### Part B — White-box testing · 7 minutes · 3 points

The checkout system uses these decision rules in order.

<div>

    If the account is inactive, return Reject.
    If the item is unavailable, return Reject.
    If the student has more than three active loans, return Reject.
    Otherwise, return Approve.

</div>

1.  Trace cases A, B, and C by hand. For each case, record the decision returned and mark it **Pass** or **Fail** by comparing it with your expected decision. **(1 point)**
2.  Identify the faulty rule and rewrite it in plain English. **(1 point)**
3.  In one or two sentences, explain why tracing these rules is both a **white-box check** and a **unit-level check**. **(1 point)**

### Part C — V-Model, verification, and validation · 6 minutes · 3 points

1.  Match each development stage to its V-Model test level. **(1 point)**

    <div>

    <div>

    <div>

    | Development stage          | Test level |
    |----------------------------|------------|
    | Requirements analysis      |            |
    | System design              |            |
    | High-level software design |            |
    | Detailed module design     |            |

    </div>

    </div>

    </div>

    **Test levels:** Acceptance testing, integration testing, system testing, unit testing.

2.  Label each activity **verification** or **validation** and give a brief reason. **(1 point)**

    - A reviewer checks the decision rules against the written three-loan limit.
    - First-time students try the checkout process. The team observes whether they can complete it on their own during a typical visit.

3.  After the decision rule is fixed, all three decision checks pass. Describe **one defect that could still exist in the checkout workflow** and a manual test that could reveal it. **(1 point)**

</div>
