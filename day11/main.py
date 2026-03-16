import os

script_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(script_dir, "input")

with open(input_file, "r") as f:
    string = f.read().strip()

def parse_file(string):
    lines = string.splitlines()
    final_tab = []
    for line in lines:
        tab = []
        for char in line:
            tab.append(char)
        final_tab.append(tab)    
    return final_tab

def expand(tab):
    empty_rows = []
    for i in range(len(tab)):
        if "#" not in tab[i]:
            empty_rows.append(i)

    empty_cols = []
    for j in range(len(tab[0])):
        col = [tab[i][j] for i in range(len(tab))]
        if "#" not in col:
            empty_cols.append(j)
    
    for i in reversed(empty_rows):
        new_row = ['.'] * len(tab[0])
        tab[i:i] = [new_row]

    for j in reversed(empty_cols):
        for row in tab:
            row[j:j] = ['.']
    return tab

def get_all_galaxies(tab):
    galaxies = {}
    count = 1
    for i in range(len(tab)):
        for j in range(len(tab[i])):
            if tab[i][j] == "#":
                galaxies[count] = (i, j)
                count += 1
    return galaxies

def calculate_shortest_distance(galaxy1, galaxy2):
    return abs(galaxy1[0] - galaxy2[0]) + abs(galaxy1[1] - galaxy2[1])

def find_all_pairs(galaxies):
    pairs = []
    for i in range(1, len(galaxies) + 1):
        for j in range(i + 1, len(galaxies) + 1):
            pairs.append((i, j))
    return pairs

tab = parse_file(string)
expansion = expand(tab)
galaxies = get_all_galaxies(expansion)
galaxie1 = galaxies[1]
galaxie2 = galaxies[7]
distance = calculate_shortest_distance(galaxie1, galaxie2)
pairs= find_all_pairs(galaxies)

total = 0 

for i in pairs:
    galaxy1 = galaxies[i[0]]
    galaxy2 = galaxies[i[1]]
    distance = calculate_shortest_distance(galaxy1, galaxy2)
    total += distance

print("Total distance: ", total)