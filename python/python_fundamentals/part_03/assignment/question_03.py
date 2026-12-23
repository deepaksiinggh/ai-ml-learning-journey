list1 = [1, 2, 7]
list2 = [2, 4, 5]

# result = list1+list2
# result.sort()
# print(result)

# list1.extend(list2)
# list1.sort()
# print(list1)
result = []

for num in list1:
    result.append(num)

for num in list2:
    result.append(num)

for i in range(len(result)):
    for j in range(len(result)):
        print(f"i is {i}, j is {j}")