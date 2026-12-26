students = {
    "Deepak": 85,
    "Rahul": 90,
    "Aman": 75
}

print("""A - Add a student
B - Update marks
C - Search for a student
D - Display all students and marks""")
def studenapp():
    data = input(" please choose one ")
    if(data=="A".lower()):
        name = input(" please enter name ")
        marks = input(" please enter marks ")
        students.update({name:marks})
    if(data=="B".lower()):
        name = input(" please enter name ")
        



