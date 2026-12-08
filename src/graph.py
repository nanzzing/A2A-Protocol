from langgraph.graph import StateGraph, START, END

from nodes import collect, summarize, tally
from state import ExpenseState

# 빌더 만들고
# 노드 만들고
# 엣지 놔주고
# 컴파일 한다

# ExpenseState는 “우리 작업에서는 이런 항목들을 담아서 주고받겠다”고 정해 놓은 형식이야
# class 파일로 선언했다.
def build_graph():
    builder = StateGraph(ExpenseState)   # 빌더를 만들 떄, 상태 타입이 뭐냐
    builder.add_node("collect", collect) # 이 이름일땐 이 함수 실행해~ 라는 의미이다.
    builder.add_node("tally", tally) # 이름을 왜 필요할까 ? 함수 객체가 아니라 이름으로 가르키기 때문이다.
    builder.add_node("summarize", summarize) # 이름이 외부에 노출된다.

    builder.add_edge(START, "collect")
    builder.add_edge("collect", "tally")
    builder.add_edge("tally", "summarize")
    builder.add_edge("summarize", END)

    return builder.compile()