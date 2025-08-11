import requests
import pytest


URL = 'https://api.pokemonbattle.ru/v2'
LEVEL = 5
CITY = 'Город'
trainer_id = 'id_тренера'
trainer_name = 'Имя_тренера'

def test_status_code():
    response = requests.get(url=f'{URL}/trainers', params = {'level':LEVEL, 'city':CITY}) 
    assert response.status_code == 200

def test_trainer_name_in_response():
    response = requests.get(url=f'{URL}/trainers', params = {'trainer_id':trainer_id})
    assert trainer_name in response.text, f"Имя '{trainer_name}' не найдено в ответе"