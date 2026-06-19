cities = ("nellore", "hyderabad", "vijayawada", "ongole", "thirupathi")

print("Cities tuple:")
print(cities)

def first_and_last(my_tuple):
    return my_tuple[0], my_tuple[-1]


result = first_and_last(cities)

print("\nFirst and last city:")
print(result)

students = (
    ("anu", 85),
    ("banu", 92),
    ("janu", 78),
    ("emmu", 95)
)

print("\nStudent details:")
print(students)




def sort_student_names(student_tuple):
    names = []

    for student in student_tuple:
        names.append(student[0])

    names.sort()

    return tuple(names)


sorted_names = sort_student_names(students)

print("\nSorted student names:")
print(sorted_names)

def unpack_tuple(my_tuple):
    a, b, c = my_tuple

    print("\nTuple unpacking:")
    print("First value:", a)
    print("Second value:", b)
    print("Third value:", c)


numbers = (10, 20, 30)

unpack_tuple(numbers)