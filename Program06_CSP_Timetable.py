import pandas as pd

df = pd.read_csv("exam_enrolments_Q6.csv")
students = df.groupby("subject")["student"].apply(set).to_dict()
subjects = list(students)
slots = range(1, 7)
rooms = {"R1": 100, "R2": 50, "R3": 50}
table = {}
def solve(i):
    if i == len(subjects):
        return True
    s = subjects[i]
    for t in slots:
        for r in rooms:
            if len(students[s]) > rooms[r]:
                continue
            if any(t == a and (r == b or students[s] & students[x]) for x, (a, b) in table.items()):
                continue
            table[s] = (t, r)
            if solve(i + 1):
                return True
            del table[s]
    return False
if solve(0):
    for s, (t, r) in sorted(table.items(), key=lambda x: x[1]):
        print(t, r, s, len(students[s]))
else:
    print("No solution")
