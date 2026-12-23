enrollments = [
    (101, "Python"),
    (102, "Java"),
    (103, "Python"),
    (101, "Python"),
    (104, "SQL"),
    (102, "Java"),
    (105, "Python")
]

unique_enrollments = set()
duplicates = set()

for enrollment in enrollments:

    if enrollment in unique_enrollments:
        duplicates.add(enrollment)

    else:
        unique_enrollments.add(enrollment)


print("Duplicate enrollments:")

for enrollment in duplicates:
    print(enrollment)