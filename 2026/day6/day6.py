from input import input

graph = {}
for line in input:
    node, connections = line
    if node not in graph:
        graph[node] = set()
    for c in connections:
        graph[node].add(c)
        if c not in graph:
            graph[c] = set()
        graph[c].add(node)

def calculateDistances(start):
    distances = {}
    visited = set()
    queue = [(start, 0)]
    while len(queue) > 0:
        node, dist = queue.pop(0)
        if node in visited:
            continue
        visited.add(node)
        distances[node] = dist
        for adj in graph[node]:
            queue.append((adj, dist+1))
    return distances

# part 1
corners = list(filter(lambda k: len(graph[k]) == 2, graph.keys()))
cornerDists = list(map(calculateDistances, corners))
# for node in graph:
#     if cornerDists[0][node] == cornerDists[1][node] == cornerDists[2][node] == cornerDists[3][node]:
#         print(node)

# part 2
# triangulation given the three points results in a line of candidates, so we'll use the corners instead
def genValidCoords(center, dist):
    x, y = center
    coords = set()
    for i in range(dist+1):
        coords.add((x+(dist-i), y+i))
        coords.add((x-(dist-i), y+i))
        coords.add((x+(dist-i), y-i))
        coords.add((x-(dist-i), y-i))
    return coords

distToFirstCorner = list(map(lambda c: (cornerDists[0][c]), corners))
cornerData = sorted(zip(distToFirstCorner, corners, cornerDists))
cornerCoords = [(0,0), (cornerData[1][0],0),(0,cornerData[2][0]),(cornerData[1][0],cornerData[2][0])]
cornerData = list(zip(cornerCoords, *zip(*cornerData)))

def idToCoord(id):
    coords = list(map(lambda cd: genValidCoords(cd[0], cd[3][id]), cornerData))
    return coords[0].intersection(coords[1]).intersection(coords[2]).intersection(coords[3])

print(f"2026: {idToCoord(2026)}")
print(f"1: {idToCoord(1)}")
print(f"2: {idToCoord(2)}")
print(f"3: {idToCoord(3)}")
print("you do the math to map to the actual coord given 1 2 and 3")