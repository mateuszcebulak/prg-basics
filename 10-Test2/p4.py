def f(subjects):
    highest = 0
    best = ""
    for i in subjects:
        grades = subjects[i]
        average = sum(grades) / len(subjects[i])
        if average > highest:
            highest = average
            best = i
    return best

subjects = {
    "math": [3, 4, 4],
    "geo": [5, 4, 4, 4],
    "comp": [5, 4,2]
}
print(f(subjects))