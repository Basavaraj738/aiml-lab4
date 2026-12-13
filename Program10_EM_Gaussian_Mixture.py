import pandas as pd
from sklearn.mixture import GaussianMixture

df = pd.read_csv("student_marks_Q10.csv")
X = df[["average_marks"]]
model = GaussianMixture(n_components=3, random_state=42)
model.fit(X)
order = model.means_.ravel().argsort()
p = pd.DataFrame(model.predict_proba(X)[:, order], columns=["Low", "Medium", "High"])
df["Cluster"] = p.idxmax(axis=1)
print(pd.concat([df, p.round(3)], axis=1))
print(df["Cluster"].value_counts())
