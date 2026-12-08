def count_numbers(data):
    s = 0
    for x in data:
        if isinstance(x, int): # если это число — считаем его
            s += 1
        # если это список — уходим в рекурсию
        elif isinstance(x, list):
            s += count_numbers(x)
    return s
print(count_numbers([2, [5, 7], [], [9, [1, 3]]]))  # 6
print(count_numbers([]))                             # 0
print(count_numbers([[], [[]]]))                     # 0
print(count_numbers([1, [2, [3]], 4]))               # 4