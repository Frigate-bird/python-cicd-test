from discount import get_discount

def test_gold_discount():
    assert get_discount(100, "gold") == 20

def test_normal_user_no_discount():
    assert get_discount(100, "regular") == 0
