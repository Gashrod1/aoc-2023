import os

script_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(script_dir, "input.txt")

with open(input_file, "r") as f:
    string = f.read()

forces = {
    "2": 1,
    "3": 2,
    "4": 3,
    "5": 4,
    "6": 5,
    "7": 6,
    "8": 7,
    "9": 8,
    "T": 9,
    "J": 10,
    "Q": 11,
    "K": 12,
    "A": 13,
}

forces_part2 = {
    "J": 0,
    "2": 1,
    "3": 2,
    "4": 3,
    "5": 4,
    "6": 5,
    "7": 6,
    "8": 7,
    "9": 8,
    "T": 9,
    "Q": 10,
    "K": 11,
    "A": 12,
}

types = {
    "high_card": 1,
    "one_pair": 2,
    "two_pairs": 3,
    "three_of_a_kind": 4,
    "full_house": 5,
    "four_of_a_kind": 6,
    "five_of_a_kind": 7
}

def parse_hand(string, line):
    hand, bid = line.split()
    bid = int(bid)
    return hand, bid

def parse_hands(string):
    lines = string.strip().split("\n")
    return [parse_hand(string, line) for line in lines]

def get_hand_type(hand):
    counts = {}
    for card in hand:
        if card not in counts:
            counts[card] = 0
        counts[card] += 1
    count_values = sorted(counts.values(), reverse=True)
    if count_values == [5]:
        return "five_of_a_kind"
    elif count_values == [4, 1]:
        return "four_of_a_kind"
    elif count_values == [3, 2]:
        return "full_house"
    elif count_values == [3, 1, 1]:
        return "three_of_a_kind"
    elif count_values == [2, 2, 1]:
        return "two_pairs"
    elif count_values == [2, 1, 1, 1]:
        return "one_pair"
    else:
        return "high_card"
    
def define_winning_hand(hand1, hand2):
    type1 = get_hand_type(hand1)
    type2 = get_hand_type(hand2)
    if types[type1] > types[type2]:
        return hand1
    elif types[type1] < types[type2]:
        return hand2
    else:
        for i in range(5):
            card1 = hand1[i]
            card2 = hand2[i]
            if forces[card1] > forces[card2]:
                return hand1
            elif forces[card1] < forces[card2]:
                return hand2
            
def sort_hands_by_strength(hands):
    n = len(hands)
    for i in range(n):
        for j in range(0, n-i-1):
            hand1, bid1 = hands[j]
            hand2, bid2 = hands[j+1]
            if define_winning_hand(hand1, hand2) == hand1:
                hands[j], hands[j+1] = hands[j+1], hands[j]
    return hands

def calculate_total(sorted_hands):
    total = 0 
    for i in range(len(sorted_hands)):
        hand, bid = sorted_hands[i]
        total += (i + 1) * bid
    return total

def get_hand_type_part2(hand):
    counts = {}
    for card in hand:
        if card not in counts:
            counts[card] = 0
        counts[card] += 1
    jokers = counts.pop("J", 0)
    if jokers == 5:
        return "five_of_a_kind"
    count_values = sorted(counts.values(), reverse=True)
    count_values[0] += jokers
    if count_values == [5]:
        return "five_of_a_kind"
    elif count_values == [4, 1]:
        return "four_of_a_kind"
    elif count_values == [3, 2]:
        return "full_house"
    elif count_values == [3, 1, 1]:
        return "three_of_a_kind"
    elif count_values == [2, 2, 1]:
        return "two_pairs"
    elif count_values == [2, 1, 1, 1]:
        return "one_pair"
    else:
        return "high_card"
    
def define_winning_hand_part2(hand1, hand2):
    type1 = get_hand_type_part2(hand1)
    type2 = get_hand_type_part2(hand2)
    if types[type1] > types[type2]:
        return hand1
    elif types[type1] < types[type2]:
        return hand2
    else:
        for i in range(5):
            card1 = hand1[i]
            card2 = hand2[i]
            if forces_part2[card1] > forces_part2[card2]:
                return hand1
            elif forces_part2[card1] < forces_part2[card2]:
                return hand2
            
def sort_hands_by_strength_part2(hands):
    n = len(hands)
    for i in range(n):
        for j in range(0, n-i-1):
            hand1, bid1 = hands[j]
            hand2, bid2 = hands[j+1]
            if define_winning_hand_part2(hand1, hand2) == hand1:
                hands[j], hands[j+1] = hands[j+1], hands[j]
    return hands

print(calculate_total(sort_hands_by_strength_part2(parse_hands(string))))