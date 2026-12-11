# Lec 2.1 Security Data Source and Telemetry

Selected slide text from the course export. Some slides are omitted; see Canvas for the full deck.

## Slide 1

S

ecurity Data Source and Telemetry

Mengyu Liu

## Slide 2

Announcement

Yuqi Zheng

Friday 9-10AM 

EMEB206

https://wsu.zoom.us/j/5603913502?pwd=HIdrQbqlumvkD5ubjXOZUCqXrUbRYh.1

 

## Slide 3

Continue

If you are interested in 4+1 program, 1 year you got your master, talk to Joseph Iannelli. (

[email omitted]

)

## Slide 4

Q&A

Any question?

## Slide 5

Quick Recap

What we covered last week:

What is security analytics

Why it is important

Concrete examples

What is DevSecOps

Why it is important

Concrete examples

## Slide 6

Data Source

The system, device, application, or service that produces security-relevant data. 

What is telemetry?

Data automatically collected from systems to describe their activity, state, or behavior. 

## Slide 7

Concrete Example of Data Source and Telemetry

Source: Windows Laptop

Telemetry: The system Log

## Slide 8

Security Analytics

It is the art of “reasoning from observations”, but we need to observe first.

What we observed and what we should observe is one of the core questions we need to answer.

## Slide 9

For Analytics, you need 

data

How do we get the data? What data are we looking for?

Discuss this with your classmates! 2min

## Slide 10

Answer in one sentence

Collect data that allows us to reconstruct “

who

 did 

what

, to 

which

 asset, 

when

, from 

where

, and with what 

result

.

The bottomline is not simply collect everything and it should be threats-driven.

Once you know what you need, you just need to find the correct tool.

## Slide 11

Example Data Source 

Database Systems

Network Systems

Robotic Systems

……

## Slide 12

Concrete Example 1

For a mobile game APP.

We can collect:

User Actions (It’s a bot or human?)

API requests (Any cheating behavior?)

Database Queries (Cheating?)

Authentication Events (The account being hacked or not?)

Discussion: What else?

## Slide 13

C

oncrete Example 2

F

or a robot system.

We can collect:

Sensor Readings

Actuator Commands

Device State

Network Traffic

Discussion: What else?

## Slide 14

Discussion

Should we make the data collection adaptive or static?

If 

adaptive

, how? If static, why?

## Slide 15

Q&A

Any question?
