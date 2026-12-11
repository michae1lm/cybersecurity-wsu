# Class Data Struct Notes

### cpts121 slides Linked List

### 📘 **1: Title**

**Data Structures**  
*MAT – Materials, Algorithms, and Techniques*  
Luis de la Torre  
5/12/2025

------------------------------------------------------------------------

### 📘 **2: What is a Data Structure?**

A software construct describing the organization and storage of information

Designed to be accessed efficiently

Composite of related items

An implementation of an abstract data type (ADT)

Defined and applied for particular applications/tasks

------------------------------------------------------------------------

### 📘 **3: Data Structures Exposed**

You've already seen some fixed-size data structures:

\*Arrays

\*Structures (structs) in C

------------------------------------------------------------------------

### 📘 **4: Review of Basic C Data Structures (1)**

**Array**: collection of related data items

\*Accessed using a variable name and index

\*Data type is uniform

\*Items are contiguous in memory

\*Indices must be integers ≥ 0

------------------------------------------------------------------------

### 📘 **5: Review of Basic C Data Structures (2)**

**Structure (struct)**: collection of related variables (fields)

\*Models real-world objects

\*Fields may differ in type

\*Contiguous memory layout

    typedef struct dog {
        char *breed;
        char name[100];
        double weight;
    } Dog;

------------------------------------------------------------------------

### 📘 **6: Expanding Data Structure Knowledge**

Focus: **Dynamic Data Structures**

\*Grow and shrink at runtime

\*Major types:

-Lists

-Stacks

-Queues

-Binary Trees

-Binary Search Trees

------------------------------------------------------------------------

### 📘 **7: Basic Applications – Lists**

Lists: linear collections of data

\*Insertion/deletion anywhere

\*Use cases: media collections, shopping lists, etc.

------------------------------------------------------------------------

### 📘 **8: Basic Applications – Stacks**

Stacks: restricted lists (LIFO)

\*Insertion/deletion at one end

\*Use cases: compilers, OS operations, backtracking

------------------------------------------------------------------------

📘 **9: Basic Applications – Queues**

Queues: restricted lists (FIFO)

\*Insert at back, delete from front

\*Use cases: scheduling, buffering, simulations

------------------------------------------------------------------------

📘 **10: Basic Applications – Binary Search Trees (BSTs)**

\*Linked data items

\*Efficient searching and sorting

\*Use case: file system directories

------------------------------------------------------------------------

📘 **11: Course Focus**

Emphasis on:

**\*Dynamic data structures**

**\*Implementation in C and C++**

------------------------------------------------------------------------

📘 **12: Commonalities of C Dynamic Structures**

\*Grow/shrink dynamically

\*Implemented with **pointers**

\*Key pointer operations:

-Declaration: `char *ptr`

-Dereference: `*ptr`

-Address-of: `&ptr`

-Assignment: `ptr1 = ptr2`

\*Use of **self-referential structs**

------------------------------------------------------------------------

📘 **13: Self-Referential Structures**

A struct containing a pointer to a struct of the same type

`typedef struct node { `

` char data; `

` struct node *pNext; `

`} Node; `

------------------------------------------------------------------------

📘 **14: Dynamic Memory Allocation in C**

Achieved via `<stdlib.h>`

- - `malloc()` – allocate memory

`-free()` – deallocate memory

`-realloc()` – resize memory

`-calloc()` – allocate and zero-initialize

------------------------------------------------------------------------

📘 **15: Example – malloc(), free(), realloc()**

`Node *pItem = NULL; `

`pItem = (Node *) malloc(sizeof(Node)); `

`free(pItem); `

`pItem = realloc(pItem, sizeof(Node) * 2); `

------------------------------------------------------------------------

📘 **16: Abstract Data Types (ADTs)**

\*Every data structure corresponds to an ADT

\*ADT defines behavior of operations, not implementation

------------------------------------------------------------------------

📘 **17: Definition of ADT (NIST)**

\*“A set of values and associated operations that are precisely specified independent of any particular implementation.”

\*“An organization of information, usually in memory, for better algorithm efficiency…”

\*Examples: Queue, Stack, Linked List, Heap, Dictionary, Tree

------------------------------------------------------------------------

📘 **18: ADTs vs Data Structures**

- **ADTs**: abstract/logical specifications

- **Data Structures**: concrete implementations

- Semantic (meaning) vs Syntactic (representation)

------------------------------------------------------------------------

📘 **19: Specification of ADT**

- Each ADT specification includes:

1.  Types/Data

2.  Functions/Methods

3.  Axioms

4.  Preconditions

5.  Postconditions

------------------------------------------------------------------------

📘 **20: Example Specification – List ADT (1)**

- **Description**: A finite sequence of nodes accessed sequentially

- **Types/Data**:

- `e`: element type

- `L`: list type

------------------------------------------------------------------------

📘 **21: List ADT – Functions (1)**

- `initList(L)`

- `destroyList(L)`

- `listIsEmpty(L) -> b`

- `listIsFull(L) -> b`

- `currIsEmpty(L) -> b`

------------------------------------------------------------------------

📘 **22: List ADT – Functions (2)**

- `toFirst(L)`

- `atFirst(L) -> b`

- `atEnd(L) -> b`

- `advance(L)`

------------------------------------------------------------------------

📘 **23: List ADT – Functions (3)**

- `insert(L, e)`

- `insertAfter(L, e)`

- `insertFront(L, e)`

- `insertInOrder(L, e)`

------------------------------------------------------------------------

📘 **24: List ADT – Functions (4)**

- `delete(L)`

- `storeInfo(L, e)`

- `retrieveInfo(L) -> e`

------------------------------------------------------------------------

📘 **25: List ADT – Axioms, Preconditions, Postconditions**

- **Axioms**

- Is list empty?

- Is list not empty?

- **Preconditions**

- `delete()` requires non-empty list

- **Postconditions**

- After `insert()`, list is not empty

## Attachments

- [linked_list.pptx](../attachments/linked-list.pptx) · [Download](https://github.com/michae1lm/cybersecurity-wsu/raw/refs/heads/main/courses/CPTS-122/materials/attachments/linked-list.pptx)
