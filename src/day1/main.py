from collections import Counter
from pathlib import Path

counter: Counter[int] = Counter()

input_path = Path(__file__).parent / "input.txt"

with open(input_path.resolve()) as f:
    for line in f:
        parse = int(line)
        counter[parse] += 1


first, second, third = counter.most_common(n=3)


print("most_common(n=3)= ", counter.most_common(n=3))
print("product= ", first[0] * second[0] * third[0])

first_least, second_least, third_least = counter.most_common()[-1:-4:-1]
print("least_common(n=3)= ", [first_least, second_least, third_least])
print("product=", first_least[0] * second_least[0] * third_least[0])
