from graph import build_graph
graph = build_graph()

for chunk in graph.stream({"trip_id": "T-2026-03", "log": []}):
    for node, update in chunk.items():
        print(f"{node}] {update}")