from langgraph.graph import StateGraph, START, END
from state import ExpenseState

# 상태는 state.py 저 저장되어 있다.

# 위에 first, second 라는 2개의 노드가 있다.
def first(state: ExpenseState) -> dict:
    return {"total": 100, "log": ["first가 씀"]}

def second(state: ExpenseState) -> dict:
    return {"total": 200, "log": ["second가 씀"]}

# 그래프에 함수를 등록하고, 실행순서를 정한다.
# 그래프에서 실행할 작업 하나를 노드라고 한다.
builder = StateGraph(ExpenseState)
builder.add_node("first", first)
builder.add_node("second", second)

# edge 설정, 연결이라는 뜻. A가 끝나면 B해라 이런 것들.
builder.add_edge(START, "first")
builder.add_edge("first", "second")
builder.add_edge("second", END)

graph = builder.compile()

## total: 200
## log: ['first가 씀', 'second가 씀']
result = graph.invoke({"trip_id": "T-2026-03", "log": []})
print("total:", result["total"])
print("log:", result["log"])