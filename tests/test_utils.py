from unittest.mock import patch

import pytest

from src.JsonSaver import JsonSaver
from src.API_hh import GetApiHH
from src.Vacancys import Vacancy
from src.utils import filter_vacancies, get_vacancies_by_salary, sort_vacancies, get_top_vacancies, user_interaction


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


def test_filter_vacancies_now_match(vacancy_list):
    result = filter_vacancies(vacancy_list, ["Go"])
    assert len(result) == 0
    assert result == []


def test_get_vacancies_by_salary(vacancy_list):
    result = get_vacancies_by_salary(vacancy_list, "60000 - 110000")
    assert any(vacancy.salary_from >= 60000 for vacancy in result)
    assert all(vacancy.salary_from <= 110000 and vacancy.salary_to >= 60000 for vacancy in result)


def test_get_vacancies_by_salary_now_match(vacancy_list):
    result = get_vacancies_by_salary(vacancy_list, "invalid")
    assert result == []


def test_sort_vacancies(vacancy_list):
    result = sort_vacancies(vacancy_list)
    assert result[0].salary_from >= result[-1].salary_from


def test_sort_vacancies_now_match():
    vacancies = [
        Vacancy("A", "desc", "url", 100000, 150000),
        Vacancy("B", "desc", "url", 100000, 150000)
    ]
    result = sort_vacancies(vacancies)
    assert len(result) == 2


def test_get_top_vacancies(vacancy_list):
    result = get_top_vacancies(vacancy_list, 2)
    assert len(result) == 2


def test_get_top_vacancies_now_match(vacancy_list):
    result = get_top_vacancies(vacancy_list, 5)
    assert len(result) == len(vacancy_list)


def test_empty_list():
    assert filter_vacancies([], ["Python"]) == []
    assert get_vacancies_by_salary([], "10000 - 20000") == []
    assert sort_vacancies([]) == []
    assert get_top_vacancies([], 5) == []


@pytest.fixture
def mock_vacancies():
    return [
        Vacancy("Python Dev", "Опыт работы", "url1", 120000, 150000),
        Vacancy("Junior Dev", "без опыта", "url2", 60000, 80000)
    ]

def test_user_interaction_success():
    user_inputs = [
        "Python",
        "1",
        "Опыт",
        "100000 - 150000"
    ]

    with patch("builtins.input", side_effect=user_inputs), \
        patch("builtins.print") as mock_print:
        try:
            user_interaction()
        except Exception:
            pass
