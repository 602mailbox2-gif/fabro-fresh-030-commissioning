from __future__ import annotations


class StockLedger:
    def __init__(self) -> None:
        self._stock: dict[str, int] = {}

    def receive(self, sku: str, qty: int) -> int:
        if qty <= 0:
            raise ValueError("qty must be positive")
        self._stock[sku] = self._stock.get(sku, 0) + qty
        return self._stock[sku]

    def reserve(self, sku: str, qty: int) -> int:
        if qty <= 0:
            raise ValueError("qty must be positive")
        current = self._stock.get(sku, 0)
        if qty > current:
            raise ValueError(f"insufficient stock for {sku}: have {current}, need {qty}")
        self._stock[sku] = current - qty
        return self._stock[sku]

    def available(self, sku: str) -> int:
        return self._stock.get(sku, 0)
