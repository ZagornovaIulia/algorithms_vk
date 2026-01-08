"""В школе прошёл экзамен по математике. Некоторые ученики списали решения, были замечены и получили 0 баллов. Помогите учителю пересортировать оценки учеников. Все оценки, равные 0, должны быть перемещены в конец списка, при этом порядок остальных оценок должен остаться неизменным."""

n = int(input())
grades = list(map(int, input().split()))

non_zero_list = []
zero_count = 0

for grade in grades:
    if grade!=0:
        non_zero_list.append(grade)
    else:
        zero_count+=1
res = non_zero_list + [0] * zero_count
print(*res)
