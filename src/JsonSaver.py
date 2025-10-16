import json
import os
from abc import ABC, abstractmethod


class AbstractJsonSaver(ABC):

    @abstractmethod
    def get_file(self):
        pass

    @abstractmethod
    def add_file(self):
        pass

    @abstractmethod
    def delete_file(self):
        pass

class JsonSaver(AbstractJsonSaver):

    def __init__(self, file_name: str = 'vacancies.json'):
        project_root = os.path.dirname(os.path.dirname(__file__))
        data_dir = os.path.join(project_root, "data")
        os.makedirs(data_dir, exist_ok=True)

        self.__file_name = os.path.join(data_dir, file_name)
        if not os.path.exists(self.__file_name):
            with open(self.__file_name, 'w', encoding='utf-8') as file:
                json.dump([], file, ensure_ascii = False, indent = 4)
    def get_file(self):
        with open(self.__file_name, 'r', encoding='utf-8') as file:
            return json.load(file)

    def add_file(self, data):
        excisting_data = self.get_file()
        excisting_url = {vac.get("url") for vac in excisting_data if 'url' in vac}
        new_data = []
        for vac in data:
            if hasattr(vac, "to_dict"):
                vac_dict = vac.to_dict()
            elif isinstance(vac, dict):
                vac_dict = vac
            else:
                continue
            if vac_dict["url"] not in excisting_url:
                new_data.append(vac_dict)

        if not new_data:
            print("Новых данных для добавления нет")
            return excisting_data

        updated_data = excisting_data + new_data
        with open(self._JsonSaver__file_name, 'w', encoding='utf-8') as f:
            json.dump(updated_data, f, ensure_ascii=False, indent=4)
        return updated_data



    def delete_file(self, vacancy_url):
        excisting_data = self.get_file()
        update_data = [vac for vac in excisting_data if vac.get('url') != vacancy_url]
        with open(self.__file_name, 'w', encoding='utf-8') as file:
            json.dump(update_data, file, ensure_ascii=False, indent=4)
        return update_data


if __name__ == '__main__':

    json_saver = JsonSaver()
    vacancy = [{"name": "Python Developer", "url": "https://hh.ru/vacancy/123", "salary_from": 120000},
        {"name": "QA Engineer", "url": "https://hh.ru/vacancy/456", "salary_from": 90000},]
    all_data = json_saver.get_file()
    print(all_data)

    update_data = json_saver.add_file(vacancy)
    print(update_data)

    delete_data = json_saver.delete_file("https://hh.ru/vacancy/456")
    print(delete_data)
