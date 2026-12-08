def count_digit(n, d):
    if n < 10: # если число однозначное 
        if n == d:
            return 1
        return 0
    x = n % 10 # берем последнюю цифру и остаток числа
    y = n // 10
    if x == d:  # если цифра совпала то +1, если нет то идем дальше
        return 1 + count_digit(y, d)
    else:
        return count_digit(y, d)
print(count_digit(707170, 7))  # 3
print(count_digit(12121, 1))   # 3
print(count_digit(0, 0))       # 1
print(count_digit(1234, 9))    # 0