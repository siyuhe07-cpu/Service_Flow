def get_refund_status(order_id: str) -> str:
    if order_id == "TEST-001":
        return "退款已受理"
    return "未找到该订单的退款记录"