import os

script_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(script_dir, "input.txt")

with open(input_file, "r") as f:
    string = f.read()

lines = string.splitlines()

d = {
    "red": 12,
    "green": 13,
    "blue": 14
}

def check_color(word):
    for key in d:
        if key in word:
            return d[key]
    return False

total = 0
for line in lines:
    number = None
    word = ""
    past = False
    last_number = ""
    game_id = ""
    valid = True
    print(line)
    for char in line:
        if char == ":":
            past = True
        if not past and char.isnumeric():
            game_id += char
        elif past and (char == " " or char == ","):
            continue 
        if char.isnumeric() and past:
            last_number += char
        elif past:
            word += char
            color = check_color(word)
            if color != False:
                print("Color found:", color)
                print("Number found:", last_number)
                if int(last_number) > color:
                    valid = False
                last_number = ""
                word = ""
    if valid:
        total += int(game_id)

print(total)