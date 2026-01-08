"""Дана строка, состоящая из повторяющихся букв. Ваша задача — определить максимальное количество повторений одной буквы в строке.
"""
arr = input()
arr = arr.lower()
def search_word(arr):
    max_count = 1
    current_count = 1
    for i in range(1, len(arr)):
        if arr[i] == arr[i - 1]:
            current_count += 1
        else:
            current_count = 1

        max_count = max(max_count, current_count)

    return max_count
print(search_word(arr))
