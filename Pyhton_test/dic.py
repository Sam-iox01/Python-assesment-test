
students = {
    'Rahul': {'age': 20, 'marks': 85},
    'Priya': {'age': 19, 'marks': 90},
    'Rohan': {'age': 21, 'marks': 78}
}
print("Initial dictionary:")
print(students)


students['Sneha'] = {'age': 20, 'marks': 92} 
students['Rahul']['marks'] = 88 
print("\nAfter adding Sneha and updating Rahul:")
print(students)


del students['Rohan'] 
print("\nAfter deleting Rohan:")
print(students)

print("\nIs 'Priya' in dictionary?", 'Priya' in students)
print("Is 'Rohan' in dictionary?", 'Rohan' in students)


print("\nAll Keys:")
for key in students.keys():
    print(key)

print("\nAll Values:")
for value in students.values():
    print(value)

print("\nAll Items:")
for name, details in students.items():
    print(f"{name} -> {details}")


student_names = list(students.keys())
print("\nList of student names:")
print(student_names)