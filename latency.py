def mean_latency(values):
    if not values:
        raise ValueError("no values")
    return sum(values) / len(values)


def is_slow(value, threshold=200):
    return value > threshold

