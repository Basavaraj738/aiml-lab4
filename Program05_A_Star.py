import pandas as pd
import networkx as nx
from heapq import heappop
from math import dist

df = pd.read_csv("city_roads_Q5.csv")
G = nx.from_pandas_edgelist(df, "place1", "place2", edge_attr="km")
pos = {}
for r in df.itertuples():
    pos[r.place1] = (r.lat1, r.lon1)
    pos[r.place2] = (r.lat2, r.lon2)
s, d = "Main Gate", "Lake Park"
def h(n):
    return 100 * dist(pos[n], pos[d])
def search(astar):
    q = [(h(s), 0, [s])]
    visited = set()
    while q:
        f, g, p = heappop(q)
        n = p[-1]
        if n in visited:
            continue
        visited.add(n)
        if n == d:
            return p
        for v in G[n]:
            if v not in visited:
                c = g + G[n][v]["km"]
                from heapq import heappush
                heappush(q, (h(v) + (c if astar else 0), c, p + [v]))
b = nx.shortest_path(G, s, d)
bf = search(False)
a = search(True)
for name, p in [("BFS", b), ("Best First", bf), ("A*", a)]:
    print(name, ":", p)
    print("Distance:", round(nx.path_weight(G, p, "km"), 2), "km")
