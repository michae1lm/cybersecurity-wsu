# Class Stack Notes

### Basics of a Stack

**What is a Stack?**  
A stack is a finite sequence of nodes where only the top node is accessible.

- Insertions (called **pushes**) and deletions (called **pops**) happen only at the top.

- It follows a **Last-In, First-Out (LIFO)** principle.

- Think of it like a stack of plates: the last plate you put on top is the first one you take off.

- A stack is a constrained list with restricted access, commonly implemented using linked lists.

------------------------------------------------------------------------

### The Function-Call Stack

**Overview:**

- The function-call stack, also known as the program stack or run-time stack, is a LIFO structure used internally by the system to manage function calls.

- It keeps track of the sequence of called functions and supports the function call/return process.

- The stack holds local variables and parameters for each function call.

**Details:**

- When a function is called, its local variables and parameters are **pushed** onto the stack.

- This memory is allocated in RAM and managed closely by the CPU.

------------------------------------------------------------------------

### Stack Frames

- Each function call generates a **stack frame** (or activation record) pushed onto the call stack.

- A stack frame contains the return address (where control should return after the function finishes) and local data.

- When the function finishes, its stack frame is **popped**, and control returns to the caller.

- If a function calls another function, a new stack frame is pushed on top.

------------------------------------------------------------------------

### Stack Frames and Local Variables

- Local variables and parameters are stored in the stack frame and remain active while the function is executing.

- They disappear when the function returns.

**Stack Overflow:**

- Happens when too many function calls exceed the memory allocated for the call stack, often due to deep or infinite recursion.

------------------------------------------------------------------------

### The Heap

- Unlike the stack, the **heap** is a memory region that requires manual management.

- You must explicitly allocate and free heap memory (e.g., using `malloc()` and `free()` in C).

------------------------------------------------------------------------

### StackNode Structure

    typedef struct stackNode {
        char data;
        struct stackNode *pNext;  // Pointer to next node
    } StackNode;

------------------------------------------------------------------------

### Initializing a Stack

- Initialize by setting the top pointer to `NULL`.

<!-- -->

    void initStack(StackNode **pStack) {
        *pStack = NULL;
    }

- Or directly in `main()`:

<!-- -->

    StackNode *pStack = NULL;  // Stack top pointer

------------------------------------------------------------------------

### Checking if Stack is Empty

    int isEmpty(StackNode *pStack) {
        return (pStack == NULL) ? 1 : 0;
    }

Using Boolean enum for clarity:

    typedef enum { FALSE, TRUE } Boolean;

    Boolean isEmpty(StackNode *pStack) {
        return (pStack == NULL) ? TRUE : FALSE;
    }

------------------------------------------------------------------------

### Printing Stack Data

**Iterative:**

    void printStackIterative(StackNode *pStack) {
        printf("Top -> ");
        while (!isEmpty(pStack)) {
            printf("%c -> ", pStack->data);
            pStack = pStack->pNext;
        }
        printf("NULL\n");
    }

**Recursive:**

    void printStackRecursive(StackNode *pStack) {
        if (!isEmpty(pStack)) {
            printf("| %c |\n", pStack->data);
            printf("  |\n  V\n");
            printStackRecursive(pStack->pNext);
        } else {
            printf("NULL\n");
        }
    }

------------------------------------------------------------------------

### Pushing Data onto the Stack

**Create a node helper:**

    StackNode *makeNode(char newData) {
        StackNode *pMem = (StackNode *) malloc(sizeof(StackNode));
        if (pMem != NULL) {
            pMem->data = newData;
            pMem->pNext = NULL;
        }
        return pMem;
    }

**Push function with error checking:**

    Boolean push(StackNode **pStack, char newData) {
        StackNode *pMem = makeNode(newData);
        if (pMem == NULL) return FALSE;  // Allocation failed

        pMem->pNext = *pStack;
        *pStack = pMem;
        return TRUE;
    }

------------------------------------------------------------------------

### Popping Data from the Stack

**Pop without returning data:**

    Boolean pop(StackNode **pStack) {
        if (isEmpty(*pStack)) return FALSE;

        StackNode *pTop = *pStack;
        *pStack = (*pStack)->pNext;
        free(pTop);
        return TRUE;
    }

**Pop and return data:**

    char pop(StackNode **pStack) {
        if (isEmpty(*pStack)) return '\0';

        StackNode *pTop = *pStack;
        char data = pTop->data;
        *pStack = pTop->pNext;
        free(pTop);
        return data;
    }

------------------------------------------------------------------------

### Peeking at the Top Element

    char peek(StackNode *pStack) {
        if (isEmpty(pStack)) return '\0';
        return pStack->data;
    }

------------------------------------------------------------------------

### Common Stack Applications

- Reversing strings

- Checking palindromes

- Maze pathfinding

- Tower of Hanoi

- Evaluating arithmetic expressions

- Managing function calls

- Many others

------------------------------------------------------------------------

### Final Notes

- `push()` behaves like `insertFront()` in a linked list.

- `pop()` is equivalent to `deleteFront()`.

- Knowing linked lists helps in implementing stacks.

- Stacks can also be implemented with arrays, but linked lists offer dynamic sizing.

- Choose between dynamic linked lists or arrays depending on your use case and memory management needs.
