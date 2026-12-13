import pandas as pd
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.inference import VariableElimination

df = pd.read_csv("student_performance_Q9.csv")
model = DiscreteBayesianNetwork([
    ("Attendance", "Result"),
    ("StudyHours", "Result"),
    ("PrevPerformance", "Result"),
    ("Assignment", "Result")
])
model.fit(df)
infer = VariableElimination(model)
q = {"Attendance": "High", "StudyHours": "High", "PrevPerformance": "Good", "Assignment": "Yes"}
result = infer.query(["Result"], evidence=q)
print(result)
