# Templates, Container Classes & Class Templates Notes

## Templates, Container Classes & Class Templates in C++

### Key Concepts

- Class and block scope

- Access and utility functions

- Container classes

- Iterators

- Class templates

------------------------------------------------------------------------

### Class Scope and Accessing Class Members (I)

- A class’s data members (attributes) and member functions (operations) belong to the class’s scope.

- Non-member functions do not belong to any class’s scope; they are in the global namespace.

- Within a class’s scope, data members are directly accessible by the member functions.

**Example:**

    #include <iostream>
    using namespace std;

    class Example {
    private:
        int data;

    public:
        void setData(int d) {
            data = d;
        }

        void display() {
            cout << "Data: " << data << endl;
        }
    };

    int main() {
        Example obj;
        obj.setData(42);
        obj.display();
        return 0;
    }

------------------------------------------------------------------------

### Class Scope and Accessing Class Members (II)

- Outside of the class’s scope, public members are accessed through one of three different handles:

  - An object name, a reference to an object, or a pointer to an object.

- The “this” pointer is an implicit handle available only within an object.

- Local variables declared inside a member function have block scope.

**Example:**

    #include <iostream>
    using namespace std;

    class Box {
    private:
        int length;

    public:
        void setLength(int length) {
            this->length = length;
        }

        int getLength() {
            return length;
        }
    };

    int main() {
        Box b;
        b.setLength(10);
        cout << "Length: " << b.getLength() << endl;
        return 0;
    }

------------------------------------------------------------------------

### Access Functions

- Functions that can read or display data are considered access functions.

- Predicate functions are access functions that test a condition and return true or false; typically they start with "is", e.g., `isEmpty()`, `isFull()`.

**Example:**

    #include <iostream>
    using namespace std;

    class Stack {
    private:
        int size;

    public:
        Stack() : size(0) {}

        bool isEmpty() const {
            return size == 0;
        }
    };

    int main() {
        Stack s;
        cout << (s.isEmpty() ? "Stack is empty" : "Stack is not empty") << endl;
        return 0;
    }

------------------------------------------------------------------------

### Utility Functions

- A utility or helper function is a private member function used to support other member functions' operations.

**Example:**

    #include <iostream>
    using namespace std;

    class Calculator {
    private:
        int add(int a, int b) {
            return a + b;
        }

    public:
        void showSum(int x, int y) {
            cout << "Sum: " << add(x, y) << endl;
        }
    };

    int main() {
        Calculator c;
        c.showSum(5, 3);
        return 0;
    }

------------------------------------------------------------------------

### Container Classes (I)

- Classes designed to hold and organize a collection of other classes.

- Sequence containers: `list`, `vector`, `deque`

- Container adapters: `stack`, `queue`, etc.

- Container adapters are interfaces that restrict functionality for existing containers.

**Example (vector):**

    #include <iostream>
    #include <vector>
    using namespace std;

    int main() {
        vector<int> v = {1, 2, 3};
        v.push_back(4);

        for (int i : v)
            cout << i << " ";
        return 0;
    }

------------------------------------------------------------------------

### Container Classes (II)

Container classes are generally separated into four categories:

1.  Sequence containers: `array`, `deque`, `list`, `vector`, `forward_list` (C++11)

2.  Container adapters: `stack`, `queue`

3.  Ordered associative containers: `set`, `multiset`, `map`, `multimap`

4.  Unordered associative containers: `unordered_set`, `unordered_map`

**Example (queue):**

    #include <iostream>
    #include <queue>
    using namespace std;

    int main() {
        queue<int> q;
        q.push(10);
        q.push(20);
        cout << "Front: " << q.front() << endl;
        q.pop();
        cout << "Front after pop: " << q.front() << endl;
        return 0;
    }

------------------------------------------------------------------------

### Properties of STL Sequence Containers

- **Array**: Fixed size, direct access

- **Deque**: Fast insertions/deletions at front/back

- **List**: Doubly linked; flexible insertions/deletions

- **Vector**: Fast insertions at back, random access

- **Forward_list**: Singly linked; available from C++11

**Example (list):**

    #include <iostream>
    #include <list>
    using namespace std;

    int main() {
        list<int> l = {1, 2, 3};
        l.push_front(0);
        for (int i : l)
            cout << i << " ";
        return 0;
    }

------------------------------------------------------------------------

### Properties of Container Adapters

- **Stack**: Last-In, First-Out (LIFO)

- **Queue**: First-In, First-Out (FIFO)

- **Priority_queue**: Highest-priority element is dequeued first

**Example (priority_queue):**

    #include <iostream>
    #include <queue>
    using namespace std;

    int main() {
        priority_queue<int> pq;
        pq.push(30);
        pq.push(10);
        pq.push(50);
        cout << "Top: " << pq.top() << endl;
        return 0;
    }

------------------------------------------------------------------------

### Functions Common to Container Classes (I)

- **Default constructor** – initializes an empty container

- **Copy constructor** – initializes a container by copying another

- **Move constructor** – moves contents without copying (C++11)

**Example:**

    #include <iostream>
    #include <vector>
    using namespace std;

    int main() {
        vector<int> a = {1, 2, 3};
        vector<int> b(a);        // Copy constructor
        vector<int> c = move(a); // Move constructor

        for (int i : b) cout << i << " ";
        cout << "\nAfter move, a.size() = " << a.size() << endl;
        return 0;
    }

------------------------------------------------------------------------

### Functions Common to Container Classes (II–IV)

- `empty()` – returns true if container has no elements

- `insert()` – adds an element

- `size()` – returns number of elements

- `clear()` – removes all elements

- `erase()` – removes specific elements

- `begin()` / `end()` – iterators

- `max_size()` – returns the max size supported

- `operator=` – copy/move assignment

**Example:**

    #include <iostream>
    #include <vector>
    using namespace std;

    int main() {
        vector<int> v = {1, 2, 3};

        cout << "Size: " << v.size() << endl;
        cout << "Empty: " << (v.empty() ? "Yes" : "No") << endl;

        v.erase(v.begin());
        v.clear();

        cout << "After clear, size: " << v.size() << endl;
        return 0;
    }

------------------------------------------------------------------------

### Iterators

- Work like pointers

- Traverse elements using `++` and `*`

- Used with most STL containers

**Example:**

    #include <iostream>
    #include <vector>
    using namespace std;

    int main() {
        vector<string> names = {"Alice", "Bob", "Eve"};
        for (vector<string>::iterator it = names.begin(); it != names.end(); ++it)
            cout << *it << " ";
        return 0;
    }

------------------------------------------------------------------------

### Class Templates

- Allow defining classes with a placeholder type

- Enable generic programming

- Syntax: `template<typename T>`

**Example:**

    #include <iostream>
    using namespace std;

    template <typename T>
    class Box {
    private:
        T value;

    public:
        Box(T v) : value(v) {}

        void show() {
            cout << "Value: " << value << endl;
        }
    };

    int main() {
        Box<int> intBox(100);
        Box<string> strBox("Hello");

        intBox.show();
        strBox.show();

        return 0;
    }

------------------------------------------------------------------------

### Conclusion

Templates and container classes in C++ enable code reuse, type flexibility, and efficient abstraction. Mastering class scope, access/utility functions, and STL components like vectors, stacks, and iterators is essential for building scalable and maintainable software in modern C++.
