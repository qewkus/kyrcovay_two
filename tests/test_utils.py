import pytest

from src.Vacancys import Vacancy
from src.utils import filter_vacancies, get_vacancies_by_salary, sort_vacancies, get_top_vacancies


@pytest.fixture
def vacancy_list():
    return [
        Vacancy("Python Dev", "Опыт работы", "url1", 120000, 150000),
        Vacancy("Junior Dev", "без опыта", "url2", 60000, 80000),
        Vacancy("QA Engineer", None, "url3", 90000, 110000)
    ]

def test_filter_vacancies(vacancy_list):
    result = filter_vacancies(vacancy_list, ["Опыт"])
    assert len(result) == 2
    assert "Python" in result[0].name


def test_get_vacancies_by_salary(vacancy_list):
    result = get_vacancies_by_salary(vacancy_list, "60000 - 110000")
    assert any(vacancy.salary_from >= 60000 for vacancy in result)


def test_sort_vacancies(vacancy_list):
    result = sort_vacancies(vacancy_list)
    assert result[0].salary_from >= result[-1].salary_from


def test_get_top_vacancies(vacancy_list):
    result = get_top_vacancies(vacancy_list, 2)
    assert len(result) == 2
