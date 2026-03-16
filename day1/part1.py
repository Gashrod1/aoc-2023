import os

script_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(script_dir, "input.txt")

with open(input_file, "r") as f:
    string = f.read()

count = 0

lines = string.splitlines()

for line in lines:
    print(line)
    first = None
    second = None
    final = None
    for char in line:
        print(char)
        if char.isnumeric():
            print(char)
            if first is None:
                print(char)
                first = str(char)
            else:
                second = str(char)
        if second is None:
            second = first
    final = first + second
    count += int(final)
print(count)