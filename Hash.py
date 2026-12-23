learner_ids = [101, 102, 103, 104, 102, 105, 103, 106]

# Find duplicate IDs
seen = set()
duplicates = []

for learner_id in learner_ids:

    if learner_id in seen:
        if learner_id not in duplicates:
            duplicates.append(learner_id)
    else:
        seen.add(learner_id)

print("Duplicate IDs:", duplicates)


# Create dictionary
learners = {
    101: "Amit",
    102: "Neha",
    103: "Raj",
    104: "Priya",
    105: "Karan",
    106: "Arun"
}

print("Learners:", learners)


# Search learner
search_id = 103

if search_id in learners:
    print("Learner Found:", learners[search_id])
else:
    print("Learner Not Found")


# Update learner name
learners[103] = "Rahul"

print("Updated Learner:", learners[103])