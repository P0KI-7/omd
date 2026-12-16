from dataset_helpers import filter, group_by


def test_filter():
    data = [{'name': 'A', 'age': 20}, {'name': 'B', 'age': 30}]
    res = filter(data, lambda x: x['age'] > 25)
    assert len(res) == 1 and res[0]['name'] == 'B'


def test_group_by():
    data = [{'c': 'USA', 'v': 1}, {'c': 'USA', 'v': 2}, {'c': 'UK', 'v': 3}]
    res = group_by(data, ['c'])
    assert len(res[('USA',)]) == 2
    assert len(res[('UK',)]) == 1
