import os
from math import lcm

script_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(script_dir, "input.txt")

with open(input_file, "r") as f:
    string = f.read()

def parse_directions(string):
    return string.splitlines()[0]

def parse_instructions(string):
    lines = string.splitlines()[1:]
    instructions = {}
    for line in lines:
        index = line[:3]
        instructions[index] = {"L": line[7:10], "R": line[12:15]}
    return instructions

def follow_instructions(direction, instructions, start, end):
    count = 0
    current = start
    current_direction = ""
    while current != end:
        instruction = instructions[current]
        current_direction = direction[count % len(direction)]
        current = instruction[current_direction]
        count += 1
        if current == end:
            break
    return count, current

def find_nodes_by_suffix(instructions, suffix):
    nodes = []
    for node in instructions.keys():
        if node.endswith(suffix):
            nodes.append(node)
    return nodes

def follow_instructions_part2(direction, instructions, start, end, indice):
    count = indice
    current = start
    current_direction = ""
    while True:
        instruction = instructions[current]
        current_direction = direction[count % len(direction)]
        current = instruction[current_direction]
        count += 1
        if current.endswith(end):
            break
    return count, current

def find_pattern(direction, instructions, start, end):
    to_end = follow_instructions_part2(direction, instructions, start, end, 0)
    return to_end[0]



# end = "ZZZ"
# start = "AAA"

# print(follow_instructions(parse_directions(string), parse_instructions(string), start, end))

start_nodes = find_nodes_by_suffix(parse_instructions(string), "A")
end = "Z"

cycles = []
for i in range(len(start_nodes)):
    cycles.append(find_pattern(parse_directions(string), parse_instructions(string), start_nodes[i], end))

reponse = lcm(*cycles)

print(reponse)