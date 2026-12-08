import math
from input import input

seed, start, length = input

# part 1
# chars = list(seed)
# i = 1
# offset = 0
# while len(chars) < start+length:
#     for j in range(i-1,-1,-1):
#         chars.append(chars[offset+j])
#     offset += 1
#     i += 1
# print(''.join(chars[start-1:start-1+length]))

def getCharAt(index):
    if index < len(seed):
        return seed[index]
    # quadratic formula solving for n where n*(n+1)/2 = index
    # need to account for the initial seed length
    # turns out to be easier to calculate the copyoverIndex without adding 1 to index to account for 0 base
    n = ((1+4*2*(index-len(seed)))**0.5 - 1)/2
    copyover = math.floor(n)+1
    copyoverIndex = copyover-round(copyover*(n%1))-1
    return getCharAt(copyover-1+copyoverIndex)

# new part 1
print(''.join(map(getCharAt, range(start-1, start+length-1))))

# part 2
start += 100000000000000
print(''.join(map(getCharAt, range(start-1, start+length-1))))