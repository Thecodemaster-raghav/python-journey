# steps for the problem
# scan the mouse and cheese row by row storing it in the queue
# firstly start with the queue = S in a dist in a dict as dist = {S: 0}
# take the front cell have a while loop 
# have a condition which says if the goal is this return the distance 
# than have another loop for the nieghbouring cells
# if there is a wall/ or off the grid/ or already in the dict skip it 
# else calculate the distance + 1 and store it in a dict dist[neighbour] = dist[curr] + 1 and append the neighbour
# queue empty return -1
from collections import deque

def mouseANdCheese(grid):
    start = None
    goal = None
    # using enumerate for getting 2 values at a time 
    for (row_num, row_text) in enumerate(grid):
        for (col_num, char) in enumerate(row_text):
            if char == "S":
                start = (row_num, col_num)
            if char == "C":
                goal = (row_num, col_num)
    if start is None:
        raise ValueError("no S found in grid")
    if goal is None:
        raise ValueError("no C found in grid")
    queue = deque([start])
    dist = {start: 0}
    directions = [(1,0), (-1,0), (0,1), (0,-1)]
    while queue:
        front = queue.popleft()
        if front == goal:
            return dist[front]
        for each_val in directions:
            neighbour = front + directions[each_val]
            if neighbour in dist:
                continue
            else:
                dist[neighbour] = dist[front] + 1
                queue.append(neighbour)
    return -1 