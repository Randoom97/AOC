from input import input

tiles = "roygbv"
distmap = {}
for i, c1 in enumerate(tiles):
    distances = {}
    for j, c2 in enumerate(tiles):
        distance = j-i
        distances[c2] = distance if distance > 0 else len(tiles)+distance
    distmap[c1] = distances

# part 1
# total = 0
# current = 'r'
# for c in input:
#     total += distmap[current][c]
#     current = c
# print(total)

# part 2
optimal = "rvbgyo"
counts = {}
for c in input:
    if c not in counts:
        counts[c] = 0
    counts[c] += 1
total = 0
current = 'r'
for c in optimal:
    if c not in counts or counts[c] == 0:
        continue
    total += distmap[current][c] + (counts[c]-1)*6
    current = c
print(total)