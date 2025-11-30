import streamlit as st
import numpy as np
from maze_generator import generate_maze
from algorithms import solve_dfs, solve_bfs, solve_dijkstra, solve_astar

st.title("🧩 Maze Solver using DSA Algorithms")
size = st.slider("Maze Size", 11, 51, 31, step=2)

algo = st.selectbox("Select Algorithm",
                    ["DFS", "BFS", "Dijkstra", "A*"])

if st.button("Generate & Solve"):
    maze = generate_maze(size, size)
    start, end = (1,1), (size-2, size-2)

    if algo == "DFS": path = solve_dfs(maze, start, end)
    elif algo == "BFS": path = solve_bfs(maze, start, end)
    elif algo == "Dijkstra": path = solve_dijkstra(maze, start, end)
    else: path = solve_astar(maze, start, end)

    grid = np.copy(maze)
    for r,c in path: grid[r][c] = 2   # mark solution path

    st.write("0 = Path | 1 = Wall | 2 = Solution")
    st.dataframe(grid)

