import pytest
from ordercalc import StockLedger


def test_receive_and_reserve():
    ledger = StockLedger()
    assert ledger.receive("SKU-A", 10) == 10
    assert ledger.reserve("SKU-A", 4) == 6
    assert ledger.available("SKU-A") == 6


def test_insufficient_stock_raises():
    ledger = StockLedger()
    ledger.receive("SKU-B", 2)
    with pytest.raises(ValueError):
        ledger.reserve("SKU-B", 5)
