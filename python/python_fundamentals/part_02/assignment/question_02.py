frist_number = int(input(" please enter the strting number"))
second_number = int(input(" please enter the second number"))

for num in range(frist_number,second_number+1):
    if(num%2==0):
        print(num)