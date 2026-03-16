import os

script_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(script_dir, "input.txt")

with open(input_file, "r") as f:
    string = f.read()

dictionnaire = {
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "nine": "9",
}

starting_letters = ["o", "t", "f", "d", "e", "n", "s"]

def check_number(word):
    for key in dictionnaire:
        if key in word:
            return dictionnaire[key]
    return False

count = 0
lines = string.splitlines()

for line in lines:
    word = ""
    first = None
    second = None
    final = None
    for char in line:
        if word == "" : 
            if char in starting_letters:
                word += char
        else :
            word += char
        if check_number(word) != False:
            char =  check_number(word)
            if word[-1] in starting_letters:
                word = word[-1]
            else:
                word = ""
        if char.isnumeric():
            if first is None:
                first = str(char)
            second = str(char)
    if second is None:
        second = first
    final = first + second
    count += int(final)
print(count)
