from json_dict_processing import extract_nested_value
from json_dict_processing import process_dictionary_with_config


def test_extract():
    assert extract_nested_value({'a': {'b': 1}}, ['a', 'b']) == 1
    assert extract_nested_value({'a': 1}, ['a', 'b']) is None


def test_process():
    d = {'a': {'b': '2020'}}
    cfg = {'year': (['a', 'b'], int)}
    assert process_dictionary_with_config(d, cfg) == {'year': 2020}
