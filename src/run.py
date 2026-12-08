from graph import build_graph

graph = build_graph()


# invoke 는 시작할 때의 기본값이다.
result = graph.invoke({"trip_id" : "T-2026-03", "log" : []})

print("합계:", result["total"])
print("보고:", result["report"])
print("기록:")
for line in result["log"]:
    print(" -", line)