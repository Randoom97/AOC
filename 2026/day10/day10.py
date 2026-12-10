from heapq import heappush, heappop

from input import input

obstacles = set()
robots = [[]]
shelters = set()
for row in range(len(input)):
    if input[row] == "":
        robots.append([])
    for col in range(len(input[row])):
        match input[row][col]:
            case '#':
                obstacles.add((row,col))
            case '@':
                robots[len(robots)-1].append((row,col))
            case 'S':
                shelters.add((row,col))

# part 1
# total = 1
# for regionBots in robots:
#     regionTotal = 0
#     for robot in regionBots:
#         visited = set()
#         queue = []
#         heappush(queue, (0, robot, []))
#         while len(queue) > 0:
#             dist, pos, path = heappop(queue)
#             if pos in visited:
#                 continue
#             if pos in shelters:
#                 print(''.join(path))
#                 regionTotal += dist
#                 break
#             visited.add(pos)
#             row, col = pos
#             adjacent = [((row-1,col), 'U'),((row+1,col), 'D'),((row,col-1), 'L'),((row,col+1), 'R')]
#             for adj in adjacent:
#                 adjPos, direction = adj
#                 if adjPos not in obstacles:
#                     newPath = path.copy()
#                     newPath.append(direction)
#                     heappush(queue, (dist+1, adjPos, newPath))
#     print(regionTotal)
#     total *= regionTotal

# print(total)

# part 2
total = 1
for regionBots in robots:
    # region paths is a terrible implementation for this
    # it's a holdover from trying to implement it such that while exploring paths in broadcast mode it can only take a step in a direction that would advance one of the paths (this results in an incorrect answer)
    # since it does effectively give me the shortest distance to the shelter it's usable, but results in some messy code near the bottom of the file
    # a much better approach would be to start a bfs from each shelter and create a mapping of pos -> distance to shelter then plug that into the heuristic on L148
    regionPaths = []
    regionTotal = 0
    for robot in regionBots:
        visited = set()
        queue = []
        heappush(queue, (0, robot, []))
        while len(queue) > 0:
            dist, pos, path = heappop(queue)
            if pos in visited:
                continue
            if pos in shelters:
                path = list(reversed(path))
                regionPaths.append(path)
                break
            visited.add(pos)
            row, col = pos
            adjacent = [((row-1,col), 'U'),((row+1,col), 'D'),((row,col-1), 'L'),((row,col+1), 'R')]
            for adj in adjacent:
                adjPos, direction = adj
                if adjPos not in obstacles:
                    newPath = path.copy()
                    newPath.append(direction)
                    heappush(queue, (dist+1, adjPos, newPath))

    visited = set()
    queue = []
    for path in regionPaths:
        print(''.join(reversed(path)))
    heappush(queue, (0, 0, tuple(regionBots), regionPaths, []))
    while len(queue) > 0:
        _, dist, bots, paths, pathSoFar = heappop(queue)
        if bots in visited:
            continue
        if all(map(lambda b: b in shelters, bots)):
            print(''.join(pathSoFar))
            regionTotal += dist
            break
        visited.add(bots)
        for option in ['U', 'D', 'L', 'R']:
            newBots = []
            newPaths = []
            newPathSoFar = pathSoFar.copy()
            newPathSoFar.append(option)
            for path in paths:
                newPaths.append(path.copy())
            for i in range(len(bots)):
                bot = bots[i]
                path = newPaths[i]
                row, col = bot
                match option:
                    case 'U':
                        up = (row-1, col)
                        if up in obstacles:
                            newBots.append(bot)
                        else:
                            newBots.append(up)
                            if len(path) > 0 and path[len(path)-1] == 'U':
                                path.pop()
                            else:
                                path.append('D')
                    case 'D':
                        down = (row+1, col)
                        if down in obstacles:
                            newBots.append(bot)
                        else:
                            newBots.append(down)
                            if len(path) > 0 and path[len(path)-1] == 'D':
                                path.pop()
                            else:
                                path.append('U')
                    case 'L':
                        left = (row,col-1)
                        if left in obstacles:
                            newBots.append(bot)
                        else:
                            newBots.append(left)
                            if len(path) > 0 and path[len(path)-1] == 'L':
                                path.pop()
                            else:
                                path.append('R')
                    case 'R':
                        right = (row,col+1)
                        if right in obstacles:
                            newBots.append(bot)
                        else:
                            newBots.append(right)
                            if len(path) > 0 and path[len(path)-1] == 'R':
                                path.pop()
                            else:
                                path.append('L')
            # key part here is the heuristic that tries to minimize the maximum path to shelter
            heappush(queue, (dist+1+max(map(lambda p: len(p), newPaths)), dist+1, tuple(newBots), newPaths, newPathSoFar))
    print(regionTotal)
    total *= regionTotal

print(total)