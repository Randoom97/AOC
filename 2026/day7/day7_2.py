# couldn't quite figure out how to do part 2 without looking up what others were doing
# they were using z3 and I'm lame so I followed suit
import z3

from input import input

s = z3.Solver()
v = {}
def var(node):
    x = node+"_x"
    y = node+"_y"
    if x not in v:
        v[x] = z3.Real(x)
    if y not in v:
        v[y] = z3.Real(y)
    return (v[x], v[y])

for line in input:
    if line.find("is at ") >= 0:
        node, _, _, pos = line.split(" ")
        x, y = tuple(map(int, pos.split(",")))
        nx, ny = var(node)
        s.add(nx == x, ny == y)
    elif line.find("from") >= 0:
        node, _, offset, _, ref = line.split(" ")
        x, y = tuple(map(int, offset.split(",")))
        nx, ny = var(node)
        rx, ry = var(ref)
        s.add(nx == rx+x, ny == ry+y)
    elif line.find("between") >= 0:
        node, _, _, ref1, _, ref2 = line.split(" ")
        nx, ny = var(node)
        r1x, r1y = var(ref1)
        r2x, r2y = var(ref2)
        s.add(nx == (r1x+r2x)/2, ny == (r1y+r2y)/2)
s.check()
m = s.model()
xx, xy = var("X")
print(f"{m[xx]},{m[xy]}")