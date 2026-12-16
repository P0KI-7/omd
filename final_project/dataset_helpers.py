def filter(data, condition):
    """аналог sql-ного where"""
    return [row for row in data if condition(row)]


def group_by(data, keys):
    """аналог sql-ного групбая"""
    grouped = {}
    for row in data:
        vals = tuple(row.get(key) for key in keys)
        if vals not in grouped:
            grouped[vals] = []
        grouped[vals].append(row)
    return grouped


def apply_aggregations(grouped_data, agg_func, metric):
    """функция для применения агрегаций"""
    return {k: agg_func(v, metric) for k, v in grouped_data.items()}
