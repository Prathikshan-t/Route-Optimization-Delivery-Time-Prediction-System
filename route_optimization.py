import pandas as pd
import numpy as np
import networkx as nx
from sklearn.ensemble import RandomForestRegressor

data = pd.read_csv("ups_delivery_data.csv")

X = data.drop("delivery_time_minutes", axis=1)
y = data["delivery_time_minutes"]

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

data["predicted_eta"] = model.predict(X)

G = nx.Graph()

hub = "HUB"

for i in range(len(data)):
    node = f"DEL_{i}"
    G.add_edge(
        hub,
        node,
        weight=data.loc[i, "predicted_eta"] + data.loc[i, "distance_km"]
    )

best_routes = []

for node in G.nodes:
    if node != hub:
        path = nx.shortest_path(G, hub, node, weight="weight")
        cost = nx.shortest_path_length(G, hub, node, weight="weight")
        best_routes.append((node, round(cost, 2)))

best_routes = sorted(best_routes, key=lambda x: x[1])

print("Top 5 Optimized Delivery Routes (Lowest Cost):")
for route in best_routes[:5]:
    print(route)
