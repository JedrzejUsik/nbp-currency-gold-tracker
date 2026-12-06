def filter_rates(rates: list[dict], threshold: float) -> list[dict]:
    return [
        rate for rate in rates
            if rate["mid"] > threshold
    ]

def calculate_mean(rates: list[dict]) -> float:
    if  not rates:
        raise ValueError("Cannot calculate mean of an empty list")
    total = sum(rate["mid"] for rate in rates)
    return total/len(rates)
            

def calculate_min(rates: list[dict]) -> float:
    if not rates:
        raise ValueError("Cannot calculate minimum of an empty list")
    return min(rate["mid"] for rate in rates)

def calculate_max(rates: list[dict]) -> float:
    if not rates:
        raise ValueError("Cannot calculate maximum of an empty list")
    return max(rate["mid"] for rate in rates)
