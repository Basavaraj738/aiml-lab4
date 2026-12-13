import pandas as pd
import networkx as nx

df = pd.read_csv("network_Q3.csv")
G = nx.from_pandas_edgelist(df, "computer1", "computer2")
visited = []
def dfs(n):
    if n not in visited:
        visited.append(n)
        for v in G[n]:
            dfs(v)
dfs("Router")
print("Recursive DFS:", visited)
stack, visited = ["Router"], []
while stack:
    n = stack.pop()
    if n not in visited:
        visited.append(n)
        stack.extend(reversed(list(G[n])))
print("Stack DFS:", visited)
print("Reachable Nodes:", len(visited))
