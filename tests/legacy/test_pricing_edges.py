from legacy.pricing import calculate_order_total


def test_empty_order_returns_zero():
    assert calculate_order_total([], "regular", None, "local") == 0.0


def test_zero_quantity_and_negative_price_are_ignored():
    items = [
        {"price": 100, "quantity": 0},
        {"price": -50, "quantity": 2},
        {"price": 100, "quantity": 1},
    ]

    assert calculate_order_total(items, "regular", None, "local") == 100.0


def test_nine_items_do_not_get_bulk_discount():
    items = [{"price": 10, "quantity": 9}]

    assert calculate_order_total(items, "regular", None, "local") == 90.0


def test_regular_customer_at_500_gets_no_discount():
    items = [{"price": 500, "quantity": 1}]

    assert calculate_order_total(items, "regular", None, "local") == 500.0


def test_regular_customer_above_500_gets_five_percent_discount():
    items = [{"price": 501, "quantity": 1}]

    assert calculate_order_total(items, "regular", None, "local") == 475.95


def test_regular_customer_at_1000_gets_five_percent_discount():
    items = [{"price": 1000, "quantity": 1}]

    assert calculate_order_total(items, "regular", None, "local") == 950.0


def test_regular_customer_above_1000_gets_ten_percent_discount():
    items = [{"price": 1001, "quantity": 1}]

    assert calculate_order_total(items, "regular", None, "local") == 900.9


def test_vip_customer_mid_order_gets_ten_percent_discount():
    items = [{"price": 600, "quantity": 1}]

    assert calculate_order_total(items, "vip", None, "local") == 540.0


def test_staff_customer_mid_order_gets_fifteen_percent_discount():
    items = [{"price": 600, "quantity": 1}]

    assert calculate_order_total(items, "staff", None, "local") == 510.0


def test_staff_customer_above_1000_gets_twenty_percent_discount():
    items = [{"price": 1200, "quantity": 1}]

    assert calculate_order_total(items, "staff", None, "local") == 960.0


def test_unknown_customer_type_gets_no_discount():
    items = [{"price": 1200, "quantity": 1}]

    assert calculate_order_total(items, "guest", None, "local") == 1200.0


def test_welcome_promo_applies_five_percent_discount():
    items = [{"price": 200, "quantity": 1}]

    assert calculate_order_total(items, "regular", "WELCOME", "local") == 190.0


def test_spring_promo_does_not_apply_at_300():
    items = [{"price": 300, "quantity": 1}]

    assert calculate_order_total(items, "regular", "SPRING", "local") == 300.0


def test_spring_promo_subtracts_50_above_300():
    items = [{"price": 301, "quantity": 1}]

    assert calculate_order_total(items, "regular", "SPRING", "local") == 251.0


def test_national_delivery_costs_60_at_800():
    items = [{"price": 800, "quantity": 1}]

    assert calculate_order_total(items, "guest", None, "national") == 860.0


def test_national_delivery_is_free_above_800():
    items = [{"price": 801, "quantity": 1}]

    assert calculate_order_total(items, "guest", None, "national") == 801.0


def test_international_delivery_costs_150_at_800():
    items = [{"price": 800, "quantity": 1}]

    assert calculate_order_total(items, "guest", None, "international") == 950.0


def test_international_delivery_drops_to_100_above_800():
    items = [{"price": 801, "quantity": 1}]

    assert calculate_order_total(items, "guest", None, "international") == 901.0
