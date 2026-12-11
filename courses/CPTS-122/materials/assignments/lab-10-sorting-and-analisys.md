# Lab 10 sorting and analisys

**Due:** 2025-06-13 23:59

<div>

## Problem 1: Descending selection sort with output during execution

<div>

<div>

<div>

Write a void function SelectionSortDescendTrace() that takes an integer array and sorts the array into descending order. The function should use nested loops and output the array after each iteration of the outer loop, thus outputting the array N-1 times (where N is the size). Complete main() to read in a list of up to 10 positive integers (ending in -1) and then call the SelectionSortDescendTrace() function. For coding simplicity, output a space after every integer, including the last one on each row.

</div>

</div>

</div>

<div>

<div>

If the input is:

    20 10 30 40 -1

then the output is:

    40 10 30 20 
    40 30 10 20 
    40 30 20 10 

## Problem 2: Insertion sort

<div>

<div>

<div>

The program has four steps:

</div>

</div>

</div>

<div>

<div>

1.  Read the size of an integer array, followed by the elements of the array (no duplicates).
2.  Output the array.
3.  Perform an insertion sort on the array.
4.  Output the number of comparisons and swaps performed.

main() performs steps 1 and 2.

Implement step 3 based on the insertion sort algorithm in the book. Modify InsertionSort() to:

- Count the number of comparisons performed.
- Count the number of swaps performed.
- Output the array during each iteration of the outside loop.

Complete main() to perform step 4, according to the format shown in the example below.

Hints: In order to count comparisons and swaps, modify the while loop in InsertionSort(). Use global variables for comparisons and swaps.

The program provides three helper functions:

    // Read size numbers from cin into a new array and return the array.
    int* ReadNums(int size)

    // Print the numbers in the array, separated by spaces
    // (No space or newline before the first number or after the last.)
    void PrintNums(int nums[], int size)

    // Exchange nums[j] and nums[k].
    void Swap(int nums[], int j, int k) 

Ex: When the input is:

    6 3 2 1 5 9 8

the output is:

` 3 2 1 5 9 8`  
`2 3 1 5 9 8`  
`1 2 3 5 9 8`  
`1 2 3 5 9 8`  
`1 2 3 5 9 8`  
`1 2 3 5 8 9`  
`comparisons: 7 swaps: 4`  
  

<div>

### Template

<div>

\#include \<iostream\>

</div>

<div>

using namespace std;

</div>

  

<div>

// Read size numbers from cin into a new array and return the array.

</div>

<div>

int\* ReadNums(int size) {

</div>

<div>

   int \*nums = new int\[size\];                // Create array

</div>

<div>

   for (int i = 0; i \< size; ++i) {          // Read the numbers

</div>

<div>

      cin \>\> nums\[i\];

</div>

<div>

      }

</div>

<div>

   return nums;

</div>

<div>

}

</div>

  

<div>

// Print the numbers in the array, separated by spaces

</div>

<div>

// (No space or newline before the first number or after the last.)

</div>

<div>

void PrintNums(int nums\[\], int size) {

</div>

<div>

   for (int i = 0; i \< size; ++i) {

</div>

<div>

      cout \<\< nums\[i\];

</div>

<div>

      if (i \< size - 1) {

</div>

<div>

         cout \<\< " ";

</div>

<div>

      }

</div>

<div>

   }

</div>

<div>

   cout \<\< endl;

</div>

<div>

}

</div>

  

<div>

// Exchange nums\[j\] and nums\[k\].

</div>

<div>

void Swap(int nums\[\], int j, int k) {

</div>

<div>

   int temp;

</div>

<div>

   temp = nums\[j\];

</div>

<div>

   nums\[j\] = nums\[k\];

</div>

<div>

   nums\[k\] = temp;

</div>

<div>

}

</div>

  

<div>

// Sort numbers

</div>

<div>

/\* TODO: Count comparisons and swaps.

</div>

<div>

         Output the array at the end of each iteration. \*/

</div>

<div>

void InsertionSort(int numbers\[\], int size) {

</div>

<div>

   int i;

</div>

<div>

   int j;

</div>

  

<div>

   for (i = 1; i \< size; ++i) {

</div>

<div>

      j = i;

</div>

<div>

      while (j \> 0 && numbers\[j\] \< numbers\[j - 1\]) {

</div>

<div>

            Swap(numbers, j, j  - 1);

</div>

<div>

            swaps += 1;

</div>

<div>

            --j;

</div>

<div>

      }

</div>

<div>

   }

</div>

<div>

}

</div>

  

<div>

int main() {

</div>

<div>

   // Step 1: Read numbers into an array

</div>

<div>

   int size;

</div>

<div>

   cin \>\> size;                             // Read array size

</div>

<div>

   int\* numbers = ReadNums(size);           // Read numbers

</div>

  

<div>

   // Step 2: Output the numbers array

</div>

<div>

   PrintNums(numbers, size);

</div>

<div>

   cout \<\< endl;

</div>

  

<div>

   // Step 3: Sort the numbers array

</div>

<div>

   InsertionSort(numbers, size);

</div>

<div>

   cout \<\< endl;

</div>

  

<div>

   // Step 4: Output the number of comparisons and swaps

</div>

<div>

   /\* TODO: Output the number of comparisons and swaps performed \*/

</div>

<div>

   

</div>

<div>

   

</div>

<div>

   return 0;

</div>

<div>

}

</div>

</div>

<div>

## Problem 3: Sorting user IDs

</div>

<div>

<div>

<div>

<div>

Given a main() that reads user IDs (until -1), complete the Quicksort() and Partition() functions to sort the IDs in ascending order using the Quicksort algorithm, and output the sorted IDs one per line.

</div>

</div>

</div>

<div>

<div>

Ex. If the input is:

    kaylasimms
    julia
    myron1994
    kaylajones
    -1

the output is:

    julia
    kaylajones
    kaylasimms
    myron1994

## Problem 4: Nested loops

    Determine the Big O worst-case runtime for each algorithm.

<div>

<div>

<div>

<div>

<div>

<div>

1)for (i = 0; i \< N; i += 1) {

</div>

<div>

<div>

<div>

<div>

       for (j = 0; j < N; j += 1) {
          if (numbers[i] < numbers[j]) {
             eqPerms += 1
          }
          else {
             neqPerms += 1
          }
       }
    }

</div>

</div>

</div>

</div>

</div>

</div>

</div>

<div>

<div>

<div>

<div>

2)for (i = 0; i \< N; i += 1) {

</div>

<div>

<div>

<div>

<div>

       for (j = 0; j < (N - 1); j += 1) {
          if (numbers[j + 1] < numbers[j]) {
             temp = numbers[j]
             numbers[j] = numbers[j + 1]
             numbers[j + 1] = temp
          }
       }
    }

</div>

</div>

</div>

</div>

</div>

<div>

<div>

<div>

3)for (i = 0; i \< N; i = i + 2) {

</div>

</div>

</div>

</div>

</div>

<div>

<div>

<div>

<div>

<div>

<div>

<div>

       for (j = 0; j < N; j = j + 2) {
          cVals[i][j] = inVals[i] * j
       }
    }

</div>

</div>

</div>

</div>

</div>

</div>

</div>

</div>

</div>

</div>

</div>

</div>

</div>

</div>

</div>

</div>

</div>
