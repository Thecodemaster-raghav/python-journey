# practicing fundamentals 
a = (2, 3)
b = (1, -1)
new_a = (a[0] + b[0])
new_b = (a[1] + b[1])
c = (new_a, new_b)
print(c)

# drill 2 loop cells with unpacking
cells = [(0, 0), (1, 2), (2, 3)]
for each_val in cells:
    row1, col1 = each_val
    print(f"row1: {row1}, col1: {col1}")

# drill 3 print the chars at row 1 and col 1
grid = ["S.#", ".C."]
row1 = grid[1][1]
col1 = grid[0]
print(row1)
print(len(col1))
print(len(grid)) # for the no of rows 