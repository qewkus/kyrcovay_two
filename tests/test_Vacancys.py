import pytest
from src.Vacancys import Vacancy



def test_Vacancys_create():
    vacancy = Vacancy(
        name="Python Developer",
        description="Develop Python applications",
        url="http://example.com/python-dev",
        salary_from=50000,
        salary_to=70000
    )
    assert vacancy.name == "Python Developer"
    assert vacancy.description == "Develop Python applications"
    assert vacancy.url == "http://example.com/python-dev"
    assert vacancy.salary_from == 50000
    assert vacancy.salary_to == 70000


def test_invite_celery():
    vacancy = Vacancy(
        name="Python Developer",
        description="Develop Python applications",
        url="http://example.com/python-dev",
        salary_from=0,
        salary_to="70000"
    )
    assert vacancy.name == "Python Developer"
    assert vacancy.description == "Develop Python applications"
    assert vacancy.url == "http://example.com/python-dev"
    assert vacancy.salary_from == 0
    assert vacancy.salary_to == 70000


def test_to_dict():
    vacancy = Vacancy(
        name="Python Developer",
        description="Develop Python applications",
        url="http://example.com/python-dev",
        salary_from=50000,
        salary_to=70000
    )
    vacancy_dict = vacancy.to_dict()
    assert vacancy_dict['name'] == "Python Developer"
    assert vacancy_dict['description'] == "Develop Python applications"
    assert vacancy_dict['url'] == "http://example.com/python-dev"
    assert vacancy_dict['salary_from'] == 50000
    assert vacancy_dict['salary_to'] == 70000


def test_lt():
    v1 = Vacancy("A", "desc", "url1", 50000, 60000)
    v2 = Vacancy("B", "desc", "url2", 100000, 120000)
    assert v1 != v2
    assert v2 > v1
    assert v1 < v2


def test_cast_object_list():
    data = [{
        "name": "Python Dev",
        "snippet": {"requirement": "Опыт работы 3 года"},
        "alternate_url": "https://hh.ru/vac/123",
        "salary": None
    }]
    result = Vacancy.cast_to_object_list(data)
    assert result[0].salary_from == 0
    assert result[0].description == "Опыт работы 3 года"
    assert result[0].url == "https://hh.ru/vac/123"


