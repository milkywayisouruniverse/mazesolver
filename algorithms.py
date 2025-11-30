from collections import deque
import heapq

def neighbors(r, c, maze):
    for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
        nr, nc = r+dr, c+dc
        if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) and maze[nr][nc] == 0:
            yield nr, nc

def solve_dfs(maze, start, end):
    stack = [start]
    parent = {start: None}
    visited = set()

    while stack:
        node = stack.pop()
        if node == end: break
        if node in visited: continue
        visited.add(node)
        for nxt in neighbors(*node, maze):
            if nxt not in parent:
                parent[nxt] = node
                stack.append(nxt)

    return build_path(parent, end)

def solve_bfs(maze, start, end):
    q = deque([start])
    parent = {start: None}
    visited = set([start])

    while q:
        node = q.popleft()
        if node == end: break
        for nxt in neighbors(*node, maze):
            if nxt not in visited:
                visited.add(nxt)
                parent[nxt] = node
                q.append(nxt)

    return build_path(parent, end)

def solve_dijkstra(maze, start, end):
    dist = {start:0}
    parent = {start:None}
    pq = [(0, start)]

    while pq:
        d, node = heapq.heappop(pq)
        if node == end: break
        for nxt in neighbors(*node, maze):
            nd = d + 1
            if nd < dist.get(nxt, 1e18):
                dist[nxt] = nd
                parent[nxt] = node
                heapq.heappush(pq, (nd, nxt))

    return build_path(parent, end)

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def solve_astar(maze, start, end):
    pq = [(0, start)]
    g = {start: 0}
    parent = {start: None}

    while pq:
        _, node = heapq.heappop(pq)
        if node == end: break
        for nxt in neighbors(*node, maze):
            ng = g[node] + 1
            if ng < g.get(nxt, 1e18):
                g[nxt] = ng
                parent[nxt] = node
                f = ng + heuristic(nxt, end)
                heapq.heappush(pq, (f, nxt))

    return build_path(parent, end)

def build_path(parent, end):
    if end not in parent: return []
    path = []
    cur = end
    while cur:
        path.append(cur)
        cur = parent[cur]
    return path[::-1]
