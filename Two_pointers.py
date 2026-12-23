def find_pair(scores, target):

    left = 0
    right = len(scores) - 1

    while left < right:

        total = scores[left] + scores[right]

        if total == target:
            return left, right

        elif total < target:
            left = left + 1

        else:
            right = right - 1

    return None


scores = [10, 20, 30, 40, 50, 60, 70]

result = find_pair(scores, 90)

if result is not None:
    print("Positions:", result)
    print("Values:", scores[result[0]], scores[result[1]])
else:
    print("Pair not found")