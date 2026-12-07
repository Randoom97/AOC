from input import input

directions = {}
for line in input:
    node = line.split(' ').pop(0)
    directions[node] = line

locations = {}
def getLocation(node):
    if node in locations:
        return locations[node]
    direction = directions[node]
    if direction.find("is at ") >= 0:
        xstr,ystr = direction.split(" ").pop().split(',')
        location = (int(xstr), int(ystr))
    elif direction.find("from") >= 0:
        _, _, offset, _, ref = direction.split(" ")
        refx, refy = getLocation(ref)
        xoffstr,yoffstr = offset.split(",")
        location = (refx+int(xoffstr), refy+int(yoffstr))
    elif direction.find("between") >= 0:
        _, _, _, ref1, _, ref2 = direction.split(" ")
        ref1x, ref1y = getLocation(ref1)
        ref2x, ref2y = getLocation(ref2)
        location = ((ref1x+ref2x)//2, (ref1y+ref2y)//2)
    locations[node] = location
    return location

print(getLocation("SHOVEL"))
