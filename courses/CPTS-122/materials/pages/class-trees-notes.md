# Class Trees Notes

## What is a Tree?

A tree is a hierarchical data structure made up of nodes connected by edges. It starts with a **root** node, from which all other nodes descend. Each node can have zero or more child nodes. Trees are essential in computer science for organizing data, enabling efficient search, insertion, and deletion operations.

------------------------------------------------------------------------

## Key Concepts

- **Node:** Contains data and pointers to its child nodes.

- **Root:** The topmost node of the tree.

- **Edge:** The connection between two nodes.

- **Leaf:** A node that has no children.

- **Subtree:** A node and all its descendants, considered as a smaller tree.

- **Binary Tree:** A tree where each node has at most two children, typically called left and right.

------------------------------------------------------------------------

## Basic Tree Operations

- **Insertion:** Adding a new node to the tree.

- **Deletion:** Removing a node from the tree.

- **Traversal:** Visiting all nodes in a specified order.

------------------------------------------------------------------------

## Binary Tree Implementation in C

    #include <stdio.h>
    #include <stdlib.h>

    // Define a tree node structure
    typedef struct node {
        int data;
        struct node *left;
        struct node *right;
    } Node;

    // Create a new node
    Node* createNode(int data) {
        Node *newNode = (Node*)malloc(sizeof(Node));
        newNode->data = data;
        newNode->left = newNode->right = NULL;
        return newNode;
    }

    // Insert data into the binary tree
    Node* insert(Node* root, int data) {
        if (root == NULL) {
            root = createNode(data);
        } else if (data < root->data) {
            root->left = insert(root->left, data);
        } else {
            root->right = insert(root->right, data);
        }
        return root;
    }

    // In-order traversal: Left, Root, Right
    void inOrderTraversal(Node* root) {
        if (root != NULL) {
            inOrderTraversal(root->left);
            printf("%d ", root->data);
            inOrderTraversal(root->right);
        }
    }

    int main() {
        Node *root = NULL;
        root = insert(root, 10);
        insert(root, 5);
        insert(root, 20);
        insert(root, 3);
        insert(root, 7);

        printf("In-Order Traversal: ");
        inOrderTraversal(root);
        printf("\n");

        return 0;
    }

------------------------------------------------------------------------

## Binary Tree Implementation in C++

    #include <iostream>
    using namespace std;

    // Define a tree node structure
    struct Node {
        int data;
        Node* left;
        Node* right;

        Node(int val) : data(val), left(nullptr), right(nullptr) {}
    };

    // Insert data into the binary tree
    Node* insert(Node* root, int data) {
        if (root == nullptr) {
            return new Node(data);
        } else if (data < root->data) {
            root->left = insert(root->left, data);
        } else {
            root->right = insert(root->right, data);
        }
        return root;
    }

    // In-order traversal: Left, Root, Right
    void inOrderTraversal(Node* root) {
        if (root != nullptr) {
            inOrderTraversal(root->left);
            std::cout << root->data << " ";
            inOrderTraversal(root->right);
        }
    }

    int main() {
        Node* root = nullptr;
        root = insert(root, 10);
        insert(root, 5);
        insert(root, 20);
        insert(root, 3);
        insert(root, 7);

        std::cout << "In-Order Traversal: ";
        inOrderTraversal(root);
        std::cout << std::endl;

        return 0;
    }

------------------------------------------------------------------------

## Key Differences Between C and C++ Implementations

- **Memory Management:**

  - C uses `malloc()` and `free()`.

  - C++ uses `new` and `delete`.

- **Standard Libraries:**

  - C uses `<stdio.h>` for input/output.

  - C++ uses `<iostream>` with `cout` and `cin`.

- **Syntax:**

  - C++ offers constructors for easier and safer initialization.

------------------------------------------------------------------------

## Conclusion

Trees are fundamental data structures for organizing hierarchical data. Mastering their implementation and operations in both C and C++ is vital for efficient algorithm design and problem-solving.
