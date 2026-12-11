# Lab 8

**Due:** 2025-06-06 23:59

<div>

## **Lab 8: The Wonderful World of C++, Classes, and Objects**

### **I. Learner Objectives**

By the end of this lab, participants should be able to:

- Design, implement, and test classes in C++

- Declare and define constructors

- Declare and define destructors

- Compare and contrast public and private access specifiers

- Describe attributes (data members) and methods of a class

- Apply and implement overloaded functions

- Distinguish between pass-by-value and pass-by-reference

- Differentiate between classes and objects

------------------------------------------------------------------------

### **II. Prerequisites**

Before beginning this assignment, participants should be able to:

- Analyze a basic set of requirements for a problem

- Write a small C++ program

- Create basic test cases for a program

------------------------------------------------------------------------

### **III. Overview & Requirements**

This lab allows you to further explore lists, and guides you through designing, implementing, and testing classes in C++.

You will create a class called `Complex` to perform arithmetic with complex numbers. A complex number has the form:

    realPart + imaginaryPart * i

Where `i = √(-1)`.

Use `double` variables to represent the private data of the class. Provide a constructor that allows an object of this class to be initialized upon declaration. The constructor should include default values in case no initializers are provided. Define public setters and getters to access the private data members.

**Figure 1: Complex Number ADT**

| Values        | Operations  |
|---------------|-------------|
| realPart      | \- Read     |
| imaginaryPart | \- Print    |
|               | \- Add      |
|               | \- Subtract |

------------------------------------------------------------------------

### **Tasks**

Create a class called `Complex` that includes:

#### a. Private Data Members

- Two `double` variables: `realPart` and `imaginaryPart`

#### b. Default Constructor

- Initializes the complex number to `0 + 0i`

#### c. Parameterized Constructor

- Initializes the complex number using provided values

#### d. Public Getter and Setter Methods

- Access and modify `realPart` and `imaginaryPart`

#### e. Methods for Arithmetic Operations

------------------------------------------------------------------------

### **Addition**

**Three versions of addition:**

#### i. Member Function `add()`

- Accepts a `Complex` number `rhs` as an argument

- Adds `rhs` to the invoking object’s members

- Returns the result

#### ii. Non-member Function `add()`

- Accepts two `Complex` numbers: `lhs` and `rhs`

- Adds them together and returns the result

- Place the declaration **outside** the class and definition in `Complex.cpp`

#### iii. Overloaded `+` Operator

- Prototype: `Complex operator+(const Complex &lhs, const Complex &rhs);`

- Adds `lhs` and `rhs` together and returns the result

**Test driver example:**

    Complex c1(3.5, 2), c2(5.5, 7), c3;

    c3 = c1.add(c2);      // Member function
    c3 = add(c1, c2);     // Non-member function
    c3 = c1 + c2;         // Overloaded operator

------------------------------------------------------------------------

### **Subtraction**

Overload the `-` operator to subtract one complex number from another.

    c3 = c1 - c2;

------------------------------------------------------------------------

### **Reading Complex Numbers**

**Two versions:**

#### i. Member Function `read()`

- No parameters

- Reads input in the form `a + bi` (or `a - bi`)

- Discards the `+`/`-` and `i` symbols

#### ii. Overloaded `>>` Operator

- Prototype: `istream& operator>>(istream& lhs, Complex& rhs);`

- Reads input as `a + bi` (or `a - bi`)

- Returns `istream` to allow chaining

**Test driver:**

    c1.read();
    cin >> c2;

------------------------------------------------------------------------

### **Printing Complex Numbers**

**Two versions:**

#### i. Member Function `print()`

- No parameters

- Outputs in the form `a + bi`

#### ii. Overloaded `<<` Operator

- Prototype: `ostream& operator<<(ostream& lhs, const Complex& rhs);`

- Outputs in the form `a + bi`

- Returns `ostream` to allow chaining

**Test driver:**

    c1.print();
    c2.print();
    c3.print();

    cout << c1 << " " << c2 << " " << c3 << endl;


### Templates

**Complex.h**

\#ifndef COMPLEX_H  
\#define COMPLEX_H

\#include \<iostream\>

class Complex {  
private:  
    double realPart;  
    double imaginaryPart;

public:  
    // Constructors  
    Complex();  
    Complex(double real, double imaginary);

    // Getter and Setter methods  
    double getRealPart() const;  
    double getImaginaryPart() const;  
    void setRealPart(double real);  
    void setImaginaryPart(double imaginary);

    // Member methods  
    Complex add(const Complex &rhs) const;  
    void read();  
    void print() const;

    // Friend functions  
    friend Complex add(const Complex &lhs, const Complex &rhs);  
    friend Complex operator+(const Complex &lhs, const Complex &rhs);  
    friend Complex operator-(const Complex &lhs, const Complex &rhs);  
    friend std::istream &operator\>\>(std::istream &lhs, Complex &rhs);  
    friend std::ostream &operator\<\<(std::ostream &lhs, const Complex &rhs);  
};

\#endif

### **Pseudocode for Complex Number Class**

#### **Complex.cpp**

- **Constructor()**

  - Set `realPart` to 0.0

  - Set `imaginaryPart` to 0.0

- **Constructor(real, imaginary)**

  - Set `realPart` to real

  - Set `imaginaryPart` to imaginary

- **getRealPart()**

  - Return `realPart`

- **getImaginaryPart()**

  - Return `imaginaryPart`

- **setRealPart(real)**

  - Set `realPart` to real

- **setImaginaryPart(imaginary)**

  - Set `imaginaryPart` to imaginary

- **add(rhs: Complex const): Complex const**

  - Create new Complex with:

    - realPart = this.realPart + rhs.realPart

    - imaginaryPart = this.imaginaryPart + rhs.imaginaryPart

  - Return new Complex

- **read()**

  - Input real, sign, imaginary, and discard 'i'

  - If sign is '-', multiply imaginary by -1

  - Set values to this.realPart and this.imaginaryPart

- **print()**

  - Output: realPart + imaginaryPart + "i"

<!-- -->

- **add(lhs: Complex, rhs: Complex): Complex**

  - Return Complex(lhs.realPart + rhs.realPart, lhs.imaginaryPart + rhs.imaginaryPart)

  - // friend Complex add(const Complex &lhs, const Complex &rhs);

- **operator+(lhs: Complex, rhs: Complex): Complex**

  - Return Complex(lhs.realPart + rhs.realPart, lhs.imaginaryPart + rhs.imaginaryPart)

- **operator-(lhs: Complex, rhs: Complex): Complex**

  - Return Complex(lhs.realPart - rhs.realPart, lhs.imaginaryPart - rhs.imaginaryPart)

- **operator\>\>(input: istream, rhs: Complex): istream**

  - Input real, sign, imaginary, and discard 'i'

  - If sign is '-', multiply imaginary by -1

  - Assign values to rhs.realPart and rhs.imaginaryPart

  - Return input

- **operator\<\<(output: ostream, rhs: Complex): ostream**

  - Output: rhs.realPart + rhs.imaginaryPart + "i"

  - Return output

------------------------------------------------------------------------

### ** Main Program (Test Driver)**

\#include "Complex.h"  
\#include \<iostream\>

int main() {  
    // Testing constructors  
    Complex c1(3.5, 2), c2(5.5, 7), c3;

    // Testing member add() function  
    c3 = c1.add(c2);  
    std::cout \<\< "Member add: c1 + c2 = " \<\< c3 \<\< std::endl;

    // Testing non-member add() function  
    c3 = add(c1, c2);  
    std::cout \<\< "Non-member add: c1 + c2 = " \<\< c3 \<\< std::endl;

    // Testing overloaded + operator  
    c3 = c1 + c2;  
    std::cout \<\< "Overloaded +: c1 + c2 = " \<\< c3 \<\< std::endl;

    // Testing overloaded - operator  
    c3 = c1 - c2;  
    std::cout \<\< "Overloaded -: c1 - c2 = " \<\< c3 \<\< std::endl;

    // Testing member read() method  
    std::cout \<\< "Enter a complex number in the form a + bi: ";  
    c1.read();  
    std::cout \<\< "You entered: " \<\< c1 \<\< std::endl;

    // Testing non-member overloaded stream extraction operator  
    std::cout \<\< "Enter another complex number in the form a + bi: ";  
    std::cin \>\> c2;  
    std::cout \<\< "You entered: " \<\< c2 \<\< std::endl;

    // Testing member print() method  
    std::cout \<\< "c1: ";  
    c1.print();  
    std::cout \<\< std::endl;

    std::cout \<\< "c2: ";  
    c2.print();  
    std::cout \<\< std::endl;

    std::cout \<\< "c3: ";  
    c3.print();  
    std::cout \<\< std::endl;

    // Testing non-member overloaded stream insertion operator  
    std::cout \<\< "All complex numbers: " \<\< c1 \<\< ", " \<\< c2 \<\< ", " \<\< c3 \<\< std::endl;

    return 0;  
}

     

</div>
