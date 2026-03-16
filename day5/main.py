import os

STARTS = ["seed-to-soil", "soil-to-fertilizer", "fertilizer-to-water", "water-to-light", "light-to-temperature", "temperature-to-humidity", "humidity-to-location"]

def parse_seeds(string):
    seeds = string.splitlines()[0][7:].split(" ")
    return seeds

def parse_maps(string, start):
    parsed = []
    parsing = False
    for line in string.splitlines()[1:]:
        if line.startswith(start):
            parsing = True
            continue
        if parsing and line and line[0].isnumeric():
            parsed.append(line.split(" "))
        if line and not line[0].isnumeric() and parsing:
            return parsed
    return parsed

def parse_all(string, starts):
    return parse_seeds(string), [parse_maps(string, start) for start in starts]

def get_ranges(mapping):
    return [(int(d), int(s), int(l)) for d, s, l in mapping]

def apply_map(value, ranges):
    for dest, src, length in ranges:
        if src <= value < src + length:
            return dest + (value - src)
    return value

def apply_all_maps(value, all_ranges):
    for ranges in all_ranges:
        value = apply_map(value, ranges)
    return value

def get_seeds_ranges(seeds):
    seed_ranges = []
    for i in range(0, len(seeds), 2):
        start = int(seeds[i])
        length = int(seeds[i + 1])
        seed_ranges.append((start, start + length))
    return seed_ranges

def apply_single_map_to_ranges(seed_ranges, mapping_ranges):
    transformed = []

    for start, end in seed_ranges:
        pending = [(start, end)]
        mapped = []

        for dest, src, length in mapping_ranges:
            src_start = src
            src_end = src + length
            offset = dest - src
            next_pending = []

            for current_start, current_end in pending:
                overlap_start = max(current_start, src_start)
                overlap_end = min(current_end, src_end)

                if overlap_start < overlap_end:
                    mapped.append((overlap_start + offset, overlap_end + offset))

                    if current_start < overlap_start:
                        next_pending.append((current_start, overlap_start))
                    if overlap_end < current_end:
                        next_pending.append((overlap_end, current_end))
                else:
                    next_pending.append((current_start, current_end))

            pending = next_pending

        transformed.extend(mapped)
        transformed.extend(pending)

    return transformed

def apply_all_maps_to_ranges(seed_ranges, all_ranges):
    current_ranges = seed_ranges
    for mapping_ranges in all_ranges:
        current_ranges = apply_single_map_to_ranges(current_ranges, mapping_ranges)
    return current_ranges

def solve_part2(seeds, all_ranges):
    seed_ranges = get_seeds_ranges(seeds)
    location_ranges = apply_all_maps_to_ranges(seed_ranges, all_ranges)
    return min(start for start, _ in location_ranges)

script_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(script_dir, "input.txt")

with open(input_file, "r") as f:
    string = f.read()

seeds, mappings = parse_all(string, STARTS)

all_ranges = [get_ranges(m) for m in mappings]
locations = [apply_all_maps(int(seed), all_ranges) for seed in seeds]

print("Part 1:", min(locations))
print("Part 2:", solve_part2(seeds, all_ranges))