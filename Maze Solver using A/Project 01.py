import tkinter as tk
from tkinter import messagebox
import heapq

CELL_SIZE = 30

# ---------- A* Logic ----------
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


# ---------- GUI ----------
class MazeGUI:
    def __init__(self, root, rows=10, cols=10):
        self.root = root
        self.rows = rows
        self.cols = cols

        self.start = None
        self.goal = None

        self.grid = [[0]*cols for _ in range(rows)]

        self.canvas = tk.Canvas(root, width=cols*CELL_SIZE, height=rows*CELL_SIZE)
        self.canvas.pack()

        self.canvas.bind("<Button-1>", self.on_click)

        btn_frame = tk.Frame(root)
        btn_frame.pack()

        tk.Button(btn_frame, text="Set Start", command=lambda: self.set_mode("start")).pack(side="left")
        tk.Button(btn_frame, text="Set Goal", command=lambda: self.set_mode("goal")).pack(side="left")
        tk.Button(btn_frame, text="Solve", command=self.solve).pack(side="left")
        tk.Button(btn_frame, text="Clear", command=self.clear).pack(side="left")

        self.mode = "wall"
        self.draw_grid()

    def set_mode(self, mode):
        self.mode = mode

    def on_click(self, event):
        row = event.y // CELL_SIZE
        col = event.x // CELL_SIZE

        if self.mode == "start":
            self.start = (row, col)
        elif self.mode == "goal":
            self.goal = (row, col)
        else:
            self.grid[row][col] = 1 - self.grid[row][col]

        self.draw_grid()

    def draw_grid(self):
        self.canvas.delete("all")
        for r in range(self.rows):
            for c in range(self.cols):
                color = "white"
                if self.grid[r][c] == 1:
                    color = "black"
                if self.start == (r, c):
                    color = "green"
                if self.goal == (r, c):
                    color = "red"

                self.canvas.create_rectangle(
                    c*CELL_SIZE, r*CELL_SIZE,
                    (c+1)*CELL_SIZE, (r+1)*CELL_SIZE,
                    fill=color, outline="gray"
                )

    def solve(self):
        if not self.start or not self.goal:
            messagebox.showerror("Error", "Set start and goal first!")
            return

        path = astar(self.grid, self.start, self.goal)

        if not path:
            messagebox.showinfo("Result", "No path found")
            return

        for (r, c) in path:
            if (r, c) != self.start and (r, c) != self.goal:
                self.canvas.create_rectangle(
                    c*CELL_SIZE, r*CELL_SIZE,
                    (c+1)*CELL_SIZE, (r+1)*CELL_SIZE,
                    fill="blue"
                )

    def clear(self):
        self.grid = [[0]*self.cols for _ in range(self.rows)]
        self.start = None
        self.goal = None
        self.draw_grid()


# ---------- Run ----------
root = tk.Tk()
root.title("A* Maze Solver GUI")

app = MazeGUI(root)

root.mainloop()
