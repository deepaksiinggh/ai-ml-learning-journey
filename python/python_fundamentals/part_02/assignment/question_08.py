
def calculator(a,b,opt):
    num = 0
    if opt.lower()=="sum":
        num = a+b
    elif opt.lower() =="sub":
        num =a-b
    elif opt.lower() == "mul":
        num = a*b
    elif opt.lower() == "dev":
        num = a//b
    return num 

print(calculator(5,4,"dev"))