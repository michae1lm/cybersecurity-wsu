# Class Queue Notes

# Basics of a Queue

### What is a Queue?

A **queue** is a linear data structure consisting of a finite sequence of nodes where elements are:

- **Inserted at the back (tail)**

- **Removed from the front (head)**

This behavior follows the **first-in, first-out (FIFO)** principle, meaning the first element added is the first one removed.

Think of a queue like a grocery store line: people join at the back, and the person at the front is served first.

Because of this insertion/removal constraint, a queue is often called a **restricted or constrained list**.

We’ll focus on implementing queues using **linked lists**.

------------------------------------------------------------------------

# Implementation of Queues in C

### Defining a Queue Node

    typedef struct queueNode {
        char data;
        struct queueNode *pNext;  // Pointer to the next node
    } QueueNode;

### Initializing a Queue

Queues require pointers to both the front (head) and back (tail) of the list.

**Method 1: Using separate pointers**

    void initQueue(QueueNode **pHead, QueueNode **pTail) {
        *pHead = NULL;  // Front of the queue
        *pTail = NULL;  // Back of the queue
    }

**Alternatively, initialize in `main()` directly:**

    int main(void) {
        QueueNode *pHead = NULL;
        QueueNode *pTail = NULL;
        // rest of code
    }

------------------------------------------------------------------------

### Combining Head and Tail Pointers into a Queue Struct

To better organize the queue, combine both pointers into a single struct:

    typedef struct queue {
        QueueNode *pHead;
        QueueNode *pTail;
    } Queue;

    void initQueue(Queue *pQueue) {
        pQueue->pHead = NULL;
        pQueue->pTail = NULL;
    }

------------------------------------------------------------------------

### Checking if the Queue is Empty

Only the head pointer needs to be checked:

    int isEmpty(Queue q) {
        return (q.pHead == NULL);
    }

For improved clarity, define a Boolean type:

    typedef enum { FALSE, TRUE } Boolean;

    Boolean isEmpty(Queue q) {
        return (q.pHead == NULL) ? TRUE : FALSE;
    }

------------------------------------------------------------------------

### Printing Queue Contents Recursively

    void printQueueRecursive(QueueNode *pHead) {
        if (pHead != NULL) {
            printf("%c -> ", pHead->data);
            printQueueRecursive(pHead->pNext);
        } else {
            printf("NULL\n");
        }
    }

------------------------------------------------------------------------

### Inserting Data at the Back (Enqueue) with Error Checking

First, create a new node safely:

    QueueNode *makeNode(char newData) {
        QueueNode *pMem = (QueueNode *) malloc(sizeof(QueueNode));
        if (pMem != NULL) {
            pMem->data = newData;
            pMem->pNext = NULL;
        }
        return pMem;
    }

Then enqueue:

    Boolean enqueue(Queue *pQueue, char newData) {
        QueueNode *pMem = makeNode(newData);
        if (pMem == NULL) return FALSE;  // Memory allocation failed

        if (isEmpty(*pQueue)) {  // First node in queue
            pQueue->pHead = pMem;
        } else {                 // Append to tail
            pQueue->pTail->pNext = pMem;
        }
        pQueue->pTail = pMem;
        return TRUE;  // Success
    }

------------------------------------------------------------------------

### Removing Data from the Front (Dequeue) with Defensive Checks

    char dequeue(Queue *pQueue) {
        if (isEmpty(*pQueue)) return '\0';  // Empty queue

        QueueNode *pFront = pQueue->pHead;
        char retData = pFront->data;

        pQueue->pHead = pFront->pNext;
        if (pQueue->pHead == NULL) {  // Queue is now empty
            pQueue->pTail = NULL;
        }
        free(pFront);
        return retData;
    }

------------------------------------------------------------------------

# Queue Applications

- Operating systems use queues to manage processes ready for execution.

- Printers manage print jobs in queues on a first-come, first-served basis.

- Simulations of real-world lines, such as grocery store checkouts or movie queues.

------------------------------------------------------------------------

# Closing Thoughts

A queue is essentially a restricted linked list with the addition of a tail pointer to efficiently track the back of the queue.

Can you write a driver program to test these functions?
