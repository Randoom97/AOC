from input import input

def getParts(line):
    left = right = operator = condition = value = None
    if line.find("if") >= 0:
        _, _, left, operator, right, _, _, condition, value = line.split(' ')
    else:
        _, _, left, operator, right = line.split(' ')
    return left, right, operator, condition, value

# part 1
# acc = 2026
# for line in input:
#     left, right, operator, condition, value = getParts(line)

#     if condition == '>' and acc <= int(value):
#         continue
#     if condition == '<' and acc >= int(value):
#         continue

#     left = int(left) if left != 'acc' else acc
#     right = int(right) if right != 'acc' else acc

#     if operator == '-':
#         acc = left - right
#     if operator == '+':
#         acc = left + right
# print(acc)

def getNumberCount(optionRanges):
    count = 0
    for range in optionRanges:
        count += range[1]-range[0]+1
    return count

optionRanges = [[2026,2026]]
revInput = list(reversed(input))
for index in range(len(revInput)):
    line = revInput[index]
    left, right, operator, condition, value = getParts(line)
    if value != None:
        value = int(value)

    newOptionRanges = []
    for optionRange in optionRanges:
        low, high = optionRange
        match condition:
            case '<':
                if low >= value:
                    newOptionRanges.append([low, high])
                elif high >= value:
                    newOptionRanges.append([value, high])
            case '>':
                if high <= value:
                    newOptionRanges.append([low, high])
                elif low <= value:
                    newOptionRanges.append([low, value])

        if operator == '+':
            low -= int(right)
            high -= int(right)
        else:
            low, high = int(left)-high, int(left)-low

        match condition:
            case '<':
                if high < value:
                    newOptionRanges.append([low,high])
                elif low < value:
                    newOptionRanges.append([low, value-1])
            case '>':
                if low > value:
                    newOptionRanges.append([low,high])
                elif high > value:
                    newOptionRanges.append([value+1,high])
            case _:
                newOptionRanges.append([low,high])
    newOptionRanges.sort()
    i = 1
    while i < len(newOptionRanges):
        if newOptionRanges[i-1][1] + 1 >= newOptionRanges[i][0]:
            newOptionRanges[i-1][1] = max(newOptionRanges[i-1][1], newOptionRanges.pop(i)[1])
        else:
            i += 1
    print(f"{len(revInput)-index} {len(newOptionRanges)} {getNumberCount(newOptionRanges)}")
    # print(newOptionRanges)
    optionRanges = newOptionRanges
print(getNumberCount(newOptionRanges))