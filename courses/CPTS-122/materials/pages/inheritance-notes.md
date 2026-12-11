# Inheritance Notes

Your explanation is clear and technically accurate. I've edited the text below for grammar, clarity, and flow, while preserving the original intent and structure. Here's the improved version:

------------------------------------------------------------------------

## **Inheritance in C++: Base and Derived Classes**

### **Introduction to Inheritance**

Inheritance is a fundamental concept in object-oriented programming that allows one class to inherit the attributes and methods of another class. It promotes **code reusability** and establishes a relationship between the **base (parent)** class and the **derived (child)** class.

------------------------------------------------------------------------

### **Base Class**

The **base class**, also known as the **parent** or **superclass**, is the class whose properties and methods are inherited by another class. It defines common attributes and behaviors that can be shared across multiple derived classes.

#### **Example:**

    class Base {
    public:
        int publicVar;

    protected:
        int protectedVar;

    private:
        int privateVar;
    };

| Access Specifier | Accessible from within the class | Accessible from derived classes | Accessible from outside the class |
|------------------|----------------------------------|---------------------------------|-----------------------------------|
| `public`         | ✅ Yes                           | ✅ Yes                          | ✅ Yes                            |
| `protected`      | ✅ Yes                           | ✅ Yes                          | ❌ No                             |
| `private`        | ✅ Yes                           | ❌ No                           | ❌ No                             |

### ** Derived Class**

The **derived class**, also known as the **child** or **subclass**, inherits the attributes and methods of the base class. It can also define additional attributes and methods or override existing ones.

#### **Example:**

    class Derived : public Base {
    public:
        void display() {
            std::cout << "Public Var: " << publicVar << std::endl;         // Accessible
            std::cout << "Protected Var: " << protectedVar << std::endl;   // Accessible
            // std::cout << "Private Var: " << privateVar << std::endl;    // Not Accessible
        }
    };

------------------------------------------------------------------------

### **Types of Inheritance**

#### **1. Public Inheritance**

- Public and protected members of the base class retain their access levels in the derived class.

- Private members remain inaccessible.

##### **Example:**

    class PublicDerived : public Base {
    public:
        void display() {
            std::cout << "Public Var: " << publicVar << std::endl;
            std::cout << "Protected Var: " << protectedVar << std::endl;
            // std::cout << "Private Var: " << privateVar << std::endl; // Not Accessible
        }
    };

------------------------------------------------------------------------

#### **2. Protected Inheritance**

- Public and protected members of the base class become **protected** in the derived class.

- Private members remain inaccessible.

##### **Example:**

    class ProtectedDerived : protected Base {
    public:
        void display() {
            std::cout << "Public Var: " << publicVar << std::endl;         // Now protected
            std::cout << "Protected Var: " << protectedVar << std::endl;
            // std::cout << "Private Var: " << privateVar << std::endl;    // Not Accessible
        }
    };

------------------------------------------------------------------------

#### **3. Private Inheritance**

- Public and protected members of the base class become **private** in the derived class.

- Private members remain inaccessible.

##### **Example:**

    class PrivateDerived : private Base {
    public:
        void display() {
            std::cout << "Public Var: " << publicVar << std::endl;         // Now private
            std::cout << "Protected Var: " << protectedVar << std::endl;
            // std::cout << "Private Var: " << privateVar << std::endl;    // Not Accessible
        }
    };

------------------------------------------------------------------------

### **Summary**

| Inheritance Type | Base Class `public` Members | Base Class `protected` Members | Base Class `private` Members |
|------------------|-----------------------------|--------------------------------|------------------------------|
| **Public**       | Remain `public`             | Remain `protected`             | Not accessible               |
| **Protected**    | Become `protected`          | Remain `protected`             | Not accessible               |
| **Private**      | Become `private`            | Become `private`               | Not accessible               |

------------------------------------------------------------------------

### **Complete Example**

    #include <iostream>
    using namespace std;

    class Base {
    public:
        int publicVar = 1;

    protected:
        int protectedVar = 2;

    private:
        int privateVar = 3;
    };

    class PublicDerived : public Base {
    public:
        void display() {
            cout << "Public Var: " << publicVar << endl;
            cout << "Protected Var: " << protectedVar << endl;
        }
    };

    class ProtectedDerived : protected Base {
    public:
        void display() {
            cout << "Public Var: " << publicVar << endl;
            cout << "Protected Var: " << protectedVar << endl;
        }
    };

    class PrivateDerived : private Base {
    public:
        void display() {
            cout << "Public Var: " << publicVar << endl;
            cout << "Protected Var: " << protectedVar << endl;
        }
    };

    int main() {
        PublicDerived pd;
        pd.display();
        pd.publicVar = 10; // Accessible
        // pd.protectedVar = 20; // Not Accessible

        ProtectedDerived prd;
        prd.display();
        // prd.publicVar = 10; // Not Accessible
        // prd.protectedVar = 20; // Not Accessible

        PrivateDerived pvd;
        pvd.display();
        // pvd.publicVar = 10; // Not Accessible
        // pvd.protectedVar = 20; // Not Accessible

        return 0;
    }

In this example, you can see how different types of inheritance affect the **accessibility** of base class members in derived classes and outside code.

| Inheritance  | Base `public` → | Base `protected` → | Base `private` → | From **within Base** | From **Derived Class**  | From **Outside Class** |
|--------------|-----------------|--------------------|------------------|----------------------|-------------------------|------------------------|
| `public`     | `public`        | `protected`        | inaccessible     | ✅                   | ✅ (public + protected) | ✅ (public only)       |
| `protected`  | `protected`     | `protected`        | inaccessible     | ✅                   | ✅ (protected only)     | ❌                     |
| `private`    | `private`       | `private`          | inaccessible     | ✅                   | ❌                      | ❌                     |
