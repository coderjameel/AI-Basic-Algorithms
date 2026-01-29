grid = [
    [0,0,0,1],
    [1,0,0,0],
    [0,0,1,0],
    [0,1,0,0]
    ]

start = (0,0)
goal = (3,3)

from collections import deque

def bfs(grid,start,goal):
    queue = deque([start])
    visited = set([start])
    parent = {}

    while queue:
        x,y = queue.popleft()

        if (x,y) == goal:
            break
        for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx,ny = x + dx , y + dy

            if (0<= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == 0 and (nx,ny) not in visited):
                queue.append((nx,ny))
                visited.add((nx,ny))
                parent[(nx,ny)] = (x,y)

    path = []
    node = goal
    while node != start:
                path.append(node)
                node = parent.get(node)
                if node is None:
                        return None
    path.append(start)
    return path[::-1]

def dfs(grid,start,goal):

    stack = [start]
    visited = set([start])
    parent = {}

    while stack:
        x,y = stack.pop()
        if (x,y) == goal:
                break
        for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                nx,ny = x + dx , y + dy

                if (0<= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == 0 and (nx,ny) not in visited):
                    stack.append((nx,ny))
                    visited.add((nx,ny))
                    parent[(nx,ny)] = (x,y)
    path = []
    node = goal
    while node != start:
            path.append(node)
            node = parent.get(node)
            if node is None:
                return None
    path.append(start)
    return path[::-1]
print("BFS Path:", bfs(grid,start,goal))
print("DFS Path:", dfs(grid,start,goal))
        
            
            
