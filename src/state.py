import operator 
from typing import Annotated, TypedDict

class ExpenseState(TypedDict) :
    trip_id: str # 시작 할 때 넣어주는 값
    receipts: list[dict] # 영수증 목록 -> 첫 번째 노드가 채운다.
    total: int # 합계 -> 두 번째 노드가 계산
    report: str # 사람이 읽는 한 줄 -> 모델이 작성
    log: Annotated[list[str], operator.add] 

