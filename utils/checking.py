'''Методы для проверки ответов'''
import json

from requests import Response


class Checking():

    '''Метод для проверки статус кода'''
    @staticmethod
    def check_status_code(result, status_code):
        assert status_code == result.status_code
        if result.status_code == status_code:
            print(f'Успешно! Статyс код = {result.status_code}')
        else:
            print(f'Провал! Статyс код = {result.status_code}')


    ''' Метод для проверки полей'''
    @staticmethod
    def check_json_token(result, expected_value):
        fields = json.loads(result.text)
        assert list(fields) == expected_value, 'ОШИБКА, Список полей не совпадает'
        print(list(fields))
        print("Все поля присутствуют")