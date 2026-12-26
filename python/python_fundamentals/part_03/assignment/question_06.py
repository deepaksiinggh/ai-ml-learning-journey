words = ["apple", "banana", "kiwi", "cherry", "mango"]
fruits={}

for word in words:
    fruits.update({word:word.__len__()})

print(fruits)