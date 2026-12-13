import pandas as pd
import re

df = pd.read_csv("email_spam_Q8.csv")
q = "Winner! Claim your free offer"
words = re.findall(r"\b\w+\b", q.lower())
prob = {}
for c in ["spam", "ham"]:
    data = df[df.label == c]
    p = len(data) / len(df)
    print(c, "Prior:", round(p, 6))
    for w in ["offer", "winner", "free"]:
        if w in words:
            count = data.text.str.contains(r"\b" + w + r"\b", case=False).sum()
            p *= (count + 1) / (len(data) + 2)
    prob[c] = p
total = sum(prob.values())
for c in prob:
    print(c, "Posterior:", round(prob[c] / total, 6))
print("Prediction:", max(prob, key=prob.get))
