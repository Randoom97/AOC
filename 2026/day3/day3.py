from input import input

rows = len(input)
cols = len(input[0])

# part 1
count = 0
for row in range(rows):
    for col in range(cols):
        if input[row][col] != '#':
            continue
        for i in range(1, min(rows-row, cols-col)):
            if input[row+i][col] == '#' and input[row][col+i] == '#' and input[row+i][col+i] == '#':
                count += 1
# print(count)

# part 2
for row1 in range(rows):
    for col1 in range(cols):
        if input[row1][col1] != '#':
            continue
        for row2 in range(row1+1, rows):
            for col2 in range(col1+1, cols):
                if input[row2][col2] != '#':
                    continue
                dx = col2-col1
                dy = row2-row1
                if row1+dx < rows and col1-dy >= 0 and row2+dx < rows and col2-dy >= 0 and input[row1+dx][col1-dy] == '#' and input[row2+dx][col2-dy] == '#':
                    count += 1
print(count)