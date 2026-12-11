# Class Activity: User Stories and Gherkin Scenarios for Your Selected Project

**Due:** 2026-09-11 23:59

<div>

## Class Activity: User Stories and Gherkin Scenarios for Your Selected Project

**Duration:** 20 minutes  
**Format:** Project teams  
**Submission:** Individual

### Purpose

In this activity, your team will translate the requirements of your selected project into clear user stories and testable acceptance scenarios using Gherkin syntax.

### Instructions

Work with your project team and complete the following tasks for your selected project.

#### Part 1: Identify the Context — 3 minutes

Briefly identify:

- the project name and purpose;

- two important user roles or stakeholders; and

- one business rule or constraint that affects the project.

#### Part 2: Write Three User Stories and Gherkin Acceptance Scenarios — 14 minutes

Write three user stories from the perspectives of three different user roles.

Use this format:

> As a **\[specific user role\]**, I want **\[goal\]** so that **\[value or benefit\]**.

For each story, briefly explain the value it provides to the user.

For each user stories and write:

1.  one successful scenario; and

2.  one meaningful alternate, failure, or boundary scenario.

Use the following format:

    Feature: [Feature name]
    User Story
        Scenario: [Successful scenario name]
        Given [initial state or precondition]
        And [additional precondition, if needed]
        When [user action or event]
        Then [observable and testable result]
        And [additional result, if needed]

      Scenario: [Alternate, failure, or boundary scenario name]
        Given [initial state or precondition]
        And [relevant business rule or condition]
        When [user action or event]
        Then [observable and testable result]
        And [additional result, if needed]

Your second scenario must test a meaningful business rule, boundary, conflict, exception, or risk. Simply replacing valid information with invalid information is not sufficient.

#### Part 4: Review and Prepare to Share 

Review your work using the following questions:

- Does each story identify a specific user, goal, and value?

- Is the story small enough to test independently?

- Does each scenario describe one primary behavior?

- Are the `Then` outcomes observable and testable?

- Does the alternate scenario examine a meaningful condition?

- Can you identify which business rule is verified?

Be prepared to share one user story and its two scenarios with the class.

**Important:** This activity should be based on your team’s selected project. Each team member should participate in discussing and reviewing the requirements.

</div>
