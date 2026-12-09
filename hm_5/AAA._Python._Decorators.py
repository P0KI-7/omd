import sys
import functools
from datetime import datetime

# Задача 1
# Подменим метод `write` у объекта `sys.stdin` на функцию,
# которая допечатывает к тексту текущую метку времени.


original_write = sys.stdout.write


def my_write(string_text):
    if string_text == '':
        return 0

    if string_text == '\n':
        return original_write(string_text)

    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    original_write(f'[{timestamp}]: {string_text}')

    return len(string_text)


sys.stdout.write = my_write

print('1, 2, 3')


sys.stdout.write = original_write


# Задача 2
# Упакуйте только что написанный код в декторатор.
# Весь вывод фукнции должен быть помечен временными метками

def timed_output(function):

    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        original_write = sys.stdout.write

        def my_write(string_text):
            if string_text == '':
                return 0

            if string_text == '\n':
                return original_write(string_text)

            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            original_write(f'[{timestamp}]: {string_text}')

            return len(string_text)

        sys.stdout.write = my_write

        try:
            return function(*args, **kwargs)
        finally:
            sys.stdout.write = original_write

    return wrapper


@timed_output
def print_greeting(name):
    print(f'Hello, {name}!')


print_greeting("Nikita")


# Задача 3
# Напишите декторатор, который будет перенаправлять вывод фукнции в файл.
# Подсказка: вы можете заменить объект sys.stdout каким-нибудь другим объектом.


def redirect_output(filepath):

    def decorator(function):

        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            original_stdout = sys.stdout

            with open(filepath, 'w', encoding='utf-8') as file:
                sys.stdout = file

                try:
                    return function(*args, **kwargs)
                finally:
                    sys.stdout = original_stdout

        return wrapper

    return decorator


@redirect_output('./function_output.txt')
def calculate():
    for power in range(1, 5):
        for num in range(1, 20):
            print(num ** power, end=' ')
        print()


calculate()

with open('function_output.txt', 'r', encoding='utf-8') as f:
    print(f.read())
