"""Учёные провели ряд экспериментов, но из-за неисправности оборудования некоторые результаты оказались ошибочными. Ошибочные результаты представлены числом element. Ваша задача — удалить все вхождения числа element из массива, сохранив порядок остальных чисел."""

n = int(input())
numbers_list = list(map(int, input().split()))
bad_num = int(input())
new_list = []
for num in numbers_list:
    if num != bad_num:
        new_list.append(num)
print(*new_list)
