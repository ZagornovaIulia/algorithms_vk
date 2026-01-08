"""Дан отсортированный по возрастанию массив целых чисел и некоторое целое число. Ваша задача — найти минимальный диапазон индексов (подмассив), в котором может находиться заданное число. Используйте метод экспоненциального поиска.
"""
n = int(input())
mas = list(map(int, input().split()))
target = int(input())
def diapazon(mas, target):
    border = 1
    while border < len(mas)-1 and mas[border] < target:
        if mas[border] == target:
            return border, border*2
        border = border*2
        if border > len(mas)-1:
            return [border/2, mas.pop()]
    return border//2, border
print(*diapazon(mas, target))
