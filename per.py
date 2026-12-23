attendance = [
    {"name": "Amt", "present": 18, "total": 20},
    {"name": "Nisha", "present": 15, "total": 20},
    {"name": "san", "present": 20, "total": 20},
    {"name": "nis", "present": 12, "total": 20}
]

for learner in attendance:

    percentage = (learner["present"] / learner["total"]) * 100

    print(learner["name"], "Attendance:", percentage, "%")