def apply_discount(price: float, percent: float) -> float:
    if price < 0:
        raise ValueError("Price must be non-negative")
    if not 0 <= percent <= 100:
        raise ValueError("Percent must be between 0 and 100")
    return price - price * percent / 100
