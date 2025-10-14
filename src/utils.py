# Создание экземпляра класса для работы с API сайтов с вакансиями
from src.API_hh import GetApiHH
from src.JsonSaver import JsonSaver
from src.Vacancys import Vacancy

hh_api = GetApiHH()

# # Получение вакансий с hh.ru в формате JSON
# hh_vacancies = hh_api.get_vacancy_from_api("Python")
#
# # Преобразование набора данных из JSON в список объектов
# vacancies_list = Vacancy.cast_to_object_list(hh_vacancies)
#
# # Пример работы контструктора класса с одной вакансией
# vacancy = Vacancy("Python Developer", "<https://hh.ru/vacancy/123456>", "100 000-150 000 руб.", "Требования: опыт работы от 3 лет...")
#
# # Сохранение информации о вакансиях в файл
json_saver = JsonSaver()
# json_saver.add_file(vacancy)
# json_saver.delete_file(vacancy)

# Функция для взаимодействия с пользователем
def user_interaction():
    platforms = ["HeadHunter"]
    while True:
        search_query = input("Введите поисковый запрос: ")
        if not search_query.strip():
            print("Строка не должна быть пустая")
            continue
        while True:
            top_n = int(input("Введите количество вакансий для вывода в топ N: "))
            if top_n <= 0:
                print("Введите положительное число для вакансий")
                continue
            break
        filter_words = input("Введите ключевые слова для фильтрации вакансий: ").split()
        salary_range = input("Введите диапазон зарплат 100000 - 150000: ") # Пример: 100000 - 150000
        hh_vacancies = hh_api.get_vacancy_from_api(search_query)
        vacancies_list = Vacancy.cast_to_object_list(hh_vacancies)
        if not vacancies_list:
            print("Вакансии по данному запросу нет")
            continue
        json_saver.add_file(vacancies_list)
        filtered_vacancies = filter_vacancies(vacancies_list, filter_words)
        if not filtered_vacancies:
            print("Вакансия удовлетворяющая вашему ключевому слову не найдена")
            continue
        ranged_vacancies = get_vacancies_by_salary(filtered_vacancies, salary_range)
        if not ranged_vacancies:
            print("Вакансия удовлетворяющая вашему диапазону не найдена")
            continue

        sorted_vacancies = sort_vacancies(ranged_vacancies)
        top_vacancies = get_top_vacancies(sorted_vacancies, top_n)
        if not top_vacancies:
            print("Вакансии удовлетворяющие вашему запросу не найдены после сортировки")
        else:
            print("Работа программы завершена!")
            print_vacancies(top_vacancies)
        break


def filter_vacancies(vacancies_list, filter_words):
    return [vacancy for vacancy in vacancies_list if any(filter_word.lower() in (vacancy.description or '').lower() \
                                                         for filter_word in filter_words)]


def get_vacancies_by_salary(filtered_vacancies, salary_range):
    try:
        minimum_salary, maximum_salary = map(int, salary_range.replace(' ', '').split('-'))
    except ValueError:
        print("Неверный формат диапазона зарплат")
        return []
    ranged_vacancies = []
    for vacancy in filtered_vacancies:
        salary_low = int(vacancy.salary_from or 0)
        salary_high = int(vacancy.salary_to or 0)
        if (salary_low >= minimum_salary and salary_low <= maximum_salary) \
            or (salary_high >= minimum_salary and salary_high <= maximum_salary) \
            or (salary_low < minimum_salary and salary_high > maximum_salary):
            ranged_vacancies.append(vacancy)
    return ranged_vacancies


def sort_vacancies(ranged_vacancies):
    sorted_vacancies = sorted(ranged_vacancies, reverse=True)
    return sorted_vacancies


def get_top_vacancies(sorted_vacancies, top_n):
    top_vacancies = sorted_vacancies[:top_n]
    return top_vacancies


def print_vacancies(top_vacancies):
    for vacancies in top_vacancies:
        print(vacancies)
