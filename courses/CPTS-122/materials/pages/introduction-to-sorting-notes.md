# Introduction to Sorting Notes

# Sorting in C++

## Introduction to Sorting

Sorting is the process of arranging data in a specific order, typically in ascending or descending order. Sorting algorithms are fundamental in computer science as they improve the efficiency of other algorithms (such as search and merge algorithms) that require sorted data.

## Key Concepts

### Stability

A sorting algorithm is stable if it preserves the relative order of records with equal keys (i.e., values). Stable sorting is important when the order of equal elements carries meaningful information.

### In-place Sorting

An in-place sorting algorithm uses only a small, constant amount of extra space for its operations. In-place sorting is efficient in terms of space complexity.

### Time Complexity

The time complexity of a sorting algorithm indicates the amount of time an algorithm takes to sort data as a function of the number of elements.

## Common Sorting Algorithms

### Bubble Sort

Bubble Sort is a simple comparison-based algorithm. It repeatedly steps through the list, compares adjacent elements, and swaps them if they are in the wrong order.

### Visualization

**Unsorted Array: ** \[64, 34, 25, 12, 22\]

**Step 1:      \[34, 64, 25, 12, 22\]     **Compare 64 with 34 → Swap  
**Step 2:     ** \[34, 25, 64, 12, 22\]     Compare 64 with 25 → Swap  
**Step 3:     ** \[34, 25, 12, 64, 22\]     Compare 64 with 12 → Swap  
**Step 4:     ** \[34, 25, 12, 22, 64\]     Compare 64 with 22 → Swap

**Array after pass 1:** \[34, 25, 12, 22, 64\]

**Sorted Array after all passes:**  
\[11, 12, 22, 25, 34, 64\]

    #include <iostream>
    #include <vector>
    using namespace std;

    void bubbleSort(vector<int>& arr) {
        int n = arr.size();
        for (int i = 0; i < n - 1; ++i) {
            for (int j = 0; j < n - i - 1; ++j) {
                if (arr[j] > arr[j + 1]) {
                    swap(arr[j], arr[j + 1]);
                }
            }
        }
    }

    int main() {
        vector<int> arr = {64, 34, 25, 12, 22, 11, 90};
        bubbleSort(arr);
        cout << "Sorted array: ";
        for (int num : arr) {
            cout << num << " ";
        }
        cout << endl;
        return 0;
    }
      

### Selection Sort

Selection Sort is an in-place comparison-based algorithm. It repeatedly selects the minimum element from the unsorted portion and swaps it with the first unsorted element.

### Visualization

**Unsorted Array:**  
\[64, 25, 12, 22, 11\]

**Step 1:   **\[11, 25, 12, 22, 64\]  Select minimum 11 and swap with first element 64

**Step 2:   **\[11, 12, 25, 22, 64\]  Select minimum 12 and swap with second element 25

**Step 3:   **\[11, 12, 22, 25, 64\]  Select minimum 22 and swap with third element 25

**Step 4:   **\[11, 12, 22, 25, 64\]  Select minimum 25 (already in place)

**Sorted Array:**  
\[11, 12, 22, 25, 64\]

    #include <iostream>
    #include <vector>
    using namespace std;

    void selectionSort(vector<int>& arr) {
        int n = arr.size();
        for (int i = 0; i < n - 1; ++i) {
            int minIdx = i;
            for (int j = i + 1; j < n; ++j) {
                if (arr[j] < arr[minIdx]) {
                    minIdx = j;
                }
            }
            swap(arr[i], arr[minIdx]);
        }
    }

    int main() {
        vector<int> arr = {64, 25, 12, 22, 11};
        selectionSort(arr);
        cout << "Sorted array: ";
        for (int num : arr) {
            cout << num << " ";
        }
        cout << endl;
        return 0;
    }
      

### Insertion Sort

Insertion Sort is an in-place comparison-based algorithm. It builds the sorted array one element at a time by repeatedly picking the next element and inserting it into the correct position.

### Visualization

**Unsorted Array:**  
\[12, 11, 13, 5, 6\]

**Step 1: ** \[11, 12, 13, 5, 6\]      Compare 11 with 12 → Insert before 12

**Step 2: ** \[11, 12, 13, 5, 6\]     13 is in the right place

**Step 3: ** \[5, 11, 12, 13, 6\]     Compare 5 with 13, 12, 11 → Insert at start

**Step 4: ** \[5, 6, 11, 12, 13\]     Compare 6 with 13, 12, 11 → Insert after 5

**Sorted Array:**  
\[5, 6, 11, 12, 13\]

    #include <iostream>
    #include <vector>
    using namespace std;

    void insertionSort(vector<int>& arr) {
        int n = arr.size();
        for (int i = 1; i < n; ++i) {
            int key = arr[i];
            int j = i - 1;
            while (j >= 0 && arr[j] > key) {
                arr[j + 1] = arr[j];
                j = j - 1;
            }
            arr[j + 1] = key;
        }
    }

    int main() {
        vector<int> arr = {12, 11, 13, 5, 6};
        insertionSort(arr);
        cout << "Sorted array: ";
        for (int num : arr) {
            cout << num << " ";
        }
        cout << endl;
        return 0;
    }
      

### Merge Sort

Merge Sort is a stable, comparison-based, divide-and-conquer algorithm. It divides the array into halves, recursively sorts each half, and then merges the sorted halves.

### Visualization

**Unsorted Array:**  
\[12, 11, 13, 5, 6, 7\]

**Step 1:**  
Divide into halves:  
                             \[12, 11, 13\]               and                          \[5, 6, 7\]

**Step 2:                     ** Divide                                                     Divide 

              into \[12\]        and     \[11, 13\]                         into \[5\]   and       \[6, 7\]

**Step 3:**Sort and merge

                      \[12\]                   \[11, 13\]: Compare 11 and 13 → \[11, 13\]

**Step 4:               **   Merge

                   \[12\]     and       \[11, 13\]: Compare 12 and 11  

                            \[11, 12, 13\]

**Step 5:Sort and merge**  
                                                                                                \[5\]     and        \[6, 7\]: Compare 6 and 7 →  
                                                                                                                         \[6, 7\]

**Step 6: Merge **  
                                                                                                            \[5, 6, 7\]

**Step 7:Merge**  
                                    \[11, 12, 13\]            and                           \[5, 6, 7\]:  
                                               Result: \[5, 6, 7, 11, 12, 13\]

by

Compare 11 and 5 → 5  
Compare 11 and 6 → 6  
Compare 11 and 7 → 7  
Remaining: 11, 12, 13

**Sorted Array:**  
\[5, 6, 7, 11, 12, 13\]

    #include <iostream>
    #include <vector>
    using namespace std;

    void merge(vector<int>& arr, int left, int mid, int right) {
        int n1 = mid - left + 1;
        int n2 = right - mid;

        vector<int> L(n1);
        vector<int> R(n2);

        for (int i = 0; i < n1; ++i)
            L[i] = arr[left + i];
        for (int j = 0; j < n2; ++j)
            R[j] = arr[mid + 1 + j];

        int i = 0, j = 0, k = left;
        while (i < n1 && j < n2) {
            if (L[i] <= R[j]) {
                arr[k] = L[i];
                i++;
            } else {
                arr[k] = R[j];
                j++;
            }
            k++;
        }

        while (i < n1) {
            arr[k] = L[i];
            i++;
            k++;
        }

        while (j < n2) {
            arr[k] = R[j];
            j++;
            k++;
        }
    }

    void mergeSort(vector<int>& arr, int left, int right) {
        if (left >= right) {
            return;
        }
        int mid = left + (right - left) / 2;
        mergeSort(arr, left, mid);
        mergeSort(arr, mid + 1, right);
        merge(arr, left, mid, right);
    }

    int main() {
        vector<int> arr = {12, 11, 13, 5, 6, 7};
        mergeSort(arr, 0, arr.size() - 1);
        cout << "Sorted array: ";
        for (int num : arr) {
            cout << num << " ";
        }
        cout << endl;
        return 0;
    }
      

### Quick Sort

Quick Sort is an in-place, comparison-based, divide-and-conquer algorithm. It picks an element as a pivot and partitions the array around the pivot.

### Visualization

**Unsorted Array:**  
\[10, 7, 8, 9, 1, 5\]

**Step 1:**  
Choose pivot 5  
Partition array:  
Elements less than pivot: \[1\]  
Elements greater than pivot: \[10, 7, 8, 9\]

**Step 2:**  
Place pivot between partitions:  
\[1, 5, 10, 7, 8, 9\]

**Step 3:**  
Recursively quicksort left partition \[1\] (already sorted) and right partition \[10, 7, 8, 9\]

**Step 4:**  
Choose pivot 9 in right partition  
Partition:  
Less than 9: \[7, 8\]  
Greater than 9: \[10\]

**Step 5:**  
Place pivot:  
\[7, 8, 9, 10\]

**Step 6:**  
Recursively sort \[7, 8\], which is already sorted

**Sorted Array:**  
\[1, 5, 7, 8, 9, 10\]

    #include <iostream>
    #include <vector>
    using namespace std;

    int partition(vector<int>& arr, int low, int high) {
        int pivot = arr[high];
        int i = low - 1;
        for (int j = low; j < high; ++j) {
            if (arr[j] < pivot) {
                i++;
                swap(arr[i], arr[j]);
            }
        }
        swap(arr[i + 1], arr[high]);
        return i + 1;
    }

    void quickSort(vector<int>& arr, int low, int high) {
        if (low < high) {
            int pi = partition(arr, low, high);
            quickSort(arr, low, pi - 1);
            quickSort(arr, pi + 1, high);
        }
    }

    int main() {
        vector<int> arr = {10, 7, 8, 9, 1, 5};
        quickSort(arr, 0, arr.size() - 1);
        cout << "Sorted array: ";
        for (int num : arr) {
            cout << num << " ";
        }
        cout << endl;
        return 0;
    }
      

## Conclusion

Sorting is a fundamental operation in computer science, and understanding different sorting algorithms helps in selecting the appropriate one for a given scenario. Each algorithm has its strengths and weaknesses in terms of time complexity, space complexity, stability, and ease of implementation. The examples above demonstrate various sorting algorithms in C++.
