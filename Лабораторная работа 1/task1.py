numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

# TODO заменить значение пропущенного элемента средним арифметическим
total = 0
for n in numbers:
    if n is not None:
        total += n
count = len(numbers)
mean = total / count
numbers[numbers.index(None)] = mean
print("Измененный список:", numbers)
