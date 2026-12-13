import pandas as pd
import networkx as nx
from collections import deque

df = pd.read_csv("campus_walkways_Q2.csv")
G = nx.from_pandas_edgelist(df, "place1", "place2")
s, d = "Class 101", "Library"
q = deque([[s]])
visited = [s]
while q:
    p = q.popleft()
    n = p[-1]
    if n == d:
        break
    for v in G[n]:
        if v not in visited:
            visited.append(v)
            q.append(p + [v])
print("Visited Nodes:", visited)
print("Shortest Path:", p)
print("Minimum Steps:", len(p) - 1)
