def add_field(data, name_field, func):
    """добавление полей"""
    for row in data:
        row[name_field] = func(row)
    return data


def delete_field(data, name_field):
    """удаление полей"""
    for row in data:
        row.pop(name_field, None)
    return data
