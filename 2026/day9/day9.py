from input import input

# just to make it writeable
for i in range(len(input)):
    input[i] = list(input[i])

upset = set(['|', 'L', 'J'])
downset = set(['|', 'F', '7'])
leftset = set(['-', '7', 'J'])
rightset = set(['-', 'F', 'L'])


height = len(input)
width = len(input[0])
baseSet = set(['|', '-', 'F', '7', 'L', 'J'])


def reduce(withGroups):
    groups = []
    if withGroups:
        for row in range(height):
            for col in range(width):
                tile = input[row][col]
                if tile not in baseSet:
                    continue
                tileGroup = set([(row,col)])
                if tile in upset:
                    tileGroup.add((row-1,col))
                if tile in downset:
                    tileGroup.add((row+1,col))
                if tile in leftset:
                    tileGroup.add((row,col-1))
                if tile in rightset:
                    tileGroup.add((row,col+1))
                newGroups = []
                for group in groups:
                    if len(tileGroup & group) != 0:
                        tileGroup |= group
                    else:
                        newGroups.append(group)
                newGroups.append(tileGroup)
                groups = newGroups

    candidates = []
    for row in range(height):
        candidatesRow = []
        for col in range(width):
            if input[row][col] != '.':
                candidatesRow.append(set([input[row][col]]))
            else:
                candidatesRow.append(baseSet.copy())
        candidates.append(candidatesRow)
    
    while True:
        updated = False
        for row in range(height):
            for col in range(width):
                if input[row][col] != '.':
                    continue

                c = candidates[row][col].copy()

                if row-1 < 0 or len(candidates[row-1][col] & downset) == 0:
                    candidates[row][col] -= upset
                elif input[row-1][col] in downset:
                    candidates[row][col] &= upset

                if col-1 < 0 or len(candidates[row][col-1] & rightset) == 0:
                    candidates[row][col] -= leftset
                elif input[row][col-1] in rightset:
                    candidates[row][col] &= leftset

                if row+1 >= height or len(candidates[row+1][col] & upset) == 0:
                    candidates[row][col] -= downset
                elif input[row+1][col] in upset:
                    candidates[row][col] &= downset

                if col+1 >= width or len(candidates[row][col+1] & leftset) == 0:
                    candidates[row][col] -= rightset
                elif input[row][col+1] in leftset:
                    candidates[row][col] &= rightset

                tileGroup = set([(row,col)])
                for group in groups:
                    if (row, col) not in group:
                        continue
                    tileGroup = group
                    break

                if withGroups:
                    if '|' in candidates[row][col] and (row-1,col) in tileGroup and (row+1,col) in tileGroup:
                        candidates[row][col].remove('|')
                    if '-' in candidates[row][col] and (row,col-1) in tileGroup and (row,col+1) in tileGroup:
                        candidates[row][col].remove('-')
                    if 'F' in candidates[row][col] and (row+1,col) in tileGroup and (row,col+1) in tileGroup:
                        candidates[row][col].remove('F')
                    if '7' in candidates[row][col] and (row+1,col) in tileGroup and (row,col-1) in tileGroup:
                        candidates[row][col].remove('7')
                    if 'L' in candidates[row][col] and (row-1,col) in tileGroup and (row,col+1) in tileGroup:
                        candidates[row][col].remove('L')
                    if 'J' in candidates[row][col] and (row-1,col) in tileGroup and (row,col-1) in tileGroup:
                        candidates[row][col].remove('J')

                if c != candidates[row][col]:
                    updated = True            

                if len(candidates[row][col]) == 1:
                    tile = list(candidates[row][col]).pop()
                    input[row][col] = tile
                    if withGroups:
                        if tile in upset:
                            tileGroup.add((row-1,col))
                        if tile in downset:
                            tileGroup.add((row+1,col))
                        if tile in leftset:
                            tileGroup.add((row,col-1))
                        if tile in rightset:
                            tileGroup.add((row,col+1))
                        newGroups = []
                        for group in groups:
                            if len(tileGroup & group) != 0:
                                tileGroup |= group
                            else:
                                newGroups.append(group)
                        newGroups.append(tileGroup)
                        groups = newGroups
        if not updated:
            break

reduce(True) # comment out for part 1
reduce(False)

# for line in input:
#     print(''.join(line))

costs = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
total = 0
for row in range(height):
    for col in range(width):
        if input[row][col] not in costs:
            continue
        total += costs[input[row][col]]*(1+row+1000*col)
print(total)