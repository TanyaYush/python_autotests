import requests

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = 'тут_токен_тренера'
HEADER = { 'Content-Type' : 'application/json', 'trainer_token' : TOKEN}


body_create = {
    "name": "Имя_покемона",
    "photo_id": 12
}


body_name_change = {
    "pokemon_id": "id_созданного покемона",
    "name": "Новое_имя_покемона",
    "photo_id": 12
}

body_pokeball = {
    "pokemon_id": "id_созданного_покемона"
}


response_create = requests.post(url= f'{URL}/pokemons', headers = HEADER, json = body_create)
print(response_create.text)

response_name_change = requests.put(url=f'{URL}/pokemons', headers= HEADER, json=body_name_change)
print(response_name_change.text)

response_pokeball = requests.post(url=f'{URL}/trainers/add_pokeball', headers = HEADER, json = body_pokeball)
print(response_pokeball.text)