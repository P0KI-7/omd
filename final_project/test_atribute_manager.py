from atribute_manager import add_field, delete_field


def test_add_delete_field():
    data = [{'a': 1}]
    add_field(data, 'b', lambda x: x['a'] + 10)
    assert data[0]['b'] == 11
    delete_field(data, 'b')
    assert 'b' not in data[0]
