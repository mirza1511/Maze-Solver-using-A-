# Maze Solver using A*

import heapq

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar(maze, start, goal):
    rows, cols = len(maze), len(maze[0])
    open_list = [(0, start)]
    came_from = {}
    g_score = {start: 0}

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1]

        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            neighbor = (current[0]+dx, current[1]+dy)

            if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols:
                if maze[neighbor[0]][neighbor[1]] == 1:
                    continue

                new_cost = g_score[current] + 1
                if neighbor not in g_score or new_cost < g_score[neighbor]:
                    g_score[neighbor] = new_cost
                    priority = new_cost + heuristic(neighbor, goal)
                    heapq.heappush(open_list, (priority, neighbor))
                    came_from[neighbor] = current
    return None


# --- User Input ---
print("=== Maze Solver (A*) ===")

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

maze = []
print("Enter maze row by row (0 = path, 1 = wall):")
for i in range(rows):
    row = list(map(int, input(f"Row {i+1}: ").split()))
    maze.append(row)

start = tuple(map(int, input("Enter start position (row col): ").split()))
goal = tuple(map(int, input("Enter goal position (row col): ").split()))

path = astar(maze, start, goal)

if path:
    print("\n✅ Shortest Path Found:")
    for step in path:
        print(step, end=" -> ")
    print("END")
else:
    print("\n❌ No path found")