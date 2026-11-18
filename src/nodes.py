import os

from langchain_ollama import ChatOllama
from state import ExpenseState

# 영수증 데이터를 딕셔너리에 박아넣는다.
RECEIPTS = {
    "T-2026-03": [
        {"item": "항공권", "amount": 820000},
        {"item": "호텔", "amount": 540000},
        {"item": "식비", "amount": 43000},
    ],
}

# 모델은 chat올리마를 쓸것이다.
model = ChatOllama(
    model="qwen2.5:3b",
    base_url=os.environ["OLLAMA_URL"],
    temperature=0,
)

# 노드 3개를 이어서 입력한다.
# 상태를 읽고 자기가 바꾼것만 돌려준다.
def collect(state: ExpenseState) -> dict:
    receipts = RECEIPTS.get(state["trip_id"], [])
    return {"receipts": receipts, "log": [f"영수증 {len(receipts)}건 수집"]}

def tally(state: ExpenseState) -> dict:
    total = sum(r["amount"] for r in state["receipts"])
    return {"total": total, "log": [f"합계 {total}원 계산"]}

def summarize(state: ExpenseState) -> dict:
    lines = "\n".join(f"- {r['item']}: {r['amount']}원" for r in state["receipts"])
    prompt = (
        f"출장 {state['trip_id']}의 경비 내역입니다.\n"
        f"{lines}\n"
        f"합계는 {state['total']}원입니다.\n"
        "이 내역을 한국어 한 문장으로 요약하세요. 숫자는 주어진 값을 그대로 쓰세요."
    )
    answer = model.invoke(prompt)
    return {"report": answer.content.strip(), "log": ["요약 작성"]}