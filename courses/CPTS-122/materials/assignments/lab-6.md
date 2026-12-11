# Lab 6

**Due:** 2025-05-30 23:59

<div>

CptS 122 – Program Design and Development

**Lab 06: Data Structures and Dynamic Linked Stacks in C**  
**Assigned:** Week of May 26, 2025  
**Due:** End of the lab session

### I. Learner Objectives

At the conclusion of this programming assignment, participants should be able to:

- Design, implement, and test a dynamic stack in C

- Compare and contrast dynamic linked lists and dynamic stacks

- Summarize the advantages of applying a stack in certain applications

- Describe the operations applied to a stack, including:

  - `push()`

  - `pop()`

  - `top()` or `peek()`

  - `isEmpty()`

### II. Prerequisites

Before starting this programming assignment, participants should be able to:

- Analyze a basic set of requirements for a problem

- Compose a small program in the C language

- Create test cases for a program

- Apply and implement structs in C

- Apply and implement pointers in C

- Apply and implement dynamic memory in C

- Design and implement a dynamic singly linked list

### III. Overview & Requirements

This lab, guided by your TA, will help you navigate the design, implementation, and testing of a dynamic stack.

Recall: a stack data structure is a restricted linked list where only the top node may be accessed at any given time. A stack is referred to as a **Last-In, First-Out (LIFO)** structure due to this constraint. Stack operations must adhere to this restriction:

- A `push()` operation adds a node to the top of the stack.

- A `pop()` operation removes a node from the top of the stack.

- A `top()` or `peek()` operation returns the data in the node at the top of the stack.

We will visualize a stack in the following way:

    [top]
    [Item 3]
    [Item 2]
    [Item 1]
     NULL

------------------------------------------------------------------------

### Tasks

For the following problem, define a `stackNode` struct with data of type `double`. Implement the following operations for your stack data structure:

- `isEmpty()` – A predicate function that checks if the stack is empty; returns `true` if it is, and `false` otherwise.

- `push()` – Inserts a node (with a double precision value) to the top of the stack. The node should be allocated dynamically. This function should accept the double precision value and a double pointer to the top of the stack.

- `pop()` – Deletes a node from the top of the stack. Accepts a double pointer to the top of the stack. Does not return a value. This function should only be called after checking with `isEmpty()`.

- `top()` or `peek()` – Returns the data in the node at the top of the stack without modifying the stack.

Test your application. In the same project, create a header file `testStack.h` and a source file `testStack.c` (for a total of **at least five files**).

The `testStack.h` file should contain function prototypes for test functions used to validate your stack operations. The `testStack.c` source file should contain the implementations of those test functions.

You will be designing and implementing **unit tests**, with **at least one test function per application function**. For example:

- You will have a stack operation function called `push()` to insert a node.

- You must create a corresponding test function `testPush()` that inserts various double precision values to verify correct behavior.

- Your test should check whether the top node holds the expected value and whether the top pointer changes as expected.

------------------------------------------------------------------------

### Tower of Hanoi

The **Tower of Hanoi** is a well-known mathematical puzzle involving the efficient movement of disks between three posts. Each disk has a different diameter and must follow these rules:

1.  Only one disk may be moved at a time.

2.  Only the top disk of any post may be accessed.

3.  No disk may be placed on top of a smaller disk.

At the beginning, all disks are placed on one post in decreasing size from bottom to top, forming a cone shape.

Write a program to **simulate the Tower of Hanoi** using stacks. For each move, print:

- The source post number (1 to 3)

- The diameter of the disk

- The destination post number

- The current diameters of disks on each post

**You must use stacks** to solve this problem. Begin with **three disks** in your simulation.  
*Tip: Visit an online Tower of Hanoi animation to see how it works.*

------------------------------------------------------------------------

### Maze (challenge)

Generate a maze with a defined start and end path. Represent the maze using a two-dimensional array of integers:

- `0` for a wall

- `1` for a door/path

Use a **stack** to find a path through the maze. Modify your `stackNode` to store a `Point` struct with `row` and `column` fields.

Whenever a **fork** in the maze is encountered, store the coordinates of the fork on the stack. If a path leads to a dead end, pop the last forking point from the stack and try a different path. This approach is known as **backtracking**.

Template

\#include "maze.h"  
\#include \<stdio.h\>  
\#include \<stdlib.h\>

int isEmpty(StackNode \*top) {  
    return top == NULL;  
}

void push(StackNode \*\*top, Point value) {  
    
}

void pop(StackNode \*\*top) {  
   
}

Point top(StackNode \*top) {  
   
}

int findPath(int maze\[5\]\[5\], int rows, int columns) {  
    StackNode \*stack = NULL;  
    Point start = {0, 0};  
    Point end = {rows - 1, columns - 1};  
    Point current = start;  
    push(&stack, current);

    while (!isEmpty(stack)) {  
   //todo

        // Mark current point as part of the path  
  

        // Move right  
  

        // Move down  
  

        // Move left  
  

        // Move up  
  
    }

    printf("No path found\n");  
    return 0;  
}

int main() {  
    int maze\[5\]\[5\] = {  
        {1, 0, 1, 1, 1},  
        {1, 1, 1, 0, 1},  
        {0, 0, 0, 0, 1},  
        {1, 1, 1, 1, 1},  
        {1, 0, 0, 1, 1}  
    };  
    findPath(maze, 5, 5);  
    return 0;  
}

</div>
