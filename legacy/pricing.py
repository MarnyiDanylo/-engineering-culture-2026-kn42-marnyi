"""Розрахунок вартості замовлення.

Модуль дістався разом із проєктом від попередньої команди. Він працює: тести
в `tests/legacy/` фіксують його поточну поведінку. Рефакторити цей модуль ви
будете на ЛР3, і ті самі тести мають лишитись зеленими без жодної правки.
"""

BULK_QUANTITY_THRESHOLD = 10
BULK_DISCOUNT_RATE = 0.05

HIGH_ORDER_THRESHOLD = 1000
MID_ORDER_THRESHOLD = 500
CUSTOMER_DISCOUNTS: dict[str, tuple[float, float]] = {
    "regular": (0.10, 0.05),
    "vip": (0.15, 0.10),
    "staff": (0.20, 0.15),
}

WELCOME_PROMO_CODE = "WELCOME"
WELCOME_DISCOUNT_RATE = 0.05
SPRING_PROMO_CODE = "SPRING"
SPRING_MIN_TOTAL = 300
SPRING_DISCOUNT_AMOUNT = 50

DELIVERY_FREE_THRESHOLD = 800
NATIONAL_DELIVERY_COST = 60
INTL_DISCOUNT_DELIVERY_COST = 100
INTL_BASE_DELIVERY_COST = 150


def _calculate_line_total(item: dict) -> float:
    quantity = item["quantity"]
    price = item["price"]
    if quantity <= 0 or price <= 0:
        return 0.0
    line = price * quantity
    if quantity >= BULK_QUANTITY_THRESHOLD:
        line -= line * BULK_DISCOUNT_RATE
    return line


def _customer_discount_rate(total: float, customer_type: str) -> float:
    rates = CUSTOMER_DISCOUNTS.get(customer_type)
    if rates is None:
        return 0.0
    high_rate, mid_rate = rates
    if total > HIGH_ORDER_THRESHOLD:
        return high_rate
    if total > MID_ORDER_THRESHOLD:
        return mid_rate
    return 0.0


def _apply_promo_code(total: float, promo_code: str | None) -> float:
    if promo_code == WELCOME_PROMO_CODE:
        return total - total * WELCOME_DISCOUNT_RATE
    if promo_code == SPRING_PROMO_CODE and total > SPRING_MIN_TOTAL:
        return total - SPRING_DISCOUNT_AMOUNT
    return total


def _calculate_delivery(total: float, region: str) -> int:
    if region == "local":
        return 0
    if region == "national":
        return 0 if total > DELIVERY_FREE_THRESHOLD else NATIONAL_DELIVERY_COST
    if total > DELIVERY_FREE_THRESHOLD:
        return INTL_DISCOUNT_DELIVERY_COST
    return INTL_BASE_DELIVERY_COST


def calculate_order_total(
    items: list[dict],
    customer_type: str,
    promo_code: str | None,
    region: str,
) -> float:
    total = sum(_calculate_line_total(item) for item in items)
    total -= total * _customer_discount_rate(total, customer_type)
    total = _apply_promo_code(total, promo_code)
    total = max(total + _calculate_delivery(total, region), 0.0)
    return round(total, 2)
