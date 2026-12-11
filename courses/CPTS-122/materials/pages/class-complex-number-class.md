# Class Complex Number class

## **Classes and Member Functions in C++**

### **I. Introduction to Classes**

- A **class** is a user-defined type created using the `class` keyword.

- An **object** is an instance of a class.

- A class contains:

  - **Data members** (attributes)

  - **Member functions** (methods/operations)

- Classes control access to their members using access specifiers (`public`, `private`, etc.).

- Member functions usually require an object to be called—except for `static` functions, which can be called without instantiating an object.

------------------------------------------------------------------------

### **II. Interface vs. Implementation**

- Good design separates interface from implementation.

- **Header file (.h)** contains class definition and member function prototypes.

- **Implementation file (.cpp)** contains the actual function definitions.

- This promotes **encapsulation**—only the interface is exposed, not the internal details.

------------------------------------------------------------------------

### **III. Object Interaction**

- Objects communicate by calling **public member functions** of other objects.

- These function calls are referred to as **messages** between objects.

------------------------------------------------------------------------

## **Example: ComplexNumber Class**

### **IV. Defining the Class**

A complex number is of the form `a + bi`, where `a` is the real part and `b` the imaginary part.

    class ComplexNumber {
    private:
        double mRealPart;
        double mImaginaryPart;
    };

- The `m` prefix denotes class **members**.

- Members are **private** to enforce **information hiding**.

------------------------------------------------------------------------

### **V. Adding Member Functions**

Add public methods for operations like addition, subtraction, and printing:

    class ComplexNumber {
    public:
        ComplexNumber(); // Default constructor
        ComplexNumber(double real, double imaginary); // Parameterized constructor

        ComplexNumber add(const ComplexNumber& operand) const;
        ComplexNumber sub(const ComplexNumber& operand) const;
        void print() const;

    private:
        double mRealPart;
        double mImaginaryPart;
    };

------------------------------------------------------------------------

### **VI. Implementing Member Functions**

**Addition:**

    ComplexNumber ComplexNumber::add(const ComplexNumber& operand) const {
        ComplexNumber result;
        result.mRealPart = mRealPart + operand.mRealPart;
        result.mImaginaryPart = mImaginaryPart + operand.mImaginaryPart;
        return result;
    }

**Subtraction:**

    ComplexNumber ComplexNumber::sub(const ComplexNumber& operand) const {
        ComplexNumber result;
        result.mRealPart = mRealPart - operand.mRealPart;
        result.mImaginaryPart = mImaginaryPart - operand.mImaginaryPart;
        return result;
    }

**Print:**

    void ComplexNumber::print() const {
        std::cout << mRealPart << " + " << mImaginaryPart << "i" << std::endl;
    }

------------------------------------------------------------------------

### **VII. Constructors**

**Default Constructor:**

    ComplexNumber::ComplexNumber() {
        mRealPart = 0.0;
        mImaginaryPart = 0.0;
    }

**Parameterized Constructor:**

    ComplexNumber::ComplexNumber(double real, double imaginary) {
        mRealPart = real;
        mImaginaryPart = imaginary;
    }

------------------------------------------------------------------------

### **VIII. Using the Class**

    int main() {
        ComplexNumber c1(2.5, 3.5);
        ComplexNumber c2(1.25, 5.0);
        ComplexNumber c3;

        c3 = c1.add(c2); // Add c1 and c2
        c3.print(); // Output: 3.75 + 8.5i

        return 0;
    }

------------------------------------------------------------------------

## **Advanced Concepts**

### **Copy Constructor**

Used to create a copy of an object:

    ComplexNumber(const ComplexNumber& copyObject);

- Invoked when objects are passed by value.

- Can perform **shallow** or **deep copies**.

------------------------------------------------------------------------

### **Destructor**

Cleans up resources when an object goes out of scope:

    ~ComplexNumber();

- Automatically called when an object is destroyed.

- If not defined, the compiler provides a default one.

------------------------------------------------------------------------

### **The Rule of Three**

If a class defines **any** of the following, it should define all three:

1.  Destructor

2.  Copy constructor

3.  Copy assignment operator

------------------------------------------------------------------------

### **Setters and Getters**

Used to **access or modify** private data members:

    void setReal(double real);
    double getReal() const;

    void setImaginary(double imaginary);
    double getImaginary() const;

- Setters can include validation logic.

- Getters provide read-only access.
