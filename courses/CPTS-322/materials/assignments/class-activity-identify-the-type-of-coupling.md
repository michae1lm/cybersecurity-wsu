# Class Activity: Identify the Type of Coupling

**Due:** 2026-10-26 23:59

<div>

# **Class Activity: Identify the Type of Coupling**

### **Snippet 1**

<div>

<div>

def calculate_total(price, quantity):  
    return price \* quantity

def checkout():  
    total = calculate_total(10, 3)  
    print(total)

</div>

</div>

**Question:** What type of coupling is this and why?

### **Snippet 2**

<div>

<div>

def toggle_feature(flag):  
    if flag:  
        print("Feature ON")  
    else:  
        print("Feature OFF")

toggle_feature(True)

</div>

</div>

**Question:** What type of coupling is this and why?

### **Snippet 3**

class ClassA {

public:

    int data;

    void setData(int value) {

        data = value;

    }

};

class ClassB {

public:

    void modifyData(ClassA& a) {

                a.data = 100;

    }

};

int main() {

    ClassA a;

    ClassB b;

    a.setData(10);

    b.modifyData(a);

    return 0;

}

**Question:** What type of coupling is this and why?

### **Snippet 4**

<div>

<div>

struct Person {

    std::string name;

    int age;

};

class Process {

public:

    void displayPersonInfo(const Person& person) {

        std::cout \<\< "Name: " \<\< person.name \<\< std::endl;

    }

};

int main() {

    Person person = {"John Doe", 30};

    Process process;

    process.displayPersonInfo(person);

    return 0;

}

**Question:** What type of coupling is this and why?

</div>

</div>

### **Snippet 5**

<div>

<div>

settings = {"theme": "light"}

def enable_dark_mode():  
    settings\["theme"\] = "dark"

def print_theme():  
    print("Current theme:", settings\["theme"\])

  
enable_dark_mode()  
print_theme()

</div>

</div>

**Question:** What type of coupling is this and why?

</div>
