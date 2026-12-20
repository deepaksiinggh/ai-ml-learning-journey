number = 3213



def number_of_digits(number):
    count = 0
    while(number>0):
        digit = number%10
        count+=1
        number=number//10
    return count


print(number_of_digits(number));