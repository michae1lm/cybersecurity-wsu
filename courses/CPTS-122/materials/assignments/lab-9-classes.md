# Lab 9 (classes)

**Due:** 2025-06-06 23:59

<div>

## Problem 1: Pet Information (Derived Classes)

### **Objective**

Implement a simple class hierarchy in C++ to model pets, demonstrating the use of inheritance, access specifiers, constructors, and member functions.

### **Background**

You are tasked with creating a base class `Pet` that contains common attributes for all pets. Then, you'll create a derived class `Cat` that extends `Pet` by adding specific attributes relevant to cats. Finally, you'll write a `main()` function to instantiate objects of these classes and display their information.

### **Instructions**

1.  **Define the `Pet` class:**

    - Protected data members:

      - `petName` (string)

      - `petAge` (int)

    - Public member functions:

      - Constructor(s) to initialize `petName` and `petAge`.

      - `PrintInfo()` function to display the pet's information.

2.  **Define the `Cat` class that inherits from `Pet`:**

    - Private data member:

      - `catBreed` (string)

    - Public member functions:

      - Constructor to initialize `petName`, `petAge`, and `catBreed`.

      - `GetBreed()` function to return the cat's breed.

      - Override the `PrintInfo()` function to include the breed information.

3.  **Implement the `main()` function:**

    - Prompt the user to enter the following information:

      - A generic pet's name and age.

      - A cat's name, age, and breed.

    - Create a `Pet` object using the generic pet's information and call its `PrintInfo()` function.

    - Create a `Cat` object using the cat's information and call its `PrintInfo()` function.

    - Use the `GetBreed()` function to display the cat's breed.(stackoverflow.com)

### **Example**

**Input:**

    Dobby
    2
    Kreacher
    3
    Scottish Fold

**Output:**

    Pet Information:
       Name: Dobby
       Age: 2
    Pet Information:
       Name: Kreacher
       Age: 3
       Breed: Scottish Fold

### **Starter Code**

    #include <iostream>
    #include <string>
    #include "Cat.h"

    using namespace std;

    int main() {
        string petName, catName, catBreed;
        int petAge, catAge;

        Pet myPet;
        Cat myCat;

        getline(cin, petName);
        cin >> petAge;
        cin.ignore();
        getline(cin, catName);
        cin >> catAge;
        cin.ignore();
        getline(cin, catBreed);

        // TODO: Create generic pet (using petName, petAge) and then call PrintInfo()

        // TODO: Create cat pet (using catName, catAge, catBreed) and then call PrintInfo()

        // TODO: Use GetBreed(), to output the breed of the cat

        return 0;
    }

## Problem 2: Zip Code and Population (Class Templates)

### **Objective**

Implement a generic class template `StatePair` that can store a key-value pair of any types. Utilize this class to map ZIP codes to state abbreviations, state abbreviations to state names, and state names to populations.

### **Instructions**

1.  **Define the `StatePair` class template: (StatePair.h)**

    - Create a class template `StatePair` with two template parameters `T1` and `T2`. //template \<typename T1, typename T2\>

    - Include private data members:

      - `key` of type `T1`

      - `value` of type `T2`

    - Implement the following public member functions:

      - A default constructor.

      - A parameterized constructor that initializes `key` and `value`.

      - Mutators: `SetKey()` and `SetValue()`.

      - Accessors: `GetKey()` and `GetValue()`.

      - `PrintInfo()` method that outputs the pair in the format: `key: value`.

2.  **In the `main()` function:**

    - Three vectors are pre-filled with `StatePair` data:

      - `vector<StatePair<int, string>> zipCodeState`: Maps ZIP codes to state abbreviations.

      - `vector<StatePair<string, string>> abbrevState`: Maps state abbreviations to state names.

      - `vector<StatePair<string, int>> statePopulation`: Maps state names to populations.

    - Prompt the user to enter a ZIP code.

    - Use the entered ZIP code to:

      - Find the corresponding state abbreviation from `zipCodeState`.

      - Find the full state name from `abbrevState` using the abbreviation.

      - Find the population from `statePopulation` using the state name.

    - Output the state name and its population in the format: `StateName: Population`.

### **Example**

**Input:**

    21044

**Output:**

    Maryland: 6079602

### **Starter Code**

    #include <iostream>
    #include <vector>
    #include <string>
    #include "StatePair.h"

    using namespace std;

    int main() {
        vector<StatePair<int, string>> zipCodeState = {
            StatePair<int, string>(21044, "MD"),
            StatePair<int, string>(90210, "CA"),
            StatePair<int, string>(30301, "GA")
        };

        vector<StatePair<string, string>> abbrevState = {
            StatePair<string, string>("MD", "Maryland"),
            StatePair<string, string>("CA", "California"),
            StatePair<string, string>("GA", "Georgia")
        };

        vector<StatePair<string, int>> statePopulation = {
            StatePair<string, int>("Maryland", 6079602),
            StatePair<string, int>("California", 39538223),
            StatePair<string, int>("Georgia", 10711908)
        };

        int inputZip;
        cin >> inputZip;

        string stateAbbrev;
        string stateName;
        int population = -1;

        // TODO: Find state abbreviation using ZIP code

        // TODO: Find state name using abbreviation

        // TODO: Find population using state name

        // TODO: Output state name and population

        return 0;
    }

</div>
