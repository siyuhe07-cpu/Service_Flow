from workflow import handle_request, identify_intent


def main() -> None:
    message = input("请输入售后诉求：").strip()
    intent = identify_intent(message)

    order_id = ""
    if intent == "refund_progress":
        order_id = input("请输入订单号：")

    print(handle_request(intent, order_id))


if __name__ == "__main__":
    main()