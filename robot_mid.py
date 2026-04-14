from collections import deque

ROWS, COLS = 10, 10
EMPTY, OBST, ITEM = ".", "#", "*"
def load_world(path: str) -> list[list[str]]:
    world = []
    
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            row = line.strip().split()
            if row:
                world.append(row)
    
    assert len(world) == ROWS and all(len(r) == COLS for r in world), "Wrong dimensions for world.txt"
    valid = {EMPTY, OBST, ITEM}
    for r in world:
        for s in r:
            assert s in valid, f"Wrong Symbols: {s}"        
    return world

def print_world(world: list[list[str]], r: int, c: int) -> None:
    for i in range(ROWS):
        line = []
        for j in range(COLS):
            line.append("R" if (i, j) == (r, c) else world[i][j])
        print(" ".join(line))
    print()

def in_bounds(r: int, c: int) -> bool:
    return 0 <= r < ROWS and 0 <= c < COLS
def neighbors(world, r, c):
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if in_bounds(nr, nc) and world[nr][nc] != OBST:
            yield nr, nc

def bfs_path_to_nearest_item(world, start):
    queue = deque([start])
    visited = {start}
    parent = {}
    while queue:
        r, c = queue.popleft()

        if world[r][c] == ITEM and (r, c) != start:
            path = [] 
            cur = (r, c)
            while cur != start:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path
        
        for nr, nc in neighbors(world, r, c):
            if (nr, nc) not in visited:
                visited.add((nr, nc))
                parent[(nr, nc)] = (r, c)
                queue.append((nr, nc))

    return []
    
def next_step_bfs(world, pos):
    path = bfs_path_to_nearest_item(world, pos)
    return path[0] if path else pos

def next_step_sweep(world, r, c, direction):
    if direction == 1 and c == COLS - 1:
        return (r + 1 if r + 1 < ROWS else r, c, -1)
    if direction == -1 and c == 0:
        return (r + 1 if r + 1 < ROWS else r, c, 1)
    return (r, c + direction, direction)

def run(strategy="BFS", verbose_every=10):
    world = load_world("world.txt")
    r, c = 0, 0
    direction = 1
    score, steps = 0, 0

    print(f"Strategy: {strategy}")
    print("Starting World:")
    print_world(world, r, c)
    while steps < 80:
        if world[r][c] == ITEM:
            world[r][c] = EMPTY
            score += 1
            print(f"An object was found in position :  ({r},{c})")
        if not any(ITEM in row for row in world):
            print("End : There are no more objects.")
            break
        if strategy.upper() == "BFS":
            nr, nc = next_step_bfs(world, (r, c))
            r, c = nr, nc
        else:
            r, c, direction = next_step_sweep(world, r, c, direction)

        steps += 1

        if verbose_every and steps % verbose_every == 0:
            print(f"Step {steps} | Pos=({r},{c}) | Score={score} | Strat={strategy}")
            print_world(world, r, c)

    print(f"Final Score: {score}")
    print(f"Total Steps: {steps}")
    print("World:")
    print_world(world, r, c)
run()
print("\nSwitching strategies\n")
run("SWEEP")

