import statistics


def get_mean(data, metric):
    """расчета среднего"""
    vals = [d[metric] for d in data if d.get(metric) is not None]
    return statistics.mean(vals) if vals else None


def get_median(data, metric):
    """расчета медианы"""
    vals = [d[metric] for d in data if d.get(metric) is not None]
    return statistics.median(vals) if vals else None


def get_top_n(data, metric, n=5, reverse=True):
    """вывод топ n-значений по какой-то метрике"""
    valid_data = [d for d in data if d.get(metric) is not None]
    return sorted(valid_data, key=lambda x: x[metric], reverse=reverse)[:n]


def get_max(data, metric):
    top = get_top_n(data, metric, n=1, reverse=True)
    return top[0][metric] if top else None


def get_min(data, metric):
    top = get_top_n(data, metric, n=1, reverse=False)
    return top[0][metric] if top else None
