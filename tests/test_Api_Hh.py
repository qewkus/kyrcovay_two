import pytest
from unittest.mock import Mock, patch
from src.API_hh import GetApiHH


@patch("src.API_hh.requests.get")
def test_get_api_HH(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {"items":[]}
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response
    api = GetApiHH()
    data = api.get_api()
    assert "items" in data


@patch("src.API_hh.requests.get")
def test_get_vacancy_from_api(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {"items": [{"name": "Python Dev"}]}
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response
    api = GetApiHH()
    vacancies = api.get_vacancy_from_api("Python")
    assert "Python" in vacancies[0]["name"]
