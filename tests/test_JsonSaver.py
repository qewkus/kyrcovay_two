import os
import json
import pytest

from src.JsonSaver import JsonSaver


@pytest.fixture
def temp_json(tmp_path):
    file_path = tmp_path / "test_vacancys.json"
    saver = JsonSaver(file_name=str(file_path))
    return saver
    # saver = JsonSaver(file_name="test_vacancys.json")
    # saver._JsonSaver__file_name = tmp_path / "test_vacancys.json"
    # with open(saver._JsonSaver__file_name, 'w', encoding='utf-8') as file:
    #     json.dump([], file)
    # return saver


def test_get_file_and_add_file(temp_json):
    data = [{"name": "Python Dev", "url": "https://hh.ru/vac/123"}]
    temp_json.add_file(data)
    result = temp_json.get_file()
    assert len(result) == 1


def test_get_file_and_add_file_dup(temp_json):
    data = [{"name": "Python Dev", "url": "https://hh.ru/vac/123"}]
    temp_json.add_file(data)
    result = temp_json.get_file()
    assert len(result) == 1


def test_delet_file(temp_json):
    data = [{"name": "Python Dev", "url": "https://hh.ru/vac/123"}]
    temp_json.add_file(data)
    temp_json.delete_file("https://hh.ru/vac/123")
    result = temp_json.get_file()
    assert len(result) == 0
