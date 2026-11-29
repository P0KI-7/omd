from json_dict_processing import create_processor


CONFIG_PRIZES = {
    'prize_amount': ['prizeAmount'],
    'prize_amount_adjusted': ['prizeAmountAdjusted'],
    'award_year': (['awardYear'], int),
    'category_en': ['category', 'en'],
    'prize_status': ['prizeStatus'],
    'motivation_en': ['motivation', 'en'],
}


def prize_processor():
    """создает процессор для обработки списков призов"""
    return create_processor(CONFIG_PRIZES, list_processor=True)
