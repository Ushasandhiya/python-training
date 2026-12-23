def search_course(learners, course_name):
    result = []

    for learner in learners:
        if learner["course"] == course_name:
            result.append(learner)

    return result


learners = [
    {"id": 101, "name": "Amit", "course": "Python"},
    {"id": 102, "name": "Neha", "course": "Java"},
    {"id": 103, "name": "nis", "course": "Python"},
    {"id": 104, "name": "Priya", "course": "SQL"},
    {"id": 105, "name": "sandy", "course": "Python"}
]

course_name = "Python"

result = search_course(learners, course_name)

if len(result) > 0:
    print("Learners enrolled in", course_name)

    for learner in result:
        print(learner)
else:
    print("No learners found")