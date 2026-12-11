# Activity I (Introduction)

**Due:** 2025-05-05 23:59

<div>

**CPS 122 – Data Structures**  
**Class Activity: Hello World & Fundamental C++ Practice**  
**Summer 2025**

<div>

------------------------------------------------------------------------

</div>

### General Instructions

Welcome to your first hands-on C++  for CPS 122! In this activity, you will:

- Set up your development environment

- Write and run your first C++ program

- Practice essential C++ skills through a set of coding tasks

This activity is designed to ensure you are ready for more advanced programming assignments in this course.  
Use whiteboards to plan before coding. You are encouraged to discuss and support each other.

<div>

------------------------------------------------------------------------

</div>

### Required Header in All Programs

Each of your `.cpp` files must begin with the following comment block:

    /*******************************************************************************************
    * Programmer: Your Name                                                                     *
    * Class: CPS 122, Summer 2025; Activity/Lab Section X                                       *
    * Programming Assignment: TaskX                                                             *
    * Date: May xx, 2025                                                                        *
    * Description: Description of what this program does.                                       *
    *******************************************************************************************/

<div>

------------------------------------------------------------------------

</div>

## Part 1: Environment Setup and Hello World

### Objective

Ensure that you can compile and run C++ programs on your machine using VS Code and MinGW.

### Instructions

1.  **Install MinGW (g++)** and add the `bin` directory to your system PATH. (Using GCC with MinGW)

2.  **Create a folder** (e.g., `Activity_I`) and open it in **Visual Studio Code**.

3.  **Write your first program** in a file named `hello.cpp`:

<!-- -->

    #include <iostream>
    using namespace std;

    int main() {
        cout << "Hello World, I am in Cpts 122!" << endl;
        return 0;
    }

1.  Configure build task:

    - add the `bin` directory to your system PATH and Use MinGW shell or

    - Press `Ctrl + Shift + P` and choose "Configure Default Build Task"

    - Select `C/C++: g++ build active file`

2.  Use the integrated terminal to compile and run your program.

3.  

## Part 2: Fundamental C++ Practice Tasks

After you have a working development setup, complete each of the following tasks in C++. 

### Warm up: Create a Personalized Greeting

Write a C++ program that:

1.  Asks the user for their name.

2.  Greets the user with a personalized message like:  
    `"Hello, <name>! Welcome to C++ programming!"`

`#include <iostream> //https://www.geeksforgeeks.org/basic-input-output-c/ `  
`#include <string> //https://www.geeksforgeeks.org/stdstring-class-in-c/`

`using namespace std;`

`int main() {`  
`    // Step 1: Declare a string variable to store the name`  
`    string name;`

`    // Step 2: Ask the user to input their name`  
`    cout << "Enter your name: ";`  
`    getline(cin, name); // Use getline to allow names with spaces`

`    // Step 3: Create a personalized greeting message`  
`    string greeting = "Hello, " + name + "! Welcome to C++ programming!";`

`    // Step 4: Print the greeting message`  
`    cout << greeting << endl;`

`    return 0;`  
`}`

### a. String Reversal

Write a function that sequentially reverses a string.

- - Your function should use a for loop.

  - Test with various inputs such as `"hello"`, `"CS122"`, etc.

Write a function that recursively reverses a string.

- - Your function should call itself until a base case is met.

  - Test with various inputs such as `"hello"`, `"CS122"`, etc.

### b. Merge Two Sorted Arrays

Implement all three versions below:

1.  1.  **Fixed-size array**: Merge two sorted arrays into a third fixed array.

    2.  **Dynamic array with** **`realloc()`**: Use `realloc()` to grow as needed.

        - More info: http://en.cppreference.com/w/c/memory/realloc

    3.  **In-place merge**: Merge without using a third array.

Each function must preserve sort order.

### d. Character Frequency Counter

Write a program that:

1.  1.  Reads characters from a file

    2.  Counts how many times each letter of the alphabet (case-insensitive) appears

    3.  Does **not** use `map` or `count()` functions

    4.  Uses an array of size 26 to track frequencies

    5.  Outputs results in a readable format

Example output:

    a: 5
    b: 2
    c: 0
    ...
    z: 1

<div>

------------------------------------------------------------------------

</div>

## Reflection Questions

Submit brief written responses with your `.cpp` files:

- Which problem was most challenging and why?

- How did you debug or verify correctness?

- Which new programming concept did you find most interesting?

## Submission Checklist

Make sure to submit the following:

- `.cpp` files for each task (`reverse.cpp`,  etc.)

- Screenshots showing successful output for each task

- Your answers to the reflection questions

**Due Date:** Submit by the end of lab session or by 11:59 PM tonight on Canvas.

**Note:** Late submissions will receive partial credit unless prior arrangements are made.

</div>
