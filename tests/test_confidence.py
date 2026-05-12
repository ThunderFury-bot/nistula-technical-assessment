from app.confidence import get_confidence, get_action

def test_confidence():
    score = get_confidence("pre_sales_pricing")
    assert score == 0.90

def test_action():
    action = get_action(0.90, "pre_sales_pricing")
    assert action == "auto_send"