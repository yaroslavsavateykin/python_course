"""
#5*. [L] Лучшее время для покупки и продажи акций

На вход подается число n - длина последовательности целых чисел, и последовательность целых чисел (prices),
в которой i-ое число - это цена акции на i-ый день.
Вы хотите получить максимальную прибыль, купив акцию в один (единственный) день, и продав ее в другой день в будущем.
Выведите максимальную прибыль, которую вы сможете получить в результате такой транзакции.
Если вы не можете извлечь никакую прибыль - выведите 0.

Ограничения:
        1 <= prices.length <= 105
        0 <= prices[i] <= 104


"""

tests = [
    {"input": [6, 7, 1, 5, 3, 6, 4], "output": 5},
    {"input": [5, 7, 6, 4, 3, 1], "output": 0},
]


def save_min_and_difference(
    num: int, min: int = 100000000, difference: int = 100000000
) -> tuple[int, int]:
    if num < min:
        min = num
    if difference < (num - min):
        difference = num - min

    return min, difference


def main(input: list[int]) -> int:
    length = input[0]
    input = input[1:]

    if not (1 <= length or length <= 105):
        raise TypeError("Limit reached")

    min = 100000000
    difference = -min
    for num in input:
        if not (0 <= num or num <= 104):
            raise TypeError("Limit reached")
        min, difference = save_min_and_difference(num, min, difference)

    if difference <= 0:
        return 0
    return difference


for test in tests:
    assert main(test["input"]) == test["output"]

print("Succesful completion!")
