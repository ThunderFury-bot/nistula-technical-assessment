def classify_message(message: str) -> str:
    text = message.lower()

    # complaint (keep FIRST)
    if any(word in text for word in [
        "not working",
        "not happy",
        "refund",
        "issue",
        "problem",
        "broken",
        "complaint",
        "bad"
    ]):
        return "complaint"

    # availability
    elif any(word in text for word in [
        "available",
        "availability"
    ]):
        return "pre_sales_availability"

    # pricing
    elif any(word in text for word in [
        "rate",
        "price",
        "cost"
    ]):
        return "pre_sales_pricing"

    # check-in
    elif any(word in text for word in [
        "check in",
        "wifi",
        "password"
    ]):
        return "post_sales_checkin"

    # special request
    elif any(word in text for word in [
        "early check",
        "airport",
        "transfer"
    ]):
        return "special_request"

    else:
        return "general_enquiry"