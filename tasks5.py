"""На складе хранятся контейнеры с товарами, каждому из которых присвоен номер. Чётный номер означает, что контейнер прошёл проверку качества. Ваша задача — найти номер последнего проверенного контейнера (последнего чётного числа в массиве). Если в массиве нет чётных чисел, вернуть - 1.
"""
n = int(input())
items = list(map(int, input().split()))
def last_item(items):
    for num in reversed(items):
        if num % 2 == 0:
            return num
    return -1
print(last_item(items))

# решение через стек:
n = int(input())
items = list(map(int, input().split()))
def last_item(items):
    stack = []
    for x in items:
        if x % 2 == 0:
            stack.append(x)
    return stack.pop() if stack else -1
print(last_item(items))
