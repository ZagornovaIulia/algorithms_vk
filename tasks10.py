"""Дан массив целых чисел. Ваша задача — определить, существует ли элемент, который встречается больше половины раз в массиве. Если такой элемент существует, вернуть его. Если такого элемента нет, вернуть  -1 .
"""
N = int(input())
arr = list(map(int, input().split()))


def majority_element(arr, N):
    candidate = None
    count = 0

    for num in arr:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1

    if arr.count(candidate) > len(arr) // 2:
        return candidate
    return -1


print(majority_element(arr, N))
