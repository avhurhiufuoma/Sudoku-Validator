# Sudoku Checker

## Description

**Sudoku Checker** is a Python program that validates whether a completed **9×9 Sudoku puzzle** is a correct solution.

The program prompts the user to enter each row of a Sudoku grid, then verifies that the puzzle follows all Sudoku rules:

- Every **row** contains the digits **1–9** exactly once.
- Every **column** contains the digits **1–9** exactly once.
- Every **3×3 sub-square** contains the digits **1–9** exactly once.

If all checks pass, the program reports that the Sudoku is valid. Otherwise, it reports that the Sudoku is invalid.

---

## Features

- Validates all **9 rows**
- Validates all **9 columns**
- Validates all **9 sub-squares (3×3)**
- Ensures each row contains exactly **9 numeric digits**
- Uses a reusable function to validate rows, columns, and sub-squares

---

## Technologies Used

- Python 3
- Lists
- Functions
- Loops (`for`, `while`)
- Conditional statements (`if`)
- String methods
- List comprehensions

---

## How It Works

1. The user enters the nine rows of a completed Sudoku puzzle.
2. The program validates that each row contains exactly nine digits.
3. Each row is checked to ensure it contains every digit from **1** to **9** exactly once.
4. Each column is checked using the same validation function.
5. Every **3×3** sub-square is extracted and validated.
6. The program prints whether the Sudoku solution is valid.

---

## Usage

Run the program:

```bash
python main.py
```

or

```bash
python3 main.py
```

---

## Example

### Input

```
Enter row #1: 295743861
Enter row #2: 431865927
Enter row #3: 876192543
Enter row #4: 387459216
Enter row #5: 612387495
Enter row #6: 549216738
Enter row #7: 763524189
Enter row #8: 928671354
Enter row #9: 154938672
```

### Output

```
Sudoku check passed.
```

---

## Invalid Example

### Input

```
Enter row #1: 295743861
Enter row #2: 431865927
Enter row #3: 876192543
Enter row #4: 387459216
Enter row #5: 612387495
Enter row #6: 549216738
Enter row #7: 763524189
Enter row #8: 928671354
Enter row #9: 154938671
```

### Output

```
Sudoku check failed.
```

---

## Project Structure

```
sudoku-checker/
│
├── main.py
└── README.md
```

---

## Algorithm

1. Read the nine Sudoku rows.
2. Validate the format of each row.
3. Store the rows in a list.
4. Check every row.
5. Check every column.
6. Check every 3×3 sub-square.
7. Print the final result.

---

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| Row validation | O(9²) |
| Column validation | O(9²) |
| Sub-square validation | O(9²) |
| **Overall** | **O(1)** |

Since a Sudoku board is always **9×9**, the running time is effectively constant.

---

## Possible Improvements

- Read Sudoku puzzles from a text file.
- Support partially completed Sudoku boards.
- Display which row, column, or sub-square is invalid.
- Build a graphical user interface (GUI).
- Automatically solve Sudoku puzzles.

---

## Author

**Name:** *Avhurhi Ufuoma*

**Language:** Python

**Project Type:** Sudoku Solution Validator