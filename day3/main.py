import os

def create_tab(file_string):
    lines = file_string.splitlines()
    tab = []
    for line in lines:
        line_tab = []
        for char in line:
            line_tab.append(char)
        tab.append(line_tab)
    return tab

def check_symbols(file_string):
    symbols = []
    for line in file_string:
        for char in line:
            if (char not in symbols) and (not char.isnumeric()) and (char not in ignored_symbols):
                symbols.append(char)
    return symbols

def full_number(tab, line, char):
    while char > 0 and tab[line][char - 1].isnumeric():
        char -= 1

    number = ""
    while char < len(tab[line]) and tab[line][char].isnumeric():
        number += tab[line][char]
        char += 1
    return int(number)

def sanityze_near_cells(tab, near_cells):
    real_near_cells = []
    starts_seen = []
    for near_line, near_char in near_cells:
        start = near_char
        while start > 0 and tab[near_line][start - 1].isnumeric():
            start -= 1
        if (near_line, start) not in starts_seen:
            starts_seen.append((near_line, start))
            real_near_cells.append((near_line, start))
    return real_near_cells

def check_near(tab, line, char):
    near = []
    directions = [
        (-1,-1), (-1, 0), (-1, 1),
        (0, -1),          (0, 1),
        (1, -1), ( 1, 0), (1, 1)
    ]
    for delta_line, delta_char in directions:
        new_line = line + delta_line
        new_char = char + delta_char

        if 0 <= new_line < len(tab) and 0 <= new_char < len(tab[new_line]):
            cell = tab[new_line][new_char]
            if cell.isnumeric():
                near.append((new_line, new_char))

    return sanityze_near_cells(tab, near)

def calculate_sum(tab, symbols):
    total_sum = 0
    for line in range(len(tab)):
        for char in range(len(tab[line])):
            if tab[line][char] in symbols:
                near_cells = check_near(tab, line, char)
                for near_line, near_char in near_cells:
                    total_sum += full_number(tab, near_line, near_char)
    return total_sum

def calculate_gear_ratio(tab):
    total_sum = 0
    for line in range(len(tab)):
        for char in range(len(tab[line])):
            if tab[line][char] == symbol:
                near_cells = check_near(tab, line, char)
                if len(near_cells) == 2:
                    number1 = full_number(tab, near_cells[0][0], near_cells[0][1])
                    number2 = full_number(tab, near_cells[1][0], near_cells[1][1])
                    total_sum += number1 * number2
    return total_sum




if __name__ == "__main__":

    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, "input.txt")

    with open(input_file, "r") as f:
        string = f.read()

    ignored_symbols = ["."]
    symbol = "*"
    
    print(calculate_sum(create_tab(string), check_symbols(string)))
    print(calculate_gear_ratio(create_tab(string))) 