# steps for the problem
# scan the mouse and cheese row by row storing it in the queue
# firstly start with the queue = S in a dist in a dict as dist = {S: 0}
# take the front cell have a while loop 
# have a condition which says if the goal is this return the distance 
# than have another loop for the nieghbouring cells
# if there is a wall/ or off the grid/ or already in the dict skip it 
# else calculate the distance + 1 and store it in a dict dist[neighbour] = dist[curr] + 1 and append the neighbour
# queue empty return -1