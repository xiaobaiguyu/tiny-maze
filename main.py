from collections import deque
from os import scandir

entry = next(scandir("/input"))
text = open(entry.path).read()
answers = []
for block in text.split(" ")[1:]:
    cols = int(block.split("\n")[0])
    grid = block.replace("\n", "#")
    start = grid.find("S")
    goal = grid.find("E")
    distance = [-1] * len(grid)
    distance[goal] = 0
    queue = deque([goal])
    while queue:
        cell = queue.popleft()
        for neighbor in (cell - 1, cell + 1, cell - cols - 1, cell + cols + 1):
            if neighbor in range(len(grid)) and grid[neighbor] != "#" and distance[neighbor] == -1:
                distance[neighbor] = distance[cell] + 1
                queue.append(neighbor)
    answers.append(str(distance[start]))
open("/output/" + entry.name[:-2] + "out", "w").write("\n".join(answers))
