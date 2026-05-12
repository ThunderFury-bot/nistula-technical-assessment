from app.classifier import classify_message


def test_pricing():
    assert classify_message("what is rate") == "pre_sales_pricing"