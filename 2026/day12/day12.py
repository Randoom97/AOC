from heapq import heappush, heappop

from input import input

recursives = {}
mundanes = {}

def genDistanceMap(start, paths):
    visited = {}
    queue = [(start, 1)]
    while len(queue) > 0:
        node, dist = queue.pop(0)
        if node in visited:
            continue
        visited[node] = dist
        row,col = node
        for adj in [(row-1,col),(row+1,col),(row,col-1),(row,col+1)]:
            if adj in paths:
                queue.append((adj, dist+1))
    return visited

def genMundanePaths(grid):
    distances = {}
    paths = set()
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == '.':
                paths.add((row,col))

    mid = len(grid)//2
    top = (0, mid)
    left = (mid, 0)
    bottom = (len(grid)-1, mid)
    right = (mid, len(grid)-1)

    topDists = genDistanceMap(top, paths)
    distances["top"] = {"top": 0, "left": topDists.get(left, float("inf")), "bottom": topDists.get(bottom, float("inf")), "right": topDists.get(right, float("inf"))}

    leftDists = genDistanceMap(left, paths)
    distances["left"] = {"top": leftDists.get(top, float("inf")), "left": 0, "bottom": leftDists.get(bottom, float("inf")), "right": leftDists.get(right, float("inf"))}

    bottomDists = genDistanceMap(bottom, paths)
    distances["bottom"] = {"top": bottomDists.get(top, float("inf")), "left": bottomDists.get(left, float("inf")), "bottom": 0, "right": bottomDists.get(right, float("inf"))}

    rightDists = genDistanceMap(right, paths)
    distances["right"] = {"top": rightDists.get(top, float("inf")), "left": rightDists.get(left, float("inf")), "bottom": rightDists.get(bottom, float("inf")), "right": 0}

    return distances

def genWeightedDistanceMap(start, entrance, grid, weights):
    visited = {}
    queue = []
    heappush(queue, (0, start, entrance))
    while len(queue) > 0:
        dist, node, entrance = heappop(queue)
        if node in visited:
            continue
        visited[node] = dist
        row,col = node
        if row < 0 or row >= len(grid) or col < 0 or col >= len(grid):
            continue
        heappush(queue, (dist+weights[grid[row][col]][entrance]["top"], (row-1,col), "bottom"))
        heappush(queue, (dist+weights[grid[row][col]][entrance]["bottom"], (row+1,col), "top"))
        heappush(queue, (dist+weights[grid[row][col]][entrance]["left"], (row,col-1), "right"))
        heappush(queue, (dist+weights[grid[row][col]][entrance]["right"], (row,col+1), "left"))
    return visited

def getRecursivePaths(grid, weights):
    distances = {}

    mid = len(grid)//2
    top = (0, mid)
    left = (mid, 0)
    bottom = (len(grid)-1, mid)
    right = (mid, len(grid)-1)

    topDists = genWeightedDistanceMap(top, "top", grid, weights)
    distances["top"] = {"top": 0, "left": topDists.get((mid, -1), float("inf")), "bottom": topDists.get((len(grid), mid), float("inf")), "right": topDists.get((mid, len(grid)), float("inf"))}
    
    leftDists = genWeightedDistanceMap(left, "left", grid, weights)
    distances["left"] = {"top": leftDists.get((-1, mid), float("inf")), "left": 0, "bottom": leftDists.get((len(grid), mid), float("inf")), "right": leftDists.get((mid, len(grid)), float("inf"))}
    
    bottomDists = genWeightedDistanceMap(bottom, "bottom", grid, weights)
    distances["bottom"] = {"top": bottomDists.get((-1, mid), float("inf")), "left": bottomDists.get((mid, -1), float("inf")), "bottom": 0, "right": bottomDists.get((mid, len(grid)), float("inf"))}
    
    rightDists = genWeightedDistanceMap(right, "right", grid, weights)
    distances["right"] = {"top": rightDists.get((-1, mid), float("inf")), "left": rightDists.get((mid, -1), float("inf")), "bottom": rightDists.get((len(grid), mid), float("inf")), "right": 0}

    return distances


currentRoom = None
state = "room"
recursive = []
mundane = []
for line in input:
    if line == "":
        match state:
            case "room":
                if currentRoom != None:
                    state = "recursive"
            case "recursive":
                recursives[currentRoom] = recursive
                recursive = []
                state = "mundane"
            case "mundane":
                mundanes[currentRoom] = genMundanePaths(mundane)
                mundane = []
                state = "room"
                currentRoom = None
    else:
        match state:
            case "room":
                currentRoom = line[6]
            case "recursive":
                recursive.append(line)
            case "mundane":
                mundane.append(line)

weights = mundanes
for _ in range(9):
    newWeights = {}
    for key in recursives:
        newWeights[key] = getRecursivePaths(recursives[key], weights)
    weights = newWeights

print(weights['T']['left']['right']-1)