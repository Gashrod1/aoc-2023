times = 61677571
distances = 430103613071150

def calculate_time(time, speed):
    return time * speed

def get_all_possibilities(time, distance):
    possibilities = []
    speed = 0
    for i in range(time):
        if calculate_time(time-i, speed+i) > distance:
            possibilities.append((time-i, speed+i))
    return possibilities

def multiply_possibilities(times, distances):
    solution = 1
    for i in range(len(times)):
        solution *= len(get_all_possibilities(times[i], distances[i]))
    return solution

print(len(get_all_possibilities(times, distances)))

