
from collections import deque

goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()

def solve(start):
    queue = deque([start])
    visited = {start}
    parent = {start: None}

    while queue:
        current = queue.popleft()

        if current == goal:
            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()

            print("Solution found!")
            for state in path:
                display(state)

            return

        zero = current.index(0)
        row = zero // 3
        col = zero % 3

        moves = [
            (-1, 0), (1, 0),
            (0, -1), (0, 1)
        ]

        for dr, dc in moves:
            r = row + dr
            c = col + dc

            if 0 <= r < 3 and 0 <= c < 3:
                new_zero = r * 3 + c

                new_state = list(current)
                new_state[zero], new_state[new_zero] = \
                    new_state[new_zero], new_state[zero]

                new_state = tuple(new_state)

                if new_state not in visited:
                    visited.add(new_state)
                    parent[new_state] = current
                    queue.append(new_state)

    print("No solution found")

start = tuple(map(int, input(
    "Enter 9 numbers (0 for blank): "
).split()))

solve(start)
