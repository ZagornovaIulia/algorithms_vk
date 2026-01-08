"""Дан отсортированный по возрастанию массив целых чисел и заданное число. Если заданное число уже находится в массиве, верните его индекс. Если числа в массиве нет, верните индекс, где оно должно находиться, чтобы сохранить порядок сортировки.
"""
nums = list(map(int, input().split()))
a = int(input())
def search_num(nums, a):
    for index, value in enumerate(nums):
        if value == a:
            return index
        if value > a:
            return index
print(search_num(nums, a))

# решение через бинарный поиск
nums = list(map(int, input().split()))
target = int(input())

def searck_index(nums, target):
    left = 0
    right = len(nums)-1
    while left <= right:
        middle = (left+right) // 2
        if nums[middle] == target:
            return middle
        if target < nums[middle]:
            right = middle-1
        else:
            left = middle+1
    return left
print(searck_index(nums, target))
