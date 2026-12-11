# Class Activity IV (Recursion)

<div>

## **Activity: Understanding and Applying Recursion **

### **Objective:**

Students will:

- Understand the concept and rules of recursion.

- Write and trace recursive functions.

- Apply recursion to solve common problems like factorial, Fibonacci, and search.

### **Part 1: Recursion Basics**

**Instructions:** Answer the following questions.

1.  Define **recursion** in your own words.

2.  What is a **base case**, and why is it necessary?

3.  What might cause a **stack overflow** in a recursive function?

4.  What are the **three rules of recursion**?

### **Part 2: Writing Recursive Functions**

#### 2.1 Factorial

**Pseudocode:**

    function factorial(n):
        if n <= 1:
            return 1
        else:
            return n * factorial(n - 1)

**Task:** Implement this function in C++ and test it for `factorial(0)`, `factorial(5)`.

#### 2.2 Fibonacci

**Pseudocode:**

    function fibonacci(n):
        if n == 0:
            return 0
        if n == 1:
            return 1
        return fibonacci(n - 1) + fibonacci(n - 2)

**Task:** Implement and test `fibonacci(5)` and `fibonacci(10)`. Add optional debug printouts for tracing.

### **Part 3: Recursive Search**

#### 3.1 Brute Force Search

**Pseudocode:**

    function recursiveSearch(array, index, target):
        if index >= length of array:
            return false
        if array[index] == target:
            return true
        return recursiveSearch(array, index + 1, target)

**Task:** Implement the above logic in C++ using a loop-free recursive approach.

#### 3.2 Binary Search (Recursive)

**Pseudocode:**

    function binarySearch(array, low, high, target):
        if low > high:
            return false
        mid = (low + high) / 2
        if array[mid] == target:
            return true
        else if target < array[mid]:
            return binarySearch(array, low, mid - 1, target)
        else:
            return binarySearch(array, mid + 1, high, target)

**Task:** Implement this in C++ and test on a sorted array.

### **Part 4: Debugging and Tracing**

**Task:** Modify your Fibonacci function to include an indentation parameter for better tracing.

**Pseudocode:**

    function fibonacci(n, indent):
        print(indent + "fibonacci(" + n + ")")
        if n == 0: return 0
        if n == 1: return 1
        return fibonacci(n - 1, indent + "  ") + fibonacci(n - 2, indent + "  ")

### **Challenge Task (Optional)**

**Recursive Number Triangle**

**Pseudocode:**

    function printTriangle(n):
        if n == 0:
            return
        printTriangle(n - 1)
        for i from 1 to n:
            print i

**Task:** Implement in C++ to print triangle pattern for any `n`.

</div>
