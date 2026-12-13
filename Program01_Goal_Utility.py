import pandas as pd
import networkx as nx

df = pd.read_csv("campus_edges_Q1.csv")
df["cost"] = df.distance_m / 100 + df.time_min + 2 * df.congestion
G = nx.from_pandas_edgelist(df, "place1", "place2", edge_attr="cost")
s, d = "Main Gate", "Physics Lab"
p1 = nx.shortest_path(G, s, d)
p2 = nx.shortest_path(G, s, d, weight="cost")
print("Goal Based:", p1)
print("Cost:", nx.path_weight(G, p1, "cost"))
print("Utility Based:", p2)
print("Cost:", nx.path_weight(G, p2, "cost"))
