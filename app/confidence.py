def get_confidence(query_type):
    scores = {
        "pre_sales_availability": 0.92,
        "pre_sales_pricing": 0.90,
        "post_sales_checkin": 0.88,
        "special_request": 0.75,
        "general_enquiry": 0.72,
        "complaint": 0.45
    }

    return scores.get(query_type, 0.50)


def get_action(score, query_type):
    if query_type == "complaint":
        return "escalate"

    if score > 0.85:
        return "auto_send"

    if score >= 0.60:
        return "agent_review"

    return "escalate"