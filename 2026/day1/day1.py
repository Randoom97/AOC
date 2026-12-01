from input import input

counts = {}
for id in input:
    if id not in counts:
        counts[id] = 0
    counts[id] += 1

counts_list = [(counts[id], id) for id in counts]
# counts_list = sorted(counts_list, reverse=True)
counts_list = sorted(counts_list, reverse=False)
print(counts_list[0][1]*counts_list[1][1]*counts_list[2][1])
