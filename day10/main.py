import os

script_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(script_dir, "input")
with open(input_file, "r") as f:
    string = f.read()

directions = {
    "|": {"Top": [(1, 0), "Top"], "Bottom": [(-1, 0), "Bottom"]},
    "-": {"Left": [(0, 1), "Left"], "Right": [(0, -1), "Right"]},
    "L": {"Top": [(0, 1), "Left"], "Right": [(-1, 0), "Bottom"]},
    "J": {"Top": [(0, -1), "Right"], "Left": [(-1, 0), "Bottom"]},
    "7": {"Bottom": [(0, -1), "Right"], "Left": [(1, 0), "Top"]},
    "F": {"Bottom": [(0, 1), "Left"], "Right": [(1, 0), "Top"]},
}

def parse_file(string):
    return [list(line) for line in string.splitlines()]

def find_start(tab, start):
    for i, line in enumerate(tab):
        for j, char in enumerate(line):
            if char == start:
                return (i, j)

def find_first_step(start_index, tab):
    r, c = start_index
    candidates = [
        ((r - 1, c), "Bottom"),
        ((r + 1, c), "Top"),
        ((r, c - 1), "Right"),
        ((r, c + 1), "Left"),
    ]
    for (nr, nc), coming_from in candidates:
        if 0 <= nr < len(tab) and 0 <= nc < len(tab[0]):
            sym = tab[nr][nc]
            if sym in directions and coming_from in directions[sym]:
                return (nr, nc), coming_from
    raise ValueError("No valid first step from S")

def find_next_index(current_index, coming_from, symbol):
    direction = directions[symbol][coming_from]
    next_index = (current_index[0] + direction[0][0], current_index[1] + direction[0][1])
    return next_index, direction[1]

def get_symbol(index, tab):
    return tab[index[0]][index[1]]

tab = parse_file(string)
start_coords = find_start(tab, "S")
coords, coming_from = find_first_step(start_coords, tab)

steps = 1
while True:
    symbol = get_symbol(coords, tab)
    if symbol == "S":
        break
    coords, coming_from = find_next_index(coords, coming_from, symbol)
    steps += 1

print(steps // 2)