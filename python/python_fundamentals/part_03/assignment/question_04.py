numbers = (10, 15, 22, 33, 40, 51, 62, 77)

even_number = []
odd_number = []

for num in numbers:
    if num%2==0:
        even_number.append(num)
    else: odd_number.append(num)

og_even_number = tuple(even_number)
og_odd_number = tuple(odd_number)
print(og_even_number)
print(og_odd_number)