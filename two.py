learners = [
    {"name": "Abi", "score": 75},
    {"name": "Nethra", "score": 92},
    {"name": "Raju", "score": 68},
    {"name": "Tamil", "score": 85},
    {"name": "sneha", "score": 88}
]

first = None
second = None

for learner in learners:

    if first is None or learner["score"] > first["score"]:

        second = first
        first = learner

    elif second is None or learner["score"] > second["score"]:

        second = learner


print("Top Two Learners:")

print(first["name"], first["score"])
print(second["name"], second["score"])