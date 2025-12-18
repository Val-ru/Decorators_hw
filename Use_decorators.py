import inspect
from datetime import datetime
import os
def logger(old_function):

    def new_function(*args, **kwargs):

        time = datetime.now()
        result = old_function(*args, **kwargs)

        with open('main.log', 'a', encoding='CP1251') as f:
            f.write(f'Время вызова функции: {time}. Имя: {old_function.__name__}. Аргументы: {args}, {kwargs}. Результат: {result}\n')
            f.close()
        return result
    return new_function

def new_logger(path):
    def __loger(old_function):
        def new_function(*args, **kwargs):
            time = datetime.now()
            result = old_function(*args, **kwargs)

            with open(path, 'a', encoding='utf-8') as f:
                f.write(
                    f'Время вызова функции: {time}. Имя: {old_function.__name__}. Аргументы: {args}, {kwargs}. Результат: {result}\n')
                f.close()
            return result
        return new_function
    return __loger