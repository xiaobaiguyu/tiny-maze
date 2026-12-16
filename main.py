from collections import deque
from os import scandir

entry = next(scandir("/input"))
with open(entry.path) as file:
    tokens = file.read().split()
answers = []
index = 1
while index < len(tokens):
    rows = int(tokens[index])
    cols = int(tokens[index + 1])
    index += 2
    grid = "#".join(tokens[index:index + rows])
    index += rows
    start = grid.index("S")
    goal = grid.index("E")
    width = cols + 1
    distance = [-1] * len(grid)
    distance[start] = 0
    queue = deque([start])
    while queue:
        cell = queue.popleft()
        neighbors = (cell - 1, cell + 1, cell - width, cell + width)
        for neighbor in neighbors:
            if 0 <= neighbor < len(grid) and grid[neighbor] != "#" and distance[neighbor] < 0:
                distance[neighbor] = distance[cell] + 1
                queue.append(neighbor)
    answers.append(str(distance[goal]))

with open("/output/" + entry.name[:-2] + "out", "w") as file:
    file.write("\n".join(answers))
