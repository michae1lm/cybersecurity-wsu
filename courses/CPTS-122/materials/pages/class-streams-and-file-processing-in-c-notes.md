# Class Streams and File Processing in C++ Notes

## Streams and File Processing in C++

### What Is a Stream?

A **stream** is a sequence of bytes that flows between a **device** and **memory**:

- **Input Stream**: Data flows **from a device** (e.g., keyboard, file, network) **into memory**.

- **Output Stream**: Data flows **from memory** **to a device** (e.g., screen, file, printer).

####  Stream Analogy

Think of a stream like a **conveyor belt**:

- You can **place items** on the belt → output/insertion (`<<`)

- You can **take items** off the belt → input/extraction (`>>`)

------------------------------------------------------------------------

### Classic vs Standard Streams

- Older C++ streams supported only **ASCII** (byte-based characters).

- ASCII is limited and can't represent characters from all languages.

- **Unicode** was introduced to support global character sets.

- C++ supports **wide character streams** using `wchar_t` for Unicode.

------------------------------------------------------------------------

### Standard Streams in C++

To work with console input/output, include:

    #include <iostream>

#### Common Standard Streams:

| Stream | Type      | Description                          |
|--------|-----------|--------------------------------------|
| `cin`  | `istream` | Reads from standard input (keyboard) |
| `cout` | `ostream` | Writes to standard output (screen)   |
| `cerr` | `ostream` | Writes errors to standard error      |
| `clog` | `ostream` | Writes logs to standard error        |

#### Examples:

    int x;
    cin >> x;         // Reads input (stops at whitespace)
    cout << x << endl; // Writes output

#### Reading Full Lines:

    string line;
    getline(cin, line); // Reads an entire line into `line`

------------------------------------------------------------------------

### File Processing in C++

To work with files, include:

    #include <fstream>

#### File Stream Types:

| Stream Type | Purpose                    |
|-------------|----------------------------|
| `ifstream`  | Input from a file          |
| `ofstream`  | Output to a file           |
| `fstream`   | Input and output to a file |

------------------------------------------------------------------------

### File Processing Steps

1.  **Open the File**

    - Provide a filename and mode (`in`, `out`, `app`, etc.)

    - Can open via constructor or `.open()` method.

2.  **Process the File**

    - **Read**: Doesn't change file contents.

    - **Write**: Overwrites existing file.

    - **Append**: Adds to the end of the file.

3.  **Close the File**

    - Frees resources and disassociates the stream.

------------------------------------------------------------------------

### File I/O Examples

#### Opening a File:

    ofstream outFile("output.txt");       // open during creation
    ifstream inFile;
    inFile.open("input.txt");             // open later

#### Writing to a File:

    outFile << "Hello, file!" << endl;

#### Reading from a File:

    string line;
    while (getline(inFile, line)) {
        cout << line << endl;
    }

#### Checking End of File:

    while (!inFile.eof()) {
        // process file
    }

#### Closing a File:

    outFile.close();
    inFile.close();

------------------------------------------------------------------------

### Complete File Stream Example

    #include <iostream>
    #include <fstream>
    using namespace std;

    int main() {
        // Writing to a file
        ofstream outFile("example.txt");
        if (!outFile) {
            cerr << "Error opening file for writing." << endl;
            return 1;
        }
        outFile << "Hello, world!" << endl;
        outFile << "Writing to a file in C++." << endl;
        outFile.close();

        // Reading from the file
        ifstream inFile("example.txt");
        if (!inFile) {
            cerr << "Error opening file for reading." << endl;
            return 1;
        }

        string line;
        while (getline(inFile, line)) {
            cout << line << endl;
        }
        inFile.close();

        return 0;
    }

------------------------------------------------------------------------

### Final Notes

- File I/O is essential in real-world C++ applications.

- Always check if a file was successfully opened.

- Don’t forget to close your files to free system resources.
