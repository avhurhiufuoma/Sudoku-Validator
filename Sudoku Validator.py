# Sudoku Checker

def checkset(digs):
    return sorted(list(digs)) == [chr(x + ord('0')) for x in range(1, 10)]


# Read the Sudoku rows
rows = []

for r in range(1, 10):
    ok = False

    while not ok:
        row = input("Enter row #" + str(r) + ": ")

        ok = len(row) == 9 and row.isdigit()

        if not ok:
            print("Incorrect data - 9 digits required.")

    rows.append(row)



# Check all rows
for r in range(9):
    if not checkset(rows[r]):
        ok = False
        break


# Check all columns
if ok:
    for c in range(9):
        col = []

        for r in range(9):
            col.append(rows[r][c])

        if not checkset(col):
            ok = False
            break


# Check every 3×3 sub-square
if ok:
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            sqr = ""

            for i in range(3):
                sqr += rows[r + i][c:c + 3]

            if not checkset(sqr):
                ok = False
                break


# Final result
if ok:
    print("Sudoku check passed.")
else:
    print("Sudoku check failed.")
