import os
from dataclasses import dataclass

@dataclass
class Card:
    winning_numbers: list[int]
    card_numbers: list[int]

#Retourne un tableau des chiffres gagnants (tab[:10]) et un tableau des chiffres de la carte (tab[11:]) pour chaque carte 
def parse_file(file_string):
    cards = []
    lines = file_string.splitlines()
    for line in lines:
            tab = line.split()
            tab = tab[2:]
            print(tab[:10])
            print(tab[11:])

            winning = list(map(int, tab[:10]))
            card_nums = list(map(int, tab[11:]))
            
            cards.append(Card(winning, card_nums))
    return cards

def count_matches(card):
     return len(set(card.winning_numbers) & set(card.card_numbers))

# Calcule le score d'une carte en fonction du nombre de chiffres gagnants
def calculate_score(card):
    matches = set(card.winning_numbers) & set(card.card_numbers)
    if len(matches) > 0:
        return 2 ** (len(matches)- 1)
    return 0

def count_total_cards(cards):
    copies = [1] * len(cards)

    for i, card in enumerate(cards):
        matches = count_matches(card)
        for j in range(i + 1, min(i+1+matches, len(cards))):
            copies[j] += copies[i]
    return sum(copies)
    


script_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(script_dir, "input.txt")

with open(input_file, "r") as f:
    string = f.read()

cards = parse_file(string)
total = sum(calculate_score(card) for card in cards)

print("part 1:" + str(total))
print("part 2:" + str(count_total_cards(cards)))



