# Lab 7

**Due:** 2025-05-30 23:59

<div>

CptS 122 – Program Design and Development

**Lab 07: More Practice with Pointers, Lists, and Stacks in C**

**Assigned:** Week of May 26, 2025  
**Due:** End of the lab session

## I. Learner Objectives

By the end of this programming assignment, participants should be able to:

- Compare and contrast dynamic linked lists and dynamic stacks.

- Distinguish between various types of pointers.

- Explore the `<string.h>` library and describe the purpose of `memset()`, `memcpy()`, `memcmp()`, and `memchr()`.

------------------------------------------------------------------------

## II. Prerequisites

Before starting this programming assignment, participants should be able to:

- Analyze a basic set of requirements for a problem.

- Compose a small C language program.

- Create test cases for a program.

- Apply and implement structs in C.

- Apply and implement pointers in C.

- Apply and implement dynamic memory in C.

- Design and implement a dynamic singly linked list.

- Design and implement a dynamic linked stack.

------------------------------------------------------------------------

## III. Overview & Requirements

This lab will allow you to further explore pointers and memory, linked lists, and stacks.

### Tasks 1:

Given the following fragment of C code, answer the provided questions. If necessary, you may copy and paste the code into Visual Studio to answer the questions.

1.  int n1 = 10, n2 = 42, list\[\] = {6, 8, 42, 3, 2, 2, -6};
2.  
3.  int \* const p1 = &n1;
4.  const int \*p2 = &n1;
5.  int \* p3 = list;
6.  const int \* const p4 = NULL;
7.  
8.  n1 = 15;
9.  \*p1 = 25;
10. p1 = &n2;
11. p2 = &n2;
12. \*p2 = 15;
13. p3\[4\] = 67;
14. p4 = &n2;
15. list = p4;

<!-- -->

     

**a.** Is there any discernible difference between the declared types for `p1` and `p2` on lines 2 and 3?

**b.** Is the assignment operation on line 6 legal?

**c.** Is the assignment operation on line 7 legal?

**d.** Is the assignment operation on line 8 legal?

**e.** Is the assignment operation on line 9 legal?

**f.** Is the assignment operation on line 10 legal?

**g.** Is the assignment operation on line 11 legal?

**h.** Is the assignment operation on line 12 legal?

**i.** Is the assignment operation on line 13 legal?

### Task 2: Exploring `<string.h>` Functions

Examine the following standard library functions, which are located in `<string.h>`. As you examine each one at the provided URL, please run the code examples in the C++ shell (click on the gear next to the example code).

- `memset()` - memset

- `memcpy()` - memcpy

- `memcmp()` - memcmp

- `memchr()` - memchr

Could you apply each one, independent of the provided code examples? Could you replace the `strncpy()` operation in Task 2 with `memcpy()`? Could you use `memcpy()` to copy structs?

### Task 3: Implementing Linked List Functions

#### Merge Two Sorted Linked Lists

    typedef struct node {
        int data;
        struct node *next;
    } Node;

    Node* mergeLists(Node *list1, Node *list2) {    

    Initialize mergedList to NULL  
    Initialize lastPtrRef to reference of mergedList

    While list1 is not NULL and list2 is not NULL:  
        If list1.data \<= list2.data:  
            Set \*lastPtrRef to list1  
            Move list1 to list1.next  
        Else:  
            Set \*lastPtrRef to list2  
            Move list2 to list2.next  
        Move lastPtrRef to reference of (\*lastPtrRef).next

    If list1 is NULL:  
        Set \*lastPtrRef to list2  
    Else:  
        Set \*lastPtrRef to list1

    Return mergedList  
}

#### Detecting a Loop in a Linked List

    int detectLoop(Node *head) {    

    Initialize slowPointer to head  
    Initialize fastPointer to head

    While fastPointer is not null and fastPointer.next is not null:  
        Move slowPointer by one node (slowPointer = slowPointer.next)  
        Move fastPointer by two nodes (fastPointer = fastPointer.next.next)

        If slowPointer equals fastPointer:  
            // A cycle is detected  
            Return true

    // No cycle found  
    Return false

     }

#### Reversing a Linked List

    Node* reverseList(Node *head) {

    Initialize previous to null  
    Initialize current to head

    While current is not null:  
        Store current.next in nextNode  
        Set current.next to previous  
        Move previous to current  
        Move current to nextNode

    Return previous

     }

------------------------------------------------------------------------

### Task 4: Array vs. Linked Implementation of Lists

Discuss with your team members:

**a.** Is it more efficient to delete the last node in an array or linked implementation of a list?

**b.** Is it more efficient to delete the first node in an array or linked implementation of a list?

**c.** Is it more efficient to delete a node, in general, in an array or linked implementation of a list?

**d.** Is it more efficient to insert a node at the end, in general, in an array or linked implementation of a list?

**e.** Is it more efficient to insert a node at the front, in general, in an array or linked implementation of a list?

**f.** Is it more efficient to insert a node at the end, in an array or linked implementation of a list?

**g.** Is it more efficient to insert a node at the front, in an array or linked implementation of a list?

**h.** Is it more efficient to access a node, in general, in an array or linked implementation of a list?

</div>

### Rubric

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Criterion</th>
<th>Points</th>
<th>Rating tiers</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><strong>Design, apply, and implement data structures including lists, stacks, queues, and binary trees</strong>
<div>
&lt;p&gt;&lt;span&gt;Design, apply, and implement data structures including lists, stacks, queues, and binary trees &amp;nbsp;(1a, 1b, 1d, 1e, 6a, 6b, 7b, 7d, 7f, 7g).&lt;/span&gt;&lt;/p&gt;
</div></td>
<td>4</td>
<td><div>
<strong>4</strong>: Exceeds Mastery
</div>
<div>
<strong>3</strong>: Mastery
</div>
<div>
<strong>2</strong>: Near Mastery
</div>
<div>
<strong>1</strong>: Below Mastery
</div>
<div>
<strong>0</strong>: No Evidence
</div></td>
</tr>
<tr class="even">
<td><strong>String Reversal</strong>
<div>
Implements the `string_reverse()` function to reverse a string in-place without using additional arrays or library functions
</div></td>
<td>3</td>
<td><div>
<strong>3</strong>: Full Credit: Successfully reverses strings in-place and prints the result correctly
</div>
<div>
<strong>2</strong>: Partial Credit: Reverses strings but with minor errors or improper implementation
</div>
<div>
<strong>1</strong>: Minimal Credit: Significant errors or use of additional arrays/library functions
</div>
<div>
<strong>0</strong>: No Marks: Function not implemented or fails to meet requirements
</div></td>
</tr>
</tbody>
</table>
