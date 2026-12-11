# Activity II Fundaments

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

## Part 1: Practice

**          Setprecision**

`#include <iostream>`  
`#include <iomanip>  // Required for fixed and setprecision`

`using namespace std;`

`int main()`  
`{`  
`    std::cout << "Hello World" << endl;`  
`    cout << fixed << setprecision(3) << 3.1244 << endl;`  
`    cout << 2.1 << endl;`

`    return 0;`  
`}`

**Constants**

`#include <iostream>`  
`#include <iomanip> // for setprecision`

`using namespace std;`

`constexpr int MAX_COUNT1 = 100; // modern C++ way (evaluated at compile time)`  
`const int MAX_COUNT2 = 100;     // traditional C++ way`

`int main()`  
`{`  
`    cout << MAX_COUNT1 << endl;`  
`    cout << MAX_COUNT2 << endl;`

`    return 0;`  
`}`

**`if-else`**

| Feature                 | C             | C++                           |
|-------------------------|---------------|-------------------------------|
| Basic `if-else` syntax  | ✅ Yes        | ✅ Yes                        |
| `bool` keyword          | ⛔ Before C99 | ✅ Yes                        |
| Type safety             | 🚫 Weaker     | ✅ Stronger                   |
| `if` with initializer   | ⛔ No         | ✅ Since C++17                |
| Object-based conditions | ⛔ No         | ✅ Yes (e.g., smart pointers) |

`#include <stdio.h>`  
`#include <stdbool.h> // Required for bool in C (since C99)`

`int someFunction() {`  
`    return 10;`  
`}`

`int main() {`  
`    int x = someFunction();`

`    // Classic if-else`  
`    if (x > 5) {`  
`        printf("x is greater than 5\n");`  
`    } else {`  
`        printf("x is 5 or less\n");`  
`    }`

`    // bool usage`  
`    bool flag = true;`  
`    if (flag) {`  
`        printf("flag is true\n");`  
`    }`

`    // Ternary operator`  
`    int result = (x > 0) ? 1 : -1;`  
`    printf("Result is: %d\n", result);`

`    return 0;`  
`}`

## Part 2: Fundamental C++ Practice Tasks

<div>

<div>

<div>

<div>

****         ****

# Math Functions

</div>

<div>

          Given three floating-point numbers x, y, and z, output x to the power of z, x to the power of (y to the power of z), the absolute value of y, and the square root of (xy to the power of z).

</div>

</div>

</div>

<div>

<div>

Ex: If the input is:

    5.0 6.5 3.2

the output is:

    172.466 1.29951e+279 6.5 262.43

</div>

</div>

</div>

<div>

# Simple statistics 1

Given 4 integers, output their product and their average using integer arithmetic.

Ex: If the input is:

    8 10 5 4

the output is:

    1600 6

Note: Integer division discards the fraction. Hence the average of 8 10 5 4 is output as 6, not 6.75.

Note: The test cases include four very large input values whose product results in overflow. You do not need to do anything special, but just observe that the output does not represent the correct product (in fact, four positive numbers yield a negative output; wow).

Submit the above for grading. Your program will fail the last test cases (which is expected), until you complete part 2 below.

# Simple statistics 2

Also output the product and average using floating-point arithmetic.

Output each floating-point value with three digits after the decimal point, which can be achieved by executing  
`cout << fixed << setprecision(3);` once before all other cout statements.

Hint: Convert the input values from `int` to `double`.

Ex: If the input is:

    8 10 5 4

the output is:

    1600 6
    1600.000 6.750

Note that fractions aren't discarded, and that overflow does not occur for the test case with large values.

</div>

<div>

# Convert to Dollars

</div>

<div>

Given three input values representing counts of nickels, dimes, and quarters, output the total amount as dollars and cents.

Output each floating-point value with two digits after the decimal point using the following statement once before all other `cout` statements:  
`cout << fixed << setprecision(2);`

Ex: If the input is:

    3 1 4

where 3 is the number of nickels (at \$0.05 each), 1 is the number of dimes (at \$0.10 each), and 4 is the number of quarters (at \$0.25 each), the output is:

    Amount: $1.25

For simplicity, assume input is non-negative.

</div>

</div>
