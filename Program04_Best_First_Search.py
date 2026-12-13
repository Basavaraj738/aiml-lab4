import pandas as pd
from heapq import heappush, heappop

df = pd.read_csv("emergency_map_Q4.csv").set_index("location")
q = [(7.0, ["Ramnagar"])]
visited = []
while q:
    h, p = heappop(q)
    n = p[-1]
    if n in visited:
        continue
    visited.append(n)
    if df.loc[n, "type"] == "Hospital" and df.loc[n, "beds"] > 0:
        print("Selected Path:", p)
        print("Hospital:", n)
        print("Available Beds:", df.loc[n, "beds"])
        break
    for v in df.loc[n, "neighbours"].split("|"):
        if v not in visited:
            heappush(q, (df.loc[v, "heuristic_km"], p + [v]))
print("Visited Nodes:", visited)
