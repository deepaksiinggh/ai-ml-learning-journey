name = input("Please Enter the String with some spaces : ")

space_count = 0
for sts in name:
    if sts ==' ':
        space_count+=1

no_of_spaces = [nm for nm in name if nm ==' ']

print(space_count)
print(name.count(" "))
print(no_of_spaces.__len__())

