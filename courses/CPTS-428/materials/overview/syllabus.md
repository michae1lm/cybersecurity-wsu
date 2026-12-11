# Syllabus — 2026-Fall-CPT_S-428-PULLM-1-01-05023-Software Security, Reverse Eng

## CptS 428 / 528

### Software Security and Reverse Engineering

### Fall 2026 

**Meeting time:** Monday, Wednesday, Friday, 3:10–4:00 pm · August 24 – December 11, 2026  
**Location:** SPRK 335

------------------------------------------------------------------------

### Instructor

**Xu Lin**  
Office: EME B45 · Zoom: https://wsu.zoom.us/my/xlinwsu (ID [phone omitted])  
Email: [email omitted]  
Office hours: Monday & Wednesday, 4:00–5:30 pm (immediately after class), in person and on Zoom, or by appointment

### Teaching Assistant

**Refaat Mohammad Alamgir**  
Office: EME B26  
Zoom:   
Email: [email omitted]  
Office hours: Friday, 4:00–6:00 pm, in person and on Zoom: https://wsu.zoom.us/j/89819324815?pwd=RYaZgNVaqZuB8j9I3r7JWbaPBseVwO.1

------------------------------------------------------------------------

### Course Description

This course teaches you to find security defects in software you did not write, and to fix them.

Its core is the practitioner's toolkit for analyzing software you have no source or documentation for: x86-64 and program memory layout, static and dynamic reverse engineering, memory-safety defects and the mitigations built to stop them, binary analysis, source-level static and taint analysis, symbolic execution, and fuzzing. The course extends that toolkit to two areas where these skills are now in heavy demand, web applications and the AI agents operating on them, and applies it to malware analysis, operating system security, and digital forensics.

Every unit asks the same question: **how do you find a flaw, prove it matters, and fix it in a way that survives an adaptive attacker?** You answer it three times over, on binaries, on source code, and on agent-driven web systems, and once at length in a semester-long team project.  
The work is weighted toward things you can show someone afterward: reproducible harnesses  
with measured success rates, a repository that runs from a clean checkout, a live demo, and for some of you a fix shipped into real software.

------------------------------------------------------------------------

### Prerequisites

**Prerequisite:** CPT S 327 with a C or better; admitted to a major or minor in EECS or Data Analytics.

------------------------------------------------------------------------

### Student Learning Objectives

Students will be able to:

1.  Describe cybersecurity practice using correct technical terms with concrete examples.
2.  Interpret key concepts in defense and attack, and differentiate among similar ones.
3.  Identify countermeasures against common risks, threats, and attacks.
4.  Employ mitigating strategies and tools to detect, assess, and diagnose security defects.
5.  Explain the criticality and challenges of systematic assurance across the full stack.
6.  **(528)** Combine techniques and tools to evaluate and counteract common threats.
7.  **(528)** Describe strengths and limitations of existing strategies and future needs.

------------------------------------------------------------------------

### Materials

**No textbook is required.** Lectures and lab handouts serve as the primary material.

**Recommended reading.** None of these are required, and three of the four are free online.

- Dennis Andriesse, *Practical Binary Analysis*, No Starch Press, 2018. The closest thing this course has to a textbook. It covers reverse engineering, binary analysis, and symbolic execution.
- *The Fuzzing Book* at https://fuzzingbook.org/. Free and interactive, and the best preparation there is for Lab 3 and the fuzzing project track.
- PortSwigger's Web Security Academy. Free interactive labs that stay current with the field. Worth working through before we get to the web unit.
- The OWASP Top 10 for LLM Applications. Free, short, and the reference for the agent security unit. Expect questions from it on the final.

------------------------------------------------------------------------

### Topics Outline and Schedule

| Week             | Topics                                                                                           | Due                    |
|------------------|--------------------------------------------------------------------------------------------------|------------------------|
| **W1** (Aug 24)  | Logistics, **ethics and authorized use**, project tracks; threat modeling and the attack surface |                        |
| **W2** (Aug 31)  | Static reverse engineering with Ghidra; OS and system security                                   | **Lab1 (Sun, Sep 6)**  |
| **W3** (Sep 7)   | *No class Monday, Labor Day.* Dynamic analysis and debugging                                     | **D1 (Tue, Sep 15)**   |
| **W4** (Sep 14)  | Web security: browser model, injection, access control                                           |                        |
| **W5** (Sep 21)  | Memory-safety defects; exploitation and modern mitigations                                       | **Lab2 (Mon, Sep 28)** |
| **W6** (Sep 28)  | Agent and LLM security; fuzzing with AFL++ and libFuzzer                                         |                        |
| **W7** (Oct 5)   | Agent security defenses                                                                          | **Lab3 (Fri, Oct 9)**  |
| **W8** (Oct 12)  | Technical interviews, Round 1                                                                    |                        |
| **W9** (Oct 19)  | Responsible disclosure and the CVE process; source code analysis                                 | **D2 (Fri, Oct 23)**   |
| **W10** (Oct 26) | Taint-Analysis and binary rewriting                                                              |                        |
| **W11** (Nov 2)  | Malware analysis and anti-analysis; ML systems security *(528 emphasis)*                         | **Lab4 (Fri, Nov 6)**  |
| **W12** (Nov 9)  | *No class Wednesday, Veterans Day.* Digital forensics and anti-forensics                         |                        |
| **W13** (Nov 16) | Guest lectures                                                                                   | **D3 (Fri, Nov 20)**   |
| **W14** (Nov 23) | *Thanksgiving break, no class*                                                                   |                        |
| **W15** (Nov 30) | Advanced topics; final exam review                                                               | **D4 (Fri, Dec 4)**    |
| **W16** (Dec 7)  | Project presentations and demos; course wrap-up                                                  |                        |

**Final exam:** Monday, December 14, 7:30–9:30 pm

*This schedule is tentative.*

------------------------------------------------------------------------

### Grading

| Component                         | Weight             | Individual or group |
|-----------------------------------|--------------------|---------------------|
| Participation and in-class work   | 5%                 | Individual          |
| Hands-on labs (4)                 | 20%                | Individual          |
| Technical interviews (2)          | 10%                | Individual          |
| Course project (5 deliverables)   | 40%                | Group               |
| Final exam (written, closed-book) | 25%                | Individual          |
| **Total**                         | **100%**           | **60% individual**  |
| *Extra credit*                    | *up to +50 points* | *Individual*        |

#### Letter grade scale

| Score     | Grade | Score     | Grade | Score     | Grade |
|-----------|-------|-----------|-------|-----------|-------|
| ≥ 93      | A     | \[80, 83) | B−    | \[66, 70) | D+    |
| \[90, 93) | A−    | \[77, 80) | C+    | \[60, 66) | D     |
| \[87, 90) | B+    | \[73, 77) | C     | \< 60     | F     |
| \[83, 87) | B     | \[70, 73) | C−    |           |       |

------------------------------------------------------------------------

### Hands-On Labs (25%)

Four individual labs. Each is graded on a working artifact plus a written explanation. The explanation is the larger half of the grade, and it always asks the same three questions:

1.  What exactly happened at the machine level?
2.  What is the root cause, the specific programming or design error?
3.  What is the correct fix, and what would an attacker try next against that fix?

| Lab       | Topic                      |
|-----------|----------------------------|
| **Lab 1** | Static reverse engineering |
| **Lab 2** | Web exploitation           |
| **Lab 3** | Fuzzing                    |
| **Lab 4** | Source analysis            |

528 students complete an additional advanced section in each lab, specified in the lab handout.

------------------------------------------------------------------------

### Technical Interviews (10%)

Twice during the semester you will sit for a **five-minute oral interview** about work you have already submitted: why your approach worked, what the root cause was, and one follow-up question you have not seen before. The format follows an industry technical interview.

Missing your slot without rescheduling at least 24 hours in advance scores 0 for that round. Interviews are not recorded; the assessor's written notes are the record if a score is challenged.

**No AI assistance is permitted during interviews.** This is a live conversation about work you submitted.

------------------------------------------------------------------------

### Course Project (40%)

A semester-long group project in teams of 3 or 4, measured by five deliverables spread across the semester. You choose one of two tracks:

- **Track A: AI Agent Trap and Remediation.** Build a web application that causes an AI agent operating on it to take an unauthorized action, measure how often it works, build a defense, then attack your own defense.
- **Track B: Open-Source Fuzzing Campaign.** Build a fuzzing harness for a real open-source C project, run a real campaign, and root-cause whatever falls out.

You may instead propose scaling up one of the **labs** into a project. 

Each member of the group will initially receive the same credit based on the quality and timeliness of group submissions, and will be later adjusted according to in-group peer evaluation by the end of the project period.

Unless specified otherwise, each lab and project deliverable shall be created and submitted electronically as a single PDF on Canvas prior to the deadline, which is 11:59 pm of the posted due  
date.

------------------------------------------------------------------------

### Final Exam (25%)

**Monday, December 14, 2026, 7:30–9:30 pm.** Written, on paper, closed-book, no electronic devices, no AI assistance.

------------------------------------------------------------------------

### Extra Credit (up to +50 points)

All extra credit is **optional**. It is never required for any grade including an A, and your final course score is capped at 100 regardless of how much you earn. Extra credit requires a credential issued by an external party that can be independently verified and that is attributable to you individually.

| Achievement                                                                                                                     | Points  |
|---------------------------------------------------------------------------------------------------------------------------------|---------|
| A bug bounty program with a published safe-harbor policy moves your report to **Triaged**                                       | **+5**  |
| A shipped fix: an open-source project **merged your fix or published an advisory**, or a bug bounty report reaches **Resolved** | **+25** |
| The same finding receives an **assigned CVE ID**                                                                                | **+50** |

These are milestones, not additions: a report that is triaged and then resolved is worth 25, not 30. The +50 cap applies across all findings. CVE assignment runs on a numbering authority's timeline, so you lose nothing if the number never arrives.

**Bug bounty routes** include the platforms (HackerOne, Bugcrowd, Intigriti) and vendors' own programs (Google VRP, Microsoft MSRC, Apple Security Bounty). Duplicates and informative-only closures do not count. Credit is earned by the report's status; whether you accept a payment is separate, and up to you.

**Open-source routes** must be a project you do not maintain or contribute to.

Where a finding comes from a project team, the bonus goes to each student who can be shown to have contributed.

**Deadline:** evidence submitted by **Friday, December 11**, the last day of instruction.

------------------------------------------------------------------------

### Ethics, Authorized Use, and Legal Boundaries

This course teaches vulnerability discovery, exploitation, malware analysis, and adversarial testing of AI systems. These skills are legal, valuable, and in demand, **when applied to systems you own or have written authorization to test.** Anywhere else, the same keystrokes are a crime. **Do not do it.** Nothing in this course authorizes you to touch a system you were not given permission to touch.

**Rules for this course:**

1.  **Test only what you own or are authorized to test.** Course-provided VMs and targets, your own systems, intentionally vulnerable applications, and formally scoped bug bounty programs. Never WSU systems, WSU networks, classmates' machines, or any third party.
2.  **Agent testing (Track A):** use your own API keys, accounts, or locally hosted models. Never target another person's deployed agent. Your application must run on localhost or behind authentication. **It must not be reachable in a way that could catch a real user's agent.**
3.  **Never exfiltrate real data.** Use canary tokens and synthetic data exclusively. This applies to every track and to all extra credit.
4.  **Malware samples:** analyze only instructor-provided samples, only inside an isolated VM with networking disabled or contained. Do not download live samples. Do not redistribute anything.
5.  **Disclosure:** follow the affected project's or vendor's published process. Do not publish working exploit details for unpatched third-party software without written approval from the instructor.
6.  **Provider terms of service:** stay within your own account, and read your provider's usage policy before you begin. Those terms are theirs, not mine, and they change.
7.  **When you are unsure, ask before you act.** Asking is always free. There is no scenario in this course where you need to act first and check later.

Violations are handled as academic integrity violations *and*, where applicable, referred to the Center for Community Standards. Where conduct may be criminal, the university's obligations are not within the instructor's discretion.

------------------------------------------------------------------------

### Policy on the Use of AI

**Short version: use it, disclose it, and be able to explain everything you submit.**

| Component                    | AI use                                                                                          |
|------------------------------|-------------------------------------------------------------------------------------------------|
| Code, harnesses, tooling     | **Permitted and encouraged**, with disclosure                                                   |
| Project work                 | **Permitted and expected**. On Track A, AI systems are the subject under test.                  |
| Written analysis and reports | **Write your own prose.** The code may be AI-assisted; the reasoning must be in your sentences. |
| Technical interviews         | **Not permitted**, live conversation                                                            |
| Final exam                   | **Not permitted**, closed-book, on paper                                                        |

Three conditions come with the permission, and they are not negotiable:

1.  **Learn the thing anyway.** The tool is not the skill. If every model went offline tomorrow, you should still be able to do the work, slower but able.
2.  **Check every line it writes.** You are responsible for what you submit. A model's characteristic failure is being confident and wrong, and noticing that is the job this course trains you for.
3.  **Write your own prose.** Writing is how you find out whether you understood something. When a model writes your root-cause paragraph, neither of us learns whether you understood it.

**Disclosure requirement.** Every lab and deliverable ends with a short **AI Use Appendix**: which tools you used, what you used them for, and what you changed. A few sentences is enough. An accurate disclosure is never penalized. A missing or false disclosure is an academic integrity violation.

How authenticity is verified in this course. 

- **Technical interviews**: you explain your own work, live
- **Live demos**: your artifact runs in front of us
- **Individualized lab material**: labs come in variants, and some are generated per student. Your answer is not necessarily your neighbour's answer
- **Git commit history**: process is visible, not just the product

The standard is simple: **you are responsible for everything you submit, and you must be able to explain any part of it on request.** If AI wrote something you cannot explain, you have not done the assignment, regardless of whether the code works.

------------------------------------------------------------------------

### Late Submission Policy

One policy, applying to all labs and project deliverables:

- **10% deduction per calendar day late**, to a maximum of **5 days**, after which the submission scores 0.
- No advance notice is required for the standard penalty to apply. Just submit as soon as you can.
- The instructor may allow for late submissions without penalty if extenuating cases are explained in an email sent to the instructor.
- The technical interviews and the final exam are not subject to this policy.

Note that by the end of the semester, missing any project deliverable will lead to an "I" (incomplete) grade except for extenuating cases communicated to the instructor in advance -- the I grade for a student means the student does not complete the course. Students missing an exam by the end of the semester will also receive an "I" grade for this course.

------------------------------------------------------------------------

### Participation (5%)

Participation credit comes from the in-class exercises, which are submitted during the session.

Please silence personal electronics and arrive on time. Laptops are expected and encouraged. This is a hands-on course.

------------------------------------------------------------------------

### Communication

We will communicate announcements, assignments, lecture materials and other learning resources all on Canvas. In particular, we will host off-class Q&A through the Discussion Board on Canvas. Canvas is also the portal to be used for project deliverables submission and grading. For questions on course materials, lectures, and course project milestones, contact the instructor on the Discussion Board by sending posts instead of by emails, so as to facilitate communication. You have options for sending private (anonymous) posts. Make sure you subscribe to each of the forums there so that you won't be missing important information about the course logistics and extended lecture discussions initiated by questions raised by other students.

------------------------------------------------------------------------

### Expectations for 428 versus 528 Students

This is a conjoined course. Coursework and learning objectives are common except as follows:

- SLOs 6 and 7 apply to 528 students; SLOs 1 to 5 apply to both.
- Every lab has an additional advanced section for 528 students, specified in that lab's handout.
- The project carries an additional requirement for 528 teams, specified in the deliverable documents: the result must be generalized or defended rather than merely produced, and the report must position it against published research.
- The final exam includes a few additional questions for 528 students, mapped to SLOs 6 and 7.
- ML systems security and advanced binary analysis are examined in depth for 528 students and at survey level for 428.

The 528 extensions are part of the same assignment, not extra credit, and both groups are graded on the same scale.

------------------------------------------------------------------------

### Collaboration in This Course

Sharing lab solutions, flags, exploit scripts, or write-ups is not permitted, nor is using solutions from previous offerings of this course, nor posting course lab solutions publicly. Public write-ups for *public* CTF challenges may be read, and must be cited when relied upon.

------------------------------------------------------------------------

### Academic Integrity and Honor Code

Academic integrity is the cornerstone of higher education. As such, all members of the university community share responsibility for maintaining and promoting the principles of integrity in all activities, including academic integrity and honest scholarship. Academic integrity will be strongly enforced in this course. Students who violate WSU's Academic Integrity Policy (identified in Washington Administrative Code (WAC) 504-26-010(4)) will receive a fail grade for the course, will not have the option to withdraw from the course pending an appeal, and will be reported to the Center for Community Standards.

Cheating includes, but is not limited to, plagiarism and unauthorized collaboration as defined in the Standards of Conduct for Students, WAC 504-26-010(3). You need to read and understand all of the definitions of cheating. If you have any questions about what is and is not allowed in this course, you should ask course instructors before proceeding. If you wish to appeal a faculty member's decision relating to academic integrity, please use the form available at communitystandards.wsu.edu. Make sure you submit your appeal within 21 calendar days of the faculty member's decision.

In particular, the fundamental requirement for all student work in this class is: Unless otherwise explicitly permitted by the instructor, all work you turn in must be your own. It is dishonest not only to copy another student's work, but to permit another student to copy yours. Nevertheless, realizing that students can assist each other in understanding general course material, there are limited ways in which student collaboration is permitted:

1.  You may communicate verbally with another student, as long as you do not communicate the answer or the content of what you are going to turn in, whether it be code or text. A good way to work in this regard is for the student providing help to ask guiding questions of the student needing help, letting them arrive at the answer themselves.
2.  You may draw diagrams and such on a whiteboard, chalkboard, or piece of blank paper to illustrate the verbal points made in 1), as long as you do not write what you are going to turn in.

It will be up to the discretion of the grader (if applicable) and instructor to determine if any assignment shows evidence of collaboration beyond these limits. Any attempt to circumvent the spirit of these rules will be treated as a violation of the fundamental requirement. If you are in doubt, do not give help to or request it from another student: that's what office hours are set for. Information on WSU Academic Integrity can be found at  
www.academicintegrity.wsu.edu and  
conduct.wsu.edu, and the WSU Honor Code is on  
provost.wsu.edu/tag/wsu-honor-code. Please also read the EECS Academic Integrity Policy carefully. Use these resources to ensure that you do not inadvertently violate WSU's standard of conduct.

------------------------------------------------------------------------

### Students with Disabilities

Reasonable accommodations are available for students with documented disabilities or chronic medical or psychological conditions. If you have a disability and need accommodations to fully participate in this class, please visit your campus' Access Center/Services website to follow published procedures to request accommodations. Students may also contact their campus offices to schedule an appointment with a Disability Specialist. All disability related accommodations are to be approved through the Access Center/Services on your campus. It is a university expectation that students visit with instructors (via email, Zoom, or in person) to discuss logistics within two weeks after they have officially requested their accommodations.

For more information contact a Disability Specialist on your home campus:

- **Pullman, WSU Global Campus, Everett, Bremerton, and Puyallup:** [phone omitted] · Access Center · [email omitted]
- **Spokane:** [phone omitted] · Access Services · [email omitted]
- **Tri-Cities:** Access Services · [email omitted]
- **Vancouver:** [phone omitted] · Access Center · [email omitted]

For the technical interviews, a written equivalent graded under the same rubric is available to students with approved accommodations affecting oral assessment.

------------------------------------------------------------------------

### Accommodation for Religious Observances or Activities

Washington State University reasonably accommodates absences allowing for students to take holidays for reasons of faith or conscience or organized activities conducted under the auspices of a religious denomination, church, or religious organization. Reasonable accommodation requires the student to coordinate with the instructor on scheduling examinations or other activities necessary for course completion. Students requesting accommodation must provide written notification within the first two weeks of the beginning of the course and include specific dates for absences. Approved accommodations for absences will not adversely impact student grades. Absence from classes or examinations for religious reasons does not relieve students from responsibility for any part of the course work required during the period of absence.

Students who feel they have been treated unfairly in terms of this accommodation may refer to Academic Regulation 104 – Academic Complaint Procedures.

------------------------------------------------------------------------

### Safety and Emergency Information

The Campus Safety Plan contains a comprehensive listing of university policies, procedures, statistics, and information relating to campus safety. The University emergency management website provides campus safety and emergency information. The emergency alternative site provides information about emergencies and communication resources WSU will use to provide warning and notification during emergencies.

Classroom safety is also of paramount importance at Washington State University, and is the shared responsibility of the entire campus population. WSU urges students to follow the "Alert, Assess, Act" protocol for all types of emergencies and the "Run, Hide, Fight" response for an active shooter incident. Remain ALERT (through direct observation or emergency notification), ASSESS your specific situation, and act in the most appropriate way to assure your own safety (and the safety of others if you are able). Please sign up for emergency alerts on your account at MyWSU.

------------------------------------------------------------------------

### University Syllabus

Students are responsible for reading and understanding all university-wide policies and resources pertaining to all courses (for instance: accommodations, crisis resources, policies on discrimination or harassment), which can be found in the university syllabus:

https://syllabus.wsu.edu/university-syllabus
