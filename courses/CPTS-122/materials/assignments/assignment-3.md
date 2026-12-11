# Assignment 3

**Due:** 2025-06-15 23:59

<div>

## **Programming Assignment 3: Morse Code Lookup Using a Binary Search Tree (BST)**

### **I. Learner Objectives**

By the end of this programming assignment, students should be able to:

- Design, implement, and test a Binary Search Tree (BST)

- Apply a BST to look up Morse code

- Distinguish between classes and objects

- Implement and use container classes

### **II. Prerequisites**

Before beginning this assignment, students should be able to:

- Analyze a basic set of requirements for a problem

- Write basic C++ programs

- Create basic test cases

- Use arrays, strings, and pointers

- Design and implement classes

- Design, implement, and work with linked lists

### **III. Overview and Requirements**

A Binary Search Tree (BST) is a nonlinear data structure in which each node contains a value, and all values in the left subtree are less than the node’s value, while all values in the right subtree are greater. This property holds recursively for each node in the tree.

In this assignment, you will use a BST to convert English characters to their Morse code equivalents. Morse code is a classic communication encoding system that assigns a series of dots and dashes to each letter, digit, and a few special characters. In audio representations, dots correspond to short sounds and dashes to long sounds. In visual or flag-based systems, dots and dashes may be represented by flashes or gestures.

#### **Morse Code Table (Partial Example):**

| Character | Morse Code | Character | Morse Code | Character | Morse Code |
|-----------|------------|-----------|------------|-----------|------------|
| A         | .-         | N         | -.         | 0         | -----      |
| B         | -...       | O         | ---        | 1         | .----      |
| C         | -.-.       | P         | .--.       | 2         | ..---      |
| D         | -..        | Q         | --.-       | 3         | ...--      |
| E         | .          | R         | .-.        | 4         | ....-      |
| F         | ..-.       | S         | ...        | 5         | .....      |
| G         | --.        | T         | \-         | 6         | -....      |
| H         | ....       | U         | ..-        | 7         | --...      |
| I         | ..         | V         | ...-       | 8         | ---..      |
| J         | .---       | W         | .--        | 9         | ----.      |

------------------------------------------------------------------------

### **Task 1: Define the BSTNode Class**

Create a `BSTNode` class to represent each node in the tree. Each node should contain:

- A `char` for the English character

- A `string` for the Morse code equivalent

- Pointers to the left and right children (`BSTNode* left`, `BSTNode* right`)

Include a constructor that initializes the character and Morse code.

------------------------------------------------------------------------

### **Task 2: Create the BST Class**

Design a class to represent the BST structure. Your class should:

- Read the Morse table from a file named `MorseTable.txt`

- Insert each Morse entry into the BST in alphabetical order

- Implement an `insert()` function

- Implement a `search()` function that returns the Morse code for a given character

- Implement a `print()` function using in-order traversal

- Implement a destructor to delete all nodes

------------------------------------------------------------------------

### **Task 3: Convert English Text to Morse Code**

1.  Print the BST using in-order traversal.

2.  Read from `Convert.txt`

3.  `Convert.txt`, which contains English letters, spaces, and periods.

4.  Convert each character to uppercase and look it up in the BST.

5.  Translate the character to Morse code and format the output:

    - Separate Morse characters with a space

    - Separate words with three spaces

#### **Example**

**Input (`Convert.txt`):**  
`This is the cpts 122`

**Output:**  
`.... .. ... / .. ... / - .... . / -.-. .--. - ... / .---- ..--- ..---`

### **Task 4** File Requirements

You must create and submit the following files:

- `BSTNode.h`, `BSTNode.cpp` – defines a single node of the tree

- `BST.h`, `BST.cpp` – defines the Binary Search Tree operations

- `MorseConverter.h`, `MorseConverter.cpp` – loads the Morse table and handles text conversion

- `main.cpp` – driver program

- `MorseTable.txt` – contains the Morse mappings (provided)

- `Convert.txt` – contains the English text to convert (provided)

- `README.txt` – optional write-up (for extra points)

### **IV. Submitting the Assignment**

Submit your assignment to the appropriate folder in Canvas: https://canvas.wsu.edu

1.  Zip all your project files into a `.zip` file named `<your_last_name>_hw3.zip`

2.  Include:

    - At least two `.h` header files

    - At least three `.cpp` source files

    - `MorseTable.txt`

    - `Convert.txt`

    - A `readme.txt` file

3.  Upload to the correct assignment submission folder in Canvas

### **Summary and Step-by-Step Guide**

1.  **Understand the Requirements**

    - Identify the two main classes and their responsibilities

2.  **Setup Development Environment**

    - Use Visual Studio code and an use  C++

3.  **Define Classes**

    - `BSTNode`: character, Morse string, left/right pointers

    - `BST`: manages the tree (root node, insert/search/print/destructor)

4.  **Build the BST from File**

    - Read and insert entries from `MorseTable.txt`

5.  **Convert Text**

    - Read from `Convert.txt`

    - Convert to Morse code using BST search

    - Format the output correctly

6.  **Bonus (Optional)**

    - Implement `BSTNode` and `BST` as class templates

7.  **Test Thoroughly**

    - Include edge cases and validate insert/search/print logic

8.  **Document Your Work**

    - Write a brief explanation in `readme.txt`

9.  **Submit**

    - Zip and upload all required files to Canvas

<!-- -->

### VI. Grading Rubric (100 points + Bonus)

| Item                                          | Points |
|-----------------------------------------------|--------|
| Design, top-down structure, headers, comments | 5      |
| `BSTNode` correctly implemented               | 15     |
| Correct pointer setup in node                 | 10     |
| Proper constructor                            | 5      |
| BST creation and structure                    | 10     |
| BST `insert`                                  | 10     |
| BST `search`                                  | 5      |
| BST `print`                                   | 5      |
| BST `destructor`                              | 5      |
| File I/O for `MorseTable.txt`                 | 10     |
| File I/O for `Convert.txt`                    | 10     |
| Morse conversion and formatting               | 10     |
| Output formatting to screen                   | 5      |
| **BONUS**: Templated BST classes              | +15    |

------------------------------------------------------------------------

### VII. Submission Instructions

1.  **Test** that your code compiles and runs as expected.

2.  **Zip your entire project folder**, naming it as:  
    **`<YourLastName>_hW6.zip`**

3.  Upload the zip file to the PA6 submission folder on **Canvas**.

### Pseudocode Template Files

### `BSTNode.h`

    #ifndef BSTNODE_H
    #define BSTNODE_H

    #include <string>

    class BSTNode {
    public:
        char character;
        std::string morseCode;
        BSTNode* left;
        BSTNode* right;

        BSTNode(char ch, const std::string& code);
    };

    #endif

### `BSTNode.cpp`

    #include "BSTNode.h"

    BSTNode::BSTNode(char ch, const std::string& code) {
        // Set character to ch
        // Set morseCode to code
        // Set left and right to nullptr
    }

### `BST.h`

    #ifndef BST_H
    #define BST_H

    #include "BSTNode.h"

    class BST {
    private:
        BSTNode* root;

        void insert(BSTNode*& node, char ch, const std::string& code);
        std::string search(BSTNode* node, char ch) const;
        void print(BSTNode* node) const;
        void destroyTree(BSTNode* node);

    public:
        BST();
        ~BST();

        void insert(char ch, const std::string& code);
        std::string search(char ch) const;
        void print() const;
    };

    #endif

### `BST.cpp`

    #include "BST.h"
    #include <iostream>

    BST::BST() {
        // Initialize root to nullptr
    }

    BST::~BST() {
        // Call destroyTree on root
    }

    void BST::destroyTree(BSTNode* node) {
        // If node is not null:
            // Recursively destroy left
            // Recursively destroy right
            // Delete current node
    }

    void BST::insert(char ch, const std::string& code) {
        // Call recursive insert on root
    }

    void BST::insert(BSTNode*& node, char ch, const std::string& code) {
        // If node is null:
            // Allocate new node with ch and code
        // Else if ch is less than node->character:
            // Recur on left child
        // Else:
            // Recur on right child
    }

    std::string BST::search(char ch) const {
        // Call recursive search on root
    }

    std::string BST::search(BSTNode* node, char ch) const {
        // If node is null:
            // Return empty string
        // Else if ch equals node->character:
            // Return node->morseCode
        // Else if ch is less than node->character:
            // Recur on left
        // Else:
            // Recur on right
    }

    void BST::print() const {
        // Call recursive print on root
    }

    void BST::print(BSTNode* node) const {
        // If node is not null:
            // Recur on left
            // Print node’s character and morseCode
            // Recur on right
    }

### `MorseConverter.h`

    #ifndef MORSECONVERTER_H
    #define MORSECONVERTER_H

    #include "BST.h"
    #include <string>

    class MorseConverter {
    private:
        BST morseTree;

    public:
        void loadTable(const std::string& filename);
        void convertFile(const std::string& filename);
        void printTree();
    };

    #endif

### `MorseConverter.cpp`

    #include "MorseConverter.h"
    #include <fstream>
    #include <iostream>
    #include <cctype>

    void MorseConverter::loadTable(const std::string& filename) {
        // Open file
        // While reading character and Morse string:
            // Convert character to uppercase
            // Insert into morseTree
    }

    void MorseConverter::convertFile(const std::string& filename) {
        // Open file
        // For each line:
            // For each character in line:
                // If alphanumeric or punctuation:
                    // Convert character to uppercase
                    // Search tree and print result + space
                // If space:
                    // Print 3 spaces
            // Print newline
    }

    void MorseConverter::printTree() {
        // Call morseTree.print()
    }

### `main.cpp`

    #include "MorseConverter.h"
    #include <iostream>

    int main() {
        MorseConverter converter;

        // Load the Morse table
        // Print tree in-order
        // Convert the contents of Convert.txt to Morse code

        return 0;
    }

</div>

## Attachments

- [MorseTable.txt](../attachments/morsetable.txt) · [Download](https://github.com/michae1lm/cybersecurity-wsu/raw/refs/heads/main/courses/CPTS-122/materials/attachments/morsetable.txt)
- [Convert.txt](../attachments/convert.txt) · [Download](https://github.com/michae1lm/cybersecurity-wsu/raw/refs/heads/main/courses/CPTS-122/materials/attachments/convert.txt)
