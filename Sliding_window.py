def sliding_window(attendance):

    k = 3

    if len(attendance) < k:
        return None, []

    # Calculate first window
    total = 0

    for i in range(k):
        total = total + attendance[i]

    max_total = total
    averages = []

    averages.append(total / k)

    # Move the window
    for i in range(k, len(attendance)):

        total = total - attendance[i - k]
        total = total + attendance[i]

        if total > max_total:
            max_total = total

        averages.append(total / k)

    return max_total, averages


attendance = [80, 90, 70, 85, 95, 75, 100]

maximum, averages = sliding_window(attendance)

print("Maximum Total:", maximum)
print("Averages:", averages)