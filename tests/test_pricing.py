from decimal import Decimal
import pytest
from ordercalc import (
    LineItem,
    calculate_subtotal,
    calculate_tax,
    calculate_total,
    format_currency,
    format_invoice_summary,
)

ZERO = Decimal("0.00")


def test_subtotal_and_tax():
    items = [
        LineItem("WIDGET-1", 2, Decimal("19.99"), taxable=True),
        LineItem("SERVICE-1", 1, Decimal("50.00"), taxable=False),
    ]
    assert calculate_subtotal(items) == Decimal("89.98")
    assert calculate_tax(items, Decimal("0.0825")) == Decimal("3.30")
    assert calculate_total(items, Decimal("0.0825")) == Decimal("93.28")


def test_negative_quantity_raises():
    with pytest.raises(ValueError):
        LineItem("BAD", -1, Decimal("10.00")).line_total()


def test_invoice_summary():
    items = [LineItem("BOLT", 4, Decimal("2.50"), taxable=True)]
    out = format_invoice_summary("Acme", items, Decimal("0.10"))
    assert out == "Customer: Acme | Items: 1 | Total: $11.00"


def test_currency_positive_cents():
    assert format_currency(1250) == "12.50"
    assert format_currency(100) == "1.00"


def test_currency_zero_cents():
    assert format_currency(0) == "0.00"


def test_currency_single_digit_cents():
    assert format_currency(5) == "0.05"
    assert format_currency(7) == "0.07"


def test_currency_negative_cents():
    assert format_currency(-505) == "-5.05"
    assert format_currency(-5) == "-0.05"


def test_currency_large_cents_stay_exact():
    big = 10**18 + 7
    parts = format_currency(big).split(".")
    assert len(parts[0]) == 17
    assert parts[1] == "07"


def test_empty_item_list_scales_to_zero():
    assert calculate_subtotal([]) == ZERO
    assert calculate_total([]) == ZERO
    assert calculate_tax([], Decimal("0.0825")) == ZERO


def test_line_item_guard_rails():
    with pytest.raises(ValueError):
        LineItem("BAD", -1, Decimal("10.00")).line_total()
    with pytest.raises(ValueError):
        LineItem("BAD", 1, Decimal("-0.01")).line_total()
    with pytest.raises(ValueError):
        calculate_tax([LineItem("OK", 1, Decimal("1.00"))], Decimal("-0.01"))


def test_sub_cent_quantizes_exactly():
    assert LineItem("X", 3, Decimal("0.01")).line_total() == Decimal("0.03")
    assert LineItem("X", 3, Decimal("0.005")).line_total() == Decimal("0.02")
    assert LineItem("W", 0, Decimal("19.99")).line_total() == ZERO
    assert LineItem("Болт", 3, Decimal("0.01")).line_total() == Decimal("0.03")


def test_taxable_mix_routes_tax_to_taxable_lines():
    untaxed = [
        LineItem("NUT", 5, Decimal("0.01"), taxable=False),
        LineItem("BOLT", 7, Decimal("2.50"), taxable=False),
    ]
    assert calculate_subtotal(untaxed) == Decimal("17.55")
    assert calculate_tax(untaxed, Decimal("0.0825")) == ZERO
    assert calculate_total(untaxed, Decimal("0.0825")) == Decimal("17.55")

    mixed = [
        LineItem("WIDGET-1", 2, Decimal("19.99"), taxable=True),
        LineItem("SERVICE-1", 1, Decimal("50.00"), taxable=False),
    ]
    assert calculate_subtotal(mixed) == Decimal("89.98")
    assert calculate_tax(mixed, Decimal("0.0825")) == Decimal("3.30")
    assert calculate_total(mixed, Decimal("0.0825")) == Decimal("93.28")


def test_formatter_and_invoice_agree_on_cents():
    items = [LineItem("BOLT", 4, Decimal("2.50"), taxable=True)]
    rate = Decimal("0.10")
    subtotal = calculate_subtotal(items)
    total = calculate_total(items, rate)
    summary = format_invoice_summary("Acme", items, rate)
    rendered = summary.split("$", 1)[1]
    assert subtotal == Decimal("10.00")
    assert total == Decimal("11.00")
    assert format_currency(1100) == "11.00"
    assert rendered == f"{total:.2f}"
    assert summary == "Customer: Acme | Items: 1 | Total: $11.00"
    assert rendered == "11.00"
