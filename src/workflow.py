from tools import get_refund_status


def identify_intent(message: str) -> str:
    if "退款" in message and ("进度" in message or "到哪" in message):
        return "refund_progress"
    return "unsupported"


def handle_request(intent: str, order_id: str = "") -> str:
    if intent != "refund_progress":
        return "当前仅支持查询退款进度。"

    order_id = order_id.strip()
    if not order_id:
        return "请提供订单号。"

    status = get_refund_status(order_id)
    return f"订单 {order_id}：{status}"