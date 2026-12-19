# CPTS 350 — Design and Analysis of Algorithms

## Final Exam — Fall 2026

Typed transcription of the two photographed exam pages, questions 1–12. Published with instructor permission as confirmed by the student. No answers or student work are included.

### Instructions

WSU Property. Please do not distribute. Closed book/notes. Three pages of single-sided cheat sheets are allowed. Please do not use hashing anywhere in this exam. I will grade on the correctness and efficiency of your algorithms. By an efficient algorithm, we mean that the algorithm is deterministic and runs in polynomial time (the lower the better).

### Question 1 (5 pts, easy)

Please briefly answer the following questions without any further explanation:

- (a) Who invented the (single-source) shortest path algorithm?
- (b) Who invented the SCC algorithm?
- (c) Who found the first NP-complete problem, SAT?
- (d) Is it true that RSA is not breakable?
- (e) What is the problem that the Karatsuba algorithm solves?

### Question 2 (6 pts, easy)

We have learned the closest-pair algorithm, the LCS algorithm, the shortest path algorithm, the Karatsuba algorithm, and the Huffman code algorithm (you did homework on it). Among these:

- (a, 2 pts) Which two are greedy algorithms?
- (b, 2 pts) Which two are divide-and-conquer algorithms?
- (c, 2 pts) Which one is a dynamic programming algorithm?

### Question 3 (6 pts, easy)

Briefly answer the following questions.

- (a, 2 pts) What is the first step of the RSA algorithm?
- (b, 2 pts) Inside the SCC algorithm, is depth-first search run once or twice?
- (c, 2 pts) What is the worst-case time complexity of the LCS algorithm?

### Question 4 (3 pts, easy)

Hamiltonian Circuit (HC) is the problem of deciding whether a directed graph has a simple cycle that contains every node of the graph. Richard Karp showed that Hamiltonian Circuit is NP-complete. Briefly explain what exactly Karp showed.

### Question 5 (10 pts, standard)

(I did this in class) Let G be a directed graph with v₀ and v₁ being two designated nodes (G may contain many other nodes). Each edge in G has a color and a positive integer weight. Design an efficient algorithm to find a shortest walk (it may contain cycles) from v₀ to v₁ such that the color sequence of the walk satisfies the regular expression `((red + green yellow)*red)*`.

### Question 6 (10 pts, standard)

VC is the following problem:

- Given: a directed graph G and a number k.
- Question: Is there a subset C of k nodes in G such that, for each edge (v, v′) in G, at least one of v and v′ is in C?

Show that VC is in NP.

### Question 7 (10 pts)

Design a linear-time algorithm to decide the following problem:

- Given: a directed graph G.
- Question: Is G a DAG?

### Question 8 (10 pts, not easy)

Let G be a DAG and v₀, v₁, v₂ be three distinct and designated nodes in G (G can have many other nodes). Design an efficient algorithm to compute the total number of walks from v₀ to v₂ that pass v₁ in G. (I need pseudo-code. You can simply call topological-sort without explaining it.)

### Question 9 (10 pts, standard)

- (a, 5 pts) Show that if A ≤ₘ B, B ∈ NP then A ∈ NP.
- (b, 5 pts) Recall that SAT is the problem of deciding whether a Boolean formula is satisfiable. Show that, if SAT is in P, then there is a deterministic polynomial-time algorithm to solve the following problem:
  - Given: two Boolean formulas C₁ and C₂.
  - Question: Is C₁ ∨ C₂ not satisfiable?

### Question 10 (10 pts, very hard)

Let G be a directed graph with v₀ and v₁ being two designated nodes (G may have many other nodes). Please design an efficient algorithm to decide whether there is exactly one walk from v₀ to v₁.

### Question 11 (10 pts, hard)

Let C be a chess board of size k by k, with k ≥ 8, on which there is only one piece, called the Knight. Initially, the Knight sits in the square in the top left corner. As we all know, the Knight can only make L-moves within the board; e.g., move to the right by two squares and move down by one square. In particular, there are a few squares pre-labeled with **forbidden**, which the piece is not allowed to move to. Please sketch an efficient algorithm to decide whether the Knight can eventually move to the bottom right corner.

### Question 12 (10 pts, hard)

There are n² (dead) bugs on a piece of paper of size n by n. Each bug is given by its x-y coordinates. It is known that any two distinct bugs must stay at least 1 apart. Design a linear-time (i.e., O(n²), since the input size is O(n²)) algorithm to find a closest pair of bugs. Please state your reasoning clearly.
