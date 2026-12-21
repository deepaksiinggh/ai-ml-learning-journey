info = [
    ("Alice", "Math"),
    ("Bob", "Science"),
    ("Alice", "Science"),
    ("Charlie", "Math"),
    ("Bob", "Math"),
    ("Alice", "English"),
    ("Charlie", "English"),
]

student = {}

for name,subject in info:
    if name not in student:
        student[name] = set()
    
    student[name].add(subject)

print(student)