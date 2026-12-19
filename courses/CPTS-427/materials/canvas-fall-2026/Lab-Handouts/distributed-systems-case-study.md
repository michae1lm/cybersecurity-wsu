# Distributed systems case study

Source attachment: `wireless (26).pdf`. Text transcription; images, capture files and private links are omitted.

Distributed Systems Case Study Activity

Overview

Each group will explore a real-world distributed system case study. Your goal is to connect
its architecture and design choices to distributed systems concepts such as scalability, fault
tolerance, replication, and consistency. Groups will prepare short presentations answering
the guiding questions below.

Guiding Questions for All Case Studies

1. What problem was this system designed to solve, and at what scale?
2. What are the core architectural components and how do they interact?
3. How does the system handle faults, replication, and consistency?
4. What is the main scalability strategy (e.g., partitioning, replication, caching)?
5. What major trade-off was made (e.g., consistency vs. availability)?
6. What distributed system principles (CAP theorem, consensus, etc.) does it illustrate?
7. How is it similar or different from Google’s design?
8. What lesson or modern influence does this system leave behind?

Case Studies

1. Google Distributed Infrastructure (GFS, MapReduce, Bigtable)

Abstract: Google’s distributed architecture integrates storage (GFS), computation (MapRe-
duce), and structured data management (Bigtable). Each component solves a classic dis-
tributed challenge: reliable file storage over thousands of machines, scalable data processing
via parallel map/reduce phases, and low-latency access to petabyte-scale structured data.
Together, they demonstrate trade-offs between strong consistency and high availability and
have influenced systems such as Hadoop, HBase, and Cassandra.
Primary Source: Google Case Study – Distributed Systems: Concepts and Design (5th
Ed., Coulouris et al.)

2. Amazon DynamoDB

Abstract: Dynamo was built to maintain high availability and partition tolerance for Ama-
zon’s shopping cart service. It introduced eventual consistency, consistent hashing for parti-

1

tioning, and quorum-based reads/writes for tunable consistency. Dynamo inspired modern
NoSQL databases like Cassandra and Riak.
Primary Source: Dynamo: Amazon’s Highly Available Key-Value Store (SOSP 2007)

3. Apache Hadoop (HDFS + MapReduce)

Abstract: HDFS and Hadoop MapReduce are open-source implementations inspired by
Google’s GFS and MapReduce. HDFS provides replicated, fault-tolerant storage; MapRe-
duce handles distributed computation over large datasets. The system automatically restarts
failed tasks and supports scalability on commodity hardware.
Primary Source: Apache Hadoop Documentation

4. Netflix Microservices & Chaos Engineering

Abstract: Netflix transitioned from a monolithic architecture to hundreds of microservices.
To ensure resilience, Netflix introduced “Chaos Monkey,” a tool that randomly terminates
instances to test system robustness. This case demonstrates proactive fault tolerance and
distributed service orchestration.
Primary Source: SEI DevOps Case Study: Netflix and the Chaos Monkey

5. Facebook TAO (The Association Object)

Abstract: TAO is Facebook’s distributed data store for the social graph. It handles high
read-heavy workloads with low latency, caching, and eventual consistency. TAO uses hi-
erarchical caching (region + global layers) to manage billions of objects and relationships
efficiently.
Primary Sources: TAO: Facebook’s Distributed Data Store for the Social Graph
(USENIX ATC 2013)
Facebook Engineering Blog: TAO – The Power of the Graph

6. Dropbox File Synchronization

Abstract: Dropbox ensures seamless file synchronization across clients using delta encoding,
conflict resolution, and metadata tracking.  It focuses on user transparency while handling
version conflicts and offline edits. It embodies distributed consistency challenges at the user
level.
Primary Sources: Dropbox Case Study (University of Minnesota)
CIO Case Study on Dropbox Operations

7. Bitcoin / Blockchain Consensus

Abstract: Bitcoin introduced decentralized consensus without a central authority, relying
on proof-of-work and cryptographic verification. It guarantees immutability through chained
hashes and incentivized mining. This model launched the modern blockchain era.

2

Primary Sources: An Empirical Study on Governance in Bitcoin’s Consensus Evolution
(arXiv 2023)
Review: Evolution of Blockchain Consensus Algorithms (SpringerOpen, 2023)

3
