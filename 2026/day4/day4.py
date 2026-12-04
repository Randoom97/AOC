from input import input

def validate(pattern, remaining):
    for i in range(min(len(pattern), len(remaining))):
        if pattern[i] == '?' and remaining[i] != '?':
            pattern[i] = remaining[i]
            continue
        if remaining[i] == '?':
            continue
        if pattern[i] != remaining[i]:
            return False
    if len(remaining) < len(pattern):
        return True
    return validate(pattern, remaining[len(pattern):])

total = 0
input = [''.join(input)] # comment out for part 1
for line in input:
    for i in range(1,len(line)+1):
        if validate(list(line[:i]), line[i:]):
            total += i
            break
print(total)