number = 312

# first approch
while(number>0): 
    digit = number%10 
    print(digit)
    number = number//10 

# second approch
for num in str(number):
    print(num);
