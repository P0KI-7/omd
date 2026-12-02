import keyword
import json


class DictToObject:
    # здесь преобразование словаря в атрибуты
    # и обработка вложенных словарей и списков
    def __init__(self, mapping):
        for key, value in mapping.items():
            setattr(self, key, value)

    def __setattr__(self, key, value):
        if not isinstance(key, str):
            raise TypeError

        if keyword.iskeyword(key):
            key += '_'

        object.__setattr__(self, key, self._wrap(value))

    @classmethod
    def _wrap(cls, value):
        if isinstance(value, dict):
            return DictToObject(value)

        if isinstance(value, list):
            return [cls._wrap(item) for item in value]

        return value


class Advert(DictToObject):
    def __init__(self, mapping):
        super().__init__(mapping)

        if not hasattr(self, 'title'):
            raise ValueError

        if not hasattr(self, 'price'):
            self.price = 0

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError
        self._price = value

    def __str__(self):
        return f'{self.title} | {self.price} ₽'


class ColorizeMixin:
    def __str__(self):
        return f'\x1b[{self.repr_color_code}m{super().__str__()}\x1b[0m'


class ColoredAdvert(ColorizeMixin, Advert):
    repr_color_code = 33
# по MRO при print (__str__) сначала вызывается ColorixeMixin
# т.к. он записан левее и будет идти первее при вызове __mro__
# а уже super в ColorizeMixin вызывает Advert,
# т.к. он идёт следующим в mro у ColoredAdvert


class AnotherOne:
    def __init__(self, fill_char="#", empty_char=" "):
        self.fill_char = fill_char
        self.empty_char = empty_char
        self.matrix = [[0] * 5 for _ in range(7)]

        # Рисуем единицу:
        for i in range(7):
            self.matrix[i][2] = 1
        self.matrix[6] = [1] * 5
        self.matrix[1][1] = 1
        self.matrix[2][0] = 1

    def __str__(self):
        lines = [
            ''.join(
                self.fill_char if cell == 1 else self.empty_char for cell in row
            )
            for row in self.matrix
        ]
        return '\n'.join(lines)


class ColorAnotherOne(ColorizeMixin, AnotherOne):
    repr_color_code = 32


# 1
listing = json.loads('''{
 "title": "Вельш-корги",
 "price": 1000,
 "class": "dogs",
 "location": {"address": "Тишково"},
 "photos": [{"url": "https://example.com/corgi.jpg"}]
}''')

ad = Advert(listing)

assert ad.location.address == "Тишково"
assert ad.photos[0].url == "https://example.com/corgi.jpg"
assert ad.class_ == "dogs"

# 2
free_ad = Advert({"title": "Учебник"})
assert free_ad.price == 0
free_ad.price = 200
assert free_ad.price == 200

# 3
assert str(ad) == "Вельш-корги | 1000 ₽"
assert str(free_ad) == "Учебник | 200 ₽"
assert str(ColoredAdvert(listing)) == "\x1b[33mВельш-корги | 1000 ₽\x1b[0m"

print(AnotherOne())
print(ColorAnotherOne())

try:
    Advert({'price': 100})
except ValueError:
    print('нет title')

try:
    Advert({'title': 'учебник', 'price': -100})
except ValueError:
    print('отрицательная цена')

test_ad = Advert({'title': 'учебник', 'price': 200})

try:
    test_ad.price = -100
except ValueError:
    assert test_ad.price == 200

assert str(ColorAnotherOne()) == (
    "\x1b[32m" + str(AnotherOne()) + "\x1b[0m"
)
