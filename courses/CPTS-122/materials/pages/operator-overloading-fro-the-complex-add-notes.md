# Operator Overloading fro the Complex add Notes

### **Operator Overloading**

#### **Key Concepts**

- **Keyword:** `operator`

- **Operator Overloading:**  
  A generalization of function overloading and an extension to C++ standard operators. It allows you to define how operators should work with user-defined types, such as classes.

------------------------------------------------------------------------

### **What is Operator Overloading?**

- It is a form of polymorphism where standard operators are given user-defined meanings for custom types (e.g., classes).

- It allows operators (like `+`, `-`, `*`, etc.) to work with objects of user-defined types.

------------------------------------------------------------------------

### **Why Overload Operators?**

- **Improves code readability**

- **Provides a more intuitive and natural coding experience**

------------------------------------------------------------------------

### **Rules and Restrictions on Operator Overloading**

- Operator **precedence** cannot be changed.

- Operator **associativity** cannot be changed (i.e., left-to-right or right-to-left).

- Operator **arity** (number of operands) cannot be changed (i.e., unary or binary).

- Only **existing operators** can be overloaded.

------------------------------------------------------------------------

### **Which Operators Cannot Be Overloaded?**

- `.` (member access operator)

- `.*` (pointer-to-member operator)

- `::` (scope resolution operator)

- `?:` (ternary conditional operator)

------------------------------------------------------------------------

### **Recall Class ComplexNumber’s `add()` Function**

**Definition for the `add()` Member Function:**

    // Prototype: ComplexNumber add(const ComplexNumber &operand);
    ComplexNumber ComplexNumber::add(const ComplexNumber &operand) {
        ComplexNumber result;
        result.mRealPart = mRealPart + operand.mRealPart;
        result.mImaginaryPart = mImaginaryPart + operand.mImaginaryPart;
        return result;
    }

- Adds the real and imaginary parts of the invoking object and the operand.

- Note: Dot operator (`.`) is used to access members of objects.

------------------------------------------------------------------------

### **Replace `add()` by Overloading `+` (Using a Friend Function)**

**Overload the binary `+` operator** using a **friend function**:

    // Prototype:
    friend ComplexNumber operator+(const ComplexNumber &lhs, const ComplexNumber &rhs);

    // Definition:
    ComplexNumber operator+(const ComplexNumber &lhs, const ComplexNumber &rhs) {
        ComplexNumber result;
        result.mRealPart = lhs.mRealPart + rhs.mRealPart;
        result.mImaginaryPart = lhs.mImaginaryPart + rhs.mImaginaryPart;
        return result;
    }

- The operator is not a member of the class but is a **friend**, which allows direct access to private data.

------------------------------------------------------------------------

### **Replace `add()` by Overloading `+` (Without Using a Friend Function)**

**Overload the binary `+` operator** using a **non-member, non-friend function**:

    // Prototype:
    ComplexNumber operator+(const ComplexNumber &lhs, const ComplexNumber &rhs);

    // Definition:
    ComplexNumber operator+(const ComplexNumber &lhs, const ComplexNumber &rhs) {
        ComplexNumber result;
        result.setRealPart(lhs.getRealPart() + rhs.getRealPart());
        result.setImaginaryPart(lhs.getImaginaryPart() + rhs.getImaginaryPart());
        return result;
    }

- As this function is **not a friend**, it must use **getters and setters** to access private members.

------------------------------------------------------------------------

### **Why Use Non-Member Overloaded Operators?**

- Enables **symmetry and commutativity** among operators.

Examples:

    ComplexNumber operator+(const ComplexNumber &lhs, int rhs);
    ComplexNumber operator+(int lhs, const ComplexNumber &rhs);

- Important when the **left-hand side is not a class object** (e.g., an integer).

------------------------------------------------------------------------

### **Complete Example with Operator Overloading**

    #include <iostream>
    using namespace std;

    class ComplexNumber {
    public:
        ComplexNumber(double real = 0.0, double imaginary = 0.0);
        ComplexNumber(const ComplexNumber &copy);
        ~ComplexNumber();

        double getRealPart() const;
        double getImaginaryPart() const;
        void setRealPart(double realPart);
        void setImaginaryPart(double imaginaryPart);

        ComplexNumber add(const ComplexNumber &operand) const;
        ComplexNumber sub(const ComplexNumber &operand) const;
        void print() const;

        // Overload the + operator as a friend function
        friend ComplexNumber operator+(const ComplexNumber &lhs, const ComplexNumber &rhs);

    private:
        double mRealPart;
        double mImaginaryPart;
    };

    // Implementation
    ComplexNumber::ComplexNumber(double real, double imaginary)
        : mRealPart(real), mImaginaryPart(imaginary) {}

    ComplexNumber::ComplexNumber(const ComplexNumber &copy)
        : mRealPart(copy.mRealPart), mImaginaryPart(copy.mImaginaryPart) {}

    ComplexNumber::~ComplexNumber() {}

    double ComplexNumber::getRealPart() const {
        return mRealPart;
    }

    double ComplexNumber::getImaginaryPart() const {
        return mImaginaryPart;
    }

    void ComplexNumber::setRealPart(double realPart) {
        mRealPart = realPart;
    }

    void ComplexNumber::setImaginaryPart(double imaginaryPart) {
        mImaginaryPart = imaginaryPart;
    }

    ComplexNumber ComplexNumber::add(const ComplexNumber &operand) const {
        return ComplexNumber(mRealPart + operand.mRealPart,
                             mImaginaryPart + operand.mImaginaryPart);
    }

    ComplexNumber ComplexNumber::sub(const ComplexNumber &operand) const {
        return ComplexNumber(mRealPart - operand.mRealPart,
                             mImaginaryPart - operand.mImaginaryPart);
    }

    void ComplexNumber::print() const {
        cout << mRealPart << " + " << mImaginaryPart << "i" << endl;
    }

    // Overloaded + operator definition
    ComplexNumber operator+(const ComplexNumber &lhs, const ComplexNumber &rhs) {
        ComplexNumber result;
        result.mRealPart = lhs.mRealPart + rhs.mRealPart;
        result.mImaginaryPart = lhs.mImaginaryPart + rhs.mImaginaryPart;
        return result;
    }

    int main() {
        ComplexNumber c1(2.5, 3.0);
        ComplexNumber c2(4.5, 6.0);
        ComplexNumber c3 = c1 + c2; // using overloaded + operator

        c1.print();
        c2.print();
        c3.print();

        return 0;
    }
