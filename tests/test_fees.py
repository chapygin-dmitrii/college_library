
from college_library.fees import calculate_late_fee


def test_no_delay():
    assert calculate_late_fee(0) == 0


def test_one_day_delay():
    assert calculate_late_fee(1) == 10


def test_five_days_delay():
    assert calculate_late_fee(5) == 50


def test_ten_days_delay():
    assert calculate_late_fee(10) == 100


def test_negative_days():
    assert calculate_late_fee(-3) == 0
