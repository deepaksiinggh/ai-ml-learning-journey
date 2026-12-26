string_by_user = input(" Please enter the string : ")

result =[]
for wrd in string_by_user:
    if string_by_user.count(wrd)==1:
        result.append(wrd);

print(result)