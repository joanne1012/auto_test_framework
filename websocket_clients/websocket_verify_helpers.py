import jsonschema
from datetime import datetime
def validate_orderbook_levels(levels, depth):
    assert len(levels) <= depth, f"More levels ({len(levels)}) than requested depth ({depth})"

    for level in levels:
        assert len(level) == 3, "Level should have 3 elements"
        price, size, count = level

        # Validate price and size format
        assert is_valid_number(price), f"Invalid price: {price}"
        assert is_valid_number(size), f"Invalid size: {size}"
        assert count.isdigit(), f"Invalid order count: {count}"

        # Validate positive values
        assert float(price) > 0, f"Price should be positive: {price}"
        assert float(size) >= 0, f"Size should be non-negative: {size}"
        assert int(count) >= 0, f"Order count should be non-negative: {count}"

def validate_orderbook_order(asks, bids):
    # Validate ask prices in ascending order
    prev_ask = 0
    for ask in asks:
        price = float(ask[0])
        assert price > prev_ask, "Asks not in ascending order"
        prev_ask = price

    # Validate bid prices in descending order
    prev_bid = float('inf')
    for bid in bids:
        price = float(bid[0])
        assert price < prev_bid, "Bids not in descending order"
        prev_bid = price


def is_valid_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

def validate_timestamps(tt, t):
    # Validate timestamp reasonableness
    current_time = datetime.now().timestamp() * 1000
    assert tt <= current_time, f"Book update time in future: {tt}"
    assert t <= current_time, f"Message time in future: {t}"
    assert t >= tt, f"Message time before book update: {t} < {tt}"
