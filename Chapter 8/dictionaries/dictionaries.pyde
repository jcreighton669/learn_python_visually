student = ['Sam', 24]
student = {'name': 'Sam', 'age': 24}

print(student['age'])      # displays: 24
print(student['name'])     # displays: Sam
print(student)             # displays: {'name': 'Sam', 'age': 24}
if 'age' in student: 
    print(student['age'])

student['age'] = 25
print(student)             # displays: {'name': 'Sam', 'age': 25}
student['id'] = 19950501
print(student)             # displays: {'name': 'Sam', 'id': 19950501, 'age': 25}

del student['age']

students = {
    'names': ['Sam', 'Lee'],
    'ids': [19950501, 19991114]
}
print(students['names'][1])  # Lee

students = [
    {'name': 'Sam', 'id': 19950501},
    {'name': 'Lee', 'id': 19991114}
]
print(students[1]['name'])   # Lee

courses = {
    'game development': 'Prof. Smith', 
    'web design': 'Prof. Ncube', 
    'code art': 'Prof. Sato'
}

for course in sorted(courses): 
    print(course)
    
print(sorted(courses.keys()))           # displays: ['code art', 'game development', 'web design']
for prof in courses.values():
    print(prof)

print(courses.items())
for kv in courses.items():
    print(kv)
    
# for course, prof in sorted(courses.items()):
for course, prof in reversed(sorted(courses.items())):
    print('{} coordinates the {} course.'.format(prof, course))
