def extract_nested_value(obj, keys):
    """извлекает значение из вложенных структур данных по цепочке ключей"""
    current = obj

    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return None
        current = current[key]

    return current


def process_dictionary_with_config(dictionary, config):
    """обрабатывает один словарь согласно словару-конфигу"""
    result = {}
    for atribute, rule in config.items():
        if isinstance(rule, tuple):
            path, func = rule
            raw = extract_nested_value(dictionary, path)
            result[atribute] = func(raw) if raw is not None else None
        else:
            result[atribute] = extract_nested_value(dictionary, rule)
    return result


def process_list_of_dicts_with_config(list_of_dicts, config):
    """обрабатывает список словарей, эта функция обрабатывает список призов"""
    return [process_dictionary_with_config(d, config) for d in list_of_dicts]


def create_processor(config, list_processor=False):
    """создает готовый процессор с предзагруженной конфигурацией"""
    if list_processor:
        return lambda data: process_list_of_dicts_with_config(data, config)
    return lambda data: process_dictionary_with_config(data, config)
