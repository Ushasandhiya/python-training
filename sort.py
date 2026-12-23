learners = [
    {"name": "Amit", "score": 75},
    {"name": "Neha", "score": 92},
    {"name": "Raj", "score": 68},
    {"name": "Priya", "score": 85},
    {"name": "Karan", "score": 92}
]

for i in range(1, len(learners)):

    current = learners[i]
    j = i - 1

    while j >= 0 and learners[j]["score"] < current["score"]:

        learners[j + 1] = learners[j]
        j = j - 1

    learners[j + 1] = current


print("Learners sorted by descending score:")

for learner in learners:
    print(learner["name"], learner["score"])