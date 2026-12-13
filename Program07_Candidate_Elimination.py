import pandas as pd

df = pd.read_csv("student_eligibility_Q7.csv")
X = df.iloc[:, :-1].values
y = df.iloc[:, -1].values
S = list(X[0])
n = len(S)
G = [["?"] * n]
def covers(h, x):
    return all(h[j] == "?" or h[j] == x[j] for j in range(n))
for i in range(len(X)):
    if y[i] == "Yes":
        for j in range(n):
            if S[j] != X[i][j]:
                S[j] = "?"
        G = [g for g in G if covers(g, X[i])]
    else:
        temp = []
        for g in G:
            if not covers(g, X[i]):
                temp.append(g)
            else:
                for j in range(n):
                    if g[j] == "?" and S[j] != "?" and S[j] != X[i][j]:
                        h = g.copy()
                        h[j] = S[j]
                        if h not in temp:
                            temp.append(h)
        G = []
        for g in temp:
            redundant = False
            for h in temp:
                if h != g and covers(h, g):
                    redundant = True
                    break
            if not redundant:
                G.append(g)
    print("Example:", i + 1, y[i])
    print("S:", S)
    print("G:", G)
print("\nFinal S:", S)
print("Final G:", G)
