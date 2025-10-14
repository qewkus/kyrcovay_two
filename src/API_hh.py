import time
from abc import ABC, abstractmethod

import requests


class AbstractGetApi(ABC):
    """
        Класс для подключения к Api и получения информации
    """

    def __init__(self):
        pass

    @abstractmethod
    def get_api(self):
        pass

    @abstractmethod
    def get_vacancy_from_api(self, keyword):
        pass

class GetApiHH(AbstractGetApi):
    """
        Класс для подключения к API HH.ru и получения данных вакансий,
        отфильтрованных по ключу.
    """

    def __init__(self):
        self.__url = 'https://api.hh.ru/vacancies'
        self.__headers = {'User-Agent': 'HH-User-Agent'}
        self.__params = {'text': '', 'page': 0, 'per_page': 100}
        self.__vacancies = []
        super().__init__()

    def __get_api(self):
        try:
            response = requests.get(self.__url, headers=self.__headers, params=self.__params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Ошибка: {e}")
            return []

    def get_api(self):
        return self.__get_api()

    def get_vacancy_from_api(self, keyword):
        self.__params['text'] = keyword
        self.__params['page'] = 0
        self.__vacancies = []
        while self.__params.get('page') != 20:
            data = self.__get_api()
            if not data or "items" not in data:
                break
            filter_vacancys = [item for item in data.get("items") if keyword.lower() in item["name"].lower()]
            self.__vacancies.extend(filter_vacancys)
            self.__params['page'] += 1
            time.sleep(0.3)
        return self.__vacancies


# if __name__ == '__main__':
#
#     parser = GetApiHH()
#     keyword = "Тестировщик"
#     vacancys = parser.get_vacancy_from_api(keyword)
#     print(vacancys)
#     print(f"Найдено вакансий: {len(vacancys)}")
#     for vacancy in vacancys[:5]:  # Показываем первые 5 вакансий
#         print(f"- {vacancy['name']}")
