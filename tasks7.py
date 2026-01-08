"""Написать функцию, которая находит корень числа или ближайшее подходящее наименьшее целое число.
"""
target = 70

def search_num(target):
    left = 0
    right = target
    while left <= right:
        middle = (left+right)//2
        if middle*middle == target:
            return middle
        elif middle*middle > target:
            right = middle-1
        else:
            left = middle+1
    return right


print(search_num(target))
