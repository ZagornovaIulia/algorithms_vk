"""Дан отсортированный массив положительных целых чисел. Необходимо найти такую пару соседних элементов, у которых абсолютная разница минимальна.
"""
n = int(input())
num = list(map(int, input().split()))
min_diff = float('inf')
pair = []
for i in range(len(num) - 1):
    diff = abs(num[i] - num[i+1])
    if diff < min_diff:
        min_diff = diff
        pair = [num[i], num[i+1]]
print(*pair)
