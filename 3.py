def create_rating(students: list) -> list:
    n = len(students)

    for i in range(n):
        max_idx = i

        for j in range(i + 1, n):
            if students[j][1] > students[max_idx][1]:
                max_idx = j

        students[i], students[max_idx] = students[max_idx], students[i]

    return students


students = [
    ("Alice", 85),
    ("Bob", 92),
    ("Charlie", 78),
    ("David", 92)
]

print(create_rating(students))
