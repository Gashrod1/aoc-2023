from dataclasses import dataclass

@dataclass
class Suit:
    prediction: list[int]

    @classmethod
    def make_from_text(self, text: str):
        return Suit(prediction=[int(number) for number in text.split(' ')])

    def compute_sub_suit(self):
        new_suit = Suit([])
        for i in range(len(self.prediction) - 1):
            new_suit.prediction.append(self.prediction[i+1] - self.prediction[i])

        return new_suit

    def is_done(self) -> bool:
        return all(prediction == 0 for prediction in self.prediction)

    def get_last_value(self) -> int:
        return self.prediction[-1]

if __name__ == 'main':
    with open('/tmp/input_matt.txt', 'r') as f:
        suits = []
        for line in f:
            clean_line = line.strip()
            suit = Suit.make_from_text(clean_line)
            suit.prediction = suit.prediction[::-1]
            suits.append(suit)

    res = 0
    for suit in suits:
        suit_list = [suit.get_last_value()]
        while not suit.is_done():
            suit = suit.compute_sub_suit()
            suit_list.insert(0, suit.get_last_value())
        print(suit_list)

        local_res = [0]
        for i in range(len(suit_list) - 1):
            local_res.append((suit_list[i+1] + local_res[-1]))
        print(local_res[-1])
        res += local_res[-1]

    print(res)
