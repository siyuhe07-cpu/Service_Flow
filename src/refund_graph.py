from argparse import ArgumentParser
from typing import Literal, NotRequired, TypedDict

from langgraph.graph import END, START, StateGraph

from workflow import handle_request, identify_intent


class RefundState(TypedDict):
    message: str
    order_id: str
    intent: NotRequired[str]
    reply: NotRequired[str]


def classify(state: RefundState) -> dict[str, str]:
    return {"intent": identify_intent(state["message"])}


def route(state: RefundState) -> Literal["query_refund", "unsupported"]:
    if state["intent"] == "refund_progress":
        return "query_refund"
    return "unsupported"


def query_refund(state: RefundState) -> dict[str, str]:
    return {"reply": handle_request(state["intent"], state["order_id"])}


def unsupported(state: RefundState) -> dict[str, str]:
    return {"reply": handle_request(state["intent"])}


builder = StateGraph(RefundState)
builder.add_node("classify", classify)
builder.add_node("query_refund", query_refund)
builder.add_node("unsupported", unsupported)
builder.add_edge(START, "classify")
builder.add_conditional_edges("classify", route)
builder.add_edge("query_refund", END)
builder.add_edge("unsupported", END)
graph = builder.compile()


def main() -> None:
    parser = ArgumentParser(description="运行退款进度查询图")
    parser.add_argument("message", help="售后诉求")
    parser.add_argument("order_id", nargs="?", default="", help="订单号")
    args = parser.parse_args()

    inputs = {"message": args.message, "order_id": args.order_id}
    for update in graph.stream(inputs, stream_mode="updates"):
        print(update)


if __name__ == "__main__":
    main()