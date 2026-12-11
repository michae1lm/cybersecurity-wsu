# Classes - A Deeper Look Notes

## Classes - A Deeper Look

### Key Concepts

- **Composition Relationship**

- **`const` Objects**

- **`const` Member Functions**

- **The `this` Pointer**

------------------------------------------------------------------------

### Composition Relationship

A class can have objects of other classes as members—this is known as *composition*.  
Composition is also referred to as a **has-a** relationship. *(We will not distinguish between composition and aggregation at this point.)*

Examples:

- A car *has an* engine.

- A pencil *has an* eraser.

------------------------------------------------------------------------

### `const` Objects

Some objects need to be mutable, and some do not (i.e., they are *immutable*).

- A **mutable** object's attributes can be modified after its creation.

- An **immutable** object's attributes must be set during construction and cannot be modified later.

Objects can be declared immutable using the `const` keyword.

**Example:**

    ComplexNumber c1(2.5, 3.0);         // mutable

    const ComplexNumber c2(4.5, 6.0);   // immutable

------------------------------------------------------------------------

### `const` Member Functions

Getter/accessor functions are typically declared as `const` member functions.

**Example:**

    double getRealPart() const; // declaration in ComplexNumber

- A `const` member function **cannot modify** the object’s members.

- It also **cannot call** other member functions that modify the object.

**Note:**

- `const` objects **cannot** call **non-const** member functions.

- **Non-const** objects **can** call `const` member functions.

------------------------------------------------------------------------

### Example: `ComplexNumber` Class with `const` Member Functions

    class ComplexNumber {
    public:
        double getRealPart() const;
        double getImaginaryPart() const;
        void setRealPart(double realPart);
        void setImaginaryPart(double imaginaryPart);

    private:
        double mRealPart;
        double mImaginaryPart;
    };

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

------------------------------------------------------------------------

### Copy Constructors for `const` Objects

A copy constructor accepts a reference to a `const` object:

    ComplexNumber(const ComplexNumber &copy);

**Example:**

    const ComplexNumber c2(4.5, 6.0);   // immutable
    ComplexNumber c3(c2);              // invokes the copy constructor
    ComplexNumber c4 = c3;             // also invokes the copy constructor
                                       // (not assignment operator, since c4 is being constructed)

------------------------------------------------------------------------

### The `this` Pointer

Every object has access to a pointer called `this`.

- It stores the **address** of the current object.

- `this` is not part of the object itself but is an **implicit argument** passed by the compiler to each non-static member function.

- It can be used explicitly to **disambiguate member variables** from parameters.

#### Example 1: Using `this` to Resolve Ambiguity

Suppose we name a private data member `realPart`:

    private:
        double realPart;

Using a setter method:

    public:
        void setRealPart(double realPart) {
            realPart = realPart;            // ambiguous!
            this->realPart = realPart;      // correct: explicitly use 'this'
        }

------------------------------------------------------------------------

### Example 2: Full Class Implementation with `this`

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
        this->mRealPart = realPart;
    }

    void ComplexNumber::setImaginaryPart(double imaginaryPart) {
        this->mImaginaryPart = imaginaryPart;
    }

    ComplexNumber ComplexNumber::add(const ComplexNumber &operand) const {
        return ComplexNumber(this->mRealPart + operand.mRealPart,
                             this->mImaginaryPart + operand.mImaginaryPart);
    }

    ComplexNumber ComplexNumber::sub(const ComplexNumber &operand) const {
        return ComplexNumber(this->mRealPart - operand.mRealPart,
                             this->mImaginaryPart - operand.mImaginaryPart);
    }

    void ComplexNumber::print() const {
        std::cout << mRealPart << " + " << mImaginaryPart << "i" << std::endl;
    }

    int main() {
        ComplexNumber c1(2.5, 3.0);
        const ComplexNumber c2(4.5, 6.0);
        ComplexNumber c3(c2);  // invokes copy constructor
        ComplexNumber c4 = c3; // also invokes copy constructor

        c1.setRealPart(5.0);
        c1.setImaginaryPart(7.0);
        c1.print();

        c3.print();
        c4.print();

        return 0;
    }

------------------------------------------------------------------------

### Type of the `this` Pointer

The type of the `this` pointer depends on the function in which it is used:

- In **non-const** member functions, the type is `ComplexNumber*`.

- In **const** member functions, the type is `const ComplexNumber*`.

This ensures that const member functions cannot modify object members.

------------------------------------------------------------------------

Let me know if you'd like this reformatted into a PDF, slide deck, or study sheet!
