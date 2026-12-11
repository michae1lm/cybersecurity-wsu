# Assignment 1

**Due:** 2025-05-26 23:59

<div>

# Programming Assignment: Basic Fitbit Data Analysis

### I. Learner Objectives

By the end of this assignment, students will be able to:

- Open and read a CSV file in C

- Parse simple data fields from a CSV line

- Store data in a basic struct

- Perform basic summation on numeric data

- Write output to a file and display it on screen

------------------------------------------------------------------------

### II. Prerequisites

- Basic knowledge of C programming

- Ability to compile and run simple C programs in Visual Studio 2019

- Familiarity with file input/output in C

------------------------------------------------------------------------

### III. Overview & Requirements

You will analyze a small subset of Fitbit data from the file **FitbitData.csv**. Each record corresponds to a single minute of data and contains these fields:

- 1.  Patient
  2.  Minute
  3.  Calories
  4.  Distance (in miles)
  5.  Floors
  6.  Heart rate
  7.  Steps
  8.  Sleep level

Your program should:

- Open and read the file **FitbitData.csv**

- Only process data for the *first patient* in the file (target patient)

- Parse and store the calories and steps fields into an array of structs

- Compute the **total calories burned** and **total steps taken** for that patient

- Print these totals on the screen

- Write the totals to a file named **Results.csv**

------------------------------------------------------------------------

### IV. Data Structures

Define a simple struct to store the relevant fields:

<div>

## Step 3: Define Data Structures

</div>

- Define the `FitbitData` struct to store the required data fields.

**Example:**

<div>

    typedef struct {
        char patient[10];
        double calories;
        unsigned int steps;
    } FitbitData;

</div>

------------------------------------------------------------------------

### V. Requirements Summary

- Open **FitbitData.csv** for reading and check for success

- Read each line and parse patient ID, calories, and steps  
   // Parse CSV line  
  char patient\[10\], minute\[9\], caloriesStr\[10\], stepsStr\[10\], heartStr\[10\], sleepStr\[20\];  
  sscanf(line, "%\[^,\],%\[^,\],%\[^,\],%\[^,\],%\[^,\],%s",  
        patient, minute, caloriesStr, stepsStr, heartStr, sleepStr);

- Process only records for the first patient in the file

- Data cleansing for empty fields

- Store the data into an array (max 1440 entries)

- Calculate total calories and steps

- Write results to **Results.csv** and print to screen  
  fprintf(outFile, "Total Steps, Total Calories Burned\n");  
  fprintf(outFile, "%u,%.2f,%u,%s\n", totalSteps,totalCalories );

- Close all files properly

**Pseudocode: Fitbit Data Analyzer**

DEFINE a struct named FitbitData with:  
    - patient (string)  
    - minute (string)  
    - steps (unsigned int)  
    - double calories;

DEFINE constant MAX_RECORDS = 1440

OPEN file "FitbitData.csv" for reading  
IF file cannot be opened  
    EXIT with error

INITIALIZE:  
    - an array of FitbitData records (size MAX_RECORDS)  
    - a line buffer  
    - a variable to store target patient ID  
    - count = 0  
    - firstLine = true

WHILE there is a line to read from the file  
    IF firstLine is true  
        EXTRACT the first field (patient ID) as targetPatient  
        SET firstLine to false

    PARSE current line to get:  
        - patient ID  
        - steps string  
        - double calories;

    IF current patient ID does not match targetPatient  
        CONTINUE to next line

    CONVERT steps string to integer (default to 0 if empty)  
    CONVERT heart rate string to integer (default to 0 if empty)

    IF count is less than MAX_RECORDS  
        STORE the data into the array at index \`count\`  
        INCREMENT count

CLOSE input file

INITIALIZE:  
    - totalSteps = 0  
    - maxSteps = 0  
    - TotalCalories = ""

FOR each record from 0 to count - 1  
    ADD steps to totalSteps  
    ADD calories to totalCalories  
    IF current steps \> maxSteps (optional)  
        SET maxSteps to current steps  
        SET maxStepsMinute to current minute

OPEN output file "Results.csv" for writing  
IF cannot open output file  
    EXIT with error

WRITE header row to file  
WRITE totalSteps, totalCalories, maxSteps to file  
CLOSE output file

PRINT totalSteps, totalCalories, maxSteps to screen

END

------------------------------------------------------------------------

### VI. Grading Criteria (Total 100 points)

| Task                                 | Points |
|--------------------------------------|--------|
| Correct struct definition            | 10     |
| File open and error handling         | 10     |
| Reading and parsing file lines       | 20     |
| Filtering records by target patient  | 10     |
| Storing data in array                | 10     |
| Calculating total calories and steps | 15     |
| Writing results to file and printing | 15     |
| Proper file closing and code style   | 10     |

------------------------------------------------------------------------

### VII. Optional Bonus (5 pts)

- Add a feature to find the maximum steps taken in a single minute and print the minute number.

------------------------------------------------------------------------

### VIII. Submission

Submit the following files:

- Your C program source code file

- Results.csv output file

- A brief readme.txt explaining how to compile and run your program

</div>

> One original attachment has no verified public copy in this archive.
