import numpy as np
import random

def generate_maze(n, m):
    maze = np.ones((n, m), dtype=int)   # 1 means wall, 0 means path
    visited = np.zeros((n, m), dtype=bool)

    def dfs(r, c):
        visited[r][c] = True
        maze[r][c] = 0
        directions = [(0,2),(0,-2),(2,0),(-2,0)]
        random.shuffle(directions)

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m and not visited[nr][nc]:
                maze[r + dr//2][c + dc//2] = 0
                dfs(nr, nc)

    dfs(1, 1)
    return maze
