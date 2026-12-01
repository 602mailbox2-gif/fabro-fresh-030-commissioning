from decimal import Decimal
from ordercalc import LineItem
from ordercalc.reporting import build_order_report


def test_build_order_report():
    items = [
        LineItem("WIDGET-1", 2, Decimal("19.99"), taxable=True),
        LineItem("SERVICE-1", 1, Decimal("50.00"), taxable=False),
    ]
    rep = build_order_report("Acme Corp", items, Decimal("0.0825"))
    assert rep == {
        "customer": "Acme Corp",
        "item_count": "2",
        "subtotal": "89.98",
        "tax": "3.30",
        "total": "93.28",
    }
