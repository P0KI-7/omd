from aggregations import get_mean, get_median, get_top_n


def test_mean():
    data = [{'val': 10}, {'val': 20}, {'val': 30}]
    assert get_mean(data, 'val') == 20


def test_median():
    data = [{'val': 10}, {'val': 20}, {'val': 30}]
    assert get_median(data, 'val') == 20


def test_top_n():
    data = [{'val': 10}, {'val': 50}, {'val': 30}]
    assert get_top_n(data, 'val', n=2)[0]['val'] == 50
