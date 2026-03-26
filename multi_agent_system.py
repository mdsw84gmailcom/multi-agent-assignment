def faq_agent(user_request: str) -> str:
    return f"FAQ Agent: Answered common question about '{user_request}'."


def crm_agent(customer_id: str) -> str:
    return f"CRM Agent: Retrieved customer data for customer ID '{customer_id}."


def log_agent(issue: str) -> str:
    return f"Log Agent: Found technical issue related to '{issue}'."


def escalation_agent(user_request: str) -> str:
    return f"Escalation Agent (Human-in-the-loop): Escalated case '{user_request}' to human reviewer."


def supervisor_agent(user_request: str) -> str:
    print("Supervisor: routing request...")

    request_lower = user_request.lower()

    if "refund" in request_lower or "complaint" in request_lower:
        return escalation_agent(user_request)

    if "order" in request_lower or "customer" in request_lower:
        return crm_agent("12345")  # stubbed function call

    if (
        "error" in request_lower
        or "bug" in request_lower
        or "login" in request_lower
        or "log in" in request_lower
    ):
        return log_agent(user_request)

    return faq_agent(user_request)


def main() -> None:
    print("Multi_Agent Customer Support System")
    print("Type 'exit' to quit.\n")

    while True:
        user_request = input("User: ")

        if user_request.lower() == "exit":
            print("System stopped.")
            break

        response = supervisor_agent(user_request)
        print(f"System: {response}\n")


if __name__ == "__main__":
    main()
