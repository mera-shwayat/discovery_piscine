import random
import sys
from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
PINK = "\033[38;5;218m"
PURPLE = "\033[38;5;183m"
RESET = "\033[0m"

def print_puzzle(puzzle: list[int]) -> None:
    for i in range(0, 9, 3):
        print(*puzzle[i:i + 3])

def generate_puzzle() -> list[int]:
    puzzle = list(range(9))
    random.shuffle(puzzle)
    return puzzle

def check_numbers(args: list[str]) -> bool:
    expected = ['0', '1', '2', '3', '4', '5', '6', '7', '8']
    return sorted(args) == expected

def get_initial_state() -> list[int]:
    if len(sys.argv) < 2:
        return generate_puzzle()
    args = sys.argv[1:]
    if not check_numbers(args):
        print("Error: enter the numbers 0 to 8, each one once")
        sys.exit(1)
    puzzle = []
    for arg in args:
        puzzle.append(int(arg))
    return puzzle

def is_solvable(puzzle: list[int]) -> bool:
    count = 0
    for i in range(9):
        for j in range(i + 1, 9):
            if puzzle[j] != 0 and puzzle[i] > puzzle[j]:
                count += 1
    return count % 2 == 0

def get_neighbors(puzzle: tuple[int, ...]) -> list[tuple[int, ...]]:
    blank = puzzle.index(0)
    row = blank // 3
    col = blank % 3
    neighbors = []

    # up
    if row > 0:
        new = list(puzzle)
        new[blank], new[blank - 3] = new[blank - 3], new[blank]
        neighbors.append(tuple(new))

    # down
    if row < 2:
        new = list(puzzle)
        new[blank], new[blank + 3] = new[blank + 3], new[blank]
        neighbors.append(tuple(new))

    # left
    if col > 0:
        new = list(puzzle)
        new[blank], new[blank - 1] = new[blank - 1], new[blank]
        neighbors.append(tuple(new))

    # right
    if col < 2:
        new = list(puzzle)
        new[blank], new[blank + 1] = new[blank + 1], new[blank]
        neighbors.append(tuple(new))
    return neighbors

def solve(start: tuple[int, ...]) -> dict:
    queue = deque([start])
    parents = {start: None}
    moves = {start: 0}
    while queue:
        current = queue.popleft()
        if current == GOAL:
            continue
        for neighbor in get_neighbors(current):
            if neighbor == GOAL:
                print(f"Solving in {moves[current] + 1} moves")
            if neighbor not in parents:
                parents[neighbor] = current
                moves[neighbor] = moves[current] + 1
                queue.append(neighbor)
    return parents

def build_path(parents: dict) -> list[tuple[int, ...]]:
    path = []
    current = GOAL
    while parents[current] is not None:
        path.append(current)
        current = parents[current]
    path.reverse()
    return path

def main() -> None:
    puzzle = get_initial_state()
    print(f"{PURPLE}Initial state of the puzzle:{PINK}")
    print_puzzle(puzzle)
    print(f"{PURPLE}Solving the puzzle...")
    if not is_solvable(puzzle):
        print("Puzzle is unsolvable!")
        return
    path = build_path(solve(tuple(puzzle)))
    print(f"Shortest path found: {len(path)} moves")
    for number, step in enumerate(path, 1):
        print(f"{PURPLE}Step {number}:{PINK}")
        print_puzzle(step)

if __name__ == "__main__":
    main()
    print(RESET, end="")