from collections import deque
import random
import time
import copy

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def generate_maze(rows, cols, obstacle_density):
    grid = []

    for r in range(rows):
        row = []
        for c in range(cols):
            if random.random() < obstacle_density:
                row.append("#")
            else:
                row.append(".")
        grid.append(row)

    start = (0, 0)
    goal = (rows - 1, cols - 1)

    grid[start[0]][start[1]] = "S"
    grid[goal[0]][goal[1]] = "G"

    return grid, start, goal


def print_maze(grid):
    for row in grid:
        print(" ".join(row))


def is_valid(grid, row, col, visited):
    rows = len(grid)
    cols = len(grid[0])

    return (
        0 <= row < rows and
        0 <= col < cols and
        grid[row][col] != "#" and
        (row, col) not in visited
    )


def reconstruct_path(parent, start, goal):
    path = []
    current = goal

    while current != start:
        path.append(current)
        current = parent[current]

    path.append(start)
    path.reverse()

    return path


def dfs(grid, start, goal):
    stack = [start]
    visited = set()
    parent = {}
    visited_count = 0

    visited.add(start)

    while stack:
        current = stack.pop()
        visited_count += 1

        if current == goal:
            return reconstruct_path(parent, start, goal), visited_count

        row, col = current

        for dr, dc in DIRECTIONS:
            next_row = row + dr
            next_col = col + dc
            next_pos = (next_row, next_col)

            if is_valid(grid, next_row, next_col, visited):
                visited.add(next_pos)
                parent[next_pos] = current
                stack.append(next_pos)

    return None, visited_count


def bfs(grid, start, goal):
    queue = deque([start])
    visited = set()
    parent = {}
    visited_count = 0

    visited.add(start)

    while queue:
        current = queue.popleft()
        visited_count += 1

        if current == goal:
            return reconstruct_path(parent, start, goal), visited_count

        row, col = current

        for dr, dc in DIRECTIONS:
            next_row = row + dr
            next_col = col + dc
            next_pos = (next_row, next_col)

            if is_valid(grid, next_row, next_col, visited):
                visited.add(next_pos)
                parent[next_pos] = current
                queue.append(next_pos)

    return None, visited_count


def run_algorithm(algorithm, grid, start, goal):
    start_time = time.perf_counter()
    path, visited_count = algorithm(grid, start, goal)
    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return {
        "found": path is not None,
        "path": path,
        "path_length": len(path) if path is not None else 0,
        "visited_count": visited_count,
        "execution_time": execution_time
    }


def show_path_on_maze(grid, path):
    maze_copy = copy.deepcopy(grid)

    if path is None:
        print("Jalur tidak ditemukan.")
        return

    for row, col in path:
        if maze_copy[row][col] not in ["S", "G"]:
            maze_copy[row][col] = "*"

    print_maze(maze_copy)


def print_result(name, result):
    print(f"\n=== HASIL {name} ===")
    print(f"Jalur ditemukan   : {result['found']}")
    print(f"Panjang jalur     : {result['path_length']}")
    print(f"Simpul dikunjungi : {result['visited_count']}")
    print(f"Waktu eksekusi    : {result['execution_time']:.8f} detik")


def main():
    random.seed(42)

    print("=== PROGRAM PERBANDINGAN DFS DAN BFS PADA LABIRIN ===")

    rows = int(input("Masukkan jumlah baris maze: "))
    cols = int(input("Masukkan jumlah kolom maze: "))
    obstacle_percent = float(input("Masukkan kepadatan rintangan (%), contoh 20: "))
    density = obstacle_percent / 100

    grid, start, goal = generate_maze(rows, cols, density)

    print("\n=== MAZE AWAL ===")
    print_maze(grid)

    while True:
        print("\n=== MENU ===")
        print("1. Jalankan DFS")
        print("2. Jalankan BFS")
        print("3. Tampilkan perbandingan akhir")
        print("4. Keluar")

        choice = input("Masukkan pilihan: ")

        if choice == "1":
            dfs_result = run_algorithm(dfs, grid, start, goal)

            print_result("DFS", dfs_result)
            print("\n=== LINTASAN DFS ===")
            show_path_on_maze(grid, dfs_result["path"])

        elif choice == "2":
            bfs_result = run_algorithm(bfs, grid, start, goal)

            print_result("BFS", bfs_result)
            print("\n=== LINTASAN BFS ===")
            show_path_on_maze(grid, bfs_result["path"])

        elif choice == "3":
            dfs_result = run_algorithm(dfs, grid, start, goal)
            bfs_result = run_algorithm(bfs, grid, start, goal)

            print("\n=== PERBANDINGAN AKHIR DFS DAN BFS ===")
            print_result("DFS", dfs_result)
            print_result("BFS", bfs_result)

            print("\n=== LINTASAN DFS ===")
            show_path_on_maze(grid, dfs_result["path"])

            print("\n=== LINTASAN BFS ===")
            show_path_on_maze(grid, bfs_result["path"])

        elif choice == "4":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()