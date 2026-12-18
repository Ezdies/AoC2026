from math import prod

numbers = {}

with open("testInput.txt") as file:
    for number in file:
        number = int(number.strip())
        numbers[number] = numbers.get(number, 0) + 1

for num, occur in numbers.items():
    print(num, occur)

numberOfRequiredNumbers = 3
result = prod(sorted(numbers, key=lambda x: numbers[x], reverse=True)[:numberOfRequiredNumbers])

print(result)

